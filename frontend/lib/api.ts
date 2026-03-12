const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000";

export async function createProject(payload: {
  project_name: string;
  department: string;
  raw_input_text: string;
}) {
  const response = await fetch(`${API_BASE_URL}/api/projects`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });

  if (!response.ok) {
    throw new Error(`Create project failed: ${response.status}`);
  }

  return response.json();
}

export async function extractProject(projectId: string) {
  const response = await fetch(`${API_BASE_URL}/api/projects/${projectId}/extract`, {
    method: "POST"
  });

  if (!response.ok) {
    throw new Error(`Extract failed: ${response.status}`);
  }

  return response.json();
}
