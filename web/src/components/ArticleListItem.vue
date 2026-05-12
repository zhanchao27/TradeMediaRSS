<template>
  <div class="article-list-item" :class="{ 'has-link': article.link }" @click="openArticle">
    <div class="item-content">
      <div class="item-source">{{ article.source || '未知来源' }}</div>
      <h4 class="item-title">{{ article.title || '无标题' }}</h4>
      <p class="item-summary">{{ article.summary || '' }}</p>
      <div class="item-meta">
        <span class="item-date">{{ formatDate(article.published) }}</span>
        <a v-if="article.link" :href="article.link" target="_blank" class="item-read-link" @click.stop>阅读全文 →</a>
      </div>
    </div>
    <div class="item-image-wrapper">
      <div class="item-image" :style="{ backgroundImage: `url(${getImageUrl()})` }"></div>
      <div v-if="article.link" class="item-link-icon">↗</div>
    </div>
  </div>
</template>

<script setup>
import { defineProps } from 'vue'

const props = defineProps({
  article: {
    type: Object,
    required: true
  }
})

function getImageUrl() {
  if (props.article && props.article.image) {
    return props.article.image
  }
  return `https://picsum.photos/120/80?random=${Math.random()}`
}

function formatDate(dateStr) {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit'
  })
}

function openArticle() {
  if (props.article && props.article.link) {
    window.open(props.article.link, '_blank')
  }
}
</script>

<style scoped>
.article-list-item {
  display: flex;
  gap: 20px;
  padding: 20px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  transition: all 0.3s;
  cursor: pointer;
}

.article-list-item:hover {
  transform: translateX(5px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.item-content {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.item-source {
  font-size: 12px;
  color: #999;
  margin-bottom: 8px;
}

.item-title {
  font-size: 16px;
  font-weight: 600;
  color: #333;
  margin-bottom: 10px;
  line-height: 1.4;
}

.item-summary {
  font-size: 14px;
  color: #666;
  margin-bottom: 12px;
  line-height: 1.6;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.item-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
  color: #999;
  margin-top: auto;
}

.item-date {
  color: #999;
}

.item-read-link {
  color: #000;
  text-decoration: none;
  font-weight: 600;
}

.item-image-wrapper {
  position: relative;
  width: 120px;
  height: 80px;
  flex-shrink: 0;
}

.item-image {
  width: 100%;
  height: 100%;
  background-size: cover;
  background-position: center;
  border-radius: 4px;
}

.item-link-icon {
  position: absolute;
  top: 5px;
  right: 5px;
  background: rgba(255, 255, 255, 0.9);
  width: 24px;
  height: 24px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: bold;
}
</style>