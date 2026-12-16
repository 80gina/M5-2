"""used_memory(키와 값의 바이트)와 파이썬이 실제로 쓰는 메모리를 비교한다. 실행: python scripts/measure_overhead.py"""
import sys
import tracemalloc
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from store import Store


def measure(count, value_length, with_ttl):
    tracemalloc.start()
    store = Store()
    for i in range(count):
        key = f"k{i:06d}"
        store.set(key, "v" * value_length + str(i % 10))
        if with_ttl:
            store.expire(key, 3600)
    real, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return store.used_memory, real


print("| 키 수 | 값 길이 | 만료 | used_memory | 실제 할당 | 배수 | 키당 추가분 |")
print("| --- | --- | --- | --- | --- | --- | --- |")
for length in (1, 100, 1000):
    for with_ttl in (False, True):
        used, real = measure(10000, length, with_ttl)
        print(f"| 10000 | {length + 1} | {'있음' if with_ttl else '없음'} | {used} | {real} | "
              f"{real / used:.1f} | {(real - used) / 10000:.0f} |")
