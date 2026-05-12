<template>
  <div class="home">
    <div class="hero-section">
      <HeroCarousel :articles="articles" :loading="loading" />
    </div>

    <div class="nav-tabs">
      <div class="nav-container">
        <button
          v-for="tab in tabs"
          :key="tab.id"
          :class="['nav-tab', { active: activeTab === tab.id }]"
          @click="activeTab = tab.id"
        >
          {{ tab.name }}
        </button>
      </div>
    </div>

    <div class="content-section">
      <div class="content-container">
        <div v-if="loading" class="loading-state">
          <div class="loading-spinner"></div>
          <p>加载中...</p>
        </div>
        <ArticleList v-else :articles="filteredArticles" :type="activeTab" />
      </div>
    </div>

    <footer class="footer">
      <p>食品饮料媒体资讯平台 &copy; 2026</p>
    </footer>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import HeroCarousel from '../components/HeroCarousel.vue'
import ArticleList from '../components/ArticleList.vue'

const articles = ref([])
const loading = ref(true)
const activeTab = ref('industry')

const tabs = [
  { id: 'industry', name: '细分行业' },
  { id: 'media', name: '媒体' },
  { id: 'hot', name: '最新热点' }
]

const filteredArticles = computed(() => {
  switch (activeTab.value) {
    case 'industry':
      return categorizeByIndustry(articles.value)
    case 'media':
      return categorizeByMedia(articles.value)
    case 'hot':
      return sortByDate(articles.value)
    default:
      return articles.value
  }
})

function categorizeByIndustry(articles) {
  const categories = {}
  articles.forEach(article => {
    const category = article.source || '其他'
    if (!categories[category]) {
      categories[category] = []
    }
    categories[category].push(article)
  })
  return categories
}

function categorizeByMedia(articles) {
  const media = {}
  articles.forEach(article => {
    const mediaName = article.source || '未知媒体'
    if (!media[mediaName]) {
      media[mediaName] = []
    }
    media[mediaName].push(article)
  })
  return media
}

function sortByDate(articles) {
  return [...articles].sort((a, b) => {
    if (!a.published) return 1
    if (!b.published) return -1
    return new Date(b.published) - new Date(a.published)
  })
}

async function fetchArticles() {
  loading.value = true
  try {
    const response = await fetch('http://localhost:4000/api/articles')
    if (response.ok) {
      const data = await response.json()
      articles.value = data
    }
  } catch (error) {
    console.error('获取文章失败:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchArticles()
})
</script>

<style scoped>
.home {
  min-height: 100vh;
  background: #f5f5f5;
}

.hero-section {
  width: 100%;
  height: 70vh;
  background: #000;
}

.nav-tabs {
  background: #fff;
  border-bottom: 1px solid #e0e0e0;
  position: sticky;
  top: 0;
  z-index: 100;
}

.nav-container {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  gap: 0;
}

.nav-tab {
  padding: 16px 32px;
  border: none;
  background: none;
  font-size: 16px;
  color: #666;
  cursor: pointer;
  border-bottom: 3px solid transparent;
  transition: all 0.3s;
}

.nav-tab:hover {
  color: #000;
  background: #f9f9f9;
}

.nav-tab.active {
  color: #000;
  border-bottom-color: #000;
  font-weight: 600;
}

.content-section {
  padding: 40px 20px;
}

.content-container {
  max-width: 1200px;
  margin: 0 auto;
}

.loading-state {
  text-align: center;
  padding: 60px 20px;
}

.loading-spinner {
  width: 40px;
  height: 40px;
  border: 4px solid #f3f3f3;
  border-top: 4px solid #000;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 20px;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.footer {
  background: #1a1a1a;
  color: #fff;
  text-align: center;
  padding: 40px 20px;
  margin-top: 60px;
}
</style>