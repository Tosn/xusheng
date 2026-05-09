import axios from "axios"
import { Message } from "@arco-design/web-vue"

import router from "@/router"
import { clearTokens, getAccessToken } from "@/utils/auth"

const request = axios.create({ baseURL: import.meta.env.VITE_API_BASE || "/api" })

request.interceptors.request.use((config) => {
  const token = getAccessToken()
  if (token) {
    config.headers = config.headers || {}
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

let hasRedirecting401 = false

request.interceptors.response.use(
  (response) => response,
  (error) => {
    const status = error?.response?.status
    if (status === 401 && !hasRedirecting401) {
      hasRedirecting401 = true
      clearTokens()
      Message.error("登录失效，请重新登录")
      router.push("/login").finally(() => {
        // 给路由跳转一点时间，避免多个请求并发重复弹窗
        setTimeout(() => {
          hasRedirecting401 = false
        }, 800)
      })
    }
    return Promise.reject(error)
  },
)

export default request
