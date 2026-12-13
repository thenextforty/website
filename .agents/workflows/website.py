#!/usr/bin/env python3
"""Commands shared by the website contributor skills."""

import argparse
from functools import partial
from http.client import HTTPConnection
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import subprocess
import sys
from threading import Thread
import time
import unicodedata
from urllib.parse import quote, urlsplit


ROOT = Path(__file__).resolve().parents[2]
REPOSITORY = "thenextforty/website"
OWNER = REPOSITORY.split("/")[0]
API = f"repos/{REPOSITORY}"
LIVE_SITE = "https://thenextforty.co/"
ACTIONS_URL = f"https://github.com/{REPOSITORY}/actions"
PAGES_WAIT_SECONDS = 90


class WorkflowError(Exception):
    """An actionable reason to stop a workflow."""


def run(*args, timeout=None):
    try:
        result = subprocess.run(args, cwd=ROOT, text=True, capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired as error:
        raise WorkflowError(f"{args[0]} {args[1]} timed out.") from error
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip()
        raise WorkflowError(f"{args[0]} {args[1]} exited with status {result.returncode}. {detail}")
    return result.stdout.strip()


def git(*args):
    return run("git", *args)


def require_idle():
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge",
                   "rebase-apply", "sequencer", "BISECT_START"):
        path = ROOT / git("rev-parse", "--git-path", marker)
        if path.exists():
            raise WorkflowError("A Git operation is in progress. Finish it before continuing.")


def require_clean():
    require_idle()
    if git("status", "--porcelain=v1", "--untracked-files=all", "--ignore-submodules=none"):
        raise WorkflowError("This checkout has uncommitted changes. Review and save them first.")


def fetch_main():
    git("fetch", "--no-tags", "origin", "+refs/heads/main:refs/remotes/origin/main")
    return git("rev-parse", "--verify", "refs/remotes/origin/main^{commit}")


def feature(name):
    if not name.strip():
        raise WorkflowError("What would you like to call the feature?")
    ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    branch = re.sub(r"[^a-z0-9]+", "-", ascii_name.lower()).strip("-")
    if not branch or branch in {"main", "head"}:
        raise WorkflowError("Choose a feature name that contains letters or numbers and differs from main.")
    git("check-ref-format", "--branch", branch)
    require_clean()
    ref = f"refs/heads/{branch}"
    if git("for-each-ref", "--format=%(refname)", ref):
        raise WorkflowError(f"The local branch name {branch} is already in use.")
    base = fetch_main()
    if git("ls-remote", "--heads", "origin", ref):
        raise WorkflowError(f"The GitHub branch name {branch} is already in use.")
    require_clean()
    git("switch", "--no-track", "--no-overwrite-ignore", "-c", branch, base)
    print(f"Started {branch} from origin/main at {base[:12]}.")


def preview(route):
    if not route.startswith("/") or route.startswith("//"):
        raise WorkflowError("Choose a local site route starting with a single /.")
    parts = urlsplit(route)
    request_path = quote(parts.path, safe="/%")
    if parts.query:
        request_path += "?" + quote(parts.query, safe="=&%+")
    handler = partial(SimpleHTTPRequestHandler, directory=str(ROOT))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            port = server.server_port
            connection = HTTPConnection("127.0.0.1", port, timeout=5)
            try:
                connection.request("HEAD", request_path)
                status = connection.getresponse().status
            finally:
                connection.close()
            if status not in {200, 301}:
                raise WorkflowError(f"Preview route returned HTTP {status}. Check the route and retry.")
            url = f"http://127.0.0.1:{port}{request_path}"
            if parts.fragment:
                url += "#" + quote(parts.fragment, safe="%")
            print(url, flush=True)
            if parts.path.rstrip("/") == "/aplicar":
                print("The intake form connects to a live service. Leave it unsubmitted.", flush=True)
            thread.join()
        except KeyboardInterrupt:
            pass
        finally:
            server.shutdown()
            thread.join()


def require_origin():
    expected = re.compile(
        rf"(?:https://github\.com/|git@github\.com:|ssh://git@github\.com(?::22)?/)"
        rf"{REPOSITORY}(?:\.git)?/?",
        re.IGNORECASE,
    )
    urls = git("remote", "get-url", "--all", "origin").splitlines()
    urls += git("remote", "get-url", "--push", "--all", "origin").splitlines()
    if not urls or any(not expected.fullmatch(url) for url in urls):
        raise WorkflowError(f"Both fetch and push for origin must point to github.com/{REPOSITORY}.")


def feature_branch():
    require_idle()
    branch = git("branch", "--show-current")
    if not branch or branch == "main":
        raise WorkflowError("Switch to a feature branch first. The main branch is the live site.")
    require_origin()
    return branch


def github(endpoint, *args):
    return json.loads(run("gh", "api", "--hostname", "github.com", endpoint, *args))


def open_pull(branch):
    pulls = github(
        f"{API}/pulls", "--method", "GET", "-f", "base=main",
        "-f", f"head={OWNER}:{branch}", "-f", "state=open",
    )
    matches = [
        pr for pr in pulls
        if pr["head"]["repo"] and pr["head"]["repo"]["full_name"].lower() == REPOSITORY
        and pr["head"]["ref"] == branch and pr["base"]["ref"] == "main"
        and pr["base"]["repo"]["full_name"].lower() == REPOSITORY
    ]
    if len(matches) > 1:
        raise WorkflowError("Multiple matching pull requests are open. Check GitHub before continuing.")
    return matches[0] if matches else None


def inspect_publish():
    branch = feature_branch()
    base = fetch_main()
    print(f"Feature branch {branch} at {git('rev-parse', 'HEAD')}")
    print("Committed feature changes:")
    print(git("diff", "--name-status", f"{base}...HEAD") or "(none)")
    print("Uncommitted or untracked changes:")
    print(git("status", "--short", "--untracked-files=all") or "(none)")


def publish(sha, title, body):
    branch = feature_branch()
    base = fetch_main()
    head = git("rev-parse", "HEAD")
    if sha != head:
        raise WorkflowError("The current commit differs from the revision you reviewed.")
    if not git("log", "--format=%H", "-1", f"{base}..{sha}"):
        raise WorkflowError("There are no feature commits to publish.")
    if git("branch", "--show-current") != branch or git("rev-parse", "HEAD") != sha:
        raise WorkflowError("The checkout changed during publishing. Review it again.")
    existing = open_pull(branch)
    git("push", "--no-follow-tags", "--recurse-submodules=no", "origin", f"{sha}:refs/heads/{branch}")
    print(f"Pushed {branch} at {sha[:12]}.", flush=True)
    git("branch", f"--set-upstream-to=origin/{branch}", "--", branch)
    if existing:
        print(f"Pull request for review: {existing['html_url']}")
        return
    try:
        pull = github(
            f"{API}/pulls", "--method", "POST", "-f", "base=main",
            "-f", f"head={branch}", "-f", f"title={title}", "-f", f"body={body}",
        )
    except WorkflowError:
        pull = open_pull(branch)
        if not pull:
            raise
    print(f"Pull request for review: {pull['html_url']}")


def deploy_candidate():
    branch = feature_branch()
    require_clean()
    pr = open_pull(branch)
    if not pr:
        raise WorkflowError("Open a same-repository pull request to main with publish first.")
    if pr["head"]["sha"] != git("rev-parse", "HEAD"):
        raise WorkflowError("The local commit and pull request revision differ. Review and publish the intended revision.")
    if pr["draft"]:
        raise WorkflowError("The pull request is still a draft.")
    return pr


def inspect_deploy():
    pr = deploy_candidate()
    print(f"Pull request #{pr['number']}: {pr['html_url']}")
    print(f"Review revision: {pr['head']['sha']}")
    print(f"Production target: {REPOSITORY} main ({LIVE_SITE})")


def pages(sha):
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise WorkflowError("Use the full production commit ID to check Pages.")
    deadline = time.monotonic() + PAGES_WAIT_SECONDS
    while True:
        try:
            runs = json.loads(run(
                "gh", "run", "list", "--repo", REPOSITORY, "--workflow", "pages-build-deployment",
                "--branch", "main", "--commit", sha, "--limit", "1",
                "--json", "headSha,status,conclusion,url",
                timeout=15,
            ))
        except WorkflowError as error:
            print(f"Pages status unavailable for {sha}. {ACTIONS_URL}\n{error}")
            return
        latest = next((job for job in runs if job["headSha"] == sha), None)
        if latest and latest["status"] == "completed":
            conclusion = latest["conclusion"]
            if conclusion == "success":
                print(f"Pages deployment succeeded for {sha}. Live site: {LIVE_SITE}")
            else:
                print(f"Pages finished with status {conclusion} for {sha}.")
            print(latest["url"])
            return
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        time.sleep(min(6, remaining))
    status = latest["status"] if latest else "waiting for a matching Pages run"
    url = latest["url"] if latest else ACTIONS_URL
    print(f"Pages is pending for {sha} ({status}). {url}")


def deploy(number, sha):
    pr = deploy_candidate()
    if number != pr["number"] or sha != pr["head"]["sha"]:
        raise WorkflowError("The pull request or revision changed. Review it again before deploying.")
    require_clean()
    if git("rev-parse", "HEAD") != sha or git("branch", "--show-current") != pr["head"]["ref"]:
        raise WorkflowError("The checkout changed. Review the deployment again.")
    result = github(
        f"{API}/pulls/{number}/merge", "--method", "PUT",
        "-f", f"sha={sha}", "-f", "merge_method=merge",
    )
    if not result.get("merged"):
        raise WorkflowError(result.get("message") or "GitHub did not confirm the merge.")
    production_sha = result["sha"]
    print(f"Merged pull request #{number} into main at {production_sha}. {pr['html_url']}", flush=True)
    pages(production_sha)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("feature")
    command.add_argument("name", nargs="?", default="")
    command.set_defaults(action=lambda args: feature(args.name))
    command = commands.add_parser("preview")
    command.add_argument("route", nargs="?", default="/")
    command.set_defaults(action=lambda args: preview(args.route))
    commands.add_parser("inspect-publish").set_defaults(action=lambda args: inspect_publish())
    command = commands.add_parser("publish")
    command.add_argument("sha")
    command.add_argument("title")
    command.add_argument("body")
    command.set_defaults(action=lambda args: publish(args.sha, args.title, args.body))
    commands.add_parser("inspect-deploy").set_defaults(action=lambda args: inspect_deploy())
    command = commands.add_parser("deploy")
    command.add_argument("--approved", action="store_true", required=True,
                         help="The contributor explicitly approved this pull request and revision.")
    command.add_argument("number", type=int)
    command.add_argument("sha")
    command.set_defaults(action=lambda args: deploy(args.number, args.sha))
    command = commands.add_parser("pages")
    command.add_argument("sha")
    command.set_defaults(action=lambda args: pages(args.sha))
    args = parser.parse_args()
    try:
        args.action(args)
    except (WorkflowError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
