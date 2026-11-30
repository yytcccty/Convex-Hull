import matplotlib.pyplot as plt
import numpy as np

# 点的坐标（尽量还原原图的相对位置）
c1 = np.array([0.0, 0.0])      # 原点
pi = np.array([3.5, 1.2])      # 右边的点
pj = np.array([2.0, 2.2])      # 中间的点
pk = np.array([1.8, 3.8])      # 最上面的点

fig, ax = plt.subplots(figsize=(6, 6))

# 画实线：c1 → pi → pj → c1（形成三角形）
ax.plot([c1[0], pi[0]], [c1[1], pi[1]], 'k-', lw=1.8, zorder=3)
ax.plot([pi[0], pj[0]], [pi[1], pj[1]], 'k-', lw=1.8, zorder=3)
ax.plot([pj[0], c1[0]], [pj[1], c1[1]], 'k-', lw=1.8, zorder=3)

# 画虚线：c1 → pk、pk → pj、pk → pi
ax.plot([c1[0], pk[0]], [c1[1], pk[1]], 'k--', lw=1.3, zorder=2)
ax.plot([pk[0], pj[0]], [pk[1], pj[1]], 'k--', lw=1.3, zorder=2)
ax.plot([pk[0], pi[0]], [pk[1], pi[1]], 'k--', lw=1.3, zorder=2)

# 画点
points = [c1, pi, pj, pk]
labels = [r'$c_1$', r"$p'_i$", r"$p'_j$", r"$p'_k$"]
offsets = [(-0.25, -0.25), (0.15, -0.15), (0.15, 0.1), (-0.15, 0.2)]

for p, label, offset in zip(points, labels, offsets):
    ax.plot(p[0], p[1], 'ko', markersize=8, zorder=5)
    ax.text(p[0] + offset[0], p[1] + offset[1], label,
            fontsize=14, ha='center', va='center')

# 设置坐标轴
ax.set_aspect('equal')
ax.axis('off')
ax.set_xlim(-0.6, 4.2)
ax.set_ylim(-0.6, 4.5)

plt.tight_layout()
plt.show()
