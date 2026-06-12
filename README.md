# HelloAgents Trip Planner

这是一个稳定版旅行规划 Web 应用。项目由 FastAPI 后端和 Vue 3 前端组成，后端负责调用高德地图、整理景点/酒店/餐饮/天气/预算等结构化上下文，再交给 OpenAI-compatible LLM 生成多日旅行计划；前端负责填写需求、展示行程、地图、图片以及导出结果。

当前 stable-cleanup 分支只保留可运行的产品主线。训练数据、评测记录、模型配置、实验报告、Codex 工作流技能和过程性 TODO 已经移出这个稳定分支。

## 功能

- 根据目的地、日期、人数、预算、交通、住宿和偏好生成多日旅行计划。
- 后端会整理景点、酒店、餐饮、天气、票价和预算 hint，减少模型自由编造。
- 提供 FastAPI 接口：行程生成、健康检查、POI 搜索、天气查询、路线规划、POI 详情和景点图片。
- 前端使用 Vue 3 + TypeScript + Ant Design Vue，支持需求填写、结果展示、地图展示、图片导出和 PDF 导出。
- 景点图片优先使用高德 POI 图片，高德没有时再使用 Unsplash，仍没有时前端显示占位图。
- 高德查询缓存默认放在 .cache/，不进入 Git。

## 界面预览

旅行需求填写：

![旅行需求填写](docs/images/trip-request.png)

旅行计划结果：

![旅行计划结果](docs/images/trip-plan-result.png)

## 技术栈

后端：

- FastAPI
- HelloAgents SimpleAgent
- OpenAI-compatible LLM 服务
- 高德地图 HTTP API 和可选高德 MCP 路由
- Pydantic schema 校验

前端：

- Vue 3
- TypeScript
- Vite
- Ant Design Vue
- 高德地图 Web JS API
- html2canvas 和 jsPDF 导出

## 目录结构

    helloagents-trip-planner/
    +-- backend/                 后端应用和规划运行逻辑
    |   +-- app/
    |   |   +-- agents/           Planner agent、prompt、query builder、反馈逻辑
    |   |   +-- api/              FastAPI app 和路由模块
    |   |   +-- models/           TripRequest / TripPlan 等 schema
    |   |   +-- planner/          上下文、POI、预算、票价、天气、rerank、输出校验
    |   |   +-- services/         LLM、高德 MCP、Unsplash、子进程环境封装
    |   +-- .env.example
    |   +-- requirements.txt
    |   +-- run.py
    +-- frontend/                Vue 3 前端
    |   +-- src/
    |   |   +-- services/
    |   |   +-- types/
    |   |   +-- views/
    |   +-- .env.example
    |   +-- package.json
    |   +-- vite.config.ts
    +-- docs/images/             README 截图
    +-- .gitignore
    +-- PROJECT_STRUCTURE.md
    +-- README.md

## 环境要求

- Python 3.11
- Node.js 22 或兼容版本
- 高德地图 API Key
- OpenAI-compatible LLM API Key
- 可选：Unsplash API Key，用于高德没有图片时兜底

## 启动后端

进入后端目录：

    cd backend

创建并启用虚拟环境：

    python -m venv .venv
    .venv\Scripts\Activate.ps1

安装依赖：

    pip install -r requirements.txt

创建本地环境文件：

    Copy-Item .env.example .env

编辑 backend/.env，至少配置：

    AMAP_API_KEY=your_amap_api_key
    LLM_MODEL_ID=your_model_name
    LLM_API_KEY=your_llm_api_key
    LLM_BASE_URL=your_openai_compatible_base_url

启动后端：

    python run.py

默认地址：

- API: http://localhost:7000
- Swagger: http://localhost:7000/docs
- Health: http://localhost:7000/health

## 启动前端

进入前端目录：

    cd frontend

安装依赖：

    npm ci

创建本地环境文件：

    Copy-Item .env.example .env

编辑 frontend/.env：

    VITE_API_BASE_URL=
    VITE_AMAP_WEB_KEY=your_amap_web_key
    VITE_AMAP_WEB_JS_KEY=your_amap_web_js_key

开发环境里，如果 VITE_API_BASE_URL 留空，Vite 会把 /api 和 /health 代理到 http://localhost:7000。

启动前端：

    npm run dev -- --host 0.0.0.0 --port 5173

默认地址：

- Web: http://localhost:5173

如果 http://localhost:5173 打不开，先确认是不是旧的 Vite 进程占着端口：

    Get-NetTCPConnection -LocalPort 5173 | Select-Object LocalAddress,LocalPort,State,OwningProcess

如果看到已有 node 进程占用 5173，可以先停止它：

    Stop-Process -Id <OwningProcess> -Force

然后重新从 frontend 目录启动：

    cd F:\Project\trip-planner\helloagents-trip-planner\frontend
    npm run dev -- --host 0.0.0.0 --port 5173

注意：`npm run dev` 后面的单独 `--` 不能省，它表示把后面的 `--host` 和 `--port` 原样传给 Vite。如果 5173 仍然被其他程序占用，可以临时换端口：

    npm run dev -- --host 0.0.0.0 --port 5174

## 主要接口

- POST /api/trip/plan：生成旅行计划
- GET /api/trip/health：检查 Planner 服务
- GET /api/map/poi：搜索 POI
- GET /api/map/weather：查询天气
- POST /api/map/route：规划路线
- GET /api/poi/detail/{poi_id}：获取 POI 详情
- GET /api/poi/photo：获取景点图片，优先高德，兜底 Unsplash

## 图片策略

景点图片接口会按这个顺序处理：

1. 使用景点名和城市查询高德 POI，并读取高德返回的照片 URL。
2. 如果高德没有合适图片，再使用 Unsplash 搜索 景点名 + 城市 + China landmark。
3. 如果仍然没有图片，前端显示本地生成的渐变占位图，不影响行程展示。

这样比只用 Unsplash 稳定，尤其是国内景点。

## 运行时缓存

默认缓存目录：

- .cache/planner_context：高德 HTTP 查询和 PlannerContext 相关缓存
- .cache/uv：高德 MCP 子进程使用的 uv 缓存

这些目录都被 .gitignore 忽略，可以删除后重新生成。

## 不再包含的内容

稳定分支已经移除：

- training/：训练数据、评测集、训练配置、训练脚本、历史实验报告
- skills/：Codex 本地工作流技能
- TODO.md：过程性任务记录
- frontend/dist/：前端构建产物，可通过 npm run build 重新生成

## 安全说明

不要提交真实 API Key 或 .env 文件。.gitignore 已忽略本地环境、密钥文件、缓存、日志、构建产物、模型权重和训练资产。

## 许可证

CC BY-NC-SA 4.0

## 致谢

- HelloAgents: https://github.com/datawhalechina/Hello-Agents
- 高德地图开放平台: https://lbs.amap.com/
- amap-mcp-server: https://github.com/sugarforever/amap-mcp-server
