# Kids Game Jenkins Pipeline

A very small Python ETL project automated with a Jenkins CI/CD pipeline.

- **Extract**: get player scores from a kids' game
- **Transform**: 1 star for every 50 points
- **Load**: print a ranked leaderboard

## Files
| File | Purpose |
|------|---------|
| game_pipeline.py | The ETL code |
| test_game_pipeline.py | Automated tests (pytest) |
| requirements.txt | Python dependencies |
| Jenkinsfile | Jenkins pipeline: Checkout -> Install -> Test -> Run -> Deploy |

## Run locally
    pip install -r requirements.txt
    python -m pytest
    python game_pipeline.py

## Run in Jenkins
1. Push this project to GitHub.
2. Jenkins -> New Item -> Pipeline.
3. Pipeline definition: "Pipeline script from SCM" -> Git -> your repo URL -> branch `main`.
4. Save, then click Build Now.

## CI/CD stages
| Stage | Type | What it does |
|-------|------|--------------|
| Checkout | CI | Pull code from GitHub |
| Install | CI | pip install -r requirements.txt |
| Test | CI | Run pytest (build stops if a test fails) |
| Run Pipeline | CI | Run the ETL script |
| Deploy | CD | Package code into game-pipeline-release.tar.gz and archive it in Jenkins |

After a successful build, download the release file from the build page under "Build Artifacts".
