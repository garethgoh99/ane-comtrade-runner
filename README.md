# ane-comtrade-runner

Runs the daily UN Comtrade download for the private repo `garethgoh99/AnE-data-dashboard`.

This repo only holds the workflow (`.github/workflows/comtrade-pull.yml`). It is public so that
GitHub Actions minutes are free. The pull script and all data stay in the private repo; HS4/HS6
go to the private Hugging Face dataset. `last-run.md` is updated after every run.
