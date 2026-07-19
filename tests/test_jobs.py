def test_create_job(client):
    payload = {
        "title": "Frontend Developer",
        "department": "Engineering",
        "location": "Bangalore",
        "description": "React developer needed for a fast-growing product team.",
    }
    response = client.post("/api/v1/jobs", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["status"] == "open"


def test_create_job_invalid_data_fails(client):
    response = client.post("/api/v1/jobs", json={"title": "A", "department": "", "location": "", "description": ""})
    assert response.status_code == 422


def test_list_jobs(client, sample_job):
    response = client.get("/api/v1/jobs")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_job_with_stats(client, sample_job):
    response = client.get(f"/api/v1/jobs/{sample_job['id']}")
    assert response.status_code == 200
    data = response.json()
    assert data["total_applications"] == 0


def test_get_nonexistent_job_404(client):
    response = client.get("/api/v1/jobs/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404


def test_update_job_status(client, sample_job):
    response = client.patch(f"/api/v1/jobs/{sample_job['id']}", json={"status": "closed"})
    assert response.status_code == 200
    assert response.json()["status"] == "closed"


def test_delete_job(client, sample_job):
    response = client.delete(f"/api/v1/jobs/{sample_job['id']}")
    assert response.status_code == 204

    check = client.get(f"/api/v1/jobs/{sample_job['id']}")
    assert check.status_code == 404


def test_filter_jobs_by_status(client, sample_job):
    client.patch(f"/api/v1/jobs/{sample_job['id']}", json={"status": "closed"})

    open_jobs = client.get("/api/v1/jobs?status_filter=open")
    closed_jobs = client.get("/api/v1/jobs?status_filter=closed")

    assert len(open_jobs.json()) == 0
    assert len(closed_jobs.json()) == 1