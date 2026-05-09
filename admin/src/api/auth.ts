import request from "./request"

interface LoginPayload {
  email: string
  password: string
}

interface LoginResponse {
  access: string
  refresh: string
}

export function loginByPassword(payload: LoginPayload) {
  return request.post<LoginResponse>("/v1/users/login/", payload)
}
