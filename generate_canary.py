import argparse
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def git(*args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--subject")
    args = parser.parse_args()

    branch = git("branch", "--show-current")
    subject = args.subject or git("log", "-1", "--format=%s")
    data = {
        "branch": branch,
        "latestCommitSubject": subject,
        "status": "pipeline test passed",
    }
    (ROOT / "canary.json").write_text(json.dumps(data, indent=2) + "\n")

    (ROOT / "index.html").write_text(
        """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Repository health canary</title>
  <style>
    body { font-family: sans-serif; max-width: 48rem; margin: 3rem auto; }
    dt { font-weight: bold; margin-top: 1rem; }
  </style>
</head>
<body>
  <h1>Repository health canary</h1>
  <dl>
    <dt>Branch</dt><dd id="branch"></dd>
    <dt>Latest commit subject</dt><dd id="subject"></dd>
    <dt>Status</dt><dd id="status"></dd>
  </dl>
  <script>
    fetch("canary.json")
      .then(response => response.json())
      .then(data => {
        document.querySelector("#branch").textContent = data.branch;
        document.querySelector("#subject").textContent = data.latestCommitSubject;
        document.querySelector("#status").textContent = data.status;
      });
  </script>
</body>
</html>
"""
    )


if __name__ == "__main__":
    main()
