from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_extract_project() -> None:
    create_response = client.post(
        "/api/projects",
        json={
            "project_name": "服务器采购项目",
            "department": "信息化办公室",
            "raw_input_text": "采购服务器一批，预算 3000000 元，交付周期 45 天，付款方式 30/60/10，验收以测试报告为准，质保 24 个月，采购方式为公开招标。",
        },
    )
    assert create_response.status_code == 201
    project_id = create_response.json()["id"]

    extract_response = client.post(f"/api/projects/{project_id}/extract")
    assert extract_response.status_code == 200
    data = extract_response.json()
    assert data["project_id"] == project_id
    assert data["extracted_fields"]["budget_cny"] == 3000000
    assert data["extracted_fields"]["method"] == "public_tender"
