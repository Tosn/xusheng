<script setup lang="ts">
import { Message } from "@arco-design/web-vue"
import {
  createProduct,
  deleteProduct,
  fetchManageCategories,
  fetchManageProducts,
  type ProductCategory,
  type ProductItem,
  updateProduct,
} from "@/api/product"

const loading = ref(false)
const visible = ref(false)
const isEdit = ref(false)
const products = ref<ProductItem[]>([])
const categories = ref<ProductCategory[]>([])
const currentId = ref<number | null>(null)

const form = reactive<ProductItem>({
  id: 0,
  name: "",
  slug: "",
  summary: "",
  description: "",
  cover_image: "",
  sort: 0,
  is_published: true,
  category_id: undefined,
  cover_file: null,
})

const loadData = async () => {
  loading.value = true
  try {
    const [productsRes, categoriesRes] = await Promise.all([fetchManageProducts(), fetchManageCategories()])
    products.value = productsRes.data.results || []
    categories.value = categoriesRes.data.results || []
  } finally {
    loading.value = false
  }
}

const resetForm = () => {
  form.name = ""
  form.slug = ""
  form.summary = ""
  form.description = ""
  form.cover_image = ""
  form.sort = 0
  form.is_published = true
  form.category_id = undefined
  form.cover_file = null
  currentId.value = null
}

const openCreate = () => {
  isEdit.value = false
  resetForm()
  visible.value = true
}

const openEdit = (row: ProductItem) => {
  isEdit.value = true
  currentId.value = row.id
  form.name = row.name
  form.slug = row.slug
  form.summary = row.summary || ""
  form.description = row.description || ""
  form.cover_image = row.cover_image || ""
  form.sort = row.sort ?? 0
  form.is_published = row.is_published
  form.category_id = row.category?.id
  form.cover_file = null
  visible.value = true
}

const save = async () => {
  if (!form.category_id) {
    Message.warning("请选择分类")
    return
  }
  const payload = {
    name: form.name,
    slug: form.slug,
    summary: form.summary,
    description: form.description,
    cover_image: form.cover_image,
    sort: form.sort,
    is_published: form.is_published,
    category_id: form.category_id,
    cover_file: form.cover_file,
  }
  try {
    if (isEdit.value && currentId.value) {
      await updateProduct(currentId.value, payload as ProductItem)
      Message.success("更新成功")
    } else {
      await createProduct(payload as ProductItem)
      Message.success("创建成功")
    }
    visible.value = false
    await loadData()
  } catch (e) {
    Message.error("保存失败")
  }
}

const remove = async (id: number) => {
  try {
    await deleteProduct(id)
    Message.success("删除成功")
    await loadData()
  } catch (e) {
    Message.error("删除失败")
  }
}

onMounted(loadData)

const onCoverChange = (fileItem: any) => {
  form.cover_file = fileItem?.file || null
}
</script>

<template>
  <div style="padding: 24px">
    <a-space style="margin-bottom: 12px">
      <a-button type="primary" @click="openCreate">新增产品</a-button>
      <router-link to="/product/category"><a-button>去分类管理</a-button></router-link>
    </a-space>
    <a-table :data="products" :loading="loading" :pagination="false" row-key="id">
      <template #columns>
        <a-table-column title="ID" data-index="id" />
        <a-table-column title="名称" data-index="name" />
        <a-table-column title="Slug" data-index="slug" />
        <a-table-column title="分类">
          <template #cell="{ record }">{{ record.category?.name || "-" }}</template>
        </a-table-column>
        <a-table-column title="排序" data-index="sort" />
        <a-table-column title="发布">
          <template #cell="{ record }">{{ record.is_published ? "是" : "否" }}</template>
        </a-table-column>
        <a-table-column title="操作">
          <template #cell="{ record }">
            <a-space>
              <a-button size="mini" @click="openEdit(record)">编辑</a-button>
              <a-popconfirm content="确认删除该产品？" @ok="remove(record.id)">
                <a-button size="mini" status="danger">删除</a-button>
              </a-popconfirm>
            </a-space>
          </template>
        </a-table-column>
      </template>
    </a-table>

    <a-modal v-model:visible="visible" :title="isEdit ? '编辑产品' : '新增产品'" @ok="save">
      <a-form :model="form" layout="vertical">
        <a-form-item label="名称" required><a-input v-model="form.name" /></a-form-item>
        <a-form-item label="Slug" required><a-input v-model="form.slug" /></a-form-item>
        <a-form-item label="分类" required>
          <a-select v-model="form.category_id" placeholder="请选择">
            <a-option v-for="c in categories" :key="c.id" :value="c.id">{{ c.name }}</a-option>
          </a-select>
        </a-form-item>
        <a-form-item label="简介"><a-input v-model="form.summary" /></a-form-item>
        <a-form-item label="封面图上传">
          <a-upload :auto-upload="false" :show-file-list="true" :limit="1" @change="onCoverChange" />
        </a-form-item>
        <a-form-item label="排序"><a-input-number v-model="form.sort" :min="0" /></a-form-item>
        <a-form-item label="发布">
          <a-switch v-model="form.is_published" />
        </a-form-item>
      </a-form>
    </a-modal>
  </div>
</template>
