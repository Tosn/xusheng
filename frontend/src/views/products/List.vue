<script setup lang="ts">
import { fetchProducts, type ProductItem } from "@/api/product"

const loading = ref(false)
const products = ref<ProductItem[]>([])
const error = ref("")

async function loadProducts() {
  loading.value = true
  error.value = ""
  try {
    const { data } = await fetchProducts()
    products.value = data.results || []
  } catch (e) {
    error.value = "产品加载失败，请稍后重试"
  } finally {
    loading.value = false
  }
}

onMounted(loadProducts)
</script>

<template>
  <div class="products-page">
    <h1>产品中心</h1>
    <a-alert v-if="error" type="error">{{ error }}</a-alert>
    <a-spin :loading="loading">
      <a-grid :cols="3" :col-gap="16" :row-gap="16">
        <a-grid-item v-for="item in products" :key="item.id">
          <a-card :title="item.name" hoverable>
            <template #cover v-if="item.cover_image">
              <img :src="item.cover_image" alt="cover" class="cover" />
            </template>
            <p class="summary">{{ item.summary || "暂无简介" }}</p>
            <p class="category">分类：{{ item.category?.name || "-" }}</p>
            <router-link :to="`/products/${item.slug}`">查看详情</router-link>
          </a-card>
        </a-grid-item>
      </a-grid>
    </a-spin>
  </div>
</template>

<style scoped>
.products-page {
  max-width: 1200px;
  margin: 24px auto;
  padding: 0 16px;
}
.summary {
  min-height: 44px;
}
.category {
  color: #666;
}
.cover {
  width: 100%;
  height: 180px;
  object-fit: cover;
}
</style>
