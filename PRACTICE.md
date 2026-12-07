# Practice: Git on your own fork

Six short missions, about 20 minutes in total. You work on **your own fork** of this repository, so nothing you do can affect the course or anyone else. You play both roles: yourself on your laptop, and a colleague editing files on GitHub in the browser.

Keep the [cheat sheet](https://dannyscodecorner.github.io/getting-started-with-git/#cheat-sheet) open next to you.

> **Windows:** run every command in **Git Bash** (installed with Git for Windows), not in PowerShell or the Command Prompt.

## Before you start (once)

1. Sign in to GitHub in your browser. A free account is enough.
2. Tell Git who you are, and two settings that keep this exercise smooth:

   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   git config --global pull.rebase false
   git config --global core.editor "code --wait"
   ```

   `pull.rebase false` makes `git pull` merge when both sides have new commits (as in the course). The last line opens VS Code when Git wants you to write a message; leave it out if you don’t use VS Code.

---

## Mission 1 — Fork, clone, look around

1. On GitHub, open this repository and click **Fork**.
2. **Untick “Copy the main branch only”**, so your fork also gets `develop`. Click **Create fork**.
3. On your fork, click **Code** and copy the HTTPS address. Then:

   ```bash
   git clone https://github.com/<your-name>/getting-started-with-git.git
   cd getting-started-with-git
   git status
   git remote -v
   git branch -a
   ```

**Check yourself:** Which branch are you on? What address does `origin` point to? `git branch -a` shows `main` and, in red or under `remotes/`, `origin/main` and `origin/develop`. Why is there an `origin/develop` but no local `develop` yet?

> Your laptop has a photo of every branch on the server (`origin/…`). A local branch only appears when you switch to it: `git switch develop` creates `develop` from `origin/develop`.

## Mission 2 — Be the colleague: status is only as fresh as your last fetch

1. On your laptop: `git switch develop`, then `git status`. It says *up to date with 'origin/develop'*.
2. **On GitHub** (your fork), switch to branch `develop`, open `practice/report.sql`, click the pencil, add a line, and commit directly to `develop`. That is your “colleague”.
3. Back on your laptop:

   ```bash
   git status          # still "up to date"? Why?
   git fetch
   git status          # now: behind 'origin/develop' by 1 commit
   git pull
   git log --oneline -3
   ```

**Check yourself:** Why did the first `git status` not notice the colleague’s commit? (Slides 14–16.)

## Mission 3 — Start new work

```bash
git switch develop
git pull
git switch -c feature/add-report
```

Edit `practice/report.sql` in your editor (add a line of your own), then:

```bash
git status
git add practice/report.sql
git commit -m "Add my line to the report"
git push -u origin feature/add-report
git log --oneline --graph --all -6
```

**Check yourself:** Where do you see `feature/add-report` and `origin/feature/add-report` in the log? Are they on the same commit?

## Mission 4 — Get rejected, and recover

1. **On GitHub**, switch to branch `feature/add-report`, edit `practice/report.sql` again (a different line than yours), and commit. Your colleague now pushed to *your* branch.
2. On your laptop, change **another** file (for example `practice/notes.md`), commit it and push:

   ```bash
   git add practice/notes.md
   git commit -m "Add a note"
   git push
   ```

   The push is **rejected**: *Updates were rejected because the remote contains work that you do not have locally.*
3. Get the colleague’s work first, then push:

   ```bash
   git pull --no-edit
   git push
   git log --oneline --graph -6
   ```

**Check yourself:** What does the graph look like after the pull? (A merge commit joins your commit and the colleague’s.)

> If `git pull` says *Need to specify how to reconcile divergent branches*, you skipped `pull.rebase false` above. Run `git pull --no-rebase --no-edit`.

## Mission 5 — Protect develop, and run into it

1. On GitHub, in your fork: **Settings → Rules → Rulesets → New ruleset → New branch ruleset**.
   - **Ruleset name:** `protect develop`
   - **Enforcement status:** Active
   - **Target branches:** Add target → *Include by pattern* → `develop`
   - Tick **Require a pull request before merging** (leave *Required approvals* at 0, because you are the only one here).
   - Click **Create**.
2. On your laptop, make a small change **on develop** and try to push it:

   ```bash
   git switch develop
   git pull
   ```

   Edit `practice/notes.md`, then:

   ```bash
   git add practice/notes.md
   git commit -m "Fix a typo"
   git push
   ```

   The server refuses: *Repository rule violations found for refs/heads/develop* (GitHub calls this GH013).
3. Nothing is lost. Move the commit to its own branch and push that instead:

   ```bash
   git switch -c feature/fix-typo
   git push -u origin feature/fix-typo
   git status
   ```

**Check yourself:** Your local `develop` is now *ahead of 'origin/develop' by 1 commit*. Leave it like that: mission 6 brings it back in line, without any special commands.

> Use a **ruleset**, not the older *Settings → Branches* protection rule. The older rule does not apply to repository admins by default, and on your own fork you are the admin, so your push would go through.

## Mission 6 — Pull requests, merge, and clean up

1. On GitHub, open a pull request for `feature/add-report`. **Check the top of the page:** in a fork, GitHub proposes the *original* course repository as the base. Change **base repository** to **your fork**, base branch `develop`.
2. Click **Create pull request**, then **Merge pull request** → choose **Create a merge commit** → **Confirm merge**. GitHub offers **Delete branch**: click it.
3. Do the same for `feature/fix-typo`.
4. Back on your laptop:

   ```bash
   git switch develop
   git pull
   git status                      # up to date again, no longer "ahead"
   git branch -d feature/add-report
   git branch -d feature/fix-typo
   git fetch --prune               # forget the origin/ photos of deleted branches
   git log --oneline --graph -8
   ```

**Check yourself:** Why is your local `develop` back in line? Your “Fix a typo” commit is now part of `origin/develop` (through the merge commit), so `git pull` simply moved `develop` forward.

> `git branch -d` (lower-case) only deletes branches that have been merged, so it can’t lose work. That is why we merged with **Create a merge commit**: with *squash* or *rebase*, GitHub would rewrite your commits and Git would no longer recognise them as merged.

---

## Using GitLab instead

Everything works the same on GitLab, with different names:

| GitHub | GitLab |
|---|---|
| Fork | Fork (untick *Only the default branch* when forking) |
| Pull request | Merge request |
| Settings → Rules → Rulesets | Settings → Repository → Protected branches: set *Allowed to push and merge* to **No one** for `develop` |
| GH013 rejection | *You are not allowed to push code to protected branches on this project* |
| Create a merge commit | Merge (with *Squash commits* unticked) |

## Done? Try this

- **Make a conflict on purpose.** On GitHub, change the *March* line of `practice/report.sql` on `develop`. On your laptop, change the same line differently on a new branch, commit, then `git fetch` and `git merge origin/develop`. Open the file, pick a version, delete the marker lines, then `git add practice/report.sql` and `git commit --no-edit` (slides 25–26).

- Run `git log --oneline --graph --all` and explain every line to someone else.
- Delete the ruleset, recreate it, and try pushing to `develop` from the browser: what does GitHub offer instead?
