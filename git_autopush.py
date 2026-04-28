import argparse
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import quote


def run_git_command(args: list[str], check: bool = True) -> str:
    process = subprocess.run(
        ["git", *args],
        capture_output=True,
        text=True,
        check=False,
    )
    if check and process.returncode != 0:
        raise RuntimeError(process.stderr.strip() or process.stdout.strip())
    return (process.stdout or "").strip()


def run_git_process(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        capture_output=True,
        text=True,
        check=False,
    )


def read_env_token(env_path: Path) -> str:
    if not env_path.exists():
        raise FileNotFoundError("Файл .env не найден.")

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        if key.strip() == "GITHUB_TOKEN":
            token = value.strip().strip("'").strip('"')
            if token:
                return token
    raise ValueError("В файле .env отсутствует GITHUB_TOKEN.")


def parse_github_remote(url: str) -> tuple[str, str]:
    ssh_match = re.match(r"^git@github\.com:(?P<owner>[^/]+)/(?P<repo>[^/.]+)(?:\.git)?$", url)
    https_match = re.match(
        r"^https://github\.com/(?P<owner>[^/]+)/(?P<repo>[^/.]+)(?:\.git)?$",
        url,
    )

    match = ssh_match or https_match
    if not match:
        raise ValueError("origin не указывает на GitHub (требуется github.com).")
    return match.group("owner"), match.group("repo")


def get_current_branch() -> str:
    # Works for regular and unborn branches.
    symbolic = run_git_process(["symbolic-ref", "--short", "HEAD"])
    if symbolic.returncode == 0 and symbolic.stdout.strip():
        return symbolic.stdout.strip()

    rev_parse = run_git_process(["rev-parse", "--abbrev-ref", "HEAD"])
    if rev_parse.returncode == 0 and rev_parse.stdout.strip():
        return rev_parse.stdout.strip()

    return "main"


def get_head_commit_hash() -> str | None:
    head = run_git_process(["rev-parse", "--verify", "HEAD"])
    if head.returncode == 0 and head.stdout.strip():
        return head.stdout.strip()
    return None


def make_branch_name(base_branch: str) -> str:
    safe_base = re.sub(r"[^a-zA-Z0-9._/-]", "-", base_branch).strip("-")
    safe_base = safe_base or "main"
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    return f"auto/{safe_base}-{stamp}"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Автокоммит и пуш с токеном GitHub из .env."
    )
    parser.add_argument(
        "-m",
        "--message",
        default="auto: update project files",
        help="Сообщение коммита",
    )
    args = parser.parse_args()

    env_path = Path(".env")
    token = read_env_token(env_path)

    origin_url = run_git_command(["remote", "get-url", "origin"])
    owner, repo = parse_github_remote(origin_url)

    status = run_git_command(["status", "--porcelain"], check=False)
    if not status:
        print("Изменений нет. Новый коммит и ветка не созданы.")
        return 0

    base_branch = get_current_branch()
    new_branch = make_branch_name(base_branch)
    run_git_command(["checkout", "-b", new_branch])

    run_git_command(["add", "-A"])
    run_git_command(["commit", "-m", args.message])

    push_url = f"https://x-access-token:{quote(token, safe='')}@github.com/{owner}/{repo}.git"
    run_git_command(["push", "-u", push_url, f"HEAD:{new_branch}"])

    commit_hash = get_head_commit_hash()
    if not commit_hash:
        raise RuntimeError(
            "В репозитории нет коммита (HEAD отсутствует). "
            "Добавьте изменения и запустите скрипт снова."
        )
    commit_url = f"https://github.com/{owner}/{repo}/commit/{commit_hash}"
    clone_url = f"https://github.com/{owner}/{repo}.git"
    print(commit_url)
    print(clone_url)
    print(f"branch={new_branch}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # pragma: no cover
        print(f"Ошибка: {exc}", file=sys.stderr)
        raise SystemExit(1)
