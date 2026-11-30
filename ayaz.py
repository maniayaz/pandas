import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

st.set_page_config(
    page_title="NEON ROSE 3D",
    page_icon="🌹",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at center, #101510, #020403 75%);
    color: white;
}
h1 {
    text-align: center;
    color: #00ff66;
    letter-spacing: 8px;
}
.block-container {
    padding-top: 2rem;
}
</style>
""", unsafe_allow_html=True)

st.title("NEON ROSE")
st.markdown(
    "<center>REALISTIC 3D PARTICLE FLOWER EXPERIENCE</center>",
    unsafe_allow_html=True
)

st.sidebar.title("CONTROL PANEL")

petal_layers = st.sidebar.slider("Petal Layers", 2, 4, 3)
particle_quality = st.sidebar.slider(
    "Particle Quality", 30, 120, 50
)
rotation_speed = st.sidebar.slider(
    "Rotation Speed", 1, 10, 4
)

auto_rotate = st.sidebar.checkbox(
    "3D Rotation", True
)

start = st.sidebar.button("START EXPERIENCE")
stop = st.sidebar.button("STOP EXPERIENCE")

if "running" not in st.session_state:
    st.session_state.running = False

if start:
    st.session_state.running = True

if stop:
    st.session_state.running = False

if not st.session_state.running:
    st.markdown("""
    <div style="text-align:center;padding:70px 10px;">
        <h1>🌹</h1>
        <h2 style="color:#00ff66;">NEON ROSE 3D</h2>
        <p>Press START EXPERIENCE to begin</p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

np.random.seed(42)

fig = plt.figure(
    figsize=(7, 7),
    facecolor="#020403"
)

ax = fig.add_subplot(
    111,
    projection="3d"
)

ax.set_facecolor("#020403")
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_zlim(-0.3, 3.7)
ax.set_axis_off()
ax.view_init(elev=25, azim=35)

petal_x = []
petal_y = []
petal_z = []
petal_colors = []
petal_sizes = []

palette = [
    "#50000c",
    "#850015",
    "#c00024",
    "#ff123b",
    "#250006",
    "#390009"
]

for layer in range(petal_layers):

    count = particle_quality * 7
    layer_radius = 0.12 + layer * 0.055

    for petal in range(7):

        angle = (
            2 * np.pi * petal / 7
            + layer * 0.24
        )

        u = np.random.uniform(0, 1, count)
        v = np.random.uniform(-1, 1, count)

        length = 1.05 - layer * 0.12

        width = (
            0.34
            * np.sin(np.pi * u) ** 0.8
            * (1 - 0.15 * u)
        )

        local_x = layer_radius + length * u
        local_y = v * width

        local_z = (
            2.65
            + 0.18 * np.sin(np.pi * u)
            + 0.10 * np.cos(v * np.pi / 2)
            - 0.13 * u
            + layer * 0.025
        )

        x = (
            local_x * np.cos(angle)
            - local_y * np.sin(angle)
        )

        y = (
            local_x * np.sin(angle)
            + local_y * np.cos(angle)
        )

        z = (
            local_z
            + np.random.normal(0, 0.012, count)
        )

        petal_x.extend(x)
        petal_y.extend(y)
        petal_z.extend(z)

        color_index = np.random.choice(
            len(palette),
            count,
            p=[0.12, 0.20, 0.28, 0.20, 0.12, 0.08]
        )

        petal_colors.extend(
            [palette[j] for j in color_index]
        )

        petal_sizes.extend(
            np.random.uniform(1.5, 4, count)
        )

petal_x = np.array(petal_x)
petal_y = np.array(petal_y)
petal_z = np.array(petal_z)

petals = ax.scatter(
    petal_x,
    petal_y,
    petal_z,
    c=petal_colors,
    s=petal_sizes,
    alpha=0.95,
    depthshade=False
)

center_count = 250

ct = np.random.uniform(
    0, 2 * np.pi, center_count
)

cr = np.random.uniform(
    0.02, 0.25, center_count
)

center_x = cr * np.cos(ct)
center_y = cr * np.sin(ct)

center_z = (
    2.72
    + 0.07 * np.cos(ct * 5)
    + np.random.normal(0, 0.025, center_count)
)

center_colors = np.random.choice(
    ["#ff1744", "#ff0033", "#00ff66", "#080808"],
    center_count
)

center = ax.scatter(
    center_x,
    center_y,
    center_z,
    c=center_colors,
    s=5,
    alpha=0.95,
    depthshade=False
)

stem_t = np.linspace(0, 1, 250)

stem_x = 0.07 * np.sin(stem_t * 3)
stem_y = 0.05 * np.cos(stem_t * 2)
stem_z = stem_t * 2.65

stem = ax.scatter(
    stem_x,
    stem_y,
    stem_z,
    c="#00ff66",
    s=5,
    alpha=0.9
)

leaf_x = []
leaf_y = []
leaf_z = []

for direction in [-1, 1]:

    t = np.random.uniform(0, 1, 200)
    side = np.random.uniform(-1, 1, 200)

    lx = direction * t * 0.95
    ly = side * np.sin(np.pi * t) * 0.30
    lz = 0.75 + t * 0.55 - side**2 * 0.08

    leaf_x.extend(lx)
    leaf_y.extend(ly)
    leaf_z.extend(lz)

leaf_x = np.array(leaf_x)
leaf_y = np.array(leaf_y)
leaf_z = np.array(leaf_z)

leaves = ax.scatter(
    leaf_x,
    leaf_y,
    leaf_z,
    c=np.random.choice(
        ["#00ff66", "#008f39", "#064d24"],
        len(leaf_x)
    ),
    s=4,
    alpha=0.95,
    depthshade=False
)


def rotate_points(x, y, angle):

    rx = x * np.cos(angle) - y * np.sin(angle)
    ry = x * np.sin(angle) + y * np.cos(angle)

    return rx, ry


def animate(frame):

    angle = (
        frame * 0.012 * rotation_speed
        if auto_rotate else 0
    )

    breathing = (
        1 + 0.025 * np.sin(frame * 0.07)
    )

    px = petal_x * breathing
    py = petal_y * breathing

    px, py = rotate_points(
        px, py, angle
    )

    pz = (
        petal_z
        + 0.035 * np.sin(
            frame * 0.06 + petal_x * 3
        )
    )

    petals._offsets3d = (px, py, pz)

    cx, cy = rotate_points(
        center_x, center_y, angle
    )

    center._offsets3d = (
        cx,
        cy,
        center_z + 0.025 * np.sin(frame * 0.08)
    )

    sx, sy = rotate_points(
        stem_x, stem_y, angle
    )

    stem._offsets3d = (
        sx, sy, stem_z
    )

    lx, ly = rotate_points(
        leaf_x, leaf_y, angle
    )

    leaves._offsets3d = (
        lx, ly, leaf_z
    )

    return petals, center, stem, leaves


anim = FuncAnimation(
    fig,
    animate,
    frames=24,
    interval=60,
    blit=False,
    repeat=True,
    cache_frame_data=False
)

st.markdown(
    "<center style='color:#00ff66;'>"
    "● GENERATING 3D EXPERIENCE"
    "</center>",
    unsafe_allow_html=True
)

html = anim.to_jshtml(
    fps=15,
    default_mode="loop"
)

st.components.v1.html(
    html,
    height=700,
    scrolling=False
)

plt.close(fig)

st.markdown("""
<center>
<p style="color:#00ff66;">
RED × BLACK × NEON GREEN
</p>
<p>PYTHON • NUMPY • MATPLOTLIB • STREAMLIT</p>
</center>
""", unsafe_allow_html=True)
