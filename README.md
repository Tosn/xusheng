# 磁铁公司官网（Monorepo）

本仓库包含三层：

| 目录 | 说明 |
|------|------|
| [backend/](backend/) | Django 5 + DRF + MySQL，REST API（`/api/v1/`） |
| [frontend/](frontend/) | Vue 3 + TypeScript + Vite + Arco Design Vue（前台展示 + 中英） |
| [admin/](admin/) | Vue 3 + TypeScript + Vite + Arco Design Vue（后台管理，Pro 风格布局） |

## 快速开始（骨架就绪后）

### 1. 数据库（可选 Docker）

```bash
docker compose up -d
```

### 2. 后端

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # 按需修改数据库等
python manage.py migrate
python manage.py runserver  # 默认 http://127.0.0.1:8000
```

### 3. 前台

```bash
cd frontend
npm install
npm run dev
```

### 4. 后台

```bash
cd admin
npm install
npm run dev
```

开发时 Vite 已将 `/api` 代理到 `http://127.0.0.1:8000`，请确保 Django 已启动。

## 目录树汇总

执行以下命令可查看当前结构：

```bash
find . -type f -not -path './.git/*' | head -200
```

完整目录说明见各子项目 `README.md`。

## 下一步开发建议

1. 在 `backend/apps/*` 中定义模型、序列化器、ViewSet 与路由。
2. 前台/后台的 `api/*.ts` 与页面视图对接真实接口。
3. 后台认证：DRF + SimpleJWT，前台可选公开接口、后台需 Bearer Token。
