"""LRU와 LFU를 같은 조건(같은 상한, 같은 요청 순서)에서 비교한다. 실행: python scripts/compare_policy.py

요청은 "읽어 보고, 없으면 저장"이다. 키와 값은 4바이트로 모두 같은 크기다.
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from store import Store


def run(policy, requests, limit):
    store = Store()
    store.policy = policy
    store.set_maxmemory(limit)
    hits = 0
    for key in requests:
        if store.get(key) is None:
            store.set(key, "v")
        else:
            hits += 1
    return hits / len(requests) * 100


def hot_keys(rng):
    """인기 키 5개(70%)와 가끔 쓰는 키 200개(30%)."""
    return [f"h{rng.randrange(5):02d}" if rng.random() < 0.7 else f"{rng.randrange(200):03d}"
            for _ in range(5000)]


def changing_keys(rng):
    """500번마다 인기 키 묶음이 통째로 바뀐다."""
    return [f"{i // 500}{rng.randrange(8):02d}" for i in range(5000)]


def uniform_keys(rng):
    """40개를 고르게 쓴다."""
    return [f"{rng.randrange(40):03d}" for _ in range(5000)]


LIMIT = 40  # 4바이트 × 10개
print("| 요청 모양 | LRU 적중률 | LFU 적중률 |")
print("| --- | --- | --- |")
for name, make in (("인기 키가 고정", hot_keys), ("인기 키가 바뀜", changing_keys), ("고르게 사용", uniform_keys)):
    requests = make(random.Random(1))
    print(f"| {name} | {run('lru', requests, LIMIT):.1f}% | {run('lfu', requests, LIMIT):.1f}% |")
