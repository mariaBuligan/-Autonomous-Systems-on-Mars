import matplotlib
matplotlib.use('Agg')
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

fig = plt.figure(figsize=(12, 9), facecolor='#0a0a1a')
ax = fig.add_subplot(111, projection='3d', facecolor='#0a0a1a')

# ── CYCLONE ──────────────────────────────────────────────────────────────────
# Light-blue palette: sky → powder → alice → pale cyan
light_blues = ['#e0f7ff', '#b3ecff', '#80d8ff', '#4fc3f7',
               '#29b6f6', '#03a9f4', '#0288d1', '#0277bd',
               '#81d4fa', '#b3e5fc', '#e1f5fe', '#cce7ff']

theta = np.linspace(0, 8 * np.pi, 500)
for i, layer in enumerate(np.linspace(0, 1, 18)):
    r = 8 * (1 - layer * 0.65)
    z = layer * 7
    x = r * np.cos(theta) * np.exp(-theta / 28)
    y = r * np.sin(theta) * np.exp(-theta / 28)
    color = light_blues[i % len(light_blues)]
    lw = 1.8 - layer * 0.8
    ax.plot(x, y, z, color=color, alpha=0.75 - layer * 0.25, linewidth=lw)

# Outer wispy bands at ground level
for band_r, band_alpha in [(9, 0.25), (10.5, 0.15)]:
    bx = band_r * np.cos(theta[:200])
    by = band_r * np.sin(theta[:200])
    bz = np.zeros(200)
    ax.plot(bx, by, bz, color='#b3ecff', alpha=band_alpha, linewidth=1)

# Cyclone eye (wider, glowing white-blue column)
eye_z = np.linspace(0, 7, 50)
for eye_r_val, eye_col, eye_a in [(0.6, 'white', 0.6), (1.0, '#e0f7ff', 0.3)]:
    eye_r = eye_r_val + 0.15 * np.sin(eye_z * 3)
    ax.plot(eye_r * np.cos(np.linspace(0, 2*np.pi, 50)),
            eye_r * np.sin(np.linspace(0, 2*np.pi, 50)),
            eye_z, color=eye_col, alpha=eye_a, linewidth=1.2)

# ── AIRCRAFT ─────────────────────────────────────────────────────────────────
# Positioned above and to the side of the cyclone
ox, oy, oz = 12, 8, 4   # aircraft origin — lowered altitude

def make_aircraft(ox, oy, oz):
    # Fuselage (elongated along x)
    fuselage = [
        [ox-2, oy,    oz],    # nose
        [ox+2, oy+0.2, oz+0.1],
        [ox+2, oy-0.2, oz+0.1],
        [ox+2, oy-0.2, oz-0.1],
        [ox+2, oy+0.2, oz-0.1],
    ]
    # Main wings
    wing_l = [[ox, oy, oz], [ox-0.3, oy+3, oz-0.2], [ox+0.8, oy+3, oz-0.2], [ox+1, oy, oz]]
    wing_r = [[ox, oy, oz], [ox-0.3, oy-3, oz-0.2], [ox+0.8, oy-3, oz-0.2], [ox+1, oy, oz]]
    # Tail fin (vertical)
    tail_v = [[ox+1.8, oy, oz], [ox+2, oy, oz], [ox+2, oy, oz+0.8], [ox+1.5, oy, oz+0.8]]
    # Tail wings (horizontal)
    tail_l = [[ox+1.6, oy, oz], [ox+1.5, oy+1.2, oz-0.1], [ox+2, oy+1.2, oz-0.1], [ox+2, oy, oz]]
    tail_r = [[ox+1.6, oy, oz], [ox+1.5, oy-1.2, oz-0.1], [ox+2, oy-1.2, oz-0.1], [ox+2, oy, oz]]
    return fuselage, wing_l, wing_r, tail_v, tail_l, tail_r

parts = make_aircraft(ox, oy, oz)
colors = ['#c0c0c0', '#a0a0ff', '#a0a0ff', '#ff6060', '#d0d0ff', '#d0d0ff']
alphas = [0.9, 0.85, 0.85, 0.95, 0.8, 0.8]

for part, col, alp in zip(parts, colors, alphas):
    poly = Poly3DCollection([part], alpha=alp)
    poly.set_facecolor(col)
    poly.set_edgecolor('white')
    ax.add_collection3d(poly)

# Engine pods
for dy in [1.2, -1.2]:
    ex, ey, ez = ox + 0.2, oy + dy, oz - 0.3
    eng = [[ex-0.6, ey-0.15, ez], [ex+0.4, ey-0.15, ez],
           [ex+0.4, ey+0.15, ez], [ex-0.6, ey+0.15, ez]]
    poly = Poly3DCollection([eng], alpha=0.9)
    poly.set_facecolor('#888888')
    poly.set_edgecolor('white')
    ax.add_collection3d(poly)

# ── STYLING ───────────────────────────────────────────────────────────────────
ax.set_xlim(-12, 16)
ax.set_ylim(-12, 14)
ax.set_zlim(0, 14)
ax.set_xlabel('X', color='white', labelpad=6)
ax.set_ylabel('Y', color='white', labelpad=6)
ax.set_zlabel('Altitude', color='white', labelpad=6)
ax.tick_params(colors='white')
ax.xaxis.pane.fill = False
ax.yaxis.pane.fill = False
ax.zaxis.pane.fill = False
ax.xaxis.pane.set_edgecolor('#333355')
ax.yaxis.pane.set_edgecolor('#333355')
ax.zaxis.pane.set_edgecolor('#333355')
ax.grid(True, color='#222244', linewidth=0.5)
ax.set_title('Aircraft & Cyclone — 3D View', color='white', fontsize=14, pad=15)
ax.view_init(elev=25, azim=-50)

plt.tight_layout()
plt.savefig('aircraft_cyclone.png', dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
print('Saved aircraft_cyclone.png')
