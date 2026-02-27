#!/usr/bin/env python3
"""하루 2문장 중국어 학습 프로그램."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "sentences_1000.json"
PROGRESS_FILE = Path.home() / ".chinese_daily_progress.json"
DAILY_SENTENCES = 2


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


def get_daily_slice(sentences: list[dict], d_index: int) -> list[dict]:
    start = d_index * DAILY_SENTENCES
    end = start + DAILY_SENTENCES
    return sentences[start:end]


def print_sentences(today: list[dict], d_index: int, total: int) -> None:
    print("\n=== 오늘의 중국어 2문장 학습 ===")
    print(f"학습 {d_index + 1}일차 | 전체 1000문장 중 {d_index * DAILY_SENTENCES + 1}~{min((d_index + 1) * DAILY_SENTENCES, total)}번")
    print("\n[학습 방법]")
    print("1) 한자를 큰 소리로 3회 읽기")
    print("2) 병음을 보며 정확한 발음 따라하기")
    print("3) 한국어 뜻을 보고 문장 의미 연결하기")

    for item in today:
        print(f"\n#{item['id']}")
        print(f"중국어 : {item['hanzi']}")
        print(f"병음   : {item['pinyin']}")
        print(f"한국식 발음: {item['korean_pron']}")
        print(f"뜻     : {item['korean']}")


def cmd_today() -> None:
    sentences = load_sentences()
    progress = load_progress()
    d_index = day_index(progress)
    today = get_daily_slice(sentences, d_index)

    if not today:
        print("축하합니다! 1000문장을 모두 학습했습니다 🎉")
        return

    print_sentences(today, d_index, len(sentences))


def cmd_reset() -> None:
    progress = {"start_date": dt.date.today().isoformat()}
    save_progress(progress)
    print("학습 진도가 오늘 기준으로 초기화되었습니다.")


def cmd_status() -> None:
    sentences = load_sentences()
    progress = load_progress()
    d_index = day_index(progress)
    learned = min(len(sentences), d_index * DAILY_SENTENCES)
    remaining = max(0, len(sentences) - learned)
    print("\n=== 학습 현황 ===")
    print(f"시작일: {progress['start_date']}")
    print(f"오늘은 {d_index + 1}일차입니다.")
    print(f"학습 완료 문장 수: {learned}")
    print(f"남은 문장 수: {remaining}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="중국어 초보자를 위한 하루 2문장 학습기")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("today", help="오늘의 2문장 보기")
    sub.add_parser("status", help="학습 상태 보기")
    sub.add_parser("reset", help="학습 시작일 초기화")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command in (None, "today"):
        cmd_today()
    elif args.command == "status":
        cmd_status()
    elif args.command == "reset":
        cmd_reset()


if __name__ == "__main__":
    main()
