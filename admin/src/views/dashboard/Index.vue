<template>
  <div style="padding: 24px">
    <h1>后台仪表盘</h1>
    <p>你已登录，后续可在这里接入统计卡片与快捷入口。</p>
    <div style="margin-top: 16px; display: flex; gap: 12px">
      <router-link to="/product/list">
        <a-button type="primary">产品管理</a-button>
      </router-link>
      <router-link to="/product/category">
        <a-button>分类管理</a-button>
      </router-link>
    </div>
  </div>
</template>
