@echo off
rem Double-click me. Needs Git for Windows (https://git-scm.com/download/win).
cd /d "%~dp0"
set /p URL=Paste the address of your empty GitHub repo, then press Enter: 
if not exist .git git init -q -b main
git config user.name >nul || git config user.name "In This Town"
git config user.email >nul || git config user.email "you@example.com"
git add -A
git commit -qm "In This Town"
git remote remove origin 2>nul
git remote add origin %URL%
git push -u origin HEAD:main
pause
