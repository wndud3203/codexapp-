@echo off
chcp 65001 > nul
python chinese_study.py %*
if %errorlevel% neq 0 (
  echo.
  echo [오류] Python 실행에 실패했습니다.
  echo 1^) Python 3 설치 확인: python --version
  echo 2^) 프로젝트 폴더에서 실행했는지 확인
)
