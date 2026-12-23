# Setup: first push, auto-refresh, adding projects

## 1. First push (your profile repo `Vyom-404/Vyom-404` is empty)
Unzip, open a terminal in the `Vyom-404` folder and run:

    git remote set-url origin https://github.com/Vyom-404/Vyom-404.git
    git branch -M main
    git push -u origin main          # add --force only if GitHub's repo already has a README you want to overwrite

Using git matters: the workflow lives in the hidden folder `.github/`, which drag-and-drop uploads often skip.
(No git? On github.com use **Add file -> Create new file**, name it `.github/workflows/archive-ledger.yml`
and paste the contents of `studio/archive-ledger.yml`. Then upload everything else.)

## 2. Turn on the refresh (one-time checks)
- **Settings -> Actions -> General**: allow actions, and set *Workflow permissions* to **Read and write permissions**.
- Open the **Actions** tab. "Rebuild the archive" starts by itself right after your push. A green tick means it works.
  It then runs every 2 hours, plus whenever you press **Run workflow**.
- If it is red, open the run and read the error; if the tab is empty, the `.github` folder did not upload (see step 1).

The terminals print the refresh date, and `assets/ledger/data.json` records the last rebuild.

## 3. Add a project yourself
Edit `projects.json` on github.com (pencil icon) and add an entry:

    {
      "name": "My New Project",
      "slug": "my-new-project",
      "description": "One or two sentences.",
      "tags": ["Java", "Docker"],
      "status": "in progress",
      "repo": "https://github.com/Vyom-404/my-new-project"
    }

Commit it. The Action rebuilds the page within about a minute and a new terminal window appears under "projects".
`status` and `repo` are optional. The `demo` field (`redact`, `verify`, `track`) is only for the three built-in demos.
