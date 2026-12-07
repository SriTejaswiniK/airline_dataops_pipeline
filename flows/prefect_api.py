"""
prefect_api.py -- Sub-objective 2: access application details via Prefect Cloud's built-in REST API.

Looks the flow and deployment up BY NAME, so you don't have to copy any IDs.
Prints 6 application details:
   1. Flow          GET  /flows/name/{flow_name}
   2. Deployment    GET  /deployments/name/{flow_name}/{deployment_name}   (schedule, tags, paused)
   3. Recent runs   POST /flow_runs/filter                                 (state, start time, duration)
   4. Run count     POST /flow_runs/count
   5. Task runs     POST /task_runs/filter                                 (tasks of the latest run)
   6. Logs          POST /logs/filter                                      (latest log lines)

Each call prints the URL and HTTP status code (needed for the report screenshots).

Run:  python prefect_api.py
"""
import json

import requests
from config import settings

T = 20  # request timeout, seconds


def call(method, path, **kw):
    url = f"{settings.workspace_url}{path}"
    r = requests.request(method, url, headers=settings.headers, timeout=T, **kw)
    print(f"\n{method} {path}\n  -> HTTP {r.status_code} {r.reason}")
    r.raise_for_status()
    return r.json()


def run():
    settings.validate()

    flow = call("GET", f"/flows/name/{settings.FLOW_NAME}")
    print(f"  [1] FLOW        name={flow['name']}  id={flow['id']}  created={flow['created']}")

    dep = call("GET", f"/deployments/name/{settings.FLOW_NAME}/{settings.DEPLOYMENT_NAME}")
    sched = dep.get("schedules") or dep.get("schedule")
    print(f"  [2] DEPLOYMENT  name={dep['name']}  paused={dep.get('paused')}  tags={dep.get('tags')}")
    print(f"                  schedule={json.dumps(sched, default=str)[:200]}")

    runs = call("POST", "/flow_runs/filter", json={
        "flows": {"id": {"any_": [flow["id"]]}}, "sort": "START_TIME_DESC", "limit": 5})
    print("  [3] RECENT FLOW RUNS")
    for r in runs:
        print(f"        {r['name']:<22} state={r['state_name']:<10} start={r.get('start_time')} "
              f"duration={round(r.get('total_run_time') or 0, 1)}s")

    count = call("POST", "/flow_runs/count", json={"flows": {"id": {"any_": [flow["id"]]}}})
    print(f"  [4] TOTAL FLOW RUNS so far = {count}")

    if runs:
        tasks = call("POST", "/task_runs/filter", json={
            "flow_runs": {"id": {"any_": [runs[0]["id"]]}}, "limit": 20})
        print(f"  [5] TASK RUNS of latest run ({len(tasks)})")
        for t in sorted(tasks, key=lambda x: x.get("start_time") or ""):
            print(f"        {t['name']:<28} state={t['state_name']}")

        logs = call("POST", "/logs/filter", json={
            "logs": {"flow_run_id": {"any_": [runs[0]["id"]]}}, "sort": "TIMESTAMP_DESC", "limit": 5})
        print(f"  [6] LATEST LOG LINES ({len(logs)})")
        for l in logs:
            print(f"        {l['timestamp']}  {l['message'][:90]}")
    return {"flow": flow, "deployment": dep, "runs": runs}


if __name__ == "__main__":
    run()
