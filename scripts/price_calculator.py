#!/usr/bin/env python3
"""接单报价计算器: ppt/resume/excel/copywriting"""
import argparse

BASE = {"ppt": 59, "resume": 29.9, "excel": 39, "copywriting": 29}
PER_UNIT = {"ppt": 6, "resume": 0, "excel": 10, "copywriting": 29}

def price(kind, units, rush=False):
    total = BASE[kind] + max(0, units - 1) * PER_UNIT[kind] if kind != "ppt" else BASE[kind] + max(0, units - 10) * PER_UNIT[kind]
    if rush:
        total *= 1.5
    return round(total, 1)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("kind", choices=BASE)
    p.add_argument("units", type=int)
    p.add_argument("--rush", action="store_true")
    a = p.parse_args()
    print(f"{a.kind} x{a.units}{' 急单' if a.rush else ''}: ¥{price(a.kind, a.units, a.rush)}")
