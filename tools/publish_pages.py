#!/usr/bin/env python3
"""Publish a fresh course build to this repository's gh-pages branch.

    python3 tools/publish_pages.py --dry-run   # build and prepare the commit, push nothing
    python3 tools/publish_pages.py             # build, prepare and push gh-pages

The working tree is never touched: the site is copied into a disposable checkout under .build/.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

# Support both the documented script command and imports through the tools package.
if __package__:
    from . import course
else:
    import course

REPOSITORY = "dannyscodecorner/getting-started-with-git"
SITE_URL = "https://dannyscodecorner.github.io/getting-started-with-git/"
BRANCH = "gh-pages"
SOURCES = ("slides", "tools", "LICENSE")


def git(*args: str, cwd: Path = course.ROOT) -> str:
    """Run Git in the chosen checkout and return its stripped standard output."""
    return subprocess.check_output(["git", *args], cwd=cwd, text=True).strip()


def publication_source() -> tuple[str, str, dict[str, str]]:
    """Require committed build inputs, the intended origin and an existing author identity."""
    dirty = git("status", "--porcelain", "--untracked-files=all", "--", *SOURCES)
    if dirty:
        raise ValueError("Commit the slide and tool changes before publishing.\n" + dirty)
    source_commit = git("rev-parse", "HEAD")
    remote = git("remote", "get-url", "origin")
    allowed = {
        f"https://github.com/{REPOSITORY}.git",
        f"https://github.com/{REPOSITORY}",
        f"git@github.com:{REPOSITORY}.git",
        f"ssh://git@ssh.github.com:443/{REPOSITORY}.git",
    }
    if remote not in allowed:
        raise ValueError(f"Expected origin to point to {REPOSITORY}; got {remote}.")
    identity = {key: git("config", "--get", f"user.{key}") for key in ("name", "email")}
    return source_commit, remote, identity


def prepare_checkout(checkout: Path, remote: str, identity: dict[str, str]) -> None:
    """Seed a disposable publication checkout while retaining any existing branch history."""
    # The repository uses SHA-256; the publication checkout must use the same object format to push.
    object_format = git("rev-parse", "--show-object-format")
    git("init", "--quiet", "--initial-branch", BRANCH, f"--object-format={object_format}", cwd=checkout)
    git("remote", "add", "origin", remote, cwd=checkout)
    for key, value in identity.items():
        git("config", f"user.{key}", value, cwd=checkout)
    if not git("ls-remote", "--heads", "origin", f"refs/heads/{BRANCH}", cwd=checkout):
        return
    git("fetch", "--quiet", "origin", f"refs/heads/{BRANCH}", cwd=checkout)
    # Only this newly created checkout is reset, never the author's working tree.
    git("reset", "--quiet", "--mixed", "FETCH_HEAD", cwd=checkout)


def stage_site(checkout: Path) -> bool:
    """Replace the checkout's files with the fresh build and report whether anything changed."""
    for entry in checkout.iterdir():
        if entry.name == ".git":
            continue
        shutil.rmtree(entry) if entry.is_dir() else entry.unlink()
    shutil.copytree(course.DIST, checkout, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".DS_Store"))
    # GitHub Pages must serve the files as they are, without Jekyll.
    (checkout / ".nojekyll").touch()
    git("add", "--all", "--force", ".", cwd=checkout)
    return bool(git("diff", "--cached", "--name-only", cwd=checkout))


def publish(dry_run: bool = False) -> None:
    """Build, prepare a publication commit and push it normally unless this is a dry run."""
    source_commit, remote, identity = publication_source()
    course.build()
    with tempfile.TemporaryDirectory(prefix="pages-", dir=course.BUILD) as temporary:
        checkout = Path(temporary)
        prepare_checkout(checkout, remote, identity)
        if not stage_site(checkout):
            print(f"The gh-pages branch already contains this build: {SITE_URL}")
            return
        git("commit", "--quiet", "-m", f"Publish course from {source_commit}", cwd=checkout)
        files = len(git("ls-files", cwd=checkout).splitlines())
        print(f"Prepared {files} website files from source {source_commit[:12]}.")
        if dry_run:
            print("Dry run complete. No remote changes were made.")
            return
        # A concurrent publication must fail as non-fast-forward, never be overwritten.
        git("push", "origin", f"HEAD:refs/heads/{BRANCH}", cwd=checkout)
    print(f"Published gh-pages. GitHub Pages will deploy it to {SITE_URL}")


def main() -> None:
    """Parse publication options."""
    parser = argparse.ArgumentParser(description="Publish the course to GitHub Pages.")
    parser.add_argument("--dry-run", action="store_true", help="Prepare publication without pushing it.")
    publish(parser.parse_args().dry_run)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error))
