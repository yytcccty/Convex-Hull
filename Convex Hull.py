import random
import math
import matplotlib.pyplot as plt
import time


# ---------- 数据结构 ----------
class node:
    def __init__(self):
        self.x = random.random()
        self.y = random.random()


# ---------- 通用几何函数 ----------
def cross(o, a, b):
    return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x)


def left_turn(o, a, b):
    return cross(o, a, b) > 0


def dist_sq(a, b):
    return (a.x - b.x) ** 2 + (a.y - b.y) ** 2


# ---------- 小规模子集的凸包 ----------
def simple_hull(pts):
    pts = sorted(pts, key=lambda p: (p.x, p.y))
    if len(pts) <= 1:
        return pts
    if len(pts) == 2:
        return pts
    if cross(pts[0], pts[1], pts[2]) > 0:
        return [pts[0], pts[1], pts[2]]
    else:
        return [pts[0], pts[2], pts[1]]


# ---------- 1. Graham Scan (已修复) ----------
def graham_scan(points):
    if len(points) <= 3:
        return simple_hull(points)

    # ★ 改动：起始点取 x 最小，其次 y 最小
    pivot = min(points, key=lambda p: (p.x, p.y))

    # ★ 修复：将 pivot 与其余点剥离，避免出现极角为负导致 pivot 不在排序第一位的 bug
    others = [p for p in points if p is not pivot]
    if not others:
        return [pivot]

    def sort_key(p):
        return (math.atan2(p.y - pivot.y, p.x - pivot.x), dist_sq(pivot, p))

    # 只对剩余的点进行极角排序
    sorted_pts = sorted(others, key=sort_key)

    # ★ 修复：手动将 pivot 置于栈底作为起点
    stack = [pivot, sorted_pts[0]]
    for p in sorted_pts[1:]:
        while len(stack) >= 2 and not left_turn(stack[-2], stack[-1], p):
            stack.pop()
        stack.append(p)
    return stack


# ---------- 2. Jarvis March ----------
def jarvis_march(points):
    if len(points) <= 3:
        return simple_hull(points)

    # ★ 改动：起始点取 x 最小，其次 y 最小
    start = min(points, key=lambda p: (p.x, p.y))

    hull, cur = [], start
    while True:
        hull.append(cur)
        candidate = next(p for p in points if p is not cur)
        for p in points:
            if p is cur or p is candidate:
                continue
            if cross(cur, candidate, p) < 0:
                candidate = p
        cur = candidate
        if cur is start:
            break
    return hull


# ---------- 3. Divide and Conquer ----------
def divide_and_conquer(points):
    pts_sorted = sorted(points, key=lambda p: (p.x, p.y))

    def solve(pts):
        if len(pts) <= 3:
            return simple_hull(pts)
        mid = len(pts) // 2
        return merge(solve(pts[:mid]), solve(pts[mid:]))

    def merge(L, R):
        li = max(range(len(L)), key=lambda i: (L[i].x, L[i].y))
        ri = min(range(len(R)), key=lambda i: (R[i].x, R[i].y))

        # 找上切线
        a, b = li, ri
        while True:
            changed = False
            if cross(L[a], R[b], L[(a + 1) % len(L)]) > 0:
                a = (a + 1) % len(L)
                changed = True
            if cross(L[a], R[b], R[(b - 1) % len(R)]) > 0:
                b = (b - 1) % len(R)
                changed = True
            if not changed:
                break
        upper_a, upper_b = a, b

        # 找下切线
        a, b = li, ri
        while True:
            changed = False
            if cross(L[a], R[b], L[(a - 1) % len(L)]) < 0:
                a = (a - 1) % len(L)
                changed = True
            if cross(L[a], R[b], R[(b + 1) % len(R)]) < 0:
                b = (b + 1) % len(R)
                changed = True
            if not changed:
                break
        lower_a, lower_b = a, b

        # 拼接
        result = []
        i = upper_a
        while True:
            result.append(L[i])
            if i == lower_a:
                break
            i = (i + 1) % len(L)
        i = lower_b
        while True:
            result.append(R[i])
            if i == upper_b:
                break
            i = (i + 1) % len(R)
        return result

    return solve(pts_sorted)


# ---------- 耗时测量辅助函数 ----------
def benchmark(func, points, repeat=100):
    start = time.perf_counter()
    for _ in range(repeat):
        func(points)
    end = time.perf_counter()
    return (end - start) / repeat * 1000


# ---------- 画图（带顺序标注 + 时间显示） ----------
def plot_results(points, algorithms, title_prefix=""):
    n = len(algorithms)
    fig, axes = plt.subplots(1, n, figsize=(6 * n, 6))
    if n == 1:
        axes = [axes]

    xs_all = [p.x for p in points]
    ys_all = [p.y for p in points]

    for ax, (name, func) in zip(axes, algorithms):
        avg_time = benchmark(func, points, repeat=100)
        hull = func(points)

        ax.scatter(xs_all, ys_all, c='royalblue', s=35,
                   alpha=0.8, zorder=3, label='Points')

        hx = [p.x for p in hull] + [hull[0].x]
        hy = [p.y for p in hull] + [hull[0].y]
        ax.plot(hx, hy, 'r-o', lw=2, ms=8, zorder=4,
                label=f'Hull ({len(hull)} vertices)')

        for i, p in enumerate(hull):
            color = 'green' if i == 0 else 'darkred'
            ax.annotate(str(i), (p.x, p.y),
                        textcoords="offset points",
                        xytext=(8, 8),
                        fontsize=12, color=color,
                        fontweight='bold', zorder=5)

        ax.set_title(f"{title_prefix}{name}\nAvg Time: {avg_time:.3f} ms")
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_xlim([-0.1, 1.1])
        ax.set_ylim([-0.1, 1.1])
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.legend(loc='best')

    plt.tight_layout()
    plt.show()


# ---------- 主程序 ----------
if __name__ == '__main__':
    random.seed(45)
    n = 20
    points = [node() for _ in range(n)]

    algorithms = [
        ("Graham Scan", graham_scan),
        ("Jarvis March", jarvis_march),
        ("Divide & Conquer", divide_and_conquer),
    ]

    print(f"=== 小样本测试 (n = {n}) ===")
    for name, func in algorithms:
        hull = func(points)
        avg_t = benchmark(func, points, repeat=100)
        print(f"{name:18s}: {len(hull):2d} 个顶点 | 平均耗时: {avg_t:.4f} ms")

    print("\n=== 大样本性能测试 (n = 5000, repeat=5) ===")
    large_points = [node() for _ in range(5000)]
    for name, func in algorithms:
        avg_t = benchmark(func, large_points, repeat=5)
        print(f"{name:18s}: 平均耗时 {avg_t:8.2f} ms")

    plot_results(points, algorithms)
