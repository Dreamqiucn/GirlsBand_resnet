<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { CHARACTER_LIST, DEFAULT_MODEL_INFO, WORK_GROUPS } from './data/characters'

const fileInputRef = ref(null)
const isDragging = ref(false)
const isLoading = ref(false)
const errorMsg = ref('')

const backendOnline = ref(false)
const checkingBackend = ref(true)
const modelInfo = ref({ ...DEFAULT_MODEL_INFO })

const topkCount = ref(5)
const currentFile = ref(null)
const previewUrl = ref('')
const prediction = ref(null)
const history = ref([])
const showRoster = ref(true)
const activeWork = ref('全部')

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

function formatMetricPct(val) {
  if (typeof val !== 'number') return '-'
  const pct = val <= 1 ? val * 100 : val
  return `${pct.toFixed(2)}%`
}

function confidenceLabel(score) {
  const s = score <= 1 ? score : score / 100
  if (s >= 0.85) return { text: '高置信度', tone: 'high' }
  if (s >= 0.55) return { text: '中等置信度', tone: 'mid' }
  return { text: '结果较接近，建议看 Top-5', tone: 'low' }
}

async function fetchBackendInfo() {
  checkingBackend.value = true
  try {
    const res = await fetch('/api/info')
    if (!res.ok) throw new Error(`HTTP ${res.status}`)
    const data = await res.json()
    modelInfo.value = {
      ...DEFAULT_MODEL_INFO,
      ...data,
    }
    backendOnline.value = true
  } catch {
    backendOnline.value = false
  } finally {
    checkingBackend.value = false
  }
}

async function runPredict(file, urlForHistory) {
  if (!file) return
  isLoading.value = true
  errorMsg.value = ''

  try {
    const formData = new FormData()
    formData.append('file', file)

    const res = await fetch(`/api/predict?topk=${topkCount.value}`, {
      method: 'POST',
      body: formData,
    })

    if (!res.ok) {
      let detail = `请求失败 (HTTP ${res.status})`
      try {
        const errJson = await res.json()
        if (errJson?.detail) detail = String(errJson.detail)
      } catch {
        // ignore JSON parse error on non-JSON proxy errors
      }
      if (res.status === 502 || res.status === 504) {
        detail = '连接后台失败，请确认 FastAPI 已在 127.0.0.1:1030 启动。'
        backendOnline.value = false
      }
      throw new Error(detail)
    }

    const data = await res.json()
    const normalizedTopk = Array.isArray(data.topk) ? data.topk : []
    const normalizedTop1 = data.top1 || normalizedTopk[0] || null

    if (!normalizedTop1) {
      throw new Error('后台返回格式缺少 top1 / topk 字段。')
    }

    const result = {
      filename: data.filename || file.name || 'image',
      top1: normalizedTop1,
      topk: normalizedTopk,
      inference_ms: data.inference_ms ?? data.inference_time ?? null,
    }

    prediction.value = result
    backendOnline.value = true

    const entry = {
      id: `${Date.now()}-${Math.random().toString(16).slice(2)}`,
      file,
      previewUrl: urlForHistory,
      result,
    }
    history.value = [entry, ...history.value.filter((item) => item.previewUrl !== urlForHistory)].slice(0, 6)
  } catch (err) {
    errorMsg.value = err?.message || '预测失败，请检查后台接口是否正常。'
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

  const nextUrl = URL.createObjectURL(file)
  currentFile.value = file
  previewUrl.value = nextUrl
  prediction.value = null
  runPredict(file, nextUrl)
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
  prediction.value = entry.result
  errorMsg.value = ''
}

function clearCurrent() {
  currentFile.value = null
  previewUrl.value = ''
  prediction.value = null
  errorMsg.value = ''
}

function reRunCurrent() {
  if (currentFile.value && previewUrl.value) {
    runPredict(currentFile.value, previewUrl.value)
  }
}

onMounted(() => {
  fetchBackendInfo()
  window.addEventListener('paste', onPaste)
})

onBeforeUnmount(() => {
  window.removeEventListener('paste', onPaste)
  const urls = new Set(history.value.map((item) => item.previewUrl))
  if (previewUrl.value) urls.add(previewUrl.value)
  urls.forEach((u) => URL.revokeObjectURL(u))
})
</script>

<template>
  <div class="page">
    <header class="topbar">
      <div class="brand">
        <span class="brand-badge">ResNet-18</span>
        <div>
          <h1 class="title">动漫人物识别推理台</h1>
          <p class="subtitle">
            从零手写卷积残差网络 · {{ modelInfo.num_classes }} 位角色 · {{ modelInfo.img_size }}×{{ modelInfo.img_size }} RGB
          </p>
        </div>
      </div>

      <div class="status-group">
        <div class="metric-pill tabular">
          <span class="metric-label">验证集</span>
          <strong>{{ formatMetricPct(modelInfo.val_acc) }}</strong>
        </div>
        <div class="metric-pill tabular">
          <span class="metric-label">测试集</span>
          <strong>{{ formatMetricPct(modelInfo.test_acc) }}</strong>
        </div>
        <button
          class="status-pill"
          :class="backendOnline ? 'online' : 'offline'"
          type="button"
          title="点击重新检测 FastAPI 后台状态"
          @click="fetchBackendInfo"
        >
          <span class="dot" />
          <span v-if="checkingBackend">检测后台中…</span>
          <span v-else-if="backendOnline">FastAPI 在线 · {{ modelInfo.exp_name }}</span>
          <span v-else>后台未连接 (127.0.0.1:1030)</span>
        </button>
      </div>
    </header>

    <div v-if="!checkingBackend && !backendOnline" class="banner-warn">
      <div>
        <strong>尚未连接到 FastAPI 推理服务</strong>
        <span class="banner-text">
          请先在项目根目录启动你的后台脚本（默认监听 <code>127.0.0.1:1030</code>），再点右上角状态徽章重连或直接上传图片。
        </span>
      </div>
      <button type="button" class="btn-secondary btn-sm" @click="fetchBackendInfo">
        重新连接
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
          <button
            type="button"
            class="btn-primary btn-sm"
            :disabled="isLoading"
            @click="reRunCurrent"
          >
            {{ isLoading ? '识别中…' : '重新识别' }}
          </button>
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
          <p>正在进行 {{ modelInfo.img_size }}×{{ modelInfo.img_size }} 预处理与 ResNet-18 前向推理…</p>
        </div>

        <div v-else-if="top1" class="result-content">
          <div class="top1-card">
            <div class="top1-meta">
              <span class="top1-tag">Top-1 预测角色</span>
              <span class="conf-badge" :class="confidenceLabel(top1.score).tone">
                {{ confidenceLabel(top1.score).text }}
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
            :class="{ matched: top1 && top1.label === char.label }"
          >
            <img
              :src="`/avatars/${char.id}.webp`"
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
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.03em;
  padding: 6px 10px;
  border-radius: var(--radius-sm);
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

.status-group {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.metric-pill {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 999px;
  padding: 6px 12px;
  font-size: 12.5px;
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

.metric-label {
  color: var(--text-muted);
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

.conf-badge.high {
  background: var(--success-soft);
  color: var(--success);
}

.conf-badge.mid {
  background: #eff6ff;
  color: #1d4ed8;
}

.conf-badge.low {
  background: var(--warning-soft);
  color: var(--warning);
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

@media (max-width: 820px) {
  .workspace {
    grid-template-columns: 1fr;
  }

  .history-strip {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
</style>
