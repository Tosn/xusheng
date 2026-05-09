<script setup lang="ts">
import { fetchProductDetail, type ProductItem } from "@/api/product"

const route = useRoute()
const loading = ref(false)
const error = ref("")
const product = ref<ProductItem | null>(null)

async function loadDetail() {
  loading.value = true
  error.value = ""
  try {
    const slug = String(route.params.slug || "")
    const { data } = await fetchProductDetail(slug)
    product.value = data
  } catch (e) {
    error.value = "产品详情加载失败"
  } finally {
    loading.value = false
  }
}

onMounted(loadDetail)
</script>

<template>
  <div class="detail-page">
    <a-alert v-if="error" type="error">{{ error }}</a-alert>
    <a-spin :loading="loading">
      <template v-if="product">
        <h1>{{ product.name }}</h1>
        <p class="meta">分类：{{ product.category?.name || "-" }}</p>
        <img v-if="product.cover_image" :src="product.cover_image" class="cover" alt="cover" />
        <p class="summary">{{ product.summary || "暂无简介" }}</p>
        <div class="desc">{{ product.description || "暂无详情" }}</div>
      </template>
    </a-spin>
  </div>
</template>

<style scoped>
.detail-page {
  max-width: 1000px;
  margin: 24px auto;
  padding: 0 16px;
}
.meta {
  color: #666;
}
.cover {
  max-width: 100%;
  margin: 12px 0;
  border-radius: 8px;
}
.summary {
  font-weight: 600;
}
.desc {
  white-space: pre-wrap;
  line-height: 1.7;
}
</style>
