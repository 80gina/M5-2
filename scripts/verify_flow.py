"""평가 보완 확인: 상한 0, OOM 앞뒤의 사용량, 비운 순서, TTL 반환값별 예시. 실행: python scripts/verify_flow.py"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from main import PROMPT, execute, split_words
from store import Store


def run(store, *lines):
    for line in lines:
        print(PROMPT + line)
        print(execute(store, split_words(line)))


print("## A. 상한 0(무제한)")
run(Store(), "CONFIG SET maxmemory 0", "SET color red", "SET fruit apple", "SET city seoul", "INFO memory", "DBSIZE")

print("## B. 상한 20: 비우기와 OOM이 한 흐름")
store = Store()
run(store, "CONFIG SET maxmemory 20", "SET color red", "SET fruit apple", "INFO memory",
    "SET city seoul", "INFO memory", "SET note this-value-is-longer-than-the-cap", "INFO memory", "KEYS")

print("## C. TTL 반환값마다 예시 두 개")
store = Store()
run(store, "SET city seoul", "SET fruit apple", "SET pet cat", "SET drink tea",
    "EXPIRE city 60", "EXPIRE fruit 5", "TTL city", "TTL fruit",
    "TTL pet", "TTL drink", "TTL none", "EXPIRE drink 1")
print("(2초 대기)")
time.sleep(2)
run(store, "TTL drink", "GET drink", "TTL fruit")
