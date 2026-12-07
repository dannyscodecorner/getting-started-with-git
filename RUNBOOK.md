# Getting started with Git — runbook

A one-hour crash course in the Danny’s Code Corner style (same look and build as *Mastering PySpark*: Incan slide source, light teaching slides, charcoal covers and code panels).

This runbook settles the story before the slides are built. Each slide below lists its key message, what is on it, the visual and the presenter notes.

## Conventions on the slides

- **Merge/pull request** everywhere, so GitLab and GitHub/Bitbucket audiences both recognise it.
- **Hover explanations:** every command (and conflict marker) in a terminal explains itself in plain language on hover or keyboard focus. New command blocks in later chapters follow the same pattern.
- Long callouts get one sentence per line.
- **Meme punchlines** (images supplied by Danny, in `slides/web/assets/`): slide 5 shows its meme on the slide; slides 15 (*make fetch happen often*), 20 (*you shall not push*), 26 (*choose wisely*) and 32 (*may the fetch be with you*) show theirs as a pop-up on the last “Next step”. They are hidden in the static, print and reduced-motion views. Sources are in each slide’s notes; decide per meme whether it stays in the public version.

## At a glance

| | |
|---|---|
| **Audience** | People who already use Git a bit (clone, commit, maybe from VS Code) but get stuck: working on the wrong branch, a local branch that is behind, a rejected push. No command-line experience needed. |
| **Goal** | A baseline understanding of *how Git works* and *how you work with Git*, so commands follow from a mental model instead of being memorised. |
| **Outcome** | The learner can always answer three questions: *Which branch am I on? Is it up to date? Where will my work go?* |
| **Length** | About 60 minutes: ~39 minutes of slides, ~20 minutes hands-on on the learner’s own fork, ~2 minutes questions (roughly 61 minutes in total). |
| **Format** | 32 slides in 7 short chapters, plus hands-on missions on a fork of the course repository. Presenter notes on every slide. |
| **Language** | English, generic examples (open source): `main`, `develop`, `feature/add-report`, `origin`. Works for GitHub and GitLab alike. |
| **Prerequisites** | Git installed (Windows: use Git Bash, which comes with Git for Windows). A free GitHub account, signed in on the laptop so `git push` works. |
| **Licence** | Same licence as *Mastering PySpark*. |

### Timing

| Chapter | Slides | Minutes |
|---|---|---|
| 00 Getting started | 1–3 | 4 |
| 01 Why Git, and what it is | 4–9 | 9 |
| 02 Local and remote | 10–14 | 9 |
| 03 Fetch, pull and push | 15–18 | 6 |
| 04 Working with branches | 19–26 | 12 |
| 05 Everyday habits | 27–29 | 4 |
| 06 Wrap-up | 30–32 | 22 (incl. 20 min hands-on) |

Chapter 02 gets the most time on purpose: it builds the intuition everything else depends on.

### Running example

One small repository, `reports`, hosted on a server (GitHub or GitLab). Two long-lived branches: `main` (what is released) and `develop` (where finished work comes together). The learner works on `feature/add-report`, branched from `develop`. Commits are letters (A, B, C …) so the diagrams stay readable. The same five-commit picture returns on slides 14–17, so “before fetch → after fetch → after pull → after push” reads as one story.

---

## 00 — Getting started

The three opening slides use the *Mastering PySpark* opening layouts as they are: the dark cover, the editorial *About Me* slide, and the *Agenda* with one linked card per chapter.

### 1. Welcome *(cover, dark — Mastering PySpark cover layout)*

- **Message:** This hour gives you a model of Git; the commands follow from it.
- **On the slide:** eyebrow “DCC / GIT ESSENTIALS”; kicker “A CRASH COURSE”; title “Getting started *with Git*”; lead “How Git works, and how you work with it”; byline “Danny Meijer”; DCC logo.
- **Notes:** Ask who has been stuck on a branch that was “behind”, or on a rejected push. By the end we will know exactly why that happens. Name the goal: after this hour you can always answer three questions: which branch am I on, is it up to date, and where will my work go? They come back on the last slide.

### 2. About Me — Danny Meijer *(taken over literally from Mastering PySpark)*

- **On the slide:** the same editorial artwork (`about-me-portland.png`) and the same accessible biography text; only the eyebrow changes to “DCC / GIT ESSENTIALS”.
- **Notes:** as in *Mastering PySpark*: short points, no CV.

### 3. Agenda *(Mastering PySpark agenda layout)*

- **On the slide:** one linked card per chapter, numbered, in the chapter’s accent colour, each jumping to the chapter’s first slide:

  | # | Card title | One line |
  |---|---|---|
  | 01 | Why Git, and what it is | Version control, repositories, snapshots and branches |
  | 02 | Local and remote | Two full copies, and how they meet |
  | 03 | Fetch, pull and push | Moving commits between them |
  | 04 | Working with branches | main, develop, protection, merge/pull requests and conflicts |
  | 05 | Everyday habits | Where am I, and how to get unstuck |
  | 06 | Wrap-up | Cheat sheet and hands-on on your own fork |

- **Notes:** The first three chapters build the model; the next three put it to work.

---

## 01 — Why Git, and what it is

### 4. Why version control?

- **Message:** Every project changes. Version control keeps every version, and tells you who changed what, when and why.
- **Visual:** left (✗) a folder with `report.sql`, `report_final.sql`, `report_final_v2.sql`, `report_final_v2_REAL.sql`, `report_final_v2_REAL_sam_DO_NOT_TOUCH.sql`; right (✓) `git log` with one line per change (id, message, author, date).
- **On the slide:** five tiles: History · Who and why · Parallel work · Review · Safety.
- **Notes:** Ask who has ever had a folder like the one on the left.

### 5. *Why* is Git? *(meme slide)*

- **Message:** How Git became the industry standard, and why.
- **On the slide:** timeline (2005 Linus Torvalds builds Git for the Linux kernel · 2008 GitHub, GitLab in 2011 · today the default) and four reasons: distributed, fast and cheap branches, free and open source, social. On the right the meme: “WHY IS ~~GAMORA~~ Git” (`slides/web/assets/meme-why-is-git.png`, supplied by Danny).
- **Notes:** the Drax nod; “Thanos would ask *where* is Git: on your laptop and on the server — that’s chapter 02”.
- **Before publishing:** decide whether the meme (a film still) stays in the public version; `meme_image()` in `why_git.incn` returning an empty string falls back to an original figure with a speech bubble. Look up the current Stack Overflow figure if you want to quote a number.


### 6. Git is not GitHub (or GitLab)

- **Message:** Git is a program on your computer. GitHub and GitLab are websites that host Git repositories and add collaboration on top.
- **On the slide:** two columns.
  - **Git:** a program you install (`git`); keeps the full history in a hidden `.git` folder; works offline (commit, branch, history); open source.
  - **Git servers:** a server that stores a copy of your repository; adds merge/pull requests, reviews, pipelines, branch protection and permissions; you talk to it with fetch, pull and push.
  - A row of Git servers you may meet: GitHub, GitLab, Bitbucket, Azure Repos, Gitea, Forgejo · Codeberg; some can also run on a company’s own servers.
  - Callout: *Merge request* (GitLab) and *pull request* (GitHub, Bitbucket) are the same idea under two names, and a feature of the website, not of Git. The course writes **merge/pull request** everywhere, so both audiences recognise it.
- **Notes:** Most confusion starts here: “I committed, why can’t my colleague see it?” Because committing is local. Only push talks to the server.

### 7. Repository — a definition *(Mastering PySpark dictionary layout)*

- **Message:** A repository (repo) is a project folder together with its complete history, kept by Git in a hidden `.git` folder.
- **On the slide:** “repository · /rɪˈpɒzɪtəri/ · *noun* · often shortened to repo”, the definition, and two lines: *Your laptop has one. The server has one too. Both are complete.* · *`git clone` makes a copy of a repository.*
- **Notes:** It is not just the folder you see: the history in `.git` is what makes it a repository. The two lines set up chapter 02.

### 8. Git saves snapshots

- **Message:** A commit is a snapshot of all files, with a message, an author and a pointer to its parent.
- **Visual:** four commits A → B → C → D on a line, each pointing back to its parent, with a commit message under each. Label `develop` on D, `HEAD` above it.
- **Callout:** Commits are not edited in place: new work means new commits on top.
- **Notes:** The history is a chain. Every commit knows where it came from, which is how Git can compare and combine work later.

### 9. A branch is just a label

- **Message:** A branch name points at one commit. When you commit, the label of the branch you are on moves forward. `HEAD` marks the branch you are on.
- **Visual:** `develop` at C; a side line C → D → E with label `feature/add-report` at E; `HEAD` pointing at the feature label.
- **Callout:** `git switch <branch>` moves `HEAD` and changes the files in your folder to that branch’s snapshot.
- **Notes:** Branches are cheap, which is why we make one for every change. Switching does not copy or lose anything: it changes which snapshot your folder shows.

---

## 02 — Local and remote

**Why this chapter carries the course.** Most learners think of Git as files and folders, like a shared drive: the folder *is* the project, and somewhere it “syncs”. With that picture, *behind*, *origin/develop* and *rejected* make no sense. This chapter replaces it, one picture at a time:

1. It is not a shared folder: there are **two complete copies** that only meet when you tell them to (slide 10).
2. Your folder is **not the repository**: it shows one snapshot taken out of it (slide 11).
3. A change **travels** through four places, and you can always say where it is (slide 12).
4. `origin` is an **address book entry**, not a connection (slide 13).
5. Your laptop keeps a **dated photo** of the server’s branches: `origin/…` (slide 14).

**Visual language for the whole chapter** (also used in chapters 03–05):

- **Laptop** and **server** are always in the same place: laptop left (light zone), server right (light zone with a server icon). The space between them is empty, deliberately: no cable, no sync icon. Only when a command runs does an arrow cross the gap, labelled with that command.
- The **repository** is drawn as a stack of snapshot cards (the history), the **working folder** as an open folder in front of it.
- **Branch labels** are solid pills; **`origin/…` labels** are dashed pills with a small clock and a date (“as of Mon 09:12”).
- Diagrams build up in **manual steps** (presenter clicks, as on the *Mastering PySpark* diagrams), with a complete static version for print and reduced motion.

### 10. It’s not a shared folder

- **Message:** Git does not sync. Your laptop and the server each hold a complete copy, and they only exchange commits when you run a command.
- **Visual (two panels, side by side):**
  - **Left, “What it feels like”** (greyed, with a ✗): one folder in a cloud with live two-way arrows to three laptops, like OneDrive, Google Drive or a network drive. Caption: *“Everyone works in the same files, changes appear by themselves.”*
  - **Right, “How Git works”** (in colour, with a ✓): a laptop and a server, each with its own full stack of snapshot cards. No arrows between them. Then step 2: a single arrow appears, labelled `git push`; step 3: one in the other direction, `git fetch`. Caption: *“Two full copies. Nothing moves until you say so.”*
- **Callout:** If you didn’t push, nobody else has it. If you didn’t fetch, you haven’t seen what others did.
- **Notes:** Ask the group which picture they had in mind. Most say the left one; that is why Git surprises them. The right picture also explains why Git works offline: the laptop has everything.

### 11. Your folder is one snapshot of the repository

- **Message:** The repository is the history, stored in the hidden `.git` folder. The files you see are one snapshot taken out of it: the one `HEAD` points at.
- **Visual:** a stack of snapshot cards (A … E) labelled *Repository (.git)*, with branch pills on two of them. In front, an open folder labelled *Working folder* showing the files of snapshot E. Step 2: `git switch develop` — HEAD moves to C, card C slides into the folder and the files change (one file disappears, one changes). Step 3: back to E.
- **Callout:** Deleting or copying files in your folder does not change the history. Only a commit adds to it.
- **Notes:** This is where “Git is files and folders” breaks. The folder is a view, not the store: that is why switching branches makes files appear and disappear, and why nothing is lost when you do.

### 12. Four places your work can be

- **Message:** A change travels from your folder to the server in steps, and at every moment you can say where it is.
- **Visual:** the laptop zone holds *Working folder*, *Staging area* and *Repository*; the server zone holds *origin*. One change, drawn as a card “report.sql — new line”, travels in four presenter steps: edit → `git add` → `git commit` → `git push`. Under each place a row of “is it here?” dots fills up as the card moves:

  | After | Working folder | Staging area | Your repository | Server |
  |---|---|---|---|---|
  | editing | ● | | | |
  | `git add` | ● | ● | | |
  | `git commit` | ● | | ● | |
  | `git push` | ● | | ● | ● |

  Final step: the way back, `git fetch` (server → your repository) and `git switch` / `git merge` (your repository → folder).
- **Callout:** `git pull` = `git fetch` + `git merge`.
- **Notes:** Keep asking “where is my change now?”. The answers that matter most: *committed but not pushed* means only on this laptop; *edited but not committed* means not in the history at all.

### 13. origin: an address, not a connection

- **Message:** `git clone` copies the whole repository and writes down where it came from, under the name `origin`. That is all `origin` is.
- **Visual:** step 1: the server with its stack of cards. Step 2: `git clone` — a complete copy of the stack lands on the laptop, and an address card appears on the laptop: *origin → https://github.com/you/getting-started-with-git.git*. Step 3: the arrow fades; the two stacks sit apart again.
- **On the slide (small terminal):** `git remote -v` showing `origin` for fetch and push.
- **Callout:** There is no live connection. Your laptop only knows what it saw the last time it talked to origin.
- **Notes:** This is the key to “behind”: Git cannot know about new work on the server until you ask.

### 14. Every branch exists twice on your laptop

- **Message:** Your own `develop`, and `origin/develop`: a dated photo of what the server’s `develop` was at your last fetch.
- **Visual (state 1 of 4 of the running example):** laptop A-B-C with `develop` and the dashed `origin/develop` pill (🕘 “as of Mon 09:12”) both at C. Server A-B-C-D-E with `develop` at E; D and E highlighted, with a note “pushed by a colleague, Tue 14:30”. Step 2: the presenter points at the clock: the laptop’s photo is a day old.
- **Callout:** `git status` says “up to date”, because it compares with the photo, not with the server.
- **Notes:** This slide explains most “I had an old version” moments. Chapter 03 continues from exactly this picture.

---

## 03 — Fetch, pull and push

### 15. git fetch: find out what’s new

- **Message:** Fetch downloads new commits and moves the `origin/` labels. Your own branches and files stay as they are.
- **Visual (state 2):** an arrow labelled `git fetch` crosses the gap; the laptop now has A-E; `develop` still at C, the dashed `origin/develop` pill at E with a fresh date (🕘 “as of Tue 15:02”). The working folder in front is unchanged.
- **Callout:** Safe at any time. Afterwards `git status` can say: *“Your branch is behind 'origin/develop' by 2 commits.”*
- **Notes:** Fetch often. It never changes your work.

### 16. git pull: bring it into your branch

- **Message:** Pull = fetch, then merge `origin/<branch>` into the branch you are on. Your files change.
- **Visual (state 3):** `develop` and `origin/develop` both at E.
- **Callout:** Pull only updates the branch you are on, so check which one that is first.
- **Notes:** A common trap: pulling while on the wrong branch merges the wrong thing into it.

### 17. git push: share your commits

- **Message:** Push sends the commits of your current branch to origin and moves `origin/<branch>` along.
- **Visual (state 4):** laptop A-B-C-F with `feature/add-report` and `origin/feature/add-report` at F; server has F too.
- **Callout:** First push of a new branch: `git push -u origin feature/add-report`. The `-u` links the two, so later a plain `git push` / `git pull` know where to go.
- **Notes:** After pushing, colleagues and the website can see the branch, and you can open a merge request.

### 18. Ahead, behind, diverged

- **Message:** `git status` compares your branch with `origin/<branch>` *as of your last fetch*.
- **On the slide:** table:

  | `git status` says | Meaning | Do |
  |---|---|---|
  | up to date with 'origin/…' | same commit as at your last fetch | `git fetch` to be sure |
  | ahead … by 1 commit | you have commits the server doesn’t | `git push` |
  | behind … by 2 commits | the server has commits you don’t | `git pull` |
  | have diverged | both sides have new commits | `git pull`, then `git push` |

  Small print: if pull asks how to reconcile divergent branches, `git pull --no-rebase` merges (or set `git config --global pull.rebase false` once).
- **Notes:** Read the status message out loud; it nearly always tells you the next command.

---

## 04 — Working with branches

### 19. main and develop

- **Message:** Two long-lived branches, each with one job: `main` is what is released; `develop` is where finished work comes together before a release.
- **Visual:** two parallel lines. Feature branches leave `develop` and merge back into it; a release merges `develop` into `main`.
- **On the slide:**
  - `main` (older repositories: `master`): the released version. Changes arrive only through a release from `develop` (or an urgent fix).
  - `develop`: the integration branch. New work starts here and comes back here.
  - Some teams work with `main` only; the habit is the same: a branch per change, back through a merge request.
- **Callout:** Never work directly on `main` or `develop`. Start your own branch from `develop`.
- **Notes:** How a release is marked and deployed (for example with tags) is a topic for a later chapter.

### 20. Branch protection

- **Message:** The server can lock important branches. That is a setting on GitHub or GitLab, not a Git feature (back to slide 6).
- **On the slide:**
  - Typical rules on `main` and `develop`: no direct pushes; changes only through a merge request; required approvals; the pipeline must pass; no force pushes, no deleting the branch.
  - What you see when you push anyway (terminal):

    ```text
    $ git push
    remote: GitLab: You are not allowed to push code to protected branches on this project.
     ! [remote rejected] develop -> develop (pre-receive hook declined)
    ```

    GitHub says `remote: error: GH006: Protected branch update failed for refs/heads/develop.` (branch protection rule) or `remote: error: GH013: Repository rule violations found for refs/heads/develop.` (ruleset).
  - Callout: Nothing is lost: your commit is still on your laptop. Put it on a new branch (`git switch -c feature/…`), push that, and open a merge request.
- **Notes:** Protection is a safety net, not a punishment: it guarantees that everything on `develop` and `main` was reviewed and tested. The setting is called *protected branches* in GitLab and *branch protection rules* or *rulesets* in GitHub. In the hands-on missions the learner switches it on for their own fork and runs into it on purpose.

### 21. Branch-based development

- **Message:** Every change gets its own short-lived branch and comes back through a merge request.
- **Visual:** `develop` line with a feature branch that leaves at B, gets commits C and D, and merges back as M. Numbered markers: ① branch off ② commit and push ③ merge request and review ④ merged, delete the branch.
- **Callout:** Small branches that live a few days merge easily. Long-lived branches drift away and collect conflicts.

### 22. Merge/pull requests: Git plus a conversation

- **Message:** A merge request asks to merge a *source* branch into a *target* branch, with review and checks in between.
- **On the slide:** source → target (check the target before you create it: usually `develop`); the diff and review comments; the pipeline runs tests; merging is done by the server; afterwards, pull the target branch locally.
- **Notes:** The target is where your work will go. Picking the wrong target is the website version of working on the wrong branch.

### 23. Starting new work

- **Message:** Always branch off a fresh copy of the base branch.
- **On the slide:** terminal:
  ```text
  $ git switch develop
  $ git pull
  $ git switch -c feature/add-report
  # edit files, then:
  $ git add report.sql
  $ git commit -m "Add monthly report"
  $ git push -u origin feature/add-report
  ```
  and the steps in words: go to the base branch → pull → create your branch → commit in small steps → push and open a merge request into `develop`.
- **Notes:** The base branch is the branch the merge request will go into.

### 24. Keeping your branch up to date: shooting at a moving target

- **Message:** You are shooting at a moving target: `develop` moves on while you work. Re-aim regularly.
- **Visual (two steps):** a dotted track with a target (`develop`) and *your branch* aiming at it, labelled “when you branched”. Step 1: the target has moved on (“develop now”), the old position fades, and the note says “you still aim at an old photo”. Step 2: an accent arrow re-aims at the current target: `git fetch + git merge origin/develop: re-aim`.
- **On the slide:** the terminal (`git switch feature/add-report`, `git fetch`, `git merge origin/develop`, `git push`, each with a hover explanation) and three points: merge `origin/develop`, not `develop` (your local develop is an older photo); when (before a merge/pull request, and on conflicts); *wait longer, miss further*, which leads into the conflict slides.
- **Notes:** The analogy combines with the photo: you aim at a moving target using a photo of where it was.

### 25. What is a conflict? *(new)*

- **Message:** Two branches changed the same lines since they split, and Git won’t guess which version is right.
- **Visual (two steps):** a card “Where you both started: `select 'March', 143`”; step 1: two cards below it, *Your branch* (`150`) and *develop · a colleague* (`140`); step 2: both flow into a red box “git merge: same line, two versions → Git can’t choose: conflict”.
- **Callout:** Changes to different lines, or different files, merge automatically. Only lines changed on both sides need you. Small branches and merging `develop` in often keep conflicts small and rare.
- **Notes:** A conflict is not an error. Git compares both sides with the point where they split; it also happens when one side edits a file the other deleted.

### 26. Solving a conflict *(new)*

- **Message:** Git marks both versions in the file. You choose, remove the markers, and finish the merge.
- **On the slide:** left, a terminal (`git merge origin/develop` → `CONFLICT …` → `git status` → `git add` → `git commit --no-edit` → `git push`); right, the file with `<<<<<<< HEAD`, `=======`, `>>>>>>> origin/develop`. Every line explains itself on hover.
- **Callout:** Keep one version, the other, or a mix, and delete the three marker lines. VS Code offers *Accept Current*, *Accept Incoming* and *Accept Both*.
- **Notes:** Unsure which version is right? Ask the colleague: that is a conversation, not a Git problem. `git merge --abort` starts over.

---

## 05 — Everyday habits

### 27. First, always: *where am I?* (emphasis on “where am I?”)

- **Message:** Two commands tell you the branch you are on and how it relates to the server.
- **On the slide:** terminal with `git status` (on branch, ahead by 1) and `git branch -vv` (`*` marks the current branch; `[origin/develop: behind 3]`). Points: the counts are fetch-based, so fetch first; in VS Code the branch name is in the bottom-left corner and the ↓/↑ numbers are behind/ahead; *Sync Changes* is pull, then push.

### 28. Oops! … *I did it again*

- **Message:** Worked on the wrong branch? Everyone does (the title is a nod to Britney). What to do depends on whether you committed yet.
- **On the slide:** two columns.
  - **Not committed yet:** `git switch -c feature/right-branch` takes your changes along to a new branch; for an existing branch: `git stash`, `git switch feature/right-branch`, `git stash pop`.
  - **Already committed:** don’t push; ask a colleague to help you move the commit (`git cherry-pick`). Nothing you committed is lost.

### 29. Push rejected? *(callback: the target moved while you were aiming)*

- **Message:** The server has commits you don’t have yet. Get them first, then push.
- **On the slide:** terminal with the `! [rejected] … (fetch first)` message, then `git pull` and `git push`.
- **Callout:** Don’t use `git push --force` on a shared branch: it throws away other people’s commits on the server. (On protected branches the server refuses it anyway.)

---

## 06 — Wrap-up

### 30. Cheat sheet *(recap)*

| Command | What it does |
|---|---|
| repo | A project folder plus its full history, in `.git`; your laptop and the server each have one |
| `git status` | Which branch, what changed, ahead/behind |
| `git fetch` | Update the `origin/` labels; nothing else |
| `git pull` | Fetch + merge into the current branch |
| `git push` (first time: `-u origin <branch>`) | Send your commits to the server |
| `git switch <branch>` / `git switch -c <new>` | Change branch / create one |
| `git branch -vv` | All branches, with ahead/behind |
| `git log --oneline --graph --all` | See the history |

### 31. Now you try *(hands-on, about 20 minutes; the time is in the notes, not on the slide)*

- **On the slide:** “Fork the course repository, clone your fork, and work through the missions in `PRACTICE.md`”, with the six mission titles (below).
- **Notes:** Walk around. Ask each learner to explain the status message in their own words before they type the next command.

### 32. Three things to ask before you push your work *(closing)*

1. Which branch am I on? *(hover: `git status`, first line; VS Code bottom-left)*
2. Did I fetch, and is my branch up to date? *(hover: `git fetch`, then `git status`)*
3. Where will my merge/pull request go? *(hover: the target branch, usually `develop`)*

- **Notes:** hover over each question to show how to check it, then open the floor for questions. No separate “questions” line on the slide.

---

## Hands-on: your own fork

The course repository doubles as the practice repository. Each learner forks it on GitHub and works against **their own fork**, so nothing they do can touch the course or anyone else’s work. The instructions live in `PRACTICE.md` at the root of the repository.

- **The server** is the learner’s fork on GitHub.
- **The colleague** is the learner too, editing a file in the browser on GitHub. That creates a commit on the server that the laptop doesn’t know about yet, exactly like a colleague’s push.
- **Branch protection** is switched on by the learner for `develop` on their fork, so they see where the setting lives and what it does.

### What the course repository needs for this

- A `develop` branch next to `main`, so the fork has both. When forking, the learner must **untick “Copy the main branch only”**.
- A small file to edit in the missions, for example `practice/report.sql`.
- `PRACTICE.md` with the missions below, GitHub first, with a short note on the GitLab equivalents (fork, protected branches, merge request).

### Missions (≈20 minutes)

| # | Mission | You learn |
|---|---|---|
| 1 | Fork the course repository (untick “Copy the main branch only”) and clone your fork. Run `git status`, `git remote -v` and `git branch -a`. | Which branch you are on; what `origin` is; local versus `origin/` branches (slides 9–14). |
| 2 | Play the colleague: on GitHub, edit `practice/report.sql` on `develop` and commit. On your laptop: `git switch develop` and `git status` (still “up to date”?), then `git fetch`, `git status` again, then `git pull`. | Status is only as fresh as your last fetch (slides 14–16). |
| 3 | Start `feature/add-report` from `develop`, commit a change, `git push -u origin feature/add-report`. Look at `git log --oneline --graph --all`. | Starting new work (slide 23). |
| 4 | Play the colleague again: on GitHub, edit a file on `feature/add-report`. On your laptop, commit another change and push: rejected. `git pull`, then `git push`. | A rejected push and how to fix it (slide 29). |
| 5 | Protect `develop` on your fork (Settings → Rules → Rulesets, or Settings → Branches: require a pull request). On your laptop, switch to `develop`, commit a small change and push: refused. Move it: `git switch -c feature/fix-typo` (the commit comes along) and `git push -u origin feature/fix-typo`. | Branch protection, and that nothing is lost (slide 20). |
| 6 | Open pull requests for both branches into `develop` **of your own fork** (check the base repository and base branch!). Merge them with **Create a merge commit**. On your laptop: `git switch develop`, `git pull`, then delete the merged branches with `git branch -d`. | Merge requests, the target branch, finishing a change (slides 21–22). |

### Why this needs no `git reset`

After mission 5, the learner’s local `develop` has one commit that `origin/develop` doesn’t (“ahead by 1”). Once the pull request for `feature/fix-typo` is merged **with a merge commit**, that commit is part of `origin/develop`, so `git pull` on `develop` simply fast-forwards and everything is back in line. With *squash* or *rebase* merging the commit would get a new identity and `develop` would diverge, which is why mission 6 asks for a merge commit.

`git branch -d` (lower-case) only deletes a branch that has been merged, so it is safe for beginners; `-D` is not taught.

### Watch out for

- **The base repository of a pull request.** In a fork, GitHub proposes the *original* repository as the target. Learners must switch it to their own fork, or they open a pull request on the public course repository. This is a good live example of slide 22 (“check the target”), and the presenter should point at it during mission 6.
- **Signing in.** The first `git push` asks for GitHub credentials. Git for Windows and macOS usually open a browser sign-in; check this before the session, or the hands-on time goes into authentication.

## Out of scope (on purpose)

Tag-based releases and deployments (a later chapter), rebase and interactive rebase, resolving conflicts in depth, `git reset` / `git revert`, submodules, Git internals (objects, refs), signing commits. Mention on request; candidates for a follow-up session.
