import numpy as np
import matplotlib.pyplot as plt


def regular_pentagon_leftmost_as_1(radius=1.0):
    """
    生成正五边形，强制让最左边的点为编号1，
    然后按逆时针方向依次为 2,3,4,5
    """
    # 先生成标准正五边形（从正上方开始）
    angles = np.linspace(np.pi / 2, np.pi / 2 + 2 * np.pi, 5, endpoint=False)
    points = np.column_stack([np.cos(angles), np.sin(angles)]) * radius

    # 找到最左边的点（x最小，平局取y最小）
    leftmost_idx = np.lexsort((points[:, 1], points[:, 0]))[0]

    # 把最左边的点旋转到索引0的位置，并保持逆时针顺序
    points = np.roll(points, -leftmost_idx, axis=0)

    # 现在 points[0] 是最左边的点 → 编号1
    # points[1] → 2, points[2] → 3, ... 逆时针
    return points


def draw_polygon_with_arrows(ax, points, order, title, color='steelblue'):
    """按给定顺序连接点，并画箭头表示方向"""
    pts = points[order]
    n = len(pts)

    # 画点和编号（编号从1开始）
    ax.scatter(points[:, 0], points[:, 1], s=90, c='black', zorder=5)
    for i, (x, y) in enumerate(points):
        # 编号 = i+1
        offset = 1.18
        ax.text(x * offset, y * offset, str(i + 1),
                fontsize=13, ha='center', va='center', fontweight='bold')

    # 画带箭头的边
    for i in range(n):
        p1 = pts[i]
        p2 = pts[(i + 1) % n]
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=color, lw=2.2, zorder=3)

        # 箭头
        mid = (p1 + p2) / 2
        direction = p2 - p1
        direction = direction / np.linalg.norm(direction) * 0.13
        ax.annotate('',
                    xy=mid + direction * 0.35,
                    xytext=mid - direction * 0.35,
                    arrowprops=dict(arrowstyle='->', color=color, lw=1.8),
                    zorder=4)

    ax.set_title(title, fontsize=13, pad=12)
    ax.set_aspect('equal')
    ax.axis('off')
    lim = 1.45
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)


# ==================== 主程序 ====================
points = regular_pentagon_leftmost_as_1(radius=1.0)

# 正确顺序：1→2→3→4→5→1（数组下标 0→1→2→3→4）
sorted_order = [0, 1, 2, 3, 4]

# 五角星顺序：1→3→5→2→4→1（下标 0→2→4→1→3）
star_order = [0, 2, 4, 1, 3]

fig, axes = plt.subplots(1, 2, figsize=(11, 5.5))

draw_polygon_with_arrows(
    axes[0], points, sorted_order,
    "After polar-angle sorting\n(Correct convex hull)",
    color='steelblue'
)

draw_polygon_with_arrows(
    axes[1], points, star_order,
    "Without proper sorting\n(Self-intersecting star)",
    color='crimson'
)

plt.suptitle("Why sorting matters in Graham Scan", fontsize=15, y=1.02)
plt.tight_layout()
plt.show()
