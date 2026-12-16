"""상한 유지 확인: 사용량이 상한 이하인지, 제거 수가 실제와 같은지. 실행: python scripts/verify_limit.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from store import Store, byte_size

store = Store()
store.set_maxmemory(20)
print("상한 20")
print("| 순서 | 저장 | 크기 | 사용량 | 남은 키 | 이번에 비운 키 |")
print("| --- | --- | --- | --- | --- | --- |")
pairs = [("color", "red"), ("fruit", "apple"), ("city", "seoul"), ("pet", "cat"), ("drink", "tea"), ("sea", "blue")]
alive = []
gone = []
for number, (key, value) in enumerate(pairs, start=1):
    store.set(key, value)
    alive.append(key)
    removed = [k for k in alive if not store.exists(k)]
    alive = [k for k in alive if store.exists(k)]
    gone += removed
    print(f"| {number} | {key}={value} | {byte_size(key, value)} | {store.used_memory} | "
          f"{', '.join(alive)} | {', '.join(removed) or '-'} |")
total = sum(store.records.get(k).size for k in alive)
print(f"실제로 사라진 키 {len(gone)}건, evicted_keys {store.evicted_keys}, 일치: {len(gone) == store.evicted_keys}")
print(f"남은 키를 직접 더한 값 {total}, used_memory {store.used_memory}, 일치: {total == store.used_memory}")
