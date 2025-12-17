@echo off
echo Starting Git Setup > git_setup_log.txt
git init >> git_setup_log.txt 2>&1
if %ERRORLEVEL% NEQ 0 (
  echo Git init failed >> git_setup_log.txt
  exit /b %ERRORLEVEL%
)
git add . >> git_setup_log.txt 2>&1
git commit -m "Initial commit" >> git_setup_log.txt 2>&1
echo Done >> git_setup_log.txt
