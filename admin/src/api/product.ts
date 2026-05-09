import request from "./request"

export interface ProductCategory {
  id: number
  name: string
  slug: string
  sort: number
  is_active?: boolean
}

export interface ProductItem {
  id: number
  name: string
  slug: string
  summary: string
  description?: string
  cover_image?: string
  sort: number
  is_published: boolean
  category?: ProductCategory
  category_id?: number
  cover_file?: File | null
}

interface ListResp<T> {
  count: number
  results: T[]
}

export const fetchManageProducts = () => request.get<ListResp<ProductItem>>("/v1/products/manage/")
function toFormData(payload: ProductItem) {
  const form = new FormData()
  form.append("name", payload.name || "")
  form.append("slug", payload.slug || "")
  form.append("summary", payload.summary || "")
  form.append("description", payload.description || "")
  form.append("sort", String(payload.sort ?? 0))
  form.append("is_published", payload.is_published ? "true" : "false")
  if (payload.category_id) form.append("category_id", String(payload.category_id))
  if (payload.cover_file) form.append("cover_image_file", payload.cover_file)
  return form
}

export const createProduct = (payload: ProductItem) =>
  request.post("/v1/products/manage/", toFormData(payload), {
    headers: { "Content-Type": "multipart/form-data" },
  })
export const updateProduct = (id: number, payload: ProductItem) =>
  request.put(`/v1/products/manage/${id}/`, toFormData(payload), {
    headers: { "Content-Type": "multipart/form-data" },
  })
export const deleteProduct = (id: number) => request.delete(`/v1/products/manage/${id}/`)

export const fetchManageCategories = () =>
  request.get<ListResp<ProductCategory>>("/v1/products/manage-categories/")
export const createCategory = (payload: ProductCategory) =>
  request.post("/v1/products/manage-categories/", payload)
export const updateCategory = (id: number, payload: ProductCategory) =>
  request.put(`/v1/products/manage-categories/${id}/`, payload)
export const deleteCategory = (id: number) => request.delete(`/v1/products/manage-categories/${id}/`)
