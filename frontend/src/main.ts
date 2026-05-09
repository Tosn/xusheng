import { createApp } from "vue"
import ArcoVue from "@arco-design/web-vue"
import "@arco-design/web-vue/dist/arco.css"
import App from "./App.vue"
import router from "./router"
import { createPinia } from "pinia"
import i18n from "./locales"
import "./assets/styles/index.less"

createApp(App).use(ArcoVue).use(createPinia()).use(router).use(i18n).mount("#app")
