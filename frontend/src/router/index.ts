import { createRouter, createWebHistory } from "vue-router"

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: "/", name: "home", component: () => import("@/views/home/Index.vue") },
    {
      path: "/products",
      name: "products",
      component: () => import("@/views/products/List.vue"),
    },
    {
      path: "/products/:slug",
      name: "product-detail",
      component: () => import("@/views/products/Detail.vue"),
      props: true,
    },
  ],
})

export default router
