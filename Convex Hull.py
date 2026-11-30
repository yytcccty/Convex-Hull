import random
import math
import matplotlib.pyplot as plt
import time


class node:
    def __init__(self):
        self.x = random.random()
        self.y = random.random()


def cross(o, a, b):
    return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x)


def left_turn(o, a, b):
    return cross(o, a, b) > 0


def dist_sq(a, b):
    return (a.x - b.x) ** 2 + (a.y - b.y) ** 2


def graham_scan(points):
    pivot = min(points, key=lambda p: (p.x, p.y))

    others = [p for p in points if p is not pivot]
    if not others:
        return [pivot]

    def sort_key(p):
        return (math.atan2(p.y - pivot.y, p.x - pivot.x), dist_sq(pivot, p))

    sorted_pts = sorted(others, key=sort_key)

    stack = [pivot, sorted_pts[0]]
    for p in sorted_pts[1:]:
        while len(stack) >= 2 and not left_turn(stack[-2], stack[-1], p):
            stack.pop()
        stack.append(p)
    return stack


def jarvis_march(points):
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


def benchmark(func, points, repeat=100):
    start = time.perf_counter()
    for _ in range(repeat):
        func(points)
    end = time.perf_counter()
    return (end - start) / repeat * 1000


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


if __name__ == '__main__':
    random.seed(97)
    n = 20
    points = [node() for _ in range(n)]

    algorithms = [
        ("Graham Scan", graham_scan),
        ("Jarvis March", jarvis_march),
        # ("Divide & Conquer", divide_and_conquer),
    ]

    print(f"=== Small scale test (n = {n}) ===")
    for name, func in algorithms:
        hull = func(points)
        avg_t = benchmark(func, points, repeat=100)
        print(f"{name:18s}: {len(hull):2d} vertices | Avg time: {avg_t:.4f} ms")

    print("\n=== Large scale test (n = 5000, repeat=10) ===")
    large_points = [node() for _ in range(5000)]
    for name, func in algorithms:
        avg_t = benchmark(func, large_points, repeat=10)
        print(f"{name:18s}: Avg time {avg_t:8.2f} ms")

    plot_results(points, algorithms)
