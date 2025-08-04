import argparse
import random
import sys

def parse_args():
    p = argparse.ArgumentParser(description="生成 CF1271D Portals 随机测试数据")
    p.add_argument("--n", type=int, default=10, help="城堡数量 (1 ≤ n ≤ 5000)")
    p.add_argument("--m", type=int, default=20, help="传送门数量 (0 ≤ m ≤ min(n(n-1)/2, 3e5))")
    p.add_argument("--k", type=int, default=5, help="初始战士数量 (0 ≤ k ≤ 5000)")
    p.add_argument("--max_a", type=int, default=10, help="每个 a_i 的最大值 (≥0)")
    p.add_argument("--max_b", type=int, default=10, help="每个 b_i 的最大值 (≥0)")
    p.add_argument("--max_c", type=int, default=20, help="每个 c_i 的最大值 (≥0)")
    p.add_argument("--total_warrior_cap", type=int, default=5000,
                   help="保证 k + sum b_i ≤ 这个值 (题目隐含上限 5000)")
    p.add_argument("--seed", type=int, default=None, help="随机种子（可选）")
    p.add_argument("--force_feasible", action="store_true",
                   help="尝试调整 b_i 使得最后能攻占所有城堡（即不会因兵力不足失败），不保证完全成功")
    return p.parse_args()

def main():
    args = parse_args()
    if args.seed is not None:
        random.seed(args.seed)

    n = args.n
    # cap m to allowed maximum
    max_possible_m = min(n*(n-1)//2, 300_000)
    m = min(args.m, max_possible_m)

    k = args.k
    if k < 0:
        k = 0

    # Generate a_i, b_i, c_i
    a = [random.randint(0, args.max_a) for _ in range(n)]
    b = [random.randint(0, args.max_b) for _ in range(n)]
    c = [random.randint(0, args.max_c) for _ in range(n)]

    # Optionally adjust b to satisfy warrior cap: k + sum b_i <= cap
    total_b = sum(b)
    if k + total_b > args.total_warrior_cap:
        # scale down b_i proportionally (with floor) then fix by random decrement
        excess = k + total_b - args.total_warrior_cap
        # naive: randomly subtract 1 from some b_i until constraint holds
        indices = list(range(n))
        random.shuffle(indices)
        idx = 0
        while excess > 0 and idx < len(indices):
            i = indices[idx]
            if b[i] > 0:
                b[i] -= 1
                excess -= 1
            else:
                idx += 1
            if idx == len(indices) and excess > 0:
                # restart if needed
                random.shuffle(indices)
                idx = 0

    # If force_feasible, try to ensure accumulating enough warriors to meet all a_i thresholds
    if args.force_feasible:
        # simple greedy: ensure prefix sums allow conquering next castle
        current = k
        for i in range(n):
            need = a[i]
            if current < need:
                # increase b earlier to compensate (if possible)
                # fallback: bump current to need by artificially increasing b[i] (if cap allows)
                delta = need - current
                # Try to add to b[i] (since we can recruit after conquering i)
                b[i] = max(b[i], delta)
            # after conquering i, recruit
            current = current - need + b[i]
        # final cap adjust again
        total_b = sum(b)
        if k + total_b > args.total_warrior_cap:
            # trim down largest b's
            overshoot = k + total_b - args.total_warrior_cap
            order = sorted(range(n), key=lambda x: b[x], reverse=True)
            for i in order:
                if overshoot <= 0:
                    break
                reduction = min(b[i], overshoot)
                b[i] -= reduction
                overshoot -= reduction

    # Build edges: need m distinct pairs with u>v
    possible_pairs = []
    # If m is large relative to n^2, avoid memory blow: sample on the fly
    if m > n * 10:
        # Use reservoir-like approach: generate all possible u>v as tuple indices but sample without storing full list
        # Here we fallback to generating list if feasible
        if n*(n-1)//2 <= 1_000_000:
            for u in range(1, n+1):
                for v in range(1, u):
                    possible_pairs.append( (u, v) )
            edges = random.sample(possible_pairs, m)
        else:
            # generate by rejection sampling
            edges = set()
            attempts = 0
            while len(edges) < m:
                u = random.randint(2, n)
                v = random.randint(1, u-1)
                if (u, v) not in edges:
                    edges.add((u, v))
                attempts += 1
                if attempts > m * 10 and len(edges) < m:
                    # fallback: reduce m to current size to avoid infinite loop
                    break
            edges = list(edges)
    else:
        # small m: build full list then sample
        for u in range(1, n+1):
            for v in range(1, u):
                possible_pairs.append( (u, v) )
        if m > len(possible_pairs):
            m = len(possible_pairs)
        edges = random.sample(possible_pairs, m)

    # Final check if it's possible to fail early: simple simulation to see if conquering all is viable
    def can_conquer_all():
        army = k
        for i in range(n):
            if army < a[i]:
                return False
            army = army - a[i] + b[i]
        return True

    if not can_conquer_all():
        # warn to stderr
        print("# Warning: 当前参数下可能无法攻占所有城堡（兵力不足）。输出仍然有效。", file=sys.stderr)

    # Output
    print(n, len(edges), k)
    for ai, bi, ci in zip(a, b, c):
        print(ai, bi, ci)
    for u, v in edges:
        print(u, v)

if __name__ == "__main__":
    main()
