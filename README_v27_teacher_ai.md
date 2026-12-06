# SQL Mentor AI v2.7 — local Qwen and teacher rubric

Update archive: extract into the existing project root, replacing matching source files. No database, dependency directories, tokens or model weights included. Back up source code first. Do not add `.env`, databases or models to Git.

## Test the update

From the project root in PowerShell:

```powershell
python -m unittest discover -s tests -v
cd frontend
npm.cmd run build
cd ..
```

## Private local demo with Qwen 14B (no Neon, no Firebase)

Use the already running llama-server at `127.0.0.1:8080`. Keep it loopback-only; never expose the unauthenticated endpoint on the internet. Use Python 3.12 for the pinned backend dependencies (the existing Python 3.15 installation has known wheel incompatibility). If installed, `py -3.12` selects it. Install dependencies in a separate venv:

```powershell
py -3.12 -m venv .venv-ai
.\.venv-ai\Scripts\python.exe -m pip install -r backend\requirements.txt
.\.venv-ai\Scripts\python.exe backend\start_ai_demo.py
```

On first run enter a new demo-only password of at least 12 characters twice. The script creates two fictional accounts and two attempts in an independent SQLite file `.sql_mentor_ai_demo.sqlite3` in your Windows user home directory, not in the repo. Both demo accounts use this new demo-only password. `teacher@example.invalid` and `student@example.invalid` belong to a fictional group. No real student data. On later runs use the same password. The backend binds only to `127.0.0.1:8000`.

In a second PowerShell (project root):

```powershell
cd frontend
npm.cmd run dev
```

Open http://127.0.0.1:5173 (or the loopback URL printed by Vite). Sign in as the demo teacher. Open the student, select the older attempt, set the six sliders, write a comment, confirm and save. Then open the newer attempt, select local Qwen, click preliminary analysis. Previous grades should appear; Qwen may need several minutes. The two calls separately analyze current SQL and the aggregate prior grades. No personal identifiers or previous raw submissions are passed into the model. Use only fictional SQL. Stop both local app terminals with Ctrl+C when finished.

## Public Render version

Sliders, weighted score and descriptive prior-grade summary work on Render. Its backend cannot reach your computer's loopback model. No public tunnel, port forwarding or new environment secrets are required by this update. Cloud mode remains existing limited hints (not model-assigned grades). Real authentication and its unresolved session revocation risk are unchanged. Real student rollout and any remote model connection require institutional approval and a security/data-handling review.

## Grading design

- Six existing criterion weights 10/20/40/10/10/10; weighted total rounded on UI and server. Only teacher-confirmed save writes a grade. Clicking apply copies only non-null recommendations, not a comment.
- The isolated checker supplies correctness, except syntax-only tasks 26–28 in demo mode (no numerical correctness recommendation). Qwen proposes logic and code quality only when it returns a valid integer and supporting text. Understanding, correction process and explanation require evidence from the teacher; no automatic score is assigned to them. Missing values remain null. No automatic cheating inference or penalty from paste/AI usage.
- Up to 100 prior graded attempts in the same student/group are summarized. Prior grades are not passed into the current score prompt; the separate model call returns a learning recommendation only. Model output is never executed and does not modify grades.
- Existing `mentor_ai_log` stores draft results, existing tables store official grades. No migration needed. The existing MySQL local mode still requires the configured lab and local DB.
- Tests: 33 unit tests passed in the build environment (7 new teacher AI tests), Python syntax and TypeScript transpilation passed. Full Vite build not verified in this environment; live llama.cpp, Render and Neon tests still required. No real credentials or real student data used for testing.
