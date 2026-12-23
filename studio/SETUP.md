# Making the auto-refresh work

The live panels (contribution heatmap, languages, streak, bloom) are redrawn by a GitHub Action.
It runs **every 2 hours**, on the **Run workflow** button, and **right after you push** changes to `studio/`.

## Checklist
1. **The workflow file must exist in your repo at exactly** `.github/workflows/archive-ledger.yml`.
   `.github` is a *hidden* folder: dragging files in Finder/Explorer often skips it. Either
   - push from the unzipped folder with git (`git add -A && git commit && git push`), or
   - on github.com: **Add file -> Create new file**, type `.github/workflows/archive-ledger.yml` as the name, paste the contents of `studio/archive-ledger.yml`, commit.
2. **Settings -> Actions -> General**: Actions must be allowed, and *Workflow permissions* should be **Read and write permissions**.
3. Open the **Actions** tab. After a push you should see "Refresh the ledger and regrow the bloom" running; green tick = working.
   If you don't see it, step 1 is the problem. If it is red, open the run and read the error.
4. Scheduled runs happen on the default branch only. GitHub can delay them a few minutes.

The terminal windows print the refresh date, so you can always see how fresh the data is.
