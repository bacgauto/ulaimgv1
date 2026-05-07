#!/usr/bin/env python3
"""Seed repeatable image-isolation test projects and jobs into the local API."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from urllib import error, request


API_BASE = "http://127.0.0.1:8001/api"
DATASET_PATH = Path("test-assets/image-isolation-datasets.json")


def api_request(method: str, path: str, payload: dict[str, Any] | None = None) -> Any:
    body = None
    headers = {}
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = request.Request(API_BASE + path, data=body, headers=headers, method=method)
    with request.urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def find_project_by_name(name: str) -> dict[str, Any] | None:
    projects = api_request("GET", "/projects").get("projects", [])
    for project in projects:
        if project.get("name") == name:
            return api_request("GET", f"/projects/{project['id']}")
    return None


def ensure_project(payload: dict[str, Any]) -> dict[str, Any]:
    existing = find_project_by_name(payload["name"])
    if existing:
        update_payload = {
            "project_type": payload.get("project_type"),
            "location": payload.get("location"),
            "description": payload.get("description"),
            "design_goals": payload.get("design_goals", []),
            "tags": payload.get("tags", []),
        }
        return api_request("PATCH", f"/projects/{existing['id']}", update_payload)
    return api_request("POST", "/projects", payload)


def list_jobs(project_id: str) -> list[dict[str, Any]]:
    return api_request("GET", f"/image-jobs?project_id={project_id}")


def find_job_by_title(project_id: str, title: str) -> dict[str, Any] | None:
    for job in list_jobs(project_id):
        if job.get("title") == title:
            return job
    return None


def ensure_job(project_id: str, payload: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    existing = find_job_by_title(project_id, payload["title"])
    merged_payload = {"project_id": project_id, **payload}
    if existing:
        job = api_request("PATCH", f"/image-jobs/{existing['id']}", merged_payload)
        return "updated", job
    job = api_request("POST", "/image-jobs", merged_payload)
    return "created", job


def main() -> None:
    raw = json.loads(DATASET_PATH.read_text(encoding="utf-8"))
    summary: list[dict[str, Any]] = []

    for dataset in raw.get("datasets", []):
        project = ensure_project(dataset["project"])
        project_id = project["id"]

        base_action, base_job = ensure_job(project_id, dataset["base_job"])
        jobs = [{"action": base_action, "id": base_job["id"], "title": base_job["title"], "type": "base"}]

        for variation in dataset.get("variations", []):
            variation_payload = {
                **dataset["base_job"],
                "title": variation["title"],
                "update_mode": True,
                "change_field": variation["change_field"],
                "change_value": variation["change_value"],
            }
            action, job = ensure_job(project_id, variation_payload)
            jobs.append(
                {
                    "action": action,
                    "id": job["id"],
                    "title": job["title"],
                    "type": "variation",
                    "change_field": job.get("change_field"),
                    "change_value": job.get("change_value"),
                }
            )

        summary.append({"project_id": project_id, "project_name": project["name"], "jobs": jobs})

    print(json.dumps({"status": "ok", "datasets_seeded": summary}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except error.URLError as exc:
        raise SystemExit(f"API request failed: {exc}") from exc
