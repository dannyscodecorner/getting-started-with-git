# Getting started with Git

Welcome to **Getting started with Git**, a Danny’s Code Corner crash course on how Git works and how you work with it. About an hour: follow the presentation, then practise on your own fork of this repository.

## Follow the course

**[Open the hosted slides](https://dannyscodecorner.github.io/getting-started-with-git/)**

The presentation runs in your browser. Use the arrow keys to move between slides, **O** to browse the sections and **F** for full screen. Diagrams with **Next step** buttons build up one step at a time.

## Get hands-on

**[Start the practice missions](PRACTICE.md)**

Fork this repository, clone your fork, and work through six short missions: see why `git status` can be out of date, start a branch, get a push rejected and recover, protect `develop`, and finish with pull requests. Everything happens on your own fork.

You need Git (on Windows: Git Bash, which comes with Git for Windows) and a free GitHub account.

## What you’ll learn

- What Git is, and how it differs from GitHub and GitLab.
- Why Git is not a shared folder: your laptop and the server each hold a full copy.
- What `origin` and `origin/<branch>` are, and why your branch can be “behind” without you knowing.
- `git fetch`, `git pull` and `git push`, and how to read `git status`.
- Working with `main`, `develop`, feature branches, branch protection and merge requests.
- Everyday habits: where am I, the wrong-branch fix, and a rejected push.

## Licence

Free for personal study and practice, including professional development. GitHub forks are allowed; other redistribution requires Danny Meijer’s written permission. Commercial training requires a separate paid licence. See [LICENSE](LICENSE) for the full terms.

---

## Building the slides

The slides are written in Incan (`slides/src/`) and rendered to a static site in `dist/`. With Incan 0.5.1 installed:

```text
python3 tools/course.py build
python3 tools/course.py serve
```

Then open <http://127.0.0.1:8767/>. Each slide is its own module under `slides/src/chapters/<chapter>/`; the chapter’s `mod.incn` lists them in teaching order. Styles are in `slides/web/git.css` on top of the shared DCC base. The course design and presenter notes are in [RUNBOOK.md](RUNBOOK.md).
