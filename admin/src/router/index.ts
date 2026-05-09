import { createRouter, createWebHistory } from "vue-router"
import { getAccessToken } from "@/utils/auth"

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: "/login", name: "login", component: () => import("@/views/login/Index.vue") },
    {
      path: "/dashboard",
      name: "dashboard",
      component: () => import("@/views/dashboard/Index.vue"),
      meta: { requiresAuth: true },
    },
    {
      path: "/product/list",
      name: "product-list",
      component: () => import("@/views/product/list.vue"),
      meta: { requiresAuth: true },
    },
    {
      path: "/product/category",
      name: "product-category",
      component: () => import("@/views/product/category.vue"),
      meta: { requiresAuth: true },
    },
    { path: "/", redirect: "/dashboard" },
  ],
})

router.beforeEach((to) => {
  if (to.meta.requiresAuth && !getAccessToken()) {
    return { path: "/login" }
  }
  if (to.path === "/login" && getAccessToken()) {
    return { path: "/dashboard" }
  }
  return true
})

export default router
