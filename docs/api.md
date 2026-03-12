# API Summary — Sprint 1

Base URL: `http://127.0.0.1:8000`

## GET /
返回项目介绍

## GET /health
服务健康检查

## POST /api/projects
创建项目

## GET /api/projects/{project_id}
查询项目详情

## POST /api/projects/{project_id}/extract
对项目中的原始需求文本做结构化抽取
