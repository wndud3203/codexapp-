#!/usr/bin/env python3
"""중국어 학습 웹앱 (하루 2문장)."""

from __future__ import annotations

import datetime as dt
import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "sentences_1000.json"
PROGRESS_FILE = Path.home() / ".chinese_daily_progress.json"
DAILY_SENTENCES = 2

HTML = """<!doctype html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>하루 2문장 중국어 학습</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 840px; margin: 0 auto; padding: 24px; background:#f7f8fb; color:#1f2937; }
    h1 { margin-bottom: 8px; }
    .muted { color:#6b7280; }
    .card { background: white; border-radius: 12px; padding: 16px; margin: 14px 0; box-shadow: 0 2px 10px rgba(0,0,0,.08); }
    .label { font-size: 13px; color:#6b7280; margin-top: 8px; }
    .value { font-size: 20px; margin-top: 3px; }
    .row { display:flex; gap:10px; margin: 14px 0 20px; }
    button { border:none; border-radius: 10px; padding: 10px 14px; cursor:pointer; font-weight:600; }
    .primary { background:#2563eb; color:white; }
    .warn { background:#ef4444; color:white; }
  </style>
</head>
<body>
  <h1>하루 2문장 중국어 학습</h1>
  <p class="muted">중국어 초보자를 위한 웹앱입니다. 매일 2문장만 학습합니다.</p>

  <div class="row">
    <button class="primary" onclick="refreshData()">새로고침</button>
    <button class="warn" onclick="resetProgress()">학습 초기화</button>
  </div>

  <div class="card" id="status">불러오는 중...</div>
  <div id="sentences"></div>

<script>
async function refreshData() {
  const statusRes = await fetch('/api/status');
  const status = await statusRes.json();
  document.getElementById('status').innerHTML = `
    <div><b>${status.day}일차 학습</b></div>
    <div class="muted">시작일: ${status.start_date} / 완료: ${status.learned}문장 / 남은 문장: ${status.remaining}</div>
  `;

  const todayRes = await fetch('/api/today');
  const payload = await todayRes.json();
  const container = document.getElementById('sentences');
  if (payload.completed) {
    container.innerHTML = '<div class="card"><b>축하합니다! 1000문장을 모두 학습했습니다 🎉</b></div>';
    return;
  }

  container.innerHTML = payload.sentences.map(s => `
    <div class="card">
      <div class="label">#${s.id}</div>
      <div class="label">중국어</div><div class="value">${s.hanzi}</div>
      <div class="label">병음</div><div>${s.pinyin}</div>
      <div class="label">한국식 발음</div><div>${s.korean_pron}</div>
      <div class="label">뜻</div><div>${s.korean}</div>
    </div>
  `).join('');
}

async function resetProgress() {
  await fetch('/api/reset', { method: 'POST' });
  await refreshData();
  alert('학습 시작일이 오늘로 초기화되었습니다.');
}

refreshData();
</script>
</body>
</html>
"""


def load_sentences() -> list[dict]:
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"문장 데이터 파일이 없습니다: {DATA_FILE}")
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def load_progress() -> dict:
    if PROGRESS_FILE.exists():
        return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
    progress = {"start_date": dt.date.today().isoformat()}
    save_progress(progress)
    return progress


def save_progress(progress: dict) -> None:
    PROGRESS_FILE.write_text(json.dumps(progress, ensure_ascii=False, indent=2), encoding="utf-8")


def day_index(progress: dict) -> int:
    start = dt.date.fromisoformat(progress["start_date"])
    return max(0, (dt.date.today() - start).days)


def daily_payload() -> dict:
    sentences = load_sentences()
    progress = load_progress()
    d_index = day_index(progress)
    start = d_index * DAILY_SENTENCES
    today = sentences[start : start + DAILY_SENTENCES]
    return {
        "day": d_index + 1,
        "completed": len(today) == 0,
        "sentences": today,
        "total": len(sentences),
    }


def status_payload() -> dict:
    sentences = load_sentences()
    progress = load_progress()
    d_index = day_index(progress)
    learned = min(len(sentences), d_index * DAILY_SENTENCES)
    return {
        "start_date": progress["start_date"],
        "day": d_index + 1,
        "learned": learned,
        "remaining": max(0, len(sentences) - learned),
    }


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, body: str, ctype: str = "application/json; charset=utf-8") -> None:
        encoded = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def do_GET(self) -> None:
        if self.path == "/":
            self._send(HTTPStatus.OK, HTML, "text/html; charset=utf-8")
            return
        if self.path == "/api/today":
            self._send(HTTPStatus.OK, json.dumps(daily_payload(), ensure_ascii=False))
            return
        if self.path == "/api/status":
            self._send(HTTPStatus.OK, json.dumps(status_payload(), ensure_ascii=False))
            return
        self._send(HTTPStatus.NOT_FOUND, json.dumps({"error": "not found"}, ensure_ascii=False))

    def do_POST(self) -> None:
        if self.path == "/api/reset":
            save_progress({"start_date": dt.date.today().isoformat()})
            self._send(HTTPStatus.OK, json.dumps({"ok": True}, ensure_ascii=False))
            return
        self._send(HTTPStatus.NOT_FOUND, json.dumps({"error": "not found"}, ensure_ascii=False))


def main() -> None:
    server = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)
    print("웹앱 실행: http://localhost:8000")
    server.serve_forever()


if __name__ == "__main__":
    main()
