#!/usr/bin/env python3
"""
静态配置、随机 n/k 的数据生成器，输出到标准输出（stdout）。
输出格式：
第一行: n k
接下来 n 行：每行一个非负整数

在顶部修改常量即可控制范围/分布/可复现性。
"""
import random
import sys

# ----------------- 静态配置（在这里修改） -----------------
N_MIN = 5        # n 的最小值（包含）
N_MAX = 10       # n 的最大值（包含）

K_MIN = 1        # k 的最小值（包含）
K_MAX = 10        # k 的最大值（包含）

MIN_VALUE = 0     # 元素最小值（非负）
MAX_VALUE = 10   # 元素最大值

DIST = "uniform"  # 分布: "uniform" / "skewed" / "normal" / "sparse"

SEED = None       # 随机种子；设为 None 则每次不同，设整数则可复现
# ----------------------------------------------------------

def gen_uniform(n, lo, hi):
    return [random.randint(lo, hi) for _ in range(n)]

def gen_skewed(n, lo, hi):
    out = []
    for _ in range(n):
        v = sum(random.uniform(lo, hi) for _ in range(3)) / 3.0
        t = (v - lo) / max(1.0, (hi - lo))
        t = t * t
        val = lo + int(t * (hi - lo) + 0.5)
        out.append(val)
    return out

def gen_normal(n, lo, hi):
    mu = (lo + hi) / 2.0
    sigma = (hi - lo) / 6.0 if (hi - lo) > 0 else 1.0
    arr = []
    for _ in range(n):
        v = int(round(random.gauss(mu, sigma)))
        v = max(lo, min(hi, v))
        arr.append(v)
    return arr

def gen_many_zeros(n, lo, hi, zero_prob=0.75):
    arr = []
    for _ in range(n):
        if random.random() < zero_prob:
            arr.append(0)
        else:
            arr.append(random.randint(max(lo, 1), hi))
    return arr

def generate(n, lo, hi, dist):
    if dist == "uniform":
        return gen_uniform(n, lo, hi)
    if dist == "skewed":
        return gen_skewed(n, lo, hi)
    if dist == "normal":
        return gen_normal(n, lo, hi)
    if dist == "sparse":
        return gen_many_zeros(n, lo, hi)
    return gen_uniform(n, lo, hi)

def pick_n_k():
    if N_MIN > N_MAX:
        raise SystemExit("配置错误：N_MIN 必须 <= N_MAX")
    if K_MIN > K_MAX:
        raise SystemExit("配置错误：K_MIN 必须 <= K_MAX")

    n = random.randint(N_MIN, N_MAX)
    k_low = max(0, K_MIN)
    k_high = min(K_MAX, n)
    if k_low > k_high:
        k = random.randint(0, n)
    else:
        k = random.randint(k_low, k_high)
    return n, k

def main():
    if MIN_VALUE < 0:
        raise SystemExit("MIN_VALUE 必须 >= 0")
    if MAX_VALUE < MIN_VALUE:
        raise SystemExit("MAX_VALUE 必须 >= MIN_VALUE")

    random.seed(SEED)

    n, k = pick_n_k()
    arr = generate(n, MIN_VALUE, MAX_VALUE, DIST)

    # 只输出符合题目格式的内容到 stdout（第一行 n k，接下来 n 行每行一个数）
    out_lines = [f"{n} {k}"]
    out_lines += [str(v) for v in arr]
    sys.stdout.write("\n".join(out_lines) + "\n")

if __name__ == "__main__":
    main()
