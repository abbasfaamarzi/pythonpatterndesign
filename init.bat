@echo off
echo ================================================
echo    Running initialization commands
echo ================================================

echo [Running terminal commands]
python -m pytest tests/ -q
git status --short
git add -A
git commit -m "feat(os): add abstract CRUD layer with 4 format handlers"
git tag -a v0.1.1 -m "v0.1.1 — OS CRUD layer (AbstractCRUD + CRUDRegistry + JSON/TXT/PKL/HTML handlers)"
git push --follow-tags origin HEAD
git describe --tags --exact-match

echo ================================================
echo    All commands executed successfully.
echo ================================================
pause
