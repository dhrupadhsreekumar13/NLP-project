# Antigravity Agent Rules

These rules apply to every agent session in this project.

1. Always check `.antigravity/PROJECT_SPEC.md` before starting a task.
2. Never commit API keys, tokens, or secrets. All credentials go in
   `backend/.env`, which is gitignored.
3. Python backend code goes in `backend/app/`, following the existing
   subfolder structure (api / core / models / services / utils). Do not
   create new top-level folders without updating PROJECT_SPEC.md.
4. Every new Python function that is part of the public service interface
   needs a docstring and type hints.
5. Before installing a new Python package, add it to
   `backend/requirements.txt` with a pinned version.
6. Do not modify `mobile_app/` and `backend/app/services/` in the same
   commit/task unless explicitly asked — these are owned by different team
   members.
7. Prefer small, reviewable commits over large ones. Stop and summarize
   after each logical chunk of work rather than doing the entire project in
   one pass.
8. When unsure about a translation model's language support (especially
   English -> Malayalam), verify the model card on Hugging Face before
   using it — do not assume support.
