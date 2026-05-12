<template>
  <div class="carousel">
    <div v-if="loading" class="carousel-loading">
      <div class="loading-spinner"></div>
      <p>加载中...</p>
    </div>

    <div v-else-if="articles.length === 0" class="carousel-empty">
      <p>暂无文章数据</p>
    </div>

    <template v-else>
      <div class="carousel-inner" :style="{ transform: `translateX(-${currentIndex * 100}%)` }">
        <div v-for="(article, index) in displayArticles" :key="index" class="carousel-item">
          <div class="carousel-image" :style="{ backgroundImage: `url(${getImageUrl(article)})` }">
            <div class="carousel-overlay"></div>
            <div class="carousel-content">
              <div class="carousel-source">{{ article.source || '未知来源' }}</div>
              <h2 class="carousel-title">{{ article.title || '无标题' }}</h2>
              <p class="carousel-summary">{{ article.summary || '' }}</p>
              <a v-if="article.link" :href="article.link" target="_blank" class="carousel-link">阅读全文</a>
            </div>
          </div>
        </div>
      </div>

      <div class="carousel-indicators">
        <button
          v-for="(_, index) in displayArticles"
          :key="index"
          :class="['indicator', { active: currentIndex === index }]"
          @click="currentIndex = index"
        ></button>
      </div>

      <button class="carousel-btn prev" @click="prev">&#10094;</button>
      <button class="carousel-btn next" @click="next">&#10095;</button>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'

const props = defineProps({
  articles: {
    type: Array,
    default: () => []
  },
  loading: {
    type: Boolean,
    default: false
  }
})

const currentIndex = ref(0)
let timer = null

const displayArticles = computed(() => {
  return props.articles.slice(0, 5)
})

function next() {
  if (displayArticles.value.length > 0) {
    currentIndex.value = (currentIndex.value + 1) % displayArticles.value.length
  }
}

function prev() {
  if (displayArticles.value.length > 0) {
    currentIndex.value = (currentIndex.value - 1 + displayArticles.value.length) % displayArticles.value.length
  }
}

function getImageUrl(article) {
  if (article && article.image) {
    return article.image
  }
  return `https://picsum.photos/1920/1080?random=${Math.random()}`
}

function startAutoPlay() {
  if (timer) clearInterval(timer)
  timer = setInterval(next, 5000)
}

onMounted(() => {
  startAutoPlay()
})

onUnmounted(() => {
  if (timer) clearInterval(timer)
})

watch(() => props.articles, () => {
  currentIndex.value = 0
  startAutoPlay()
})
</script>

<style scoped>
.carousel {
  position: relative;
  width: 100%;
  height: 100%;
  overflow: hidden;
}

.carousel-loading,
.carousel-empty {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100%;
  color: #fff;
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 4px solid rgba(255, 255, 255, 0.3);
  border-top: 4px solid #fff;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 20px;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.carousel-inner {
  display: flex;
  transition: transform 0.5s ease-in-out;
  height: 100%;
}

.carousel-item {
  min-width: 100%;
  height: 100%;
  position: relative;
}

.carousel-image {
  width: 100%;
  height: 100%;
  background-size: cover;
  background-position: center;
  position: relative;
}

.carousel-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(to bottom, rgba(0, 0, 0, 0.3) 0%, rgba(0, 0, 0, 0.7) 100%);
}

.carousel-content {
  position: absolute;
  bottom: 80px;
  left: 50%;
  transform: translateX(-50%);
  text-align: center;
  color: #fff;
  max-width: 800px;
  padding: 0 20px;
}

.carousel-source {
  font-size: 14px;
  margin-bottom: 10px;
  opacity: 0.9;
}

.carousel-title {
  font-size: 36px;
  font-weight: 700;
  margin-bottom: 15px;
  line-height: 1.3;
}

.carousel-summary {
  font-size: 16px;
  margin-bottom: 20px;
  opacity: 0.9;
  line-height: 1.6;
}

.carousel-link {
  display: inline-block;
  padding: 12px 30px;
  background: #fff;
  color: #000;
  text-decoration: none;
  border-radius: 25px;
  font-weight: 600;
  transition: all 0.3s;
}

.carousel-link:hover {
  background: #f0f0f0;
  transform: translateY(-2px);
}

.carousel-indicators {
  position: absolute;
  bottom: 30px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  gap: 10px;
}

.indicator {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  border: none;
  background: rgba(255, 255, 255, 0.5);
  cursor: pointer;
  transition: all 0.3s;
}

.indicator.active {
  background: #fff;
  width: 30px;
  border-radius: 6px;
}

.carousel-btn {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  background: rgba(255, 255, 255, 0.3);
  border: none;
  color: #fff;
  font-size: 24px;
  padding: 15px 20px;
  cursor: pointer;
  transition: all 0.3s;
}

.carousel-btn:hover {
  background: rgba(255, 255, 255, 0.5);
}

.carousel-btn.prev {
  left: 20px;
}

.carousel-btn.next {
  right: 20px;
}
</style>