# BidCraft AI — Sprint 1 Snapshot

这是一个“只完成 Sprint 1 时仓库应有的样子”的可运行快照版本。

## Sprint 1 目标
Sprint 1 只聚焦三件事：

1. 搭建项目底座（backend / frontend / data / docs）
2. 跑通“需求录入 -> 项目创建 -> 结构化抽取”的最小闭环
3. 做出一个能用于发布会演示的前端单页 Demo

## 本版本已完成
- FastAPI 后端基础框架
- 健康检查接口
- 项目创建 / 查询接口
- 需求结构化抽取接口
- 基于规则的 fallback extractor（不依赖真实 LLM 也能演示）
- 抽取字段 JSON Schema
- 前端单页录入与结果展示 Demo
- Swagger 文档可直接查看接口

## 本版本未完成（留给后续 Sprint）
- 条款匹配
- 模板组装
- 规则校验与风险摘要
- HTML 预览
- DOCX / PDF 导出
- 一键 generate 全链路接口

## 目录结构
```text
.
├─ backend/
│  ├─ app/
│  │  ├─ api/
│  │  ├─ core/
│  │  ├─ models/
│  │  ├─ repositories/
│  │  ├─ schemas/
│  │  └─ services/
│  └─ tests/
├─ config/
├─ data/
│  ├─ schemas/
│  ├─ seeds/
│  └─ runtime/
├─ docs/
└─ frontend/
```

## 启动方式

### 1) 启动后端
```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
cd backend
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

后端地址：
- Home: `http://127.0.0.1:8000/`
- Swagger: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/health`

### 2) 启动前端
```bash
cd frontend
npm install
npm run dev
```

前端地址：
- `http://127.0.0.1:3000`

## 演示路径
1. 在前端输入项目名称、部门、采购需求原文
2. 点击“创建项目”
3. 点击“执行抽取”
4. 查看结构化结果 JSON
5. 在发布会中说明：Sprint 1 已经把输入和抽取闭环打通，后续 Sprint 再接条款匹配、规则校验、导出能力

## 示例需求
可直接使用 `data/seeds/sample_requirement.txt` 中的示例文本。
