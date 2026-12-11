<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { CHARACTER_LIST, DEFAULT_MODEL_INFO, WORK_GROUPS } from './data/characters'
import { EXPECTED_MODEL_BYTES, loadOnnxModel, predictWithOnnx } from './utils/onnxPredictor'
import ImageCropModal from './components/ImageCropModal.vue'
import ModelInfoModal from './components/ModelInfoModal.vue'

const BASE = import.meta.env.BASE_URL || './'
const showBeian =
  typeof window !== 'undefined' &&
  (window.location.hostname === 'dreamqiu.cn' ||
    window.location.hostname.endsWith('.dreamqiu.cn'))

const fileInputRef = ref(null)
const isDragging = ref(false)
const isLoading = ref(false)
const errorMsg = ref('')

const engineMode = ref('api') // 优先探测同源 /api/info；若不可达（如 GitHub Pages）自动回退浏览器 ONNX
const onnxStatus = ref('idle') // 'idle' | 'loading' | 'ready' | 'error'
const onnxProgress = ref(0)
const onnxLoadedBytes = ref(0)
const onnxTotalBytes = ref(EXPECTED_MODEL_BYTES)
const onnxPhase = ref('downloading') // 'downloading' | 'initializing' | 'ready'
const onnxError = ref('')

const backendOnline = ref(false)
const checkingBackend = ref(true)
const starCount = ref(null)
const modelInfo = ref({ ...DEFAULT_MODEL_INFO })

const topkCount = ref(5)
const currentFile = ref(null)
const previewUrl = ref('')
const originalFile = ref(null)
const originalUrl = ref('')
const isCropped = ref(false)
const prediction = ref(null)
const history = ref([])
const showRoster = ref(true)
const activeWork = ref('全部')
const showCropModal = ref(false)
const showModelModal = ref(false)
const createdUrls = new Set()

function registerObjectUrl(file) {
  const url = URL.createObjectURL(file)
  createdUrls.add(url)
  return url
}

const workLookup = Object.fromEntries(CHARACTER_LIST.map((item) => [item.label, item.work]))

const rosterCharacters = computed(() => {
  if (Array.isArray(modelInfo.value.classes) && modelInfo.value.classes.length > 0) {
    return modelInfo.value.classes.map((label, idx) => ({
      id: idx,
      label,
      work: workLookup[label] || '角色',
    }))
  }
  return CHARACTER_LIST
})

const filteredRoster = computed(() => {
  if (activeWork.value === '全部') return rosterCharacters.value
  return rosterCharacters.value.filter((item) => item.work === activeWork.value)
})

const top1 = computed(() => {
  if (!prediction.value) return null
  return prediction.value.top1 || prediction.value.topk?.[0] || null
})

const topkList = computed(() => prediction.value?.topk || [])

const isLowConfidence = computed(() => {
  if (!top1.value || typeof top1.value.score !== 'number') return false
  const s = top1.value.score <= 1 ? top1.value.score : top1.value.score / 100
  return s < 0.35
})

function formatScore(score) {
  if (typeof score !== 'number' || Number.isNaN(score)) return '0.00%'
  const pct = score <= 1 ? score * 100 : score
  return `${pct.toFixed(2)}%`
}

function barWidth(score) {
  if (typeof score !== 'number' || Number.isNaN(score)) return '0%'
  const pct = score <= 1 ? score * 100 : score
  return `${Math.max(2, Math.min(100, pct)).toFixed(1)}%`
}

function confidenceLabel(score) {
  const s = score <= 1 ? score : score / 100
  if (s >= 0.5) return null
  if (s >= 0.35) return { text: '结果较接近，建议看 Top-5', tone: 'low' }
  return { text: '低置信度 · 可能不在收录角色内', tone: 'reject' }
}

const top1ConfidenceBadge = computed(() => {
  if (!top1.value || typeof top1.value.score !== 'number') return null
  return confidenceLabel(top1.value.score)
})

function formatMB(bytes) {
  if (typeof bytes !== 'number' || Number.isNaN(bytes) || bytes <= 0) return '0.0 MB'
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`
}

function handleOnnxProgress({ loaded, total, percent, phase } = {}) {
  if (typeof percent === 'number') onnxProgress.value = percent
  if (typeof loaded === 'number') onnxLoadedBytes.value = loaded
  if (typeof total === 'number' && total > 0) onnxTotalBytes.value = total
  if (phase) onnxPhase.value = phase
}

async function initOnnxModel() {
  if (onnxStatus.value === 'ready' || onnxStatus.value === 'loading') return
  onnxStatus.value = 'loading'
  onnxProgress.value = 0
  onnxLoadedBytes.value = 0
  onnxTotalBytes.value = EXPECTED_MODEL_BYTES
  onnxPhase.value = 'downloading'
  onnxError.value = ''
  try {
    await loadOnnxModel(handleOnnxProgress)
    onnxStatus.value = 'ready'
    onnxPhase.value = 'ready'
  } catch (err) {
    onnxStatus.value = 'error'
    onnxError.value = err?.message || '浏览器本地模型加载失败'
  }
}

async function fetchBackendInfo({ autoFallback = false, switchToApiOnSuccess = false } = {}) {
  checkingBackend.value = true
  const controller = new AbortController()
  const timer = setTimeout(() => controller.abort(), 2000)
  try {
    const res = await fetch('/api/info', { signal: controller.signal })
    if (!res.ok) throw new Error(`HTTP ${res.status}`)
    const contentType = res.headers.get('content-type') || ''
    if (!contentType.includes('application/json')) {
      throw new Error('Non-JSON response')
    }
    const data = await res.json()
    if (!data || !Array.isArray(data.classes)) {
      throw new Error('Invalid /api/info payload')
    }
    modelInfo.value = {
      ...DEFAULT_MODEL_INFO,
      ...data,
      test_acc: data.test_acc ?? data.cc ?? DEFAULT_MODEL_INFO.test_acc,
    }
    backendOnline.value = true
    if (switchToApiOnSuccess) {
      engineMode.value = 'api'
    }
    return true
  } catch {
    backendOnline.value = false
    if (autoFallback || engineMode.value === 'api') {
      engineMode.value = 'onnx'
      initOnnxModel()
    }
    return false
  } finally {
    clearTimeout(timer)
    checkingBackend.value = false
  }
}

async function handleStatusClick() {
  if (engineMode.value === 'onnx') {
    if (onnxStatus.value === 'error') {
      initOnnxModel()
      return
    }
    if (backendOnline.value) {
      engineMode.value = 'api'
    } else {
      await fetchBackendInfo({ switchToApiOnSuccess: true })
    }
  } else {
    engineMode.value = 'onnx'
    initOnnxModel()
  }
}

async function runPredict(file, urlForHistory, meta = {}) {
  if (!file) return
  isLoading.value = true
  errorMsg.value = ''

  const runOnnx = async () => {
    if (onnxStatus.value !== 'ready') {
      onnxStatus.value = 'loading'
      onnxError.value = ''
    }
    const res = await predictWithOnnx(file, {
      topk: topkCount.value,
      imgSize: modelInfo.value.img_size,
      classes: rosterCharacters.value,
      onProgress: handleOnnxProgress,
    })
    onnxStatus.value = 'ready'
    onnxPhase.value = 'ready'
    return res
  }

  try {
    let result

    if (engineMode.value === 'onnx') {
      result = await runOnnx()
    } else {
      const formData = new FormData()
      formData.append('file', file)

      let res
      try {
        res = await fetch(`/api/predict?topk=${topkCount.value}`, {
          method: 'POST',
          body: formData,
        })
      } catch {
        // 后台不可达，自动回退浏览器 ONNX
        backendOnline.value = false
        engineMode.value = 'onnx'
        result = await runOnnx()
      }

      if (!result) {
        if (res.status === 404 || res.status === 502 || res.status === 504) {
          backendOnline.value = false
          engineMode.value = 'onnx'
          result = await runOnnx()
        } else if (!res.ok) {
          let detail = `请求失败 (HTTP ${res.status})`
          try {
            const errJson = await res.json()
            if (errJson?.detail) detail = String(errJson.detail)
          } catch {
            // ignore JSON parse error on non-JSON proxy errors
          }
          throw new Error(detail)
        } else {
          const data = await res.json()
          const normalizedTopk = Array.isArray(data.topk) ? data.topk : []
          const normalizedTop1 = data.top1 || normalizedTopk[0] || null

          if (!normalizedTop1) {
            throw new Error('后台返回格式缺少 top1 / topk 字段。')
          }

          result = {
            filename: data.filename || file.name || 'image',
            top1: normalizedTop1,
            topk: normalizedTopk,
            inference_ms: data.inference_ms ?? data.inference_time ?? null,
          }
          backendOnline.value = true
        }
      }
    }

    prediction.value = result

    const entry = {
      id: `${Date.now()}-${Math.random().toString(16).slice(2)}`,
      file,
      previewUrl: urlForHistory,
      originalFile: meta.origFile || originalFile.value || file,
      originalUrl: meta.origUrl || originalUrl.value || urlForHistory,
      isCropped: Boolean(meta.cropped ?? isCropped.value),
      result,
    }
    history.value = [entry, ...history.value.filter((item) => item.previewUrl !== urlForHistory)].slice(0, 6)
  } catch (err) {
    if (engineMode.value === 'onnx' && onnxStatus.value === 'loading') {
      onnxStatus.value = 'error'
      onnxError.value = err?.message || '浏览器模型加载失败'
    }
    errorMsg.value = err?.message || '预测失败，请稍后重试。'
  } finally {
    isLoading.value = false
  }
}

function handleSelectedFile(file) {
  if (!file) return
  if (!file.type.startsWith('image/')) {
    errorMsg.value = '请选择图片文件（支持 JPG / PNG / WEBP）。'
    return
  }

  const nextUrl = registerObjectUrl(file)
  originalFile.value = file
  originalUrl.value = nextUrl
  currentFile.value = file
  previewUrl.value = nextUrl
  isCropped.value = false
  prediction.value = null
  runPredict(file, nextUrl, { origFile: file, origUrl: nextUrl, cropped: false })
}

function onCropConfirm(croppedFile) {
  showCropModal.value = false
  if (!croppedFile) return
  const croppedUrl = registerObjectUrl(croppedFile)
  currentFile.value = croppedFile
  previewUrl.value = croppedUrl
  isCropped.value = true
  prediction.value = null
  runPredict(croppedFile, croppedUrl, {
    origFile: originalFile.value,
    origUrl: originalUrl.value,
    cropped: true,
  })
}

function restoreOriginal() {
  if (!originalFile.value || !originalUrl.value) return
  currentFile.value = originalFile.value
  previewUrl.value = originalUrl.value
  isCropped.value = false
  runPredict(originalFile.value, originalUrl.value, {
    origFile: originalFile.value,
    origUrl: originalUrl.value,
    cropped: false,
  })
}

function onFileChange(event) {
  const file = event.target.files?.[0]
  if (file) handleSelectedFile(file)
  event.target.value = ''
}

function onDrop(event) {
  isDragging.value = false
  const file = event.dataTransfer?.files?.[0]
  if (file) handleSelectedFile(file)
}

function onPaste(event) {
  const items = event.clipboardData?.items
  if (!items) return
  for (const item of items) {
    if (item.type.startsWith('image/')) {
      const file = item.getAsFile()
      if (file) {
        handleSelectedFile(file)
        break
      }
    }
  }
}

function openFileDialog() {
  fileInputRef.value?.click()
}

function selectHistory(entry) {
  currentFile.value = entry.file
  previewUrl.value = entry.previewUrl
  originalFile.value = entry.originalFile || entry.file
  originalUrl.value = entry.originalUrl || entry.previewUrl
  isCropped.value = Boolean(entry.isCropped)
  prediction.value = entry.result
  errorMsg.value = ''
}

function clearCurrent() {
  currentFile.value = null
  previewUrl.value = ''
  originalFile.value = null
  originalUrl.value = ''
  isCropped.value = false
  prediction.value = null
  errorMsg.value = ''
}

function reRunCurrent() {
  if (currentFile.value && previewUrl.value) {
    runPredict(currentFile.value, previewUrl.value)
  }
}

async function fetchStarCount() {
  try {
    const res = await fetch('https://api.github.com/repos/Dreamqiucn/GirlsBand_resnet')
    if (!res.ok) return
    const data = await res.json()
    if (typeof data?.stargazers_count === 'number') {
      starCount.value = data.stargazers_count
    }
  } catch {
    // 忽略网络或 GitHub API 限流错误，保留按钮正常显示
  }
}

onMounted(() => {
  fetchBackendInfo({ autoFallback: true })
  fetchStarCount()
  window.addEventListener('paste', onPaste)
})

onBeforeUnmount(() => {
  window.removeEventListener('paste', onPaste)
  createdUrls.forEach((u) => URL.revokeObjectURL(u))
  createdUrls.clear()
})
</script>

<template>
  <div class="page">
    <header class="topbar">
      <div class="brand">
        <button
          type="button"
          class="brand-badge"
          title="查看模型结构与实验档案"
          @click="showModelModal = true"
        >
          GirlsBand<br />ResNet-18
        </button>
        <div>
          <h1 class="title">少女乐队人物识别</h1>
          <p class="subtitle">
            手写 ResNet-18 · {{ modelInfo.num_classes }} 位角色 ·
            <a
              href="https://github.com/Dreamqiucn"
              target="_blank"
              rel="noopener noreferrer"
              class="author-link"
            >@Dreamqiu</a>
          </p>
        </div>
      </div>

      <div class="status-group">
        <a
          href="https://github.com/Dreamqiucn/GirlsBand_resnet"
          target="_blank"
          rel="noopener noreferrer"
          class="github-btn"
          title="去 GitHub 仓库给项目点个 Star"
        >
          <svg
            class="gh-icon"
            viewBox="0 0 16 16"
            width="15"
            height="15"
            fill="currentColor"
            aria-hidden="true"
          >
            <path
              d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8"
            />
          </svg>
          <span>Star</span>
          <span class="star-section tabular">
            <svg
              class="star-icon"
              viewBox="0 0 16 16"
              width="13.5"
              height="13.5"
              fill="currentColor"
              aria-hidden="true"
            >
              <path
                d="M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.751.751 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Z"
              />
            </svg>
            <span v-if="starCount !== null">{{ starCount }}</span>
          </span>
        </a>
        <button
          type="button"
          class="archive-btn"
          title="打开模型结构、实验对比图与混淆矩阵"
          @click="showModelModal = true"
        >
          模型档案
        </button>
        <button
          class="status-pill"
          :class="
            engineMode === 'api'
              ? backendOnline
                ? 'online'
                : 'offline'
              : onnxStatus === 'ready'
                ? 'online'
                : onnxStatus === 'error'
                  ? 'error'
                  : 'offline'
          "
          type="button"
          :title="
            engineMode === 'api'
              ? '当前使用服务端 FastAPI 推理，点击可切换为浏览器 ONNX 推理'
              : backendOnline
                ? '点击切回服务端 FastAPI 推理'
                : onnxStatus === 'error'
                  ? '点击重试加载浏览器本地模型'
                  : '未检测到服务端后台，已自动使用浏览器 ONNX 推理（点击可重检服务端后台）'
          "
          @click="handleStatusClick"
        >
          <span class="dot" />
          <template v-if="engineMode === 'api'">
            <span v-if="checkingBackend">连接推理服务…</span>
            <span v-else-if="modelInfo.engine === 'onnxruntime'">服务端 · ONNX</span>
            <span v-else>FastAPI · {{ modelInfo.exp_name }}</span>
          </template>
          <template v-else>
            <span v-if="onnxStatus === 'ready'">浏览器本地 · ONNX FP16</span>
            <span v-else-if="onnxStatus === 'error'">本地模型加载失败</span>
            <span v-else-if="onnxPhase === 'initializing'">初始化引擎…</span>
            <span v-else class="tabular">下载模型 {{ onnxProgress }}%</span>
          </template>
        </button>
      </div>
    </header>

    <div v-if="engineMode === 'onnx' && onnxStatus === 'loading'" class="banner-progress">
      <div class="progress-head">
        <div class="progress-title">
          <span class="progress-dot" />
          <strong v-if="onnxPhase === 'initializing'">模型下载完成，正在初始化推理引擎…</strong>
          <strong v-else>首次访问正在下载 ResNet-18 模型…</strong>
          <span class="progress-hint">下载完成后将自动缓存于浏览器，无需重复等待</span>
        </div>
        <div class="progress-meta tabular">
          <template v-if="onnxPhase === 'initializing'">WASM 初始化中…</template>
          <template v-else>
            {{ formatMB(onnxLoadedBytes) }} / {{ formatMB(onnxTotalBytes) }} · {{ onnxProgress }}%
          </template>
        </div>
      </div>
      <div class="progress-track">
        <div
          class="progress-fill"
          :class="{ pulse: onnxPhase === 'initializing' }"
          :style="{ width: `${Math.max(onnxPhase === 'initializing' ? 100 : onnxProgress, 2)}%` }"
        />
      </div>
    </div>

    <div v-if="engineMode === 'onnx' && onnxStatus === 'error'" class="banner-warn">
      <div>
        <strong>浏览器本地模型加载失败</strong>
        <span class="banner-text">{{ onnxError }}</span>
      </div>
      <button type="button" class="btn-secondary btn-sm" @click="initOnnxModel">
        重新加载
      </button>
    </div>

    <main class="workspace">
      <section class="panel upload-panel">
        <div class="panel-header">
          <h2>输入图片</h2>
          <div class="panel-actions">
            <label class="topk-select">
              <span>展示</span>
              <select v-model.number="topkCount" @change="reRunCurrent">
                <option :value="3">Top 3</option>
                <option :value="5">Top 5</option>
                <option :value="modelInfo.num_classes">全部 ({{ modelInfo.num_classes }} 位)</option>
              </select>
            </label>
            <button
              v-if="originalUrl"
              type="button"
              class="btn-secondary btn-sm"
              @click="showCropModal = true"
            >
              框选裁剪
            </button>
            <button v-if="previewUrl" type="button" class="btn-secondary btn-sm" @click="clearCurrent">
              清空
            </button>
          </div>
        </div>

        <input
          ref="fileInputRef"
          type="file"
          accept="image/*"
          class="hidden-input"
          @change="onFileChange"
        />

        <div
          class="dropzone"
          :class="{ dragging: isDragging, hasImage: Boolean(previewUrl) }"
          @click="openFileDialog"
          @dragover.prevent="isDragging = true"
          @dragleave.prevent="isDragging = false"
          @drop.prevent="onDrop"
        >
          <template v-if="previewUrl">
            <img :src="previewUrl" alt="待识别图片预览" class="preview-image" />
            <div class="preview-overlay">
              <span>点击或拖拽新图片替换 · 支持 Cmd/Ctrl+V 粘贴</span>
            </div>
          </template>
          <template v-else>
            <div class="drop-icon" aria-hidden="true">↑</div>
            <p class="drop-title">点击选择图片，或直接拖拽到这里</p>
            <p class="drop-hint">也支持截图后直接按 Cmd+V / Ctrl+V 粘贴识别（JPG / PNG / WEBP）</p>
          </template>
        </div>

        <div v-if="currentFile" class="file-meta">
          <span class="file-name" :title="currentFile.name">{{ currentFile.name }}</span>
          <div class="file-actions">
            <button
              v-if="isCropped"
              type="button"
              class="btn-secondary btn-sm"
              :disabled="isLoading"
              @click="restoreOriginal"
            >
              还原原图
            </button>
            <button
              type="button"
              class="btn-primary btn-sm"
              :disabled="isLoading"
              @click="reRunCurrent"
            >
              {{ isLoading ? '识别中…' : '重新识别' }}
            </button>
          </div>
        </div>

        <div v-if="history.length > 0" class="history-section">
          <div class="history-header">
            <span>最近识别（点击切换）</span>
            <span class="tabular">{{ history.length }} 张</span>
          </div>
          <div class="history-strip">
            <button
              v-for="item in history"
              :key="item.id"
              type="button"
              class="history-item"
              :class="{ active: previewUrl === item.previewUrl }"
              @click="selectHistory(item)"
            >
              <img :src="item.previewUrl" :alt="item.result.top1.label" />
              <div class="history-caption">
                <span class="history-label">{{ item.result.top1.label }}</span>
                <span class="history-score tabular">{{ formatScore(item.result.top1.score) }}</span>
              </div>
            </button>
          </div>
        </div>
      </section>

      <section class="panel result-panel">
        <div class="panel-header">
          <h2>识别结果</h2>
          <span v-if="prediction?.inference_ms != null" class="latency tabular">
            推理耗时 {{ Number(prediction.inference_ms).toFixed(1) }} ms
          </span>
        </div>

        <div v-if="errorMsg" class="error-box">
          <strong>识别出错：</strong>{{ errorMsg }}
        </div>

        <div v-if="isLoading" class="loading-state">
          <div class="spinner" />
          <template v-if="engineMode === 'onnx' && onnxStatus !== 'ready'">
            <p class="tabular">
              <template v-if="onnxPhase === 'initializing'">模型已下载，正在初始化 WASM 引擎…</template>
              <template v-else>
                正在下载浏览器本地模型（{{ formatMB(onnxLoadedBytes) }} / {{ formatMB(onnxTotalBytes) }} · {{ onnxProgress }}%），完成后将自动识别…
              </template>
            </p>
            <div class="loading-progress">
              <div
                class="progress-fill"
                :class="{ pulse: onnxPhase === 'initializing' }"
                :style="{ width: `${Math.max(onnxPhase === 'initializing' ? 100 : onnxProgress, 2)}%` }"
              />
            </div>
          </template>
          <p v-else>正在进行 {{ modelInfo.img_size }}×{{ modelInfo.img_size }} 预处理与 ResNet-18 前向推理…</p>
        </div>

        <div v-else-if="top1" class="result-content">
          <div class="top1-card" :class="{ uncertain: isLowConfidence }">
            <div class="top1-meta">
              <span class="top1-tag">Top-1 预测角色</span>
              <span v-if="top1ConfidenceBadge" class="conf-badge" :class="top1ConfidenceBadge.tone">
                {{ top1ConfidenceBadge.text }}
              </span>
            </div>
            <div class="top1-main">
              <div>
                <div class="top1-name">{{ top1.label }}</div>
                <div class="top1-sub">
                  <span>所属作品：{{ workLookup[top1.label] || '收录角色' }}</span>
                  <span v-if="top1.class_id != null" class="tabular"> · ID #{{ top1.class_id }}</span>
                </div>
              </div>
              <div class="top1-score tabular">{{ formatScore(top1.score) }}</div>
            </div>
          </div>

          <div v-if="isLowConfidence" class="reject-notice">
            <div>
              <strong>置信度低于 35%，可能不是收录的 {{ modelInfo.num_classes }} 位角色</strong>
              <p>如果原图是全身立绘、远景截图或多人合照，可以框选头部区域后再试一次。</p>
            </div>
            <button
              v-if="originalUrl"
              type="button"
              class="btn-warn-inline"
              @click="showCropModal = true"
            >
              去框选裁剪头部
            </button>
          </div>

          <div class="topk-section">
            <h3 class="section-title">
              {{
                topkList.length >= modelInfo.num_classes
                  ? `全部 ${topkList.length} 位角色概率分布`
                  : `Top-${topkList.length} 概率分布`
              }}
            </h3>
            <div class="topk-list" :class="{ scrollable: topkList.length > 5 }">
              <div
                v-for="(item, idx) in topkList"
                :key="`${item.label}-${idx}`"
                class="topk-row"
                :class="{ first: idx === 0 }"
              >
                <div class="topk-info">
                  <span class="rank-num tabular">#{{ idx + 1 }}</span>
                  <span class="char-name">{{ item.label }}</span>
                  <span v-if="workLookup[item.label]" class="char-work">
                    {{ workLookup[item.label] }}
                  </span>
                  <span class="char-score tabular">{{ formatScore(item.score) }}</span>
                </div>
                <div class="bar-track">
                  <div class="bar-fill" :style="{ width: barWidth(item.score) }" />
                </div>
              </div>
            </div>
          </div>
        </div>

        <div v-else class="empty-state">
          <p class="empty-title">等待图片输入</p>
          <p class="empty-desc">
            上传一张单人立绘或动漫截图后，这里会展示模型最看好的角色名称和{{
              topkCount >= modelInfo.num_classes ? `全部 ${modelInfo.num_classes} 位角色` : ` Top-${topkCount} `
            }}Softmax 概率分数。
          </p>
        </div>
      </section>
    </main>

    <section class="panel roster-panel">
      <div class="panel-header">
        <div>
          <h2>支持识别的 {{ rosterCharacters.length }} 位角色</h2>
          <p class="roster-hint">识别命中后会自动高亮对应角色卡片</p>
        </div>
        <button type="button" class="btn-secondary btn-sm" @click="showRoster = !showRoster">
          {{ showRoster ? '收起名单' : '展开名单' }}
        </button>
      </div>

      <template v-if="showRoster">
        <div class="work-tabs">
          <button
            v-for="work in ['全部', ...WORK_GROUPS]"
            :key="work"
            type="button"
            class="work-tab"
            :class="{ active: activeWork === work }"
            @click="activeWork = work"
          >
            {{ work }}
          </button>
        </div>

        <div class="roster-grid">
          <div
            v-for="char in filteredRoster"
            :key="char.id"
            class="roster-chip"
            :class="{ matched: !isLowConfidence && top1 && top1.label === char.label }"
          >
            <img
              :src="`${BASE}avatars/${char.id}.webp`"
              :alt="char.label"
              class="chip-avatar"
              loading="lazy"
            />
            <div class="chip-info">
              <div class="chip-name">{{ char.label }}</div>
              <div class="chip-sub">
                <span class="chip-id tabular">#{{ char.id }}</span>
                <span class="chip-work">{{ char.work }}</span>
              </div>
            </div>
          </div>
        </div>
      </template>
    </section>

    <footer v-if="showBeian" class="beian-footer">
      <a href="http://beian.miit.gov.cn/" target="_blank" rel="noopener">鲁ICP备2026040204号-1</a>
    </footer>

    <ImageCropModal
      :open="showCropModal"
      :image-url="originalUrl"
      :filename="originalFile?.name || 'image'"
      @close="showCropModal = false"
      @confirm="onCropConfirm"
    />

    <ModelInfoModal
      :open="showModelModal"
      :model-info="modelInfo"
      @close="showModelModal = false"
    />
  </div>
</template>

<style scoped>
.page {
  max-width: 1120px;
  margin: 0 auto;
  padding: 24px 20px 40px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
}

.brand {
  display: flex;
  align-items: center;
  gap: 14px;
}

.brand-badge {
  background: var(--text);
  color: #fff;
  border: none;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.03em;
  line-height: 1.25;
  text-align: center;
  flex-shrink: 0;
  padding: 6px 10px;
  border-radius: var(--radius-sm);
  transition: opacity 0.15s ease;
}

.brand-badge:hover {
  opacity: 0.86;
}

.archive-btn,
.github-btn {
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text);
  border-radius: 999px;
  padding: 6px 12px;
  font-size: 12.5px;
  font-weight: 600;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  text-decoration: none;
  transition: border-color 0.15s ease, background-color 0.15s ease, color 0.15s ease;
}

.archive-btn:hover,
.github-btn:hover {
  border-color: var(--accent);
  background: var(--accent-soft);
  color: var(--accent);
}

.github-btn .gh-icon {
  flex-shrink: 0;
}

.github-btn .star-section {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding-left: 7px;
  margin-left: 1px;
  border-left: 1px solid var(--border);
  color: var(--text-muted);
  font-weight: 600;
}

.github-btn .star-icon {
  color: #f59e0b;
  flex-shrink: 0;
}

.github-btn:hover .star-section {
  border-left-color: currentColor;
  color: inherit;
}

.title {
  margin: 0;
  font-size: 20px;
  font-weight: 700;
  line-height: 1.25;
}

.subtitle {
  margin: 2px 0 0;
  font-size: 13px;
  color: var(--text-muted);
}

.author-link {
  font-size: 13px;
  color: var(--text-muted);
  font-weight: 600;
  text-decoration: none;
  transition: color 0.15s ease;
}

.author-link:hover {
  color: var(--accent);
  text-decoration: underline;
}

.status-group {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.status-pill {
  border-radius: 999px;
  padding: 6px 12px;
  font-size: 12.5px;
  font-weight: 600;
  border: 1px solid var(--border);
  background: var(--surface);
  display: inline-flex;
  align-items: center;
  gap: 7px;
  transition: border-color 0.15s ease;
}

.status-pill .dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--text-faint);
}

.status-pill.online {
  background: var(--success-soft);
  border-color: #a7f3d0;
  color: var(--success);
}

.status-pill.online .dot {
  background: #10b981;
}

.status-pill.offline {
  background: var(--warning-soft);
  border-color: #fde68a;
  color: var(--warning);
}

.status-pill.offline .dot {
  background: #f59e0b;
}

.status-pill.error {
  background: var(--danger-soft);
  border-color: #fecaca;
  color: var(--danger);
}

.status-pill.error .dot {
  background: #ef4444;
}

.banner-progress {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 12px 16px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.progress-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.progress-title {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  font-size: 13.5px;
}

.progress-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--accent);
  animation: pulse-dot 1.2s ease-in-out infinite;
  flex-shrink: 0;
}

.progress-hint {
  font-size: 12.5px;
  color: var(--text-muted);
}

.progress-meta {
  font-size: 12.5px;
  font-weight: 600;
  color: var(--accent);
}

.progress-track,
.loading-progress {
  width: 100%;
  height: 7px;
  background: var(--surface-subtle);
  border: 1px solid var(--border);
  border-radius: 999px;
  overflow: hidden;
}

.loading-progress {
  max-width: 300px;
  margin-top: 10px;
}

.progress-fill {
  height: 100%;
  background: var(--accent);
  border-radius: 999px;
  transition: width 0.18s ease;
}

.progress-fill.pulse {
  opacity: 0.85;
  animation: pulse-dot 1.1s ease-in-out infinite;
}

@keyframes pulse-dot {
  0%,
  100% {
    opacity: 1;
  }
  50% {
    opacity: 0.45;
  }
}

.banner-warn {
  background: var(--warning-soft);
  border: 1px solid #fde68a;
  color: #78350f;
  border-radius: var(--radius-md);
  padding: 12px 16px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
  font-size: 13.5px;
}

.banner-text {
  margin-left: 8px;
  color: #92400e;
}

.banner-text code {
  background: rgba(255, 255, 255, 0.7);
  padding: 1px 6px;
  border-radius: 4px;
  font-size: 12.5px;
}

.workspace {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr);
  gap: 16px;
  align-items: stretch;
}

.panel {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.panel-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}

.panel-header h2 {
  margin: 0;
  font-size: 15.5px;
  font-weight: 700;
}

.panel-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}

.topk-select {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 12.5px;
  color: var(--text-muted);
}

.topk-select select {
  border: 1px solid var(--border);
  background: var(--surface-subtle);
  border-radius: var(--radius-sm);
  padding: 4px 8px;
  font-size: 12.5px;
  color: var(--text);
}

.hidden-input {
  display: none;
}

.dropzone {
  position: relative;
  border: 1.5px dashed var(--border-strong);
  border-radius: var(--radius-md);
  background: var(--surface-subtle);
  min-height: 290px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 20px;
  cursor: pointer;
  overflow: hidden;
  transition: border-color 0.15s ease, background-color 0.15s ease;
}

.dropzone:hover,
.dropzone.dragging {
  border-color: var(--accent);
  background: var(--accent-soft);
}

.dropzone.hasImage {
  border-style: solid;
  padding: 10px;
  background: #fafafa;
}

.preview-image {
  max-width: 100%;
  max-height: 330px;
  object-fit: contain;
  border-radius: var(--radius-sm);
}

.preview-overlay {
  position: absolute;
  left: 10px;
  right: 10px;
  bottom: 10px;
  padding: 6px 10px;
  border-radius: var(--radius-sm);
  background: rgba(17, 24, 39, 0.72);
  color: #fff;
  font-size: 12px;
  opacity: 0;
  transition: opacity 0.15s ease;
}

.dropzone.hasImage:hover .preview-overlay {
  opacity: 1;
}

.drop-icon {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: var(--surface);
  border: 1px solid var(--border);
  display: grid;
  place-items: center;
  font-size: 18px;
  font-weight: 700;
  color: var(--accent);
  margin-bottom: 10px;
}

.drop-title {
  margin: 0;
  font-size: 14.5px;
  font-weight: 600;
}

.drop-hint {
  margin: 6px 0 0;
  font-size: 12.5px;
  color: var(--text-muted);
}

.file-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  background: var(--surface-subtle);
  border-radius: var(--radius-sm);
  padding: 8px 12px;
}

.file-name {
  font-size: 13px;
  color: var(--text-muted);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.file-actions {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-shrink: 0;
}

.btn-primary,
.btn-secondary {
  border-radius: var(--radius-sm);
  border: 1px solid transparent;
  font-weight: 600;
  transition: opacity 0.15s ease, background-color 0.15s ease;
}

.btn-primary {
  background: var(--accent);
  color: #fff;
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-secondary {
  background: var(--surface);
  border-color: var(--border);
  color: var(--text);
}

.btn-secondary:hover {
  background: var(--surface-subtle);
}

.btn-sm {
  padding: 5px 11px;
  font-size: 12.5px;
}

.history-section {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.history-header {
  display: flex;
  justify-content: space-between;
  font-size: 12.5px;
  color: var(--text-muted);
}

.history-strip {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 8px;
}

.history-item {
  border: 1px solid var(--border);
  background: var(--surface);
  border-radius: var(--radius-sm);
  padding: 5px;
  display: flex;
  align-items: center;
  gap: 8px;
  text-align: left;
  transition: border-color 0.15s ease;
}

.history-item.active {
  border-color: var(--accent);
  background: var(--accent-soft);
}

.history-item img {
  width: 36px;
  height: 36px;
  object-fit: cover;
  border-radius: 6px;
  flex-shrink: 0;
}

.history-caption {
  min-width: 0;
  display: flex;
  flex-direction: column;
}

.history-label {
  font-size: 12px;
  font-weight: 600;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.history-score {
  font-size: 11px;
  color: var(--text-muted);
}

.latency {
  font-size: 12.5px;
  color: var(--text-muted);
}

.error-box {
  background: var(--danger-soft);
  border: 1px solid #fecaca;
  color: var(--danger);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
  font-size: 13px;
}

.loading-state,
.empty-state {
  flex: 1;
  min-height: 260px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  color: var(--text-muted);
  padding: 20px;
}

.spinner {
  width: 28px;
  height: 28px;
  border: 3px solid var(--border);
  border-top-color: var(--accent);
  border-radius: 50%;
  animation: spin 0.75s linear infinite;
  margin-bottom: 12px;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.empty-title {
  margin: 0;
  font-size: 15px;
  font-weight: 600;
  color: var(--text);
}

.empty-desc {
  margin: 6px 0 0;
  max-width: 320px;
  font-size: 13px;
  line-height: 1.55;
}

.result-content {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.top1-card {
  background: var(--accent-soft);
  border: 1px solid var(--accent-border);
  border-radius: var(--radius-md);
  padding: 16px 18px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.top1-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}

.top1-tag {
  font-size: 12px;
  font-weight: 700;
  color: var(--accent);
}

.conf-badge {
  font-size: 11.5px;
  font-weight: 600;
  padding: 3px 9px;
  border-radius: 999px;
}

.conf-badge.low {
  background: var(--warning-soft);
  color: var(--warning);
}

.conf-badge.reject {
  background: var(--danger-soft);
  color: var(--danger);
}

.top1-card.uncertain {
  background: var(--warning-soft);
  border-color: #fde68a;
}

.top1-card.uncertain .top1-tag,
.top1-card.uncertain .top1-score {
  color: var(--warning);
}

.reject-notice {
  background: var(--danger-soft);
  border: 1px solid #fecaca;
  color: #7f1d1d;
  border-radius: var(--radius-md);
  padding: 12px 14px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
  font-size: 12.5px;
}

.reject-notice p {
  margin: 4px 0 0;
  color: #991b1b;
}

.btn-warn-inline {
  background: #ffffff;
  border: 1px solid #fca5a5;
  color: var(--danger);
  border-radius: var(--radius-sm);
  padding: 6px 11px;
  font-size: 12.5px;
  font-weight: 600;
  flex-shrink: 0;
}

.btn-warn-inline:hover {
  background: #fee2e2;
}

.top1-main {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 12px;
  flex-wrap: wrap;
}

.top1-name {
  font-size: 28px;
  font-weight: 800;
  line-height: 1.2;
}

.top1-sub {
  margin-top: 4px;
  font-size: 13px;
  color: var(--text-muted);
}

.top1-score {
  font-size: 28px;
  font-weight: 800;
  color: var(--accent);
}

.section-title {
  margin: 0 0 10px;
  font-size: 13.5px;
  font-weight: 700;
  color: var(--text-muted);
}

.topk-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.topk-list.scrollable {
  max-height: 360px;
  overflow-y: auto;
  padding-right: 6px;
}

.topk-row {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.topk-info {
  display: flex;
  align-items: baseline;
  gap: 8px;
  font-size: 14px;
}

.rank-num {
  font-size: 12px;
  font-weight: 700;
  color: var(--text-faint);
  width: 24px;
}

.char-name {
  font-weight: 700;
}

.char-work {
  font-size: 12px;
  color: var(--text-muted);
}

.char-score {
  margin-left: auto;
  font-weight: 700;
}

.bar-track {
  height: 9px;
  background: var(--surface-subtle);
  border-radius: 999px;
  overflow: hidden;
}

.bar-fill {
  height: 100%;
  border-radius: 999px;
  background: #94a3b8;
  transition: width 0.35s cubic-bezier(0.22, 1, 0.36, 1);
}

.topk-row.first .bar-fill {
  background: var(--accent);
}

.roster-hint {
  margin: 2px 0 0;
  font-size: 12.5px;
  color: var(--text-muted);
}

.work-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.work-tab {
  border: 1px solid var(--border);
  background: var(--surface-subtle);
  color: var(--text-muted);
  border-radius: 999px;
  padding: 5px 12px;
  font-size: 12.5px;
  font-weight: 600;
}

.work-tab.active {
  background: var(--text);
  border-color: var(--text);
  color: #fff;
}

.roster-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(185px, 1fr));
  gap: 10px;
}

.roster-chip {
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 8px 10px;
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 13px;
  background: var(--surface);
  transition: border-color 0.15s ease, background-color 0.15s ease, transform 0.15s ease;
}

.roster-chip:hover {
  border-color: var(--border-strong);
  transform: translateY(-1px);
}

.roster-chip.matched {
  border-color: var(--accent);
  background: var(--accent-soft);
}

.chip-avatar {
  width: 48px;
  height: 48px;
  border-radius: 10px;
  object-fit: cover;
  object-position: center top;
  background: #f8fafc;
  border: 1px solid var(--border);
  flex-shrink: 0;
}

.chip-info {
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.chip-name {
  font-weight: 700;
  font-size: 13.5px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.chip-sub {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 11.5px;
}

.chip-id {
  color: var(--text-faint);
}

.chip-work {
  color: var(--text-muted);
}

.beian-footer {
  text-align: center;
  padding: 6px 0 0;
  font-size: 12px;
  color: var(--text-faint);
}

.beian-footer a {
  color: inherit;
  text-decoration: none;
  transition: color 0.15s ease;
}

.beian-footer a:hover {
  color: var(--text-muted);
  text-decoration: underline;
}

@media (max-width: 820px) {
  .workspace {
    grid-template-columns: 1fr;
  }

  .history-strip {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
</style>
