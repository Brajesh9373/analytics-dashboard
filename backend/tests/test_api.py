"""Integration tests for the analytics‑dashboard backend API.
These tests run against the in‑process FastAPI app (no Docker needed).
"""
import os
import json
import pathlib
import shutil
from fastapi.testclient import TestClient

# Import the FastAPI app from the repository
import sys, pathlib
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
from app.main import app

client = TestClient(app)

# Helper to create a tiny CSV for testing
TEST_CSV_PATH = pathlib.Path("../data/uploads/test_small.csv").resolve()

def setup_module(module):
    """Create a minimal CSV file before any tests run."""
    TEST_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write a couple of rows with just the columns referenced by our test query
    TEST_CSV_PATH.write_text(
        "loan_id,partner_code,disbursement_date,amount_proposed_now,run_date\n"
        "L001,ND,2022-01-15,1000,2022-01-31\n"
        "L002,DF,2022-02-20,2000,2022-02-28\n"
    )

def teardown_module(module):
    """Clean up the temporary CSV after tests."""
    try:
        TEST_CSV_PATH.unlink()
    except FileNotFoundError:
        pass

def test_template_crud_and_query_run():
    # 1️⃣ Create a simple template that selects all loans
    template_payload = {
        "template_id": "test_simple",
        "name": "Test Simple Template",
        "description": "Select all loans from tiny CSV",
        "input_source": {"type": "csv", "path": str(TEST_CSV_PATH)},
        "sql": "SELECT loan_id, partner_code, amount_proposed_now FROM loans WHERE 1=1",
        "output": {"formats": ["csv", "excel"], "excel_template_path": None},
    }
    resp = client.post("/templates/", json=template_payload)
    assert resp.status_code == 200, resp.text
    data = resp.json()
    assert data["template_id"] == "test_simple"

    # 2️⃣ List templates – should contain our newly created one
    resp = client.get("/templates/")
    assert resp.status_code == 200
    ids = [t["template_id"] for t in resp.json()]
    assert "test_simple" in ids

    # 3️⃣ Run the query (dates are ignored by our simple SQL but required by schema)
    run_payload = {
        "template_id": "test_simple",
        "start_date": "2022-01-01",
        "end_date": "2022-12-31",
    }
    resp = client.post("/analytics/run", json=run_payload)
    assert resp.status_code == 200, resp.text
    result = resp.json()
    assert "result_id" in result
    assert result["total_rows"] == 2
    # preview should contain both rows
    loan_ids = {row["loan_id"] for row in result["rows_preview"]}
    assert loan_ids == {"L001", "L002"}

    # 4️⃣ Download the CSV and Excel artifacts and ensure they exist
    result_id = result["result_id"]
    csv_resp = client.get(f"/analytics/download/{result_id}/csv")
    assert csv_resp.status_code == 200
    assert csv_resp.content.startswith(b"loan_id,partner_code,amount_proposed_now")

    xls_resp = client.get(f"/analytics/download/{result_id}/excel")
    assert xls_resp.status_code == 200
    # Excel files start with the PKZIP magic bytes "PK"
    assert xls_resp.content[:2] == b"PK"
