"""Inspect a single local release candidate or publish its reviewed Git object."""
import argparse
import re
import subprocess
from urllib.parse import urlsplit


def git(*args):
    return subprocess.check_output(["git", *args]).decode("utf-8").rstrip("\n")


def remote_tip(url, ref):
    result = git("ls-remote", "--exit-code", url, ref).split()
    if len(result) != 2 or result[1] != ref:
        raise ValueError("Could not identify the requested remote ref")
    return result[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["inspect", "publish"])
    parser.add_argument("--repo-url", required=True)
    parser.add_argument("--branch", required=True)
    parser.add_argument("--skills", nargs="+", required=True)
    parser.add_argument("--removed-skills", nargs="*", default=[])
    parser.add_argument("--reviewed-commit")
    parser.add_argument("--reviewed-tree")
    args = parser.parse_args()
    url = urlsplit(args.repo_url)
    if url.scheme != "https" or not url.hostname or url.username or url.password or url.query or url.fragment:
        raise ValueError("Use a verified HTTPS repository URL without embedded credentials")
    if not all(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) for name in args.skills + args.removed_skills):
        raise ValueError("Invalid skill name")
    if set(args.skills) & set(args.removed_skills):
        raise ValueError("A skill cannot be both selected and removed")
    git("check-ref-format", "--branch", args.branch)
    ref = "refs/heads/" + args.branch
    commit = git("rev-parse", "HEAD")
    tree = git("rev-parse", "HEAD^{tree}")
    parents = git("show", "-s", "--format=%P", commit).split()
    if len(parents) != 1:
        raise ValueError("Expected a single-parent candidate")
    parent = parents[0]
    target = remote_tip(args.repo_url, ref)
    if target not in (parent, commit):
        raise ValueError("Remote base differs; reconcile and review a fresh candidate")
    paths = git("diff", "--no-renames", "--name-only", "-z", parent, commit).rstrip("\0").split("\0")
    prefixes = tuple("skills/" + name + "/" for name in args.skills + args.removed_skills)
    if not paths or any(path != "README.md" and not path.startswith(prefixes) for path in paths):
        raise ValueError("Candidate includes changes outside the selected packages and root README")
    for name in args.skills:
        git("cat-file", "-e", commit + ":skills/" + name + "/SKILL.md")
    for name in args.removed_skills:
        prefix = "skills/" + name + "/"
        if not any(path.startswith(prefix) for path in paths):
            raise ValueError("Removed skill has no changed paths: " + name)
        if git("ls-tree", "-r", "--name-only", commit, "--", prefix):
            raise ValueError("Removed skill still has tracked files: " + name)
    print(f"Candidate {commit}\nTree {tree}\nBase {parent}")
    for path in paths:
        print(path)
    if args.action == "inspect":
        return
    if (commit, tree) != (args.reviewed_commit, args.reviewed_tree):
        raise ValueError("Candidate differs from the supplied independent review")
    if target != commit:
        git("-c", "push.followTags=false", "push", "--no-follow-tags", "--recurse-submodules=no", args.repo_url, commit + ":" + ref)
    if remote_tip(args.repo_url, ref) != commit:
        raise ValueError("Remote verification failed")
    print("Verified " + ref + " at " + commit)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error)) from None
