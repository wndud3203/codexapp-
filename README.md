# 하루 2문장 중국어 학습 프로그램

중국어를 **처음 시작하는 분**을 위해 만든 웹앱 + CLI 학습 프로그램입니다.

- 생활회화 중심 문장 1000개 수록
- 하루에 2문장만 자동으로 보여줌
- 한자 + 병음 + 한국식 발음 + 한국어 뜻을 함께 표시

## 웹앱으로 실행하기 (브라우저)

아래 명령으로 웹 서버를 실행한 뒤 브라우저에서 접속하세요.

```bash
python web_app.py
```

브라우저 주소: `http://localhost:8000`

- 매일 2문장 표시
- 학습 초기화 버튼 제공
- 한자/병음/한국식 발음/뜻 표시

## CLI 실행 방법

```bash
python chinese_study.py today
```

명령어를 생략해도 `today`와 동일하게 동작합니다.

## Windows에서 실행하기 (처음 사용자용)

1. **Python 설치 확인**
   - PowerShell 또는 명령 프롬프트에서 아래 실행:

```powershell
python --version
```

   - 버전이 안 나오면 Python 3을 설치하고, 설치 시 **Add Python to PATH** 체크 후 다시 시도하세요.

2. **프로젝트 폴더로 이동**

```powershell
cd C:\path\to\codexapp-
```

3. **프로그램 실행**

```powershell
python chinese_study.py today
```

또는 포함된 배치 파일로 더 쉽게 실행할 수 있습니다.

```powershell
run_windows.bat today
run_windows.bat status
run_windows.bat reset
```

4. **한글이 깨질 때**
   - PowerShell에서 아래를 먼저 실행한 뒤 다시 실행하세요:

```powershell
chcp 65001
```

## 주요 명령어

```bash
python chinese_study.py today   # 오늘의 2문장
python chinese_study.py status  # 현재 학습 현황
python chinese_study.py reset   # 시작일 초기화
```

## 학습 데이터

- 파일: `data/sentences_1000.json`
- 총 1000문장
- 각 문장 포맷:
  - `hanzi`: 중국어 문장
  - `pinyin`: 병음
  - `korean_pron`: 병음을 한국식으로 읽는 발음 가이드
  - `korean`: 한국어 뜻

## 학습 방식

프로그램은 `~/.chinese_daily_progress.json` 파일에 시작일을 저장하고,
시작일로부터 지난 날짜를 계산해 **하루 2문장씩** 보여줍니다.

예) 시작 후 10일차라면 19~20번째 문장이 표시됩니다.
