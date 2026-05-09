import request from "./request"

export interface ProductCategory {
  id: number
  name: string
  slug: string
}

export interface ProductItem {
  id: number
  name: string
  slug: string
  summary: string
  cover_image: string
  category: ProductCategory
  description?: string
  specs?: Record<string, unknown>
  is_published?: boolean
  sort?: number
}

export interface ProductListResponse {
  count: number
  next: string | null
  previous: string | null
  results: ProductItem[]
}

export function fetchProducts(category?: string) {
  return request.get<ProductListResponse>("/v1/products/", { params: { category } })
}

export function fetchProductDetail(slug: string) {
  return request.get<ProductItem>(`/v1/products/${slug}/`)
}
