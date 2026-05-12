<template>
  <div class="article-card" :class="{ 'has-link': article.link }" @click="openArticle">
    <div class="card-image" :style="{ backgroundImage: `url(${getImageUrl()})` }">
      <div class="card-source">{{ article.source || '未知来源' }}</div>
      <div v-if="article.link" class="card-link-icon">↗</div>
    </div>
    <div class="card-content">
      <h4 class="card-title">{{ article.title || '无标题' }}</h4>
      <p class="card-summary">{{ article.summary || '' }}</p>
      <div class="card-meta">
        <span class="card-date">{{ formatDate(article.published) }}</span>
        <a v-if="article.link" :href="article.link" target="_blank" class="card-read-link" @click.stop>阅读全文 →</a>
      </div>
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
  return `https://picsum.photos/400/250?random=${props.article.link ? props.article.link.charCodeAt(0) : Math.random()}`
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
.article-card {
  background: #fff;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  transition: all 0.3s;
  cursor: pointer;
}

.article-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.15);
}

.card-image {
  width: 100%;
  height: 250px;
  background-size: cover;
  background-position: center;
  position: relative;
}

.card-source {
  position: absolute;
  top: 15px;
  left: 15px;
  background: rgba(0, 0, 0, 0.7);
  color: #fff;
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
}

.card-link-icon {
  position: absolute;
  top: 15px;
  right: 15px;
  background: rgba(255, 255, 255, 0.9);
  width: 30px;
  height: 30px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  font-weight: bold;
}

.card-content {
  padding: 20px;
}

.card-title {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 10px;
  color: #333;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.card-summary {
  font-size: 14px;
  color: #666;
  margin-bottom: 15px;
  line-height: 1.6;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.card-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
  color: #999;
}

.card-date {
  color: #999;
}

.card-read-link {
  color: #000;
  text-decoration: none;
  font-weight: 600;
  transition: color 0.3s;
}

.card-read-link:hover {
  color: #666;
}
</style>