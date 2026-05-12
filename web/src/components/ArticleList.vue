<template>
  <div class="article-list">
    <div v-if="type === 'industry'" class="industry-view">
      <div v-for="(catArticles, category) in articles" :key="category">
        <div v-if="catArticles.length > 0">
          <h3 class="category-title">{{ category }}</h3>
          <div class="article-grid">
            <ArticleCard v-for="(article, idx) in catArticles" :key="idx" :article="article" />
          </div>
        </div>
      </div>
    </div>

    <div v-else-if="type === 'media'" class="media-view">
      <div v-for="(mediaArticles, mediaName) in articles" :key="mediaName">
        <div v-if="mediaArticles.length > 0">
          <h3 class="media-title">{{ mediaName }}</h3>
          <div class="article-list-view">
            <ArticleListItem v-for="(article, idx) in mediaArticles" :key="idx" :article="article" />
          </div>
        </div>
      </div>
    </div>

    <div v-else class="hot-view">
      <div class="article-grid">
        <ArticleCard v-for="(article, idx) in articles" :key="idx" :article="article" />
      </div>
    </div>

    <div v-if="isEmpty" class="empty-state">
      <p>暂无文章数据</p>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import ArticleCard from './ArticleCard.vue'
import ArticleListItem from './ArticleListItem.vue'

const props = defineProps({
  articles: {
    type: [Array, Object],
    default: () => []
  },
  type: {
    type: String,
    default: 'hot'
  }
})

const isEmpty = computed(() => {
  if (props.type === 'industry' || props.type === 'media') {
    const obj = props.articles || {}
    return Object.keys(obj).length === 0
  }
  return !props.articles || props.articles.length === 0
})
</script>

<style scoped>
.article-list {
  padding: 20px 0;
}

.industry-view,
.media-view,
.hot-view {
  display: flex;
  flex-direction: column;
  gap: 40px;
}

.category-title,
.media-title {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 20px;
  color: #333;
  border-left: 4px solid #000;
  padding-left: 15px;
}

.article-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 30px;
}

.article-list-view {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.empty-state {
  text-align: center;
  padding: 60px 20px;
  color: #999;
  font-size: 16px;
}
</style>