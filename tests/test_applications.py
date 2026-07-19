def test_apply_to_job(client, sample_job, sample_candidate):
    payload = {
        "job_id": sample_job["id"],
        "candidate_id": sample_candidate["id"],
        "notes": "Strong FastAPI background",
    }
    response = client.post("/api/v1/applications", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["status"] == "applied"
    assert data["job_id"] == sample_job["id"]


def test_duplicate_application_rejected(client, sample_job, sample_candidate):
    payload = {"job_id": sample_job["id"], "candidate_id": sample_candidate["id"]}
    client.post("/api/v1/applications", json=payload)

    response = client.post("/api/v1/applications", json=payload)
    assert response.status_code == 400


def test_apply_to_nonexistent_job_404(client, sample_candidate):
    payload = {
        "job_id": "00000000-0000-0000-0000-000000000000",
        "candidate_id": sample_candidate["id"],
    }
    response = client.post("/api/v1/applications", json=payload)
    assert response.status_code == 404


def test_get_application_with_candidate_details(client, sample_job, sample_candidate):
    payload = {"job_id": sample_job["id"], "candidate_id": sample_candidate["id"]}
    create_response = client.post("/api/v1/applications", json=payload)
    application_id = create_response.json()["id"]

    response = client.get(f"/api/v1/applications/{application_id}")
    assert response.status_code == 200
    assert response.json()["candidate"]["email"] == sample_candidate["email"]


def test_update_application_status_flow(client, sample_job, sample_candidate):
    payload = {"job_id": sample_job["id"], "candidate_id": sample_candidate["id"]}
    create_response = client.post("/api/v1/applications", json=payload)
    application_id = create_response.json()["id"]

    response = client.patch(
        f"/api/v1/applications/{application_id}/status",
        json={"status": "shortlisted", "notes": "Good portfolio"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "shortlisted"
    assert data["notes"] == "Good portfolio"


def test_list_applications_for_job(client, sample_job, sample_candidate):
    payload = {"job_id": sample_job["id"], "candidate_id": sample_candidate["id"]}
    client.post("/api/v1/applications", json=payload)

    response = client.get(f"/api/v1/applications/by-job/{sample_job['id']}")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_job_stats_reflect_applications(client, sample_job, sample_candidate):
    payload = {"job_id": sample_job["id"], "candidate_id": sample_candidate["id"]}
    client.post("/api/v1/applications", json=payload)

    response = client.get(f"/api/v1/jobs/{sample_job['id']}")
    assert response.json()["total_applications"] == 1