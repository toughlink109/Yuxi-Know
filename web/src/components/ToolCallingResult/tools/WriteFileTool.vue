<template>
  <BaseToolCall :tool-call="toolCall">
    <template #header>
      <div class="sep-header">
        <span class="note">write_file</span>
        <span class="separator" v-if="filePath">|</span>
        <span class="description"
          >{{ filePath }} <span v-if="lineCount"> ({{ lineCount }} lines)</span></span
        >
        <span class="download-btn" v-if="isReportFile">
          <a-button type="link" size="small" @click="downloadFile" class="download-link">
            <template #icon>
              <DownloadOutlined />
            </template>
            下载
          </a-button>
        </span>
      </div>
    </template>

    <template #result> </template>
  </BaseToolCall>
</template>

<script setup>
import { computed } from 'vue'
import { DownloadOutlined } from '@ant-design/icons-vue'
import BaseToolCall from '../BaseToolCall.vue'

const props = defineProps({
  toolCall: {
    type: Object,
    required: true
  }
})

const parsedArgs = computed(() => {
  const args = props.toolCall.args || props.toolCall.function?.arguments
  if (!args) return {}
  if (typeof args === 'object') return args
  try {
    return JSON.parse(args)
  } catch (e) {
    return {}
  }
})

const filePath = computed(() => {
  const path = parsedArgs.value.file_path || ''
  return path.startsWith('/') ? path.slice(1) : path
})
const content = computed(() => parsedArgs.value.content || '')
const lineCount = computed(() => {
  if (!content.value) return 0
  return String(content.value).split('\n').length
})

const isReportFile = computed(() => {
  const path = filePath.value
  return path === 'final_report.md' || path.includes('report')
})

const downloadFile = () => {
  const fileName = filePath.value
  const fileContent = content.value
  
  if (!fileName || !fileContent) return
  
  // 创建 Blob 对象
  const blob = new Blob([fileContent], { type: 'text/markdown;charset=utf-8' })
  
  // 创建下载链接
  const link = document.createElement('a')
  link.href = URL.createObjectURL(blob)
  link.download = fileName
  
  // 触发下载
  document.body.appendChild(link)
  link.click()
  document.body.removeChild(link)
  
  // 释放 URL 对象
  URL.revokeObjectURL(link.href)
}
</script>

<style lang="less" scoped>
.sep-header {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.download-btn {
  margin-left: auto;
  flex-shrink: 0;
}

.download-link {
  color: var(--primary-color);
  font-size: 12px;
  padding: 2px 6px;
  border-radius: 4px;
  transition: all 0.2s ease;
  
  &:hover {
    background-color: rgba(0, 122, 255, 0.1);
  }
  
  .anticon {
    font-size: 12px;
    margin-right: 2px;
  }
}

@media (max-width: 768px) {
  .sep-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 4px;
  }
  
  .download-btn {
    margin-left: 0;
    margin-top: 4px;
  }
}
</style>
