<script setup lang="ts">
import { Message } from "@arco-design/web-vue"
import { loginByPassword } from "@/api/auth"
import { setTokens } from "@/utils/auth"

const router = useRouter()
const loading = ref(false)
const form = reactive({
  email: "",
  password: "",
})

async function onSubmit() {
  loading.value = true
  try {
    const { data } = await loginByPassword(form)
    setTokens(data.access, data.refresh)
    Message.success("登录成功")
    router.push("/dashboard")
  } catch (error) {
    Message.error("账号或密码错误")
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="login-page">
    <a-card title="后台登录" style="width: 360px">
      <a-form :model="form" layout="vertical" @submit-success="onSubmit">
        <a-form-item field="email" label="邮箱" required>
          <a-input v-model="form.email" placeholder="请输入邮箱" />
        </a-form-item>
        <a-form-item field="password" label="密码" required>
          <a-input-password v-model="form.password" placeholder="请输入密码" />
        </a-form-item>
        <a-button type="primary" long :loading="loading" @click="onSubmit">登录</a-button>
      </a-form>
    </a-card>
  </div>
</template>

<style scoped>
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
