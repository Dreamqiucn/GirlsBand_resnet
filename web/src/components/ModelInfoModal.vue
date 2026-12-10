<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue'

const props = defineProps({
  open: { type: Boolean, default: false },
  modelInfo: { type: Object, required: true },
})

const emit = defineEmits(['close'])

const BASE = import.meta.env.BASE_URL || './'
const activeTab = ref('overview')

const experimentRows = [
  {
    name: 'week14_mac（基线）',
    size: '128×128',
    recipe: '手写 ResNet-18 · 40 轮 · 无数据增强',
    valLoss: '1.3067',
    valAcc: '72.35%',
    note: '基础链路打通，但训练集过拟合较明显',
  },
  {
    name: 'day107_aug',
    size: '128×128',
    recipe: '水平翻转 + 随机裁剪 + 亮度对比度抖动',
    valLoss: '0.8655',
    valAcc: '79.97%',
    note: '安全数据增强显著缓解过拟合（+7.62%）',
  },
  {
    name: 'day108_reg',
    size: '128×128',
    recipe: '+ weight_decay=5e-4 + CosineAnnealingLR',
    valLoss: '0.7888',
    valAcc: '80.12%',
    note: '消除训练后期震荡，验证 loss 继续下降',
  },
  {
    name: 'day107_aug224',
    size: '224×224',
    recipe: '安全增强 · 分辨率提升至 224×224',
    valLoss: '0.5649',
    valAcc: '85.95%',
    note: '保留五官与发饰细节，准确率跃升近 6%',
  },
  {
    name: 'day111_ls（最终锁定）',
    size: '224×224',
    recipe: '60 轮 + wd=1e-4 + Rotation(10) + Erasing(0.25) + LS(0.1)',
    valLoss: '0.5703',
    valAcc: '86.70%',
    note: '隔离测试集 667 张封关成绩 88.01%（Macro-F1 0.8790）',
    highlight: true,
  },
  {
    name: 'transfer_224（预训练参考）',
    size: '224×224',
    recipe: '官方预训练权重迁移学习微调对照',
    valLoss: '0.1891',
    valAcc: '94.60%',
    note: '仅作外部参考上限，正式交付保留纯手写模型',
    muted: true,
  },
]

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
      <div class="info-dialog" role="dialog" aria-modal="true" aria-label="模型档案与实验结果">
        <div class="dialog-header">
          <div>
            <h3>模型档案 · {{ modelInfo.exp_name }}</h3>
            <p class="dialog-sub">
              {{ modelInfo.arch }} · 从零手写卷积残差网络，严格按同源 group_id 隔离划分验证与测试集
            </p>
          </div>
          <button type="button" class="close-btn" aria-label="关闭" @click="emit('close')">×</button>
        </div>

        <div class="tab-bar">
          <button
            type="button"
            class="tab-btn"
            :class="{ active: activeTab === 'overview' }"
            @click="activeTab = 'overview'"
          >
            概览与演进
          </button>
          <button
            type="button"
            class="tab-btn"
            :class="{ active: activeTab === 'experiments' }"
            @click="activeTab = 'experiments'"
          >
            实验对比图
          </button>
          <button
            type="button"
            class="tab-btn"
            :class="{ active: activeTab === 'confusion' }"
            @click="activeTab = 'confusion'"
          >
            测试集混淆矩阵
          </button>
        </div>

        <div class="tab-body">
          <template v-if="activeTab === 'overview'">
            <div class="spec-grid">
              <div class="spec-card">
                <span class="spec-label">网络结构</span>
                <strong class="spec-value">手写 ResNet-18</strong>
                <span class="spec-desc">BasicBlock + 下采样残差分支 + AdaptiveAvgPool2d → 29 类</span>
              </div>
              <div class="spec-card">
                <span class="spec-label">数据集划分</span>
                <strong class="spec-value tabular">4,540 张 / 29 类</strong>
                <span class="spec-desc">4,437 个同源 group_id 隔离：训练 3,204 / 验证 669 / 测试 667</span>
              </div>
              <div class="spec-card">
                <span class="spec-label">锁定训练配方</span>
                <strong class="spec-value tabular">224×224 · 60 轮</strong>
                <span class="spec-desc">SGD + 余弦退火 · wd=1e-4 · label_smoothing=0.1</span>
              </div>
              <div class="spec-card accent">
                <span class="spec-label">封关测试成绩</span>
                <strong class="spec-value tabular">88.01%（587 / 667）</strong>
                <span class="spec-desc">test_loss 0.5209 · Macro-F1 0.8790（全员 F1 &gt; 0.70）</span>
              </div>
            </div>

            <div class="table-wrap">
              <table class="exp-table">
                <thead>
                  <tr>
                    <th>实验阶段</th>
                    <th>输入尺寸</th>
                    <th>核心配置变化</th>
                    <th class="num">验证 Loss</th>
                    <th class="num">验证准确率</th>
                    <th>关键结论</th>
                  </tr>
                </thead>
                <tbody>
                  <tr
                    v-for="row in experimentRows"
                    :key="row.name"
                    :class="{ highlight: row.highlight, muted: row.muted }"
                  >
                    <td class="exp-name">{{ row.name }}</td>
                    <td class="tabular">{{ row.size }}</td>
                    <td>{{ row.recipe }}</td>
                    <td class="num tabular">{{ row.valLoss }}</td>
                    <td class="num tabular"><strong>{{ row.valAcc }}</strong></td>
                    <td>{{ row.note }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </template>

          <template v-else-if="activeTab === 'experiments'">
            <div class="chart-box">
              <img :src="`${BASE}charts/plot_experiment.png`" alt="第16周对比实验汇总图" class="chart-img" />
              <p class="chart-caption">
                包含 7 组手写 ResNet-18 验证实验（含 day111 与 day111_ls）、1 组隔离测试集封关成绩（final_test 88.01%）以及 2 组预训练迁移学习参考对比（data/experiment.csv）。
              </p>
            </div>
          </template>

          <template v-else>
            <div class="chart-box">
              <img :src="`${BASE}charts/final_confusion.png`" alt="667张隔离测试集29x29混淆矩阵" class="chart-img" />
              <p class="chart-caption">
                基于 667 张隔离测试集绘制的 29×29 混淆矩阵：总体准确率 88.01%（587/667），29 个角色 F1 均高于 0.70（最低 河原木桃香 0.7059，最高 deepseek娘 1.0000）。
              </p>
            </div>
          </template>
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

.info-dialog {
  width: min(880px, 100%);
  max-height: 90vh;
  background: var(--surface, #fff);
  border: 1px solid var(--border, #e4e7ec);
  border-radius: 16px;
  padding: 18px 22px;
  display: flex;
  flex-direction: column;
  gap: 14px;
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
  font-size: 17px;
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

.tab-bar {
  display: flex;
  gap: 8px;
  border-bottom: 1px solid var(--border, #e4e7ec);
  padding-bottom: 10px;
}

.tab-btn {
  border: 1px solid var(--border, #e4e7ec);
  background: var(--surface-subtle, #f1f3f6);
  color: var(--text-muted, #5b6472);
  border-radius: 999px;
  padding: 6px 14px;
  font-size: 13px;
  font-weight: 600;
}

.tab-btn.active {
  background: var(--text, #111827);
  border-color: var(--text, #111827);
  color: #fff;
}

.tab-body {
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 14px;
  padding-right: 2px;
}

.spec-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}

.spec-card {
  background: var(--surface-subtle, #f1f3f6);
  border: 1px solid var(--border, #e4e7ec);
  border-radius: 12px;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.spec-card.accent {
  background: var(--accent-soft, #eff6ff);
  border-color: var(--accent-border, #bfdbfe);
}

.spec-label {
  font-size: 12px;
  color: var(--text-muted, #5b6472);
}

.spec-value {
  font-size: 16px;
  font-weight: 800;
}

.spec-card.accent .spec-value {
  color: var(--accent, #2563eb);
}

.spec-desc {
  font-size: 12px;
  color: var(--text-muted, #5b6472);
  line-height: 1.45;
}

.table-wrap {
  overflow-x: auto;
  border: 1px solid var(--border, #e4e7ec);
  border-radius: 12px;
}

.exp-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 12.5px;
  text-align: left;
}

.exp-table th,
.exp-table td {
  padding: 9px 10px;
  border-bottom: 1px solid var(--border, #e4e7ec);
}

.exp-table thead th {
  background: var(--surface-subtle, #f1f3f6);
  color: var(--text-muted, #5b6472);
  font-weight: 700;
  white-space: nowrap;
}

.exp-table tbody tr:last-child td {
  border-bottom: none;
}

.exp-table tr.highlight {
  background: var(--accent-soft, #eff6ff);
}

.exp-table tr.muted {
  color: var(--text-muted, #5b6472);
}

.exp-name {
  font-weight: 700;
  white-space: nowrap;
}

.num {
  text-align: right;
  white-space: nowrap;
}

.chart-box {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
}

.chart-img {
  max-width: 100%;
  max-height: 58vh;
  object-fit: contain;
  border: 1px solid var(--border, #e4e7ec);
  border-radius: 10px;
  background: #fff;
}

.chart-caption {
  margin: 0;
  font-size: 12.5px;
  color: var(--text-muted, #5b6472);
  text-align: center;
}

@media (max-width: 680px) {
  .spec-grid {
    grid-template-columns: 1fr;
  }
}
</style>
