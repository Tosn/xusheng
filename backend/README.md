# Backend — Django API

- **配置**：`config/settings/`（`dev` 默认，`prod` 生产）
- **业务应用**：`apps/*`
- **API 前缀**：`/api/v1/`（骨架阶段路由占位）

## 安装与运行

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

MySQL 未就绪时可临时在 `config/settings/dev.py` 中使用 SQLite（开发仅限）。
