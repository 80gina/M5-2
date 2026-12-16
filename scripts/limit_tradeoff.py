"""상한을 낮출 때 얻는 것과 잃는 것, LFU의 선형 탐색 시간. 실행: python scripts/limit_tradeoff.py"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from store import Store

print("### 키 100개(1,000바이트)를 넣고 상한을 정한 뒤, 100개를 모두 다시 읽으면")
print("maxmemory | 남은 키 | 사용 바이트 | 비운 키 | 다시 읽기 성공률")
for limit in (0, 800, 500, 200):
    store = Store()
    for i in range(100):
        store.set(f"k{i:03d}", "v" * 6)
    store.set_maxmemory(limit)
    hits = sum(store.get(f"k{i:03d}") is not None for i in range(100))
    print(f"{limit or '무제한'} | {store.size()} | {store.used_memory} | {store.evicted_keys} | {hits}%")
store.set_maxmemory(0)
print(f"상한을 다시 풀어도 남은 키: {store.size()} (비운 키는 돌아오지 않음)")

print("\n### 비울 키 하나를 고르는 시간 (µs)")
print("키 수 | LRU | LFU")
for n in (100, 1000, 10000):
    store = Store()
    for i in range(n):
        store.set(f"k{i}", "v")
    row = []
    for policy in ("lru", "lfu"):
        store.policy = policy
        start = time.perf_counter()
        for _ in range(20):
            store.victim(None)
        row.append((time.perf_counter() - start) / 20 * 1e6)
    print(f"{n} | {row[0]:.2f} | {row[1]:.0f}")
