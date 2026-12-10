import * as ort from 'onnxruntime-web/wasm'

const BASE = import.meta.env.BASE_URL || './'

ort.env.wasm.wasmPaths = new URL(`${BASE}ort/`, window.location.href).href
ort.env.wasm.numThreads = 1
ort.env.wasm.proxy = false

export const EXPECTED_MODEL_BYTES = 22385102

let cachedSession = null
let sessionPromise = null
const progressListeners = new Set()

function emitProgress(info) {
  progressListeners.forEach((cb) => {
    try {
      cb(info)
    } catch {
      // ignore listener error
    }
  })
}

async function fetchModelBytes(url) {
  const res = await fetch(url)
  if (!res.ok) {
    throw new Error(`模型下载失败 (HTTP ${res.status})`)
  }

  const headerTotal = Number(res.headers.get('content-length') || 0)
  const estimatedTotal = headerTotal > 0 ? Math.max(headerTotal, EXPECTED_MODEL_BYTES) : EXPECTED_MODEL_BYTES

  if (!res.body) {
    emitProgress({ loaded: 0, total: estimatedTotal, percent: 0, phase: 'downloading' })
    const buf = await res.arrayBuffer()
    emitProgress({ loaded: buf.byteLength, total: buf.byteLength, percent: 100, phase: 'initializing' })
    return new Uint8Array(buf)
  }

  const reader = res.body.getReader()
  const chunks = []
  let loaded = 0

  emitProgress({ loaded: 0, total: estimatedTotal, percent: 0, phase: 'downloading' })

  while (true) {
    const { done, value } = await reader.read()
    if (done) break
    chunks.push(value)
    loaded += value.byteLength
    const total = Math.max(estimatedTotal, loaded)
    const percent = Math.min(99, Math.round((loaded / total) * 100))
    emitProgress({ loaded, total, percent, phase: 'downloading' })
  }

  const bytes = new Uint8Array(loaded)
  let offset = 0
  for (const chunk of chunks) {
    bytes.set(chunk, offset)
    offset += chunk.byteLength
  }
  emitProgress({ loaded: bytes.byteLength, total: bytes.byteLength, percent: 100, phase: 'initializing' })
  return bytes
}

export async function loadOnnxModel(onProgress) {
  if (cachedSession) {
    onProgress?.({
      loaded: EXPECTED_MODEL_BYTES,
      total: EXPECTED_MODEL_BYTES,
      percent: 100,
      phase: 'ready',
    })
    return cachedSession
  }
  if (onProgress) {
    progressListeners.add(onProgress)
  }
  if (sessionPromise) return sessionPromise

  const modelUrl = new URL(`${BASE}models/final_resnet18.onnx`, window.location.href).href

  sessionPromise = (async () => {
    try {
      const modelBytes = await fetchModelBytes(modelUrl)
      const session = await ort.InferenceSession.create(modelBytes, {
        executionProviders: ['wasm'],
        graphOptimizationLevel: 'all',
      })
      cachedSession = session
      emitProgress({
        loaded: modelBytes.byteLength,
        total: modelBytes.byteLength,
        percent: 100,
        phase: 'ready',
      })
      return session
    } catch (err) {
      sessionPromise = null
      throw err
    } finally {
      progressListeners.clear()
    }
  })()

  return sessionPromise
}

async function decodeImageSource(file) {
  if (typeof createImageBitmap === 'function') {
    try {
      const bitmap = await createImageBitmap(file)
      return {
        source: bitmap,
        width: bitmap.width,
        height: bitmap.height,
        cleanup: () => bitmap.close(),
      }
    } catch {
      // fallback to HTMLImageElement
    }
  }

  return new Promise((resolve, reject) => {
    const url = URL.createObjectURL(file)
    const img = new Image()
    img.onload = () => {
      resolve({
        source: img,
        width: img.naturalWidth,
        height: img.naturalHeight,
        cleanup: () => URL.revokeObjectURL(url),
      })
    }
    img.onerror = () => {
      URL.revokeObjectURL(url)
      reject(new Error('无法解码图片文件'))
    }
    img.src = url
  })
}

function preprocessToTensor(source, w, h, imgSize) {
  // 先在透明底画布检测透明区域，决定是否自动对瘦高全身立绘聚焦上半身
  const probeCanvas = document.createElement('canvas')
  probeCanvas.width = w
  probeCanvas.height = h
  const probeCtx = probeCanvas.getContext('2d', { willReadFrequently: true })
  probeCtx.drawImage(source, 0, 0, w, h)
  const raw = probeCtx.getImageData(0, 0, w, h).data

  let transparentCount = 0
  let bx0 = w
  let by0 = h
  let bx1 = -1
  let by1 = -1

  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      const alpha = raw[(y * w + x) * 4 + 3]
      if (alpha < 128) transparentCount++
      if (alpha > 20) {
        if (x < bx0) bx0 = x
        if (x > bx1) bx1 = x
        if (y < by0) by0 = y
        if (y > by1) by1 = y
      }
    }
  }

  let sx = 0
  let sy = 0
  let sw = w
  let sh = h

  if (transparentCount / (w * h) > 0.2 && bx1 > bx0 && by1 > by0) {
    const bw = bx1 - bx0
    const bh = by1 - by0
    if (bh > bw * 1.2) {
      const cx = (bx0 + bx1) / 2
      let side = Math.max(Math.floor(bh * 0.42), Math.floor(bw * 0.55))
      side = Math.min(side, w, h)
      sx = Math.floor(Math.max(0, Math.min(w - side, cx - side / 2)))
      sy = Math.floor(Math.max(0, Math.min(h - side, by0 - side * 0.08)))
      sw = side
      sh = side
    }
  }

  // 铺白底并缩放到 imgSize x imgSize
  const outCanvas = document.createElement('canvas')
  outCanvas.width = imgSize
  outCanvas.height = imgSize
  const outCtx = outCanvas.getContext('2d', { willReadFrequently: true })
  outCtx.fillStyle = '#ffffff'
  outCtx.fillRect(0, 0, imgSize, imgSize)
  outCtx.imageSmoothingEnabled = true
  outCtx.imageSmoothingQuality = 'high'
  outCtx.drawImage(probeCanvas, sx, sy, sw, sh, 0, 0, imgSize, imgSize)

  const pixels = outCtx.getImageData(0, 0, imgSize, imgSize).data
  const planeSize = imgSize * imgSize
  const tensorData = new Float32Array(3 * planeSize)

  for (let i = 0; i < planeSize; i++) {
    const base = i * 4
    tensorData[i] = pixels[base] / 255.0
    tensorData[planeSize + i] = pixels[base + 1] / 255.0
    tensorData[2 * planeSize + i] = pixels[base + 2] / 255.0
  }

  return tensorData
}

function softmax(logits) {
  let maxVal = -Infinity
  for (let i = 0; i < logits.length; i++) {
    if (logits[i] > maxVal) maxVal = logits[i]
  }
  const exps = new Float32Array(logits.length)
  let sum = 0
  for (let i = 0; i < logits.length; i++) {
    const e = Math.exp(logits[i] - maxVal)
    exps[i] = e
    sum += e
  }
  const probs = new Array(logits.length)
  for (let i = 0; i < logits.length; i++) {
    probs[i] = exps[i] / sum
  }
  return probs
}

export async function predictWithOnnx(file, { topk = 5, imgSize = 224, classes = [], onProgress } = {}) {
  const session = await loadOnnxModel(onProgress)
  const t0 = performance.now()
  const decoded = await decodeImageSource(file)

  try {
    const tensorData = preprocessToTensor(decoded.source, decoded.width, decoded.height, imgSize)
    const inputTensor = new ort.Tensor('float32', tensorData, [1, 3, imgSize, imgSize])
    const outputs = await session.run({ input: inputTensor })
    const logitsTensor = outputs.logits || Object.values(outputs)[0]
    const probs = softmax(logitsTensor.data)

    const ranked = probs
      .map((score, idx) => ({
        class_id: idx,
        label: classes[idx]?.label || `类别 ${idx}`,
        score,
      }))
      .sort((a, b) => b.score - a.score)
      .slice(0, Math.min(topk, probs.length))

    return {
      filename: file.name || 'image',
      top1: ranked[0],
      topk: ranked,
      inference_ms: performance.now() - t0,
    }
  } finally {
    decoded.cleanup()
  }
}
