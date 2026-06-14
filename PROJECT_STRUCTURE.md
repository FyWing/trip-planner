# 项目结构

更新时间：2026-06-12

本文档说明旅行规划 Web 应用的目录结构。

## 顶层目录

| 路径 | 用途 |
| --- | --- |
| backend/ | FastAPI 后端应用、行程规划逻辑和服务封装。 |
| frontend/ | Vue 3 前端应用。 |
| docs/images/ | 根目录 README 使用的界面截图。 |
| README.md | 产品说明和本地启动指南。 |
| PROJECT_STRUCTURE.md | 当前项目结构说明文档。 |
| .gitignore | 密钥、缓存和构建产物的 Git 忽略规则。 |

## 后端

| 路径 | 用途 |
| --- | --- |
| backend/run.py | 本地后端启动入口。 |
| backend/requirements.txt | Python 依赖列表。 |
| backend/.env.example | 本地环境变量模板。 |
| backend/app/api/ | FastAPI 应用和接口路由模块。 |
| backend/app/models/ | Pydantic 数据模型。 |
| backend/app/agents/ | Planner Agent、提示词、查询构造和反馈逻辑。 |
| backend/app/planner/ | 规划上下文、POI 选择、价格、天气、重排和输出校验。 |
| backend/app/services/ | LLM、高德 MCP、Unsplash 和子进程环境辅助模块。 |

## 前端

| 路径 | 用途 |
| --- | --- |
| frontend/src/main.ts | Vue 应用入口和路由初始化。 |
| frontend/src/App.vue | 前端根组件。 |
| frontend/src/views/Home.vue | 旅行需求填写页面。 |
| frontend/src/views/Result.vue | 行程结果展示页面。 |
| frontend/src/services/api.ts | 后端 API 客户端。 |
| frontend/src/types/ | 前端共享类型定义。 |
| frontend/package.json | 前端脚本和依赖配置。 |
| frontend/package-lock.json | 前端依赖锁定文件。 |
| frontend/vite.config.ts | Vite 开发服务器和代理配置。 |
| frontend/.env.example | 前端环境变量模板。 |

## 运行说明

- Planner 默认将缓存写入 `.cache/planner_context`。
- `.cache/`、`backend/.cache/` 和 `frontend/.cache/` 已被 Git 忽略，可以在本地删除后重新生成。
