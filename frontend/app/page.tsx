"use client";

import { useMemo, useState } from "react";
import { createProject, extractProject } from "../lib/api";

const defaultText =
  "采购服务器一批，项目名称为数据中心服务器采购，需求部门为信息化办公室，预算 3000000 元，交付周期 45 天，付款方式 30/60/10，验收以测试报告为准，质保 24 个月，采购方式为公开招标。";

export default function Page() {
  const [projectName, setProjectName] = useState("数据中心服务器采购");
  const [department, setDepartment] = useState("信息化办公室");
  const [rawInputText, setRawInputText] = useState(defaultText);
  const [projectId, setProjectId] = useState("");
  const [projectResult, setProjectResult] = useState<object | null>(null);
  const [extractResult, setExtractResult] = useState<object | null>(null);
  const [loading, setLoading] = useState<"idle" | "creating" | "extracting">("idle");
  const [error, setError] = useState("");

  const canExtract = useMemo(() => Boolean(projectId), [projectId]);

  async function handleCreate() {
    setLoading("creating");
    setError("");
    setExtractResult(null);
    try {
      const result = await createProject({
        project_name: projectName,
        department,
        raw_input_text: rawInputText
      });
      setProjectId(result.id);
      setProjectResult(result);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Create project failed");
    } finally {
      setLoading("idle");
    }
  }

  async function handleExtract() {
    if (!projectId) return;
    setLoading("extracting");
    setError("");
    try {
      const result = await extractProject(projectId);
      setExtractResult(result);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Extract failed");
    } finally {
      setLoading("idle");
    }
  }

  return (
    <main className="grid">
      <section className="card">
        <div className="badge">Sprint 1 Demo</div>
        <h1>BidCraft AI</h1>
        <p>
          当前页面只演示 Sprint 1 最小闭环：需求录入、项目创建、结构化抽取。
        </p>
      </section>

      <section className="grid grid-2">
        <div className="card">
          <h2>需求输入</h2>

          <label>项目名称</label>
          <input value={projectName} onChange={(e) => setProjectName(e.target.value)} />

          <label style={{ marginTop: 16 }}>需求部门</label>
          <input value={department} onChange={(e) => setDepartment(e.target.value)} />

          <label style={{ marginTop: 16 }}>采购需求原文</label>
          <textarea value={rawInputText} onChange={(e) => setRawInputText(e.target.value)} />

          <div style={{ marginTop: 18 }}>
            <button onClick={handleCreate} disabled={loading !== "idle"}>
              {loading === "creating" ? "创建中..." : "创建项目"}
            </button>
            <button className="secondary" onClick={handleExtract} disabled={!canExtract || loading !== "idle"}>
              {loading === "extracting" ? "抽取中..." : "执行抽取"}
            </button>
          </div>

          <div className="tip">
            发布会演示建议：先创建项目，再执行抽取。这样更符合“输入 -> API -> 结构化输出”的讲法。
          </div>

          {error ? (
            <div style={{ marginTop: 16, color: "#b91c1c", fontWeight: 600 }}>{error}</div>
          ) : null}
        </div>

        <div className="grid">
          <div className="card">
            <h2>项目结果</h2>
            <p>当前 Project ID：{projectId || "尚未创建"}</p>
            <pre>{projectResult ? JSON.stringify(projectResult, null, 2) : "暂无结果"}</pre>
          </div>

          <div className="card">
            <h2>抽取结果</h2>
            <pre>{extractResult ? JSON.stringify(extractResult, null, 2) : "暂无结果"}</pre>
          </div>
        </div>
      </section>
    </main>
  );
}
