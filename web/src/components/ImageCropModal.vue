<script setup>
import { computed, onBeforeUnmount, onMounted, reactive, ref, watch } from 'vue'

const props = defineProps({
  open: { type: Boolean, default: false },
  imageUrl: { type: String, default: '' },
  filename: { type: String, default: 'image' },
})

const emit = defineEmits(['close', 'confirm'])

const imgRef = ref(null)
const stageRef = ref(null)
const lockSquare = ref(true)
const isExporting = ref(false)
const imageReady = ref(false)

const stage = reactive({ w: 0, h: 0, natW: 0, natH: 0 })
const box = reactive({ x: 0, y: 0, w: 0, h: 0 })

let dragState = null

const naturalCropSize = computed(() => {
  if (!stage.w || !stage.h || !stage.natW || !stage.natH) return { w: 0, h: 0 }
  const sx = stage.natW / stage.w
  const sy = stage.natH / stage.h
  return {
    w: Math.max(1, Math.round(box.w * sx)),
    h: Math.max(1, Math.round(box.h * sy)),
  }
})

function resetDefaultBox(upperBias = true) {
  if (!stage.w || !stage.h) return
  const side = Math.min(stage.w, stage.h) * 0.72
  box.w = side
  box.h = side
  box.x = (stage.w - side) / 2
  if (upperBias && stage.h > stage.w * 1.15) {
    box.y = Math.min(stage.h - side, stage.h * 0.04)
  } else {
    box.y = (stage.h - side) / 2
  }
}

function syncStageMetrics() {
  const img = imgRef.value
  if (!img) return
  const rect = img.getBoundingClientRect()
  if (rect.width <= 0 || rect.height <= 0) return
  stage.w = rect.width
  stage.h = rect.height
  stage.natW = img.naturalWidth
  stage.natH = img.naturalHeight
  imageReady.value = true
  resetDefaultBox(true)
}

function onImageLoad() {
  syncStageMetrics()
}

watch(
  () => props.open,
  (val) => {
    if (val) {
      isExporting.value = false
      if (imgRef.value?.complete && imgRef.value.naturalWidth > 0) {
        setTimeout(syncStageMetrics, 20)
      }
    } else {
      imageReady.value = false
      dragState = null
    }
  }
)

watch(lockSquare, (locked) => {
  if (!locked || !stage.w || !stage.h) return
  const side = Math.max(32, Math.min(box.w, box.h, stage.w, stage.h))
  box.w = side
  box.h = side
  box.x = Math.max(0, Math.min(stage.w - side, box.x))
  box.y = Math.max(0, Math.min(stage.h - side, box.y))
})

function getStagePoint(event) {
  const rect = stageRef.value.getBoundingClientRect()
  return {
    x: Math.max(0, Math.min(stage.w, event.clientX - rect.left)),
    y: Math.max(0, Math.min(stage.h, event.clientY - rect.top)),
  }
}

function startDrag(mode, event) {
  if (!imageReady.value) return
  event.preventDefault()
  event.stopPropagation()
  const pt = getStagePoint(event)
  stageRef.value?.setPointerCapture(event.pointerId)
  dragState = {
    mode,
    pointerId: event.pointerId,
    startPt: pt,
    startBox: { x: box.x, y: box.y, w: box.w, h: box.h },
  }
}

function onStagePointerDown(event) {
  if (!imageReady.value) return
  const pt = getStagePoint(event)
  stageRef.value?.setPointerCapture(event.pointerId)
  dragState = {
    mode: 'draw',
    pointerId: event.pointerId,
    startPt: pt,
    startBox: { x: box.x, y: box.y, w: box.w, h: box.h },
  }
}

function onStagePointerMove(event) {
  if (!dragState) return
  const pt = getStagePoint(event)
  const { mode, startPt, startBox } = dragState

  if (mode === 'move') {
    const dx = pt.x - startPt.x
    const dy = pt.y - startPt.y
    box.x = Math.max(0, Math.min(stage.w - startBox.w, startBox.x + dx))
    box.y = Math.max(0, Math.min(stage.h - startBox.h, startBox.y + dy))
    return
  }

  if (mode === 'draw') {
    const dx = pt.x - startPt.x
    const dy = pt.y - startPt.y
    const sx = dx < 0 ? -1 : 1
    const sy = dy < 0 ? -1 : 1
    if (lockSquare.value) {
      const maxX = sx < 0 ? startPt.x : stage.w - startPt.x
      const maxY = sy < 0 ? startPt.y : stage.h - startPt.y
      const side = Math.min(Math.max(Math.abs(dx), Math.abs(dy)), maxX, maxY)
      if (side >= 8) {
        box.w = side
        box.h = side
        box.x = sx < 0 ? startPt.x - side : startPt.x
        box.y = sy < 0 ? startPt.y - side : startPt.y
      }
    } else {
      const x0 = Math.min(startPt.x, pt.x)
      const y0 = Math.min(startPt.y, pt.y)
      const w = Math.abs(dx)
      const h = Math.abs(dy)
      if (w >= 8 && h >= 8) {
        box.x = x0
        box.y = y0
        box.w = w
        box.h = h
      }
    }
    return
  }

  // Corner resize: nw, ne, sw, se
  const isW = mode.includes('w')
  const isN = mode.includes('n')
  const ax = isW ? startBox.x + startBox.w : startBox.x
  const ay = isN ? startBox.y + startBox.h : startBox.y
  const sx = isW ? -1 : 1
  const sy = isN ? -1 : 1

  if (lockSquare.value) {
    const maxX = isW ? ax : stage.w - ax
    const maxY = isN ? ay : stage.h - ay
    const minSide = Math.min(32, maxX, maxY)
    const ex = Math.max(minSide, sx * (pt.x - ax))
    const ey = Math.max(minSide, sy * (pt.y - ay))
    const side = Math.max(minSide, Math.min(Math.max(ex, ey), maxX, maxY))
    box.w = side
    box.h = side
    box.x = isW ? ax - side : ax
    box.y = isN ? ay - side : ay
  } else {
    const minW = Math.min(32, isW ? ax : stage.w - ax)
    const minH = Math.min(32, isN ? ay : stage.h - ay)
    const w = Math.max(minW, Math.min(sx * (pt.x - ax), isW ? ax : stage.w - ax))
    const h = Math.max(minH, Math.min(sy * (pt.y - ay), isN ? ay : stage.h - ay))
    box.w = w
    box.h = h
    box.x = isW ? ax - w : ax
    box.y = isN ? ay - h : ay
  }
}

function onStagePointerUp(event) {
  if (!dragState) return
  if (dragState.mode === 'draw' && (box.w < 16 || box.h < 16)) {
    Object.assign(box, dragState.startBox)
  }
  try {
    stageRef.value?.releasePointerCapture(event.pointerId)
  } catch {
    // ignore if capture already released
  }
  dragState = null
}

function confirmCrop() {
  const img = imgRef.value
  if (!img || !imageReady.value || isExporting.value) return
  isExporting.value = true

  const scaleX = img.naturalWidth / stage.w
  const scaleY = img.naturalHeight / stage.h
  const sx = Math.max(0, Math.round(box.x * scaleX))
  const sy = Math.max(0, Math.round(box.y * scaleY))
  const sw = Math.max(1, Math.min(img.naturalWidth - sx, Math.round(box.w * scaleX)))
  const sh = Math.max(1, Math.min(img.naturalHeight - sy, Math.round(box.h * scaleY)))

  const canvas = document.createElement('canvas')
  canvas.width = sw
  canvas.height = sh
  const ctx = canvas.getContext('2d')
  ctx.fillStyle = '#ffffff'
  ctx.fillRect(0, 0, sw, sh)
  ctx.drawImage(img, sx, sy, sw, sh, 0, 0, sw, sh)

  canvas.toBlob((blob) => {
    isExporting.value = false
    if (!blob) return
    const stem = (props.filename || 'image').replace(/\.[^.]+$/, '')
    const croppedFile = new File([blob], `${stem}_crop.png`, { type: 'image/png' })
    emit('confirm', croppedFile)
  }, 'image/png')
}

function onKeyDown(event) {
  if (props.open && event.key === 'Escape') {
    emit('close')
  }
}

onMounted(() => {
  window.addEventListener('keydown', onKeyDown)
})

onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKeyDown)
})
</script>

<template>
  <Teleport to="body">
    <div v-if="open" class="modal-backdrop" @click.self="emit('close')">
      <div class="crop-dialog" role="dialog" aria-modal="true" aria-label="框选裁剪图片">
        <div class="dialog-header">
          <div>
            <h3>框选裁剪头部区域</h3>
            <p class="dialog-sub">把全身图或合照中的角色头部框出来，通常能大幅提高识别准确率</p>
          </div>
          <button type="button" class="close-btn" aria-label="关闭" @click="emit('close')">×</button>
        </div>

        <div class="crop-toolbar">
          <label class="lock-toggle">
            <input v-model="lockSquare" type="checkbox" />
            <span>锁定正方形 (1:1)</span>
          </label>
          <button type="button" class="tool-btn" @click="resetDefaultBox(true)">偏上居中</button>
          <button type="button" class="tool-btn" @click="resetDefaultBox(false)">正中重置</button>
          <span class="crop-dim tabular">
            裁剪区域：{{ naturalCropSize.w }} × {{ naturalCropSize.h }} px
          </span>
        </div>

        <div class="stage-wrap">
          <div
            ref="stageRef"
            class="crop-stage"
            @pointerdown="onStagePointerDown"
            @pointermove="onStagePointerMove"
            @pointerup="onStagePointerUp"
            @pointercancel="onStagePointerUp"
          >
            <img
              ref="imgRef"
              :src="imageUrl"
              alt="待裁剪原图"
              class="stage-img"
              draggable="false"
              @load="onImageLoad"
            />
            <div
              v-if="imageReady"
              class="crop-box"
              :style="{
                left: `${box.x}px`,
                top: `${box.y}px`,
                width: `${box.w}px`,
                height: `${box.h}px`,
              }"
              @pointerdown="startDrag('move', $event)"
            >
              <div class="grid-v grid-v-1" />
              <div class="grid-v grid-v-2" />
              <div class="grid-h grid-h-1" />
              <div class="grid-h grid-h-2" />
              <span class="handle handle-nw" @pointerdown="startDrag('nw', $event)" />
              <span class="handle handle-ne" @pointerdown="startDrag('ne', $event)" />
              <span class="handle handle-sw" @pointerdown="startDrag('sw', $event)" />
              <span class="handle handle-se" @pointerdown="startDrag('se', $event)" />
            </div>
          </div>
        </div>

        <div class="dialog-footer">
          <span class="footer-tip">提示：拖动框内部移动位置，拖动四角圆点调整大小，也可直接在图上重新拉框</span>
          <div class="footer-actions">
            <button type="button" class="btn-secondary" @click="emit('close')">取消</button>
            <button
              type="button"
              class="btn-primary"
              :disabled="!imageReady || isExporting"
              @click="confirmCrop"
            >
              {{ isExporting ? '导出中…' : '确认裁剪并识别' }}
            </button>
          </div>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 1000;
  background: rgba(15, 23, 42, 0.58);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.crop-dialog {
  width: min(760px, 100%);
  max-height: 92vh;
  background: var(--surface, #fff);
  border: 1px solid var(--border, #e4e7ec);
  border-radius: 16px;
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  box-shadow: 0 20px 50px rgba(15, 23, 42, 0.22);
}

.dialog-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 12px;
}

.dialog-header h3 {
  margin: 0;
  font-size: 16.5px;
  font-weight: 700;
}

.dialog-sub {
  margin: 3px 0 0;
  font-size: 12.5px;
  color: var(--text-muted, #5b6472);
}

.close-btn {
  width: 30px;
  height: 30px;
  border-radius: 8px;
  border: 1px solid var(--border, #e4e7ec);
  background: var(--surface-subtle, #f1f3f6);
  color: var(--text, #111827);
  font-size: 18px;
  line-height: 1;
}

.crop-toolbar {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
  background: var(--surface-subtle, #f1f3f6);
  padding: 8px 12px;
  border-radius: 10px;
  font-size: 12.5px;
}

.lock-toggle {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  font-weight: 600;
}

.tool-btn {
  border: 1px solid var(--border, #e4e7ec);
  background: var(--surface, #fff);
  color: var(--text, #111827);
  border-radius: 6px;
  padding: 4px 9px;
  font-size: 12px;
  font-weight: 600;
}

.tool-btn:hover {
  border-color: var(--accent, #2563eb);
  color: var(--accent, #2563eb);
}

.crop-dim {
  margin-left: auto;
  color: var(--text-muted, #5b6472);
  font-weight: 600;
}

.stage-wrap {
  background: #111827;
  border-radius: 12px;
  padding: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 280px;
  max-height: 58vh;
  overflow: hidden;
}

.crop-stage {
  position: relative;
  display: inline-block;
  line-height: 0;
  user-select: none;
  touch-action: none;
  overflow: hidden;
  cursor: crosshair;
}

.stage-img {
  display: block;
  max-width: 100%;
  max-height: 54vh;
  width: auto;
  height: auto;
  pointer-events: none;
}

.crop-box {
  position: absolute;
  border: 2px solid #3b82f6;
  box-shadow: 0 0 0 9999px rgba(15, 23, 42, 0.56);
  cursor: move;
}

.grid-v,
.grid-h {
  position: absolute;
  background: rgba(255, 255, 255, 0.32);
  pointer-events: none;
}

.grid-v {
  top: 0;
  bottom: 0;
  width: 1px;
}

.grid-v-1 {
  left: 33.33%;
}

.grid-v-2 {
  left: 66.66%;
}

.grid-h {
  left: 0;
  right: 0;
  height: 1px;
}

.grid-h-1 {
  top: 33.33%;
}

.grid-h-2 {
  top: 66.66%;
}

.handle {
  position: absolute;
  width: 14px;
  height: 14px;
  border-radius: 50%;
  background: #ffffff;
  border: 2px solid #2563eb;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.35);
}

.handle-nw {
  left: -7px;
  top: -7px;
  cursor: nwse-resize;
}

.handle-ne {
  right: -7px;
  top: -7px;
  cursor: nesw-resize;
}

.handle-sw {
  left: -7px;
  bottom: -7px;
  cursor: nesw-resize;
}

.handle-se {
  right: -7px;
  bottom: -7px;
  cursor: nwse-resize;
}

.dialog-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.footer-tip {
  font-size: 12px;
  color: var(--text-muted, #5b6472);
}

.footer-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-left: auto;
}

.btn-primary,
.btn-secondary {
  border-radius: 8px;
  border: 1px solid transparent;
  padding: 7px 14px;
  font-size: 13px;
  font-weight: 600;
}

.btn-primary {
  background: var(--accent, #2563eb);
  color: #fff;
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-secondary {
  background: var(--surface, #fff);
  border-color: var(--border, #e4e7ec);
  color: var(--text, #111827);
}
</style>
