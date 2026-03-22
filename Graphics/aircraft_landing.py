import matplotlib
matplotlib.use('Agg')
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

fig = plt.figure(figsize=(14, 10), facecolor='#05050d')
ax = fig.add_subplot(111, projection='3d', facecolor='#05050d')

# ── CYCLONE ───────────────────────────────────────────────────────────────────
# Darker warm palette: deep reds, burnt oranges, dark amber
dark_warm = [
    '#ffcc44', '#ffaa00', '#ff8800', '#ff6600',
    '#ee4400', '#cc2200', '#aa1100', '#881100',
    '#660000', '#440000', '#330000', '#220000',
]

theta = np.linspace(0, 10 * np.pi, 600)
n_layers = 22
for i, layer in enumerate(np.linspace(0, 1, n_layers)):
    r = 22 * (1 - layer * 0.05)      # nearly uniform radius top to bottom
    z = layer * 16
    x = r * np.cos(theta) * np.exp(-theta / 35)
    y = r * np.sin(theta) * np.exp(-theta / 35)
    color = dark_warm[int(layer * (len(dark_warm) - 1))]
    lw = 2.4 - layer * 1.1
    ax.plot(x, y, z, color=color, alpha=0.75 - layer * 0.3, linewidth=lw)

# Outer wispy base rings
for band_r, band_a in [(23, 0.18), (26, 0.10), (29, 0.06)]:
    btheta = np.linspace(0, 2 * np.pi, 200)
    ax.plot(band_r * np.cos(btheta), band_r * np.sin(btheta),
            np.zeros(200), color='#cc4400', alpha=band_a, linewidth=1)

# Eye — dark glowing column
eye_z = np.linspace(0, 16, 60)
for eye_r_val, eye_col, eye_a in [(0.9, '#ffcc44', 0.65), (1.8, '#aa2200', 0.25)]:
    eye_r = eye_r_val + 0.2 * np.sin(eye_z * 2)
    ang = np.linspace(0, 2 * np.pi, 60)
    ax.plot(eye_r * np.cos(ang), eye_r * np.sin(ang),
            eye_z, color=eye_col, alpha=eye_a, linewidth=1.4)

# ── AIRCRAFT TRAJECTORY — landing approach near the cyclone ──────────────────
# Comes from high altitude far away, descends steeply and lands just beside
# the cyclone edge (~25 units out on the y axis)
t = np.linspace(0, 1, 400)

p0 = np.array([-30, -30, 18])   # high up, far away
p1 = np.array([-10, -28, 14])   # start descending
p2 = np.array([10,  -26,  6])   # getting close, still descending
p3 = np.array([20,  -24,  0])   # touchdown just beside the cyclone

traj_pts = (
    (1-t)**3 * p0[:, None] +
    3*(1-t)**2*t * p1[:, None] +
    3*(1-t)*t**2 * p2[:, None] +
    t**3 * p3[:, None]
)
traj_x, traj_y, traj_z = traj_pts[0], traj_pts[1], traj_pts[2]

# Draw trajectory
n = len(t)
for j in range(n - 1):
    frac = j / n
    color = plt.cm.YlOrRd(0.15 + frac * 0.75)
    ax.plot(traj_x[j:j+2], traj_y[j:j+2], traj_z[j:j+2],
            color=color, alpha=0.85, linewidth=2)

# Dashed ground shadow
ax.plot(traj_x, traj_y, np.zeros_like(traj_z),
        color='#ff6600', alpha=0.15, linewidth=0.8, linestyle='--')

# ── AIRCRAFT (at end of trajectory) ──────────────────────────────────────────
ox, oy, oz = traj_x[-1], traj_y[-1], traj_z[-1]

dx = traj_x[-1] - traj_x[-10]
dy = traj_y[-1] - traj_y[-10]
angle = np.arctan2(dy, dx)
c, s = np.cos(angle), np.sin(angle)

def rot(pts, cx, cy, cz):
    result = []
    for p in pts:
        rx = p[0] * c - p[1] * s + cx
        ry = p[0] * s + p[1] * c + cy
        rz = p[2] + cz
        result.append([rx, ry, rz])
    return result

fuselage = rot([[-2,0,0],[2,0.2,0.1],[2,-0.2,0.1],[2,-0.2,-0.1],[2,0.2,-0.1]], ox, oy, oz)
wing_l   = rot([[0,0,0],[-0.3,3,-0.2],[0.8,3,-0.2],[1,0,0]], ox, oy, oz)
wing_r   = rot([[0,0,0],[-0.3,-3,-0.2],[0.8,-3,-0.2],[1,0,0]], ox, oy, oz)
tail_v   = rot([[1.8,0,0],[2,0,0],[2,0,0.8],[1.5,0,0.8]], ox, oy, oz)
tail_l   = rot([[1.6,0,0],[1.5,1.2,-0.1],[2,1.2,-0.1],[2,0,0]], ox, oy, oz)
tail_r   = rot([[1.6,0,0],[1.5,-1.2,-0.1],[2,-1.2,-0.1],[2,0,0]], ox, oy, oz)

for part, col, alp in zip(
    [fuselage, wing_l, wing_r, tail_v, tail_l, tail_r],
    ['#d0d0d0', '#aaaaff', '#aaaaff', '#ff5555', '#ccccff', '#ccccff'],
    [0.95, 0.9, 0.9, 0.95, 0.85, 0.85]
):
    poly = Poly3DCollection([part], alpha=alp)
    poly.set_facecolor(col)
    poly.set_edgecolor('white')
    ax.add_collection3d(poly)

ax.scatter([traj_x[0]], [traj_y[0]], [traj_z[0]], color='lime', s=50, zorder=5)
ax.text(traj_x[0]+0.8, traj_y[0]+0.8, traj_z[0]+0.5, 'START', color='lime', fontsize=8)
ax.scatter([traj_x[-1]], [traj_y[-1]], [0], color='#ff4444', s=60, zorder=5, marker='X')
ax.text(traj_x[-1]+0.8, traj_y[-1]+0.8, 0.5, 'LANDING', color='#ff4444', fontsize=8)

# ── STYLING ───────────────────────────────────────────────────────────────────
ax.set_xlim(-32, 32)
ax.set_ylim(-32, 32)
ax.set_zlim(0, 22)
ax.set_xlabel('X (km)', color='#888888', labelpad=6)
ax.set_ylabel('Y (km)', color='#888888', labelpad=6)
ax.set_zlabel('Altitude (km)', color='#888888', labelpad=6)
ax.tick_params(colors='#555555', labelsize=7)
ax.xaxis.pane.fill = False
ax.yaxis.pane.fill = False
ax.zaxis.pane.fill = False
ax.xaxis.pane.set_edgecolor('#111122')
ax.yaxis.pane.set_edgecolor('#111122')
ax.zaxis.pane.set_edgecolor('#111122')
ax.grid(True, color='#111122', linewidth=0.5)
ax.set_title('Aircraft Landing Approach Near a Cyclone', color='white', fontsize=14, pad=15)
ax.view_init(elev=28, azim=-45)

plt.tight_layout()
plt.savefig('cyclone_landing.png', dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
print('Saved cyclone_landing.png')
