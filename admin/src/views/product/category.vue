<script setup lang="ts">
import { Message } from "@arco-design/web-vue"
import {
  createCategory,
  deleteCategory,
  fetchManageCategories,
  type ProductCategory,
  updateCategory,
} from "@/api/product"

const loading = ref(false)
const visible = ref(false)
const isEdit = ref(false)
const list = ref<ProductCategory[]>([])
const currentId = ref<number | null>(null)
const form = reactive<ProductCategory>({
  id: 0,
  name: "",
  slug: "",
  sort: 0,
  is_active: true,
})

const loadData = async () => {
  loading.value = true
  try {
    const { data } = await fetchManageCategories()
    list.value = data.results || []
  } finally {
    loading.value = false
  }
}

const openCreate = () => {
  isEdit.value = false
  currentId.value = null
  form.name = ""
  form.slug = ""
  form.sort = 0
  form.is_active = true
  visible.value = true
}

const openEdit = (row: ProductCategory) => {
  isEdit.value = true
  currentId.value = row.id
  form.name = row.name
  form.slug = row.slug
  form.sort = row.sort || 0
  form.is_active = row.is_active ?? true
  visible.value = true
}

const save = async () => {
  const payload = { name: form.name, slug: form.slug, sort: form.sort, is_active: form.is_active }
  try {
    if (isEdit.value && currentId.value) {
      await updateCategory(currentId.value, payload as ProductCategory)
      Message.success("更新成功")
    } else {
      await createCategory(payload as ProductCategory)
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
    await deleteCategory(id)
    Message.success("删除成功")
    await loadData()
  } catch (e) {
    Message.error("删除失败")
  }
}

onMounted(loadData)
</script>

<template>
  <div style="padding: 24px">
    <a-space style="margin-bottom: 12px">
      <a-button type="primary" @click="openCreate">新增分类</a-button>
      <router-link to="/product/list"><a-button>返回产品管理</a-button></router-link>
    </a-space>
    <a-table :data="list" :loading="loading" :pagination="false" row-key="id">
      <template #columns>
        <a-table-column title="ID" data-index="id" />
        <a-table-column title="名称" data-index="name" />
        <a-table-column title="Slug" data-index="slug" />
        <a-table-column title="排序" data-index="sort" />
        <a-table-column title="启用">
          <template #cell="{ record }">{{ record.is_active ? "是" : "否" }}</template>
        </a-table-column>
        <a-table-column title="操作">
          <template #cell="{ record }">
            <a-space>
              <a-button size="mini" @click="openEdit(record)">编辑</a-button>
              <a-popconfirm content="确认删除该分类？" @ok="remove(record.id)">
                <a-button size="mini" status="danger">删除</a-button>
              </a-popconfirm>
            </a-space>
          </template>
        </a-table-column>
      </template>
    </a-table>

    <a-modal v-model:visible="visible" :title="isEdit ? '编辑分类' : '新增分类'" @ok="save">
      <a-form :model="form" layout="vertical">
        <a-form-item label="名称" required><a-input v-model="form.name" /></a-form-item>
        <a-form-item label="Slug" required><a-input v-model="form.slug" /></a-form-item>
        <a-form-item label="排序"><a-input-number v-model="form.sort" :min="0" /></a-form-item>
        <a-form-item label="启用"><a-switch v-model="form.is_active" /></a-form-item>
      </a-form>
    </a-modal>
  </div>
</template>
