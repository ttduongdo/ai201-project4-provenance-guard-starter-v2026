import argparse
import datetime as dt
import json
import sys

import config

N = 10


def one_trial(requests, url, trial):
    rows = []
    for i in range(1, N + 1):
        text = ("The kettle boiled over again this morning and I forgot about the toast. "
                f"Appeal check trial {trial}, submission {i}.")
        row = {"n": i}
        try:
            s = requests.post(f"{url}/submit", json={"text": text,
                              "creator_id": f"appeal_check_{trial}_{i}"}, timeout=90)
            row["submit_status"] = s.status_code
            cid = s.json().get("content_id")
            row["content_id"] = cid
            a = requests.post(f"{url}/appeal", json={
                "content_id": cid,
                "reasoning": "Test appeal: checking that status changes and the log records it."},
                timeout=30)
            row["appeal_status"] = a.status_code
            row["status_after"] = requests.get(f"{url}/content/{cid}", timeout=30).json().get("status")
            entries = requests.get(f"{url}/log", params={"limit": 200}, timeout=30).json()["entries"]
            row["logged"] = any(e.get("content_id") == cid and e.get("event") == "appeal"
                                for e in entries)
            row["ok"] = (row["appeal_status"] == 200 and row["status_after"] == "under_review"
                         and row["logged"])
        except Exception as exc:  # noqa: BLE001
            row["error"] = f"{type(exc).__name__}: {exc}"
            row["ok"] = False
        rows.append(row)

    fake = requests.post(f"{url}/appeal", json={"content_id": "does-not-exist",
                         "reasoning": "test"}, timeout=30)
    return rows, fake.status_code


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--trials", type=int, default=3)
    parser.add_argument("--label", default="")
    parser.add_argument("--url", default=f"http://{config.HOST}:{config.PORT}")
    args = parser.parse_args()

    try:
        import requests
    except ImportError:
        print("The `requests` package isn't installed.", file=sys.stderr)
        sys.exit(1)

    try:
        requests.get(f"{args.url}/health", timeout=5)
    except Exception:  # noqa: BLE001
        print(f"Nothing answering at {args.url}. Start it:  python app.py", file=sys.stderr)
        sys.exit(1)

    trials = []
    for t in range(1, args.trials + 1):
        rows, fake_status = one_trial(requests, args.url, t)
        ok = sum(r["ok"] for r in rows)
        print(f"  trial {t}: {ok}/{N} appeals changed status and logged, nonexistent id -> {fake_status}")
        trials.append({"rows": rows, "ok": ok, "fake_status": fake_status})

    write_report(trials, args)


def write_report(trials, args):
    config.RESULTS_DIR.mkdir(exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y-%m-%d_%H%M")
    label = f"_{args.label}" if args.label else ""
    path = config.RESULTS_DIR / f"appeal_{stamp}{label}.md"

    n = len(trials)
    headers = " | ".join(f"Run {i}" for i in range(1, n + 1))
    cells = " | ".join(f"{t['ok']}/{N}, 404: {t['fake_status']}" for t in trials)

    lines = [
        f"# Appeal check{f' — {args.label}' if args.label else ''}",
        "",
        "- Produced by: `appeal_check.py::main`",
        "- Service: `app.py::appeal`, `app.py::get_content`, `audit.py::log_appeal`",
        f"- {n} trials · {dt.datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "",
        f"| Criterion | Target | {headers} | Verdict |",
        f"|---|---|{'|'.join(['---'] * n)}|---|",
        f"| 4. Appeals change status and are logged |  | {cells} |  |",
        "",
        "---", "",
        "## What actually came back", "",
    ]
    for i, t in enumerate(trials, 1):
        lines += [f"**Trial {i}** (nonexistent id returned {t['fake_status']})", "",
                  "```json", json.dumps(t["rows"], indent=2), "```", ""]

    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nWrote {path.relative_to(config.ROOT)}")
    print("Commit it. It's the evidence the test actually happened.")


if __name__ == "__main__":
    main()