#Hackaton Fall 2025, SFU
#Authors: ALdiad Mehdizadehnamin(301604653), Avgusta Gasenko (301634584)

#Electromagnetic Field 2D/3D Visualizer: This project is designed to make
#electric classes in SFU easier for students to understand by providing
#visualizasion for simple concept such as dipole inteactions, to higher 
#level courses like laplace and fourier transform in different frequencies,
#harmonics and time. our program will make the material much easier to digest
#for students and is a great tool for teachers to have all the concepts in the
#same place, ready to present.Feature additions will include a convenient dropdown menu
#smooth transition along the dipoles, interactive toolbar showing EMF value and
#distance separating charges or dipoles and switching between 2D/3D modes .

#This project was is a prototype and has heavy use of chatgpt.
#citations are provided below:


apa_references = [
    # OpenStax – Electric Field
    #"Urone, P. P., & Hinrichs, R. (2020). 18.3 Electric Field. In Physics. OpenStax. Retrieved from https://openstax.org/books/physics/pages/18-3-electric-field",
    
    # ScienceDirect – Fourier Transform Pair
    #"ScienceDirect. (n.d.). Fourier transform pair. In ScienceDirect Topics. Retrieved October 18, 2025, from https://www.sciencedirect.com/topics/computer-science/fourier-transform-pair",
    
    # BYJU'S – Laplace Transform
    #"BYJU'S. (2020, October 2). Laplace transform. In BYJU'S. Retrieved from https://byjus.com/maths/laplace-transform/",
    
    # EngineeringCheatSheet – Dipole and Quadrupole Fields
    #"EngineeringCheatSheet. (n.d.). Dipole and quadrupole fields. Retrieved October 18, 2025, from https://engineeringcheatsheet.com/dipole-and-quadrupole-fields/",
    
    # HyperPhysics – Electric Potential for Point Charges
    #"HyperPhysics. (n.d.). Electric potential for different charge geometries. In HyperPhysics. Retrieved October 18, 2025, from http://hyperphysics.phy-astr.gsu.edu/hbase/electric/potpoi.html",
    
    # HyperPhysics – Electric Dipole
    #"HyperPhysics. (n.d.). Electric dipole. In HyperPhysics. Retrieved October 18, 2025, from http://hyperphysics.phy-astr.gsu.edu/hbase/electric/dipole.html",
    
    # ChatGPT
    #"OpenAI. (2025, October 18). ChatGPT. Retrieved from https://chat.openai.com/"
]

# Print all APA references
for ref in apa_references:
    print(ref)


import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

# ======================================================
# 🌙 THEME: Navy Blue + Gold Accent
# ======================================================
# Load Google Font first (for Poppins)
st.markdown(
    "<link href='https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap' rel='stylesheet'>",
    unsafe_allow_html=True
)

# Global styling and theme
st.markdown(
    """
    <style>
    /* === GLOBAL THEME === */
    .main, .stApp {
        background-color: #003366; /* lighter navy */
        color: #ffffff;            /* all text white */
        font-family: 'Poppins', 'Segoe UI', sans-serif;
        font-size: 20px !important;
        line-height: 1.6em;
    }

    /* === SIDEBAR === */
    section[data-testid="stSidebar"] {
        background-color: #004080; /* slightly lighter navy for sidebar */
        color: #ffffff;
        font-family: 'Poppins', 'Segoe UI', sans-serif;
        font-size: 24px !important;
    }

    /* === HEADERS AND TEXT === */
    h1 { font-size: 36px !important; font-weight: 700 !important; color: #ffffff !important; }
    h2 { font-size: 30px !important; font-weight: 650 !important; color: #ffffff !important; }
    h3 { font-size: 26px !important; font-weight: 600 !important; color: #ffffff !important; }
    h4, h5, h6 { font-size: 26px !important; color: #ffffff !important; }

    p, span, div, label {
        font-size: 18px !important;
        color: #ffffff !important;
    }

    /* === MATH FORMULAS (LaTeX) === */
    .stMarkdown div[data-testid="stMarkdownContainer"] {
        font-size: 20px !important;
        color: #ffffff !important;
    }

    /* === INPUT WIDGETS === */
    input, select, textarea, div[data-baseweb="input"] {
        font-size: 20px !important;
        color: #000000;
    }

    /* === BUTTONS === */
    .stButton>button {
        background-color: #004080;
        color: #ffffff;
        font-size: 22px !important;
        font-weight: 600;
        border-radius: 8px;
        border: 1px solid #ffffff;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #ffffff;
        color: #003366;
        border: 1px solid #004080;
    }

    /* === SLIDERS === */
    .stSlider > div > div > div {
        color: #ffffff;
    }
    .stSlider label, .stSlider span {
        color: #ffffff !important;
        font-size: 20px !important;
    }

    /* === DATAFRAMES === */
    .stDataFrame {
        background-color: #003366;
        color: #ffffff;
        border-radius: 6px;
        font-size: 20px !important;
    }

    /* === TABS === */
    div[data-baseweb="tab-list"] {
        background-color: #004080;
        border-radius: 10px;
    }
    div[data-baseweb="tab"] > button {
        color: #ffeb99 !important;
        font-size: 20px !important;
    }
    div[data-baseweb="tab"]:hover > button {
        color: #ffeb99 !important;
    }

    /* === CUSTOM CHARGE BOXES === */
    div.charge-box {
        background-color: #ffeb99; /* soft yellow */
        color: #000000;            /* dark black text */
        padding: 10px;
        border-radius: 10px;
        border: 2px solid #ffffff;
        font-weight: 600;
        font-size: 20px !important;
        text-align: center;
        margin-bottom: 6px;
    }

    /* === FIX WHITE DROPDOWNS === */
    div[data-baseweb="select"] > div {
        background-color: #003366 !important; /* dark navy background */
        color: #ffffff !important;             /* white text */
        border: 1px solid #ffffff !important;
        border-radius: 6px !important;
    }

    div[data-baseweb="select"] svg {
        fill: #ffffff !important;              /* white dropdown arrow */
    }

    div[data-baseweb="select"] div[role="option"] {
        background-color: #003366 !important;
        color: #ffffff !important;
    }

    div[data-baseweb="select"] div[role="option"]:hover {
        background-color: #004080 !important;
        color: #ffeb99 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)




# PAGE CONFIGURATION


st.set_page_config(page_title="Hackaton SFU 2025", layout="wide")
st.title("⚡Charge Interactions,Ring Of Charges, Fourier, Laplace, & Multipole Visualizer⚡")


# Constants & Materials

eps0 = 8.854187817e-12
mu0 = 4e-7 * np.pi
kC = 1.0 / (4.0 * np.pi * eps0)

MATERIALS = {
    "Air":   {"eps_r": 1.0,  "sigma": 0.0,   "color": "#e5f7ff"},
    "Metal": {"eps_r": 1.0,  "sigma": 1e7,   "color": "#f7e5ff"},
    "Skin":  {"eps_r": 80.0, "sigma": 0.2,   "color": "#fff2e5"},
    "Bone":  {"eps_r": 15.0, "sigma": 0.02,  "color": "#e5ffe8"},
}


# Helper Functions

def attenuation_alpha(sigma, f_hz):
    """Good-conductor low-frequency attenuation constant alpha ≈ sqrt(pi*mu*sigma*f)."""
    if sigma <= 0 or f_hz <= 0:
        return 0.0
    return np.sqrt(np.pi * mu0 * sigma * f_hz)

def e_contrib_point_charge(q, rx, ry, rz):
    """Electric field contribution from a point charge at vector r=(rx,ry,rz)."""
    r2 = rx**2 + ry**2 + rz**2
    r = np.sqrt(r2) + 1e-20
    fac = kC * q / (r2 * r)
    return fac * rx, fac * ry, fac * rz

def v_contrib_point_charge(q, rx, ry, rz):
    """Electric potential from a point charge at vector r."""
    r = np.sqrt(rx**2 + ry**2 + rz**2) + 1e-20
    return kC * q / r

def apply_material_effects(Ex, Ey, Ez, r, eps_r, sigma, f_hz, wave_mode):
    """Scale E for permittivity and optional conductive attenuation."""
    scale = 1.0 / max(eps_r, 1e-12)
    if wave_mode and f_hz > 0 and sigma > 0:
        alpha = attenuation_alpha(sigma, f_hz)
        scale *= np.exp(-alpha * r)
    return Ex * scale, Ey * scale, Ez * scale

def apply_material_effects_V(V, r, eps_r, sigma, f_hz, wave_mode):
    """Scale V for permittivity and optional conductive attenuation."""
    scale = 1.0 / max(eps_r, 1e-12)
    if wave_mode and f_hz > 0 and sigma > 0:
        alpha = attenuation_alpha(sigma, f_hz)
        scale *= np.exp(-alpha * r)
    return V * scale

def compute_field_2d(bounds, npoints, charges, f_hz=0.0, wave_mode=False):
    xmin, xmax, ymin, ymax = bounds
    X, Y = np.meshgrid(np.linspace(xmin, xmax, npoints),
                       np.linspace(ymin, ymax, npoints))
    Ex = np.zeros_like(X); Ey = np.zeros_like(Y); V = np.zeros_like(X)
    for c in charges:
        q, xq, yq, mat = c["q"], c["x"], c["y"], c["material"]
        eps_r, sigma = MATERIALS[mat]["eps_r"], MATERIALS[mat]["sigma"]
        rx, ry = X - xq, Y - yq
        cx, cy, _ = e_contrib_point_charge(q, rx, ry, 0.0)
        r = np.sqrt(rx**2 + ry**2) + 1e-20
        v = v_contrib_point_charge(q, rx, ry, 0.0)
        cx, cy, _ = apply_material_effects(cx, cy, 0.0, r, eps_r, sigma, f_hz, wave_mode)
        v = apply_material_effects_V(v, r, eps_r, sigma, f_hz, wave_mode)
        Ex += cx; Ey += cy; V += v
    Emag = np.sqrt(Ex**2 + Ey**2)
    return X, Y, Ex, Ey, Emag, V

def compute_field_3d(grid_range, npoints, charges, f_hz=0.0, wave_mode=False):
    lin = np.linspace(-grid_range, grid_range, npoints)
    X, Y, Z = np.meshgrid(lin, lin, lin)
    Ex = np.zeros_like(X); Ey = np.zeros_like(Y); Ez = np.zeros_like(Z); V = np.zeros_like(X)
    for c in charges:
        q, xq, yq, zq, mat = c.values()
        eps_r, sigma = MATERIALS[mat]["eps_r"], MATERIALS[mat]["sigma"]
        rx, ry, rz = X - xq, Y - yq, Z - zq
        cx, cy, cz = e_contrib_point_charge(q, rx, ry, rz)
        r = np.sqrt(rx**2 + ry**2 + rz**2) + 1e-20
        v = v_contrib_point_charge(q, rx, ry, rz)
        cx, cy, cz = apply_material_effects(cx, cy, cz, r, eps_r, sigma, f_hz, wave_mode)
        v = apply_material_effects_V(v, r, eps_r, sigma, f_hz, wave_mode)
        Ex += cx; Ey += cy; Ez += cz; V += v
    Emag = np.sqrt(Ex**2 + Ey**2 + Ez**2)
    return X, Y, Z, Ex, Ey, Ez, Emag, V

def sample_field_at_point(point, charges, f_hz=0.0, wave_mode=False):
    """Return Ex,Ey,Ez,|E|,V at a single (x,y,z) point."""
    x, y, z = point
    Ex=Ey=Ez=V=0.0
    for c in charges:
        if "z" in c:
            q, xq, yq, zq, mat = c["q"], c["x"], c["y"], c["z"], c["material"]
        else:
            q, xq, yq, zq, mat = c["q"], c["x"], c["y"], 0.0, c["material"]
        eps_r, sigma = MATERIALS[mat]["eps_r"], MATERIALS[mat]["sigma"]
        rx, ry, rz = x-xq, y-yq, z-zq
        cx, cy, cz = e_contrib_point_charge(q, rx, ry, rz)
        r = (rx**2 + ry**2 + rz**2)**0.5 + 1e-20
        v  = v_contrib_point_charge(q, rx, ry, rz)
        cx, cy, cz = apply_material_effects(cx, cy, cz, r, eps_r, sigma, f_hz, wave_mode)
        v  = apply_material_effects_V(v,  r, eps_r, sigma, f_hz, wave_mode)
        Ex += cx; Ey += cy; Ez += cz; V += v
    Emag = (Ex**2 + Ey**2 + Ez**2)**0.5
    return Ex, Ey, Ez, Emag, V

def trace_field_line(start, charges, step=0.2, nsteps=400, grid_limit=20.0, f_hz=0.0, wave_mode=False):
    """Simple Euler streamline integrator along +E direction with clamping."""
    pts = [np.array(start, dtype=float)]
    p = pts[0].copy()
    for _ in range(nsteps):
        Ex, Ey, Ez, Emag, _ = sample_field_at_point((p[0], p[1], p[2]), charges, f_hz, wave_mode)
        if Emag < 1e-16 or not np.isfinite(Emag):
            break
        v = np.array([Ex, Ey, Ez]) / (Emag + 1e-20)
        p = p + step * v
        if np.any(np.abs(p) > grid_limit * 1.2):
            break
        pts.append(p.copy())
    return np.array(pts)


# Streamlit Page Setup

st.set_page_config(page_title="⚡ConceptLens — Charge Interactions, Fourier, Laplace, & Multipole Visualizer⚡", layout="wide")


mode = st.sidebar.radio(
    "Select Mode",
    [
        "2D Charge Interactions",
        "3D Charge Interactions",
        "Ring of Charge",
        "Discrete Ring of Charge",
        "Fourier Transform",
        "Laplace Transform",
        "Multipole Analysis"
    ]
)


# 2D CHARGE INTERACTIONS  (with Probe, Field Line, Cross-Section)

if mode == "2D Charge Interactions":
    st.markdown(r"$$\vec{E}(x,y)=\sum_i \frac{1}{4\pi\varepsilon_0}\frac{q_i(\vec{r}-\vec{r_i})}{|\vec{r}-\vec{r_i}|^3}$$")
    num_charges = st.number_input("Number of Charges", 1, 6, 2)
    wave_mode = st.checkbox("Enable EM/Wave Attenuation", value=False)
    freq_khz = st.slider("Wave Frequency (kHz)", 0.0, 1000.0, 100.0, 10.0)
    f_hz = freq_khz * 1e3

    charges = []
    cols = st.columns(num_charges)
    palette = ["#eef112", "#f0ba08", "#eba510", "#e2b80e", "#deec10", "#dfdb10"]
    for i in range(num_charges):
        with cols[i]:
            st.markdown(
                f"<div style='background-color:{palette[i%len(palette)]};padding:10px;border-radius:10px;'><h4>Charge {i+1}</h4></div>",
                unsafe_allow_html=True)
            mat = st.selectbox(f"Material {i+1}", list(MATERIALS.keys()), key=f"mat2d_{i}")
            q = st.slider(f"q{i+1} (C)", -5.0, 5.0, 1.0 if i%2==0 else -1.0, 0.1)
            x = st.slider(f"x{i+1}", -10.0, 10.0, -4.0+i*3.0, 0.1)
            y = st.slider(f"y{i+1}", -10.0, 10.0, 0.0, 0.1)
            charges.append({"q": q, "x": x, "y": y, "material": mat})

    bounds = (-10, 10, -10, 10)
    X, Y, Ex, Ey, Emag, V = compute_field_2d(bounds, 100, charges, f_hz, wave_mode)

    # Field plot
    fig, ax = plt.subplots(figsize=(6,6))
    ax.streamplot(X, Y, Ex, Ey, color=np.log10(Emag+1e-20), cmap="plasma", density=1.2)
    for c in charges:
        ax.scatter(c["x"], c["y"], color="red" if c["q"]>0 else "blue", s=120, edgecolor="k")
        ax.text(c["x"]+0.3, c["y"]+0.3, f"{c['q']:+.2f}C\n{c['material']}", fontsize=9)
    ax.set_aspect("equal"); ax.set_xlabel("X (m)"); ax.set_ylabel("Y (m)")
    ax.set_title("2D Charge Interactions")
    st.pyplot(fig, clear_figure=True)

    # Analysis Tools 
    st.subheader("📈 Analysis Tools (2D)")
    tab_probe, tab_trace, tab_cross = st.tabs(["🧭 Probe", "🧠 Field Line", "📊 Cross-Section"])

    with tab_probe:
        px = st.number_input("Probe x (m)", value=0.0, step=0.1)
        py = st.number_input("Probe y (m)", value=0.0, step=0.1)
        Ex0, Ey0, Ez0, Em0, V0 = sample_field_at_point((px, py, 0.0), charges, f_hz, wave_mode)
        st.write(f"**E** = ({Ex0:.3e}, {Ey0:.3e}) N/C,  **|E|** = {Em0:.3e} N/C")
        st.write(f"**V** = {V0:.3e} V")
        figp, axp = plt.subplots(figsize=(5,5))
        axp.streamplot(X, Y, Ex, Ey, color=np.log10(Emag+1e-20), cmap="plasma", density=1.1)
        axp.scatter(px, py, c="lime", s=80, edgecolor="k", label="Probe")
        axp.legend(loc="upper right"); axp.set_aspect("equal")
        st.pyplot(figp, clear_figure=True)

    with tab_trace:
        sx = st.number_input("Seed x (m)", value=-6.0, step=0.1)
        sy = st.number_input("Seed y (m)", value=0.0, step=0.1)
        step = st.slider("Integration step", 0.05, 1.0, 0.2, 0.05)
        nsteps = st.slider("Max steps", 50, 1500, 400, 50)
        pts = trace_field_line((sx, sy, 0.0), charges, step=step, nsteps=nsteps, grid_limit=12.0, f_hz=f_hz, wave_mode=wave_mode)
        figt, axt = plt.subplots(figsize=(5,5))
        axt.streamplot(X, Y, Ex, Ey, color=np.log10(Emag+1e-20), cmap="plasma", density=1.1)
        if len(pts) > 1:
            axt.plot(pts[:,0], pts[:,1], "r-", lw=2, label="Field line")
        axt.scatter(sx, sy, c="cyan", s=60, edgecolor="k", label="Seed")
        axt.legend(loc="upper right"); axt.set_aspect("equal")
        st.pyplot(figt, clear_figure=True)

    with tab_cross:
        st.write("Line cut of |E| along a horizontal or vertical line.")
        cut_mode = st.radio("Cut Direction", ["Horizontal (y=y0)", "Vertical (x=x0)"])
        if cut_mode.startswith("Horizontal"):
            y0 = st.slider("y0", -10.0, 10.0, 0.0, 0.1)
            j = np.argmin(np.abs(Y[:,0] - y0))
            xline = X[j,:]; emag_line = Emag[j,:]
            figc, axc = plt.subplots(figsize=(6,3))
            axc.plot(xline, emag_line, lw=2)
            axc.set_xlabel("x (m)"); axc.set_ylabel("|E| (N/C)")
            st.pyplot(figc, clear_figure=True)
        else:
            x0 = st.slider("x0", -10.0, 10.0, 0.0, 0.1)
            i = np.argmin(np.abs(X[0,:] - x0))
            yline = Y[:,i]; emag_line = Emag[:,i]
            figc, axc = plt.subplots(figsize=(6,3))
            axc.plot(yline, emag_line, lw=2)
            axc.set_xlabel("y (m)"); axc.set_ylabel("|E| (N/C)")
            st.pyplot(figc, clear_figure=True)


# 3D CHARGE INTERACTIONS  (with Probe, Field Line, Cross-Section)

elif mode == "3D Charge Interactions":
    st.markdown(r"$$\vec{E}(x,y,z)=\sum_i \frac{1}{4\pi\varepsilon_0}\frac{q_i(\vec{r}-\vec{r_i})}{|\vec{r}-\vec{r_i}|^3}$$")
    num_charges = st.number_input("Number of Charges", 1, 6, 2)
    wave_mode = st.checkbox("Enable EM/Wave Attenuation", value=False)
    freq_khz = st.slider("Wave Frequency (kHz)", 0.0, 1000.0, 100.0, 10.0)
    f_hz = freq_khz * 1e3

    charges = []
    cols = st.columns(num_charges)
    palette = ["#eef112", "#f0ba08", "#eba510", "#e2b80e", "#deec10", "#dfdb10"]
    for i in range(num_charges):
        with cols[i]:
            st.markdown(
                f"<div style='background-color:{palette[i%len(palette)]};padding:10px;border-radius:10px;'><h4>Charge {i+1}</h4></div>",
                unsafe_allow_html=True)
            mat = st.selectbox(f"Material {i+1}", list(MATERIALS.keys()), key=f"mat3d_{i}")
            q = st.slider(f"q{i+1} (C)", -5.0, 5.0, 1.0 if i%2==0 else -1.0, 0.1)
            x = st.slider(f"x{i+1}", -10.0, 10.0, -4.0+i*3.0, 0.1)
            y = st.slider(f"y{i+1}", -10.0, 10.0, 0.0, 0.1)
            z = st.slider(f"z{i+1}", -10.0, 10.0, 0.0, 0.1)
            charges.append({"q": q, "x": x, "y": y, "z": z, "material": mat})

    npoints = st.slider("Grid Resolution", 6, 35, 10)
    zoom = st.slider("Zoom (%)", 10, 200, 100, 10)
    rotate = st.slider("Rotation (°)", 0, 360, 45, 5)
    grid_range = 10.0 * zoom / 100.0

    X, Y, Z, Ex, Ey, Ez, Emag, V = compute_field_3d(grid_range, npoints, charges, f_hz, wave_mode)

    # Main 3D quiver
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection="3d")
    step = max(1, npoints // 10)
    Xs, Ys, Zs = X[::step, ::step, ::step], Y[::step, ::step, ::step], Z[::step, ::step, ::step]
    Exs, Eys, Ezs = Ex[::step, ::step, ::step], Ey[::step, ::step, ::step], Ez[::step, ::step, ::step]
    mags = np.sqrt(Exs**2 + Eys**2 + Ezs**2) + 1e-20
    norm = plt.Normalize(vmin=np.percentile(mags, 5), vmax=np.percentile(mags, 97))
    ax.quiver(Xs, Ys, Zs, Exs/mags, Eys/mags, Ezs/mags, length=1.0, colors=plt.cm.plasma(norm(mags.flatten())))
    for c in charges:
        ax.scatter(c["x"], c["y"], c["z"], color="red" if c["q"] > 0 else "blue", s=200, edgecolor="k")
        ax.text(c["x"]+0.3, c["y"]+0.3, c["z"]+0.3, f"{c['q']:+.1f} C\n{c['material']}", fontsize=9)
    ax.view_init(elev=30, azim=rotate)
    ax.set_xlim(-grid_range, grid_range); ax.set_ylim(-grid_range, grid_range); ax.set_zlim(-grid_range, grid_range)
    ax.set_xlabel("X (m)"); ax.set_ylabel("Y (m)"); ax.set_zlabel("Z (m)")
    ax.set_title("3D Charge Interaction (Zoom & Rotation)")
    st.pyplot(fig, clear_figure=True)

    # Analysis Tools
    st.subheader("📈 Analysis Tools (3D)")
    tab_probe, tab_trace, tab_cross = st.tabs(["🧭 Probe", "🧠 Field Line", "📊 Cross-Section"])

    with tab_probe:
        px = st.number_input("Probe x (m)", value=0.0, step=0.1)
        py = st.number_input("Probe y (m)", value=0.0, step=0.1)
        pz = st.number_input("Probe z (m)", value=0.0, step=0.1)
        Ex0, Ey0, Ez0, Em0, V0 = sample_field_at_point((px, py, pz), charges, f_hz, wave_mode)
        st.write(f"**E** = ({Ex0:.3e}, {Ey0:.3e}, {Ez0:.3e}) N/C,  **|E|** = {Em0:.3e} N/C")
        st.write(f"**V** = {V0:.3e} V")

    with tab_trace:
        sx = st.number_input("Seed x (m)", value=-6.0, step=0.1, key="seedx3d")
        sy = st.number_input("Seed y (m)", value=0.0,  step=0.1, key="seedy3d")
        sz = st.number_input("Seed z (m)", value=0.0,  step=0.1, key="seedz3d")
        step_len = st.slider("Integration step", 0.05, 1.0, 0.2, 0.05, key="step3d")
        nsteps = st.slider("Max steps", 50, 1500, 400, 50, key="nsteps3d")
        pts = trace_field_line((sx, sy, sz), charges, step=step_len, nsteps=nsteps, grid_limit=grid_range, f_hz=f_hz, wave_mode=wave_mode)

        figt = plt.figure(figsize=(7,6))
        axt = figt.add_subplot(111, projection="3d")
        axt.scatter(Xs.flatten(), Ys.flatten(), Zs.flatten(), c=np.log10(mags.flatten()), s=2)
        if len(pts) > 1:
            axt.plot(pts[:,0], pts[:,1], pts[:,2], "r-", lw=2, label="Field line")
            axt.scatter([sx],[sy],[sz], c="cyan", s=40, edgecolor="k")
        axt.view_init(elev=30, azim=rotate)
        axt.set_xlim(-grid_range, grid_range); axt.set_ylim(-grid_range, grid_range); axt.set_zlim(-grid_range, grid_range)
        axt.set_title("3D Field Line")
        st.pyplot(figt, clear_figure=True)

    with tab_cross:
        plane = st.radio("Plane", ["XY (z=z0)", "XZ (y=y0)", "YZ (x=x0)"])
        if plane.startswith("XY"):
            z0 = st.slider("z0", -grid_range, grid_range, 0.0, 0.1)
            k = np.argmin(np.abs(Z[0,0,:] - z0))
            Em = np.sqrt(Ex[:,:,k]**2 + Ey[:,:,k]**2)
            figc, axc = plt.subplots(figsize=(6,5))
            im = axc.imshow(Em.T, origin="lower",
                            extent=[-grid_range, grid_range, -grid_range, grid_range],
                            aspect="equal", interpolation="nearest", cmap="inferno")
            axc.set_xlabel("x"); axc.set_ylabel("y"); axc.set_title("|E| slice @ z=%.2f" % z0)
            figc.colorbar(im, ax=axc)
            st.pyplot(figc, clear_figure=True)
        elif plane.startswith("XZ"):
            y0 = st.slider("y0", -grid_range, grid_range, 0.0, 0.1)
            j = np.argmin(np.abs(Y[0,:,0] - y0))
            Em = np.sqrt(Ex[:,j,:]**2 + Ez[:,j,:]**2)
            figc, axc = plt.subplots(figsize=(6,5))
            im = axc.imshow(Em.T, origin="lower",
                            extent=[-grid_range, grid_range, -grid_range, grid_range],
                            aspect="equal", interpolation="nearest", cmap="inferno")
            axc.set_xlabel("x"); axc.set_ylabel("z"); axc.set_title("|E| slice @ y=%.2f" % y0)
            figc.colorbar(im, ax=axc)
            st.pyplot(figc, clear_figure=True)
        else:
            x0 = st.slider("x0", -grid_range, grid_range, 0.0, 0.1)
            i = np.argmin(np.abs(X[:,0,0] - x0))
            Em = np.sqrt(Ey[i,:,:]**2 + Ez[i,:,:]**2)
            figc, axc = plt.subplots(figsize=(6,5))
            im = axc.imshow(Em.T, origin="lower",
                            extent=[-grid_range, grid_range, -grid_range, grid_range],
                            aspect="equal", interpolation="nearest", cmap="inferno")
            axc.set_xlabel("y"); axc.set_ylabel("z"); axc.set_title("|E| slice @ x=%.2f" % x0)
            figc.colorbar(im, ax=axc)
            st.pyplot(figc, clear_figure=True)


# RING OF CHARGES

elif mode == "Ring of Charge":
    st.markdown(r"$$E_x(x)=\frac{1}{4\pi\varepsilon_0}\frac{Qx}{(x^2+a^2)^{3/2}}$$")
    Q = st.number_input("Total Charge Q (C)", -10.0, 10.0, 1.0)
    a = st.number_input("Ring Radius a (m)", 0.1, 10.0, 1.0)
    xmax = st.number_input("Axis Range (m)", 1.0, 20.0, 10.0)
    x = np.linspace(-xmax, xmax, 400)
    E = kC * (Q * x) / ((x**2 + a**2)**1.5)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.plot(x, E, lw=2, color="darkorange")
    ax1.set_xlabel("x (m)"); ax1.set_ylabel("E (N/C)"); ax1.set_title("Axial Field")

    theta = np.linspace(0, 2*np.pi, 200)
    ax2.plot(a*np.cos(theta), a*np.sin(theta), "b--")
    ax2.set_aspect("equal"); ax2.set_xlabel("y (m)"); ax2.set_ylabel("z (m)")
    ax2.set_title("Ring in y–z plane (center at origin)")
    st.pyplot(fig, clear_figure=True)


# DISCRETE RING OF CHARGES

elif mode == "Discrete Ring of Charge":
    st.markdown(r"$$E_x(x)=\sum_i \frac{1}{4\pi\varepsilon_0}\frac{q_i(x-x_i)}{[(x-x_i)^2+y_i^2+z_i^2]^{3/2}}$$")
    N = st.selectbox("Number of Charges", [1, 2, 3, 4], index=1)
    a = st.number_input("Ring Radius (m)", 0.1, 10.0, 1.0)
    xmax = st.number_input("Axis Range (m)", 1.0, 20.0, 10.0)
    charges_ring = [st.slider(f"Charge {i+1} (C)", -5.0, 5.0, 1.0, 0.1, key=f"ringq_{i}") for i in range(N)]
    theta = np.linspace(0, 2*np.pi, N, endpoint=False)

    x = np.linspace(-xmax, xmax, 500)
    E = np.zeros_like(x)
    for i, q in enumerate(charges_ring):
        # charges on y–z ring; x_i = 0
        yq, zq = a*np.cos(theta[i]), a*np.sin(theta[i])
        dx = x
        r2 = dx**2 + yq**2 + zq**2
        E += kC * q * dx / np.power(r2, 1.5)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.plot(x, E, lw=2)
    ax1.set_xlabel("x (m)"); ax1.set_ylabel("E (N/C)"); ax1.set_title("Axial Field (discrete)")

    circ = np.linspace(0, 2*np.pi, 200)
    ax2.plot(a*np.cos(circ), a*np.sin(circ), "b--")
    for t in theta:
        y, z = a*np.cos(t), a*np.sin(t)
        ax2.scatter(y, z, color="red", s=80, edgecolor="k")
    ax2.set_aspect("equal"); ax2.set_xlabel("y (m)"); ax2.set_ylabel("z (m)")
    ax2.set_title(f"{N} Point Charges on Ring")
    st.pyplot(fig, clear_figure=True)

# FOURIER TRANSFORMS

elif mode == "Fourier Transform":
    st.markdown(r"$$S(\omega)=\int s(t)e^{-i\omega t}\,dt$$")
    freq = st.number_input("Base Frequency (ω₀)", -100.0, 100.0, 1.0)
    duration = st.number_input("Time Window (×π)", -100.0, 100.0, 2.0)
    harmonics = int(st.number_input("Number of Harmonics", 1, 100, 10))

    t = np.linspace(-abs(duration)*np.pi, abs(duration)*np.pi, 3000)
    signal = np.zeros_like(t)
    for k in range(1, harmonics+1):
        signal += (1.0/k) * np.sin(k * freq * t)
    signal /= (np.max(np.abs(signal)) + 1e-20)

    f = np.fft.fftfreq(len(t), d=(t[1]-t[0]))
    f = np.fft.fftshift(f)
    F = np.fft.fftshift(np.fft.fft(signal))
    F_mag = np.abs(F) / (np.max(np.abs(F)) + 1e-20)
    mask = (f >= -20) & (f <= 20)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
    ax1.plot(t, signal, lw=2); ax1.set_title("s(t)")
    ax1.set_xlabel("t"); ax1.set_ylabel("Amplitude")
    ax2.stem(f[mask], F_mag[mask], basefmt=" ", linefmt="r-", markerfmt="ro")
    ax2.set_title("|S(ω)| (−20…20)"); ax2.set_xlabel("ω"); ax2.set_ylabel("Magnitude")
    fig.tight_layout()
    st.pyplot(fig, clear_figure=True)


# LAPLACE TRANSFORMS

elif mode == "Laplace Transform":
    st.subheader("🔹 Laplace Transform")

    st.latex(r"S(s)=\int_0^{\infty}s(t)e^{-st}\,dt")
    st.latex(r"s(t)=\frac{1}{2\pi i}\int_{\gamma-i\infty}^{\gamma+i\infty}S(s)e^{st}\,ds")

    a = st.number_input("Decay constant a", -10.0, 10.0, 1.0, 0.1)
    t = np.linspace(0, 10, 400)
    s_t = np.exp(-a * t)

    s = np.linspace(-10, 10, 400)
    S_s = 1.0 / (s + a + 1e-20)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.plot(t, s_t, lw=2, color="tab:blue")
    ax1.set_xlabel("t"); ax1.set_ylabel("s(t)")
    ax1.set_title("Time-Domain Decaying Signal")

    ax2.plot(s, np.real(S_s), "r-", label="Re[S(s)]")
    ax2.plot(s, np.imag(S_s), "b--", label="Im[S(s)]")
    ax2.axvline(-a, color="k", ls=":", lw=1.5)
    ax2.text(-a, 0.8, f"Pole at s={-a:+.2f}", ha="center")
    ax2.set_xlabel("Re[s]"); ax2.set_ylabel("Amplitude")
    ax2.set_title("Laplace Transform Spectrum")
    ax2.legend()
    st.pyplot(fig, clear_figure=True)


# MULTIPOLE ANALYSIS

elif mode == "Multipole Analysis":
    st.subheader("🧮 Multipole Expansion")

    st.latex(r"Q = \sum_i q_i")
    st.latex(r"\mathbf{p} = \sum_i q_i(\mathbf{r}_i - \mathbf{r}_c)")
    st.latex(r"Q_{ij} = \sum_i q_i\left[3(r_i-r_{c,i})(r_j-r_{c,j}) - |\mathbf{r}_i-\mathbf{r}_c|^2\delta_{ij}\right]")

    n = st.number_input("Number of Charges", 1, 6, 2)
    charges = []
    cols = st.columns(n)
    for i in range(n):
        with cols[i]:
            q = st.slider(f"q{i+1} (C)", -5.0, 5.0, 1.0 if i % 2 == 0 else -1.0, 0.1)
            x = st.slider(f"x{i+1}", -5.0, 5.0, -2.0 + i, 0.1)
            y = st.slider(f"y{i+1}", -5.0, 5.0, 0.0, 0.1)
            z = st.slider(f"z{i+1}", -5.0, 5.0, 0.0, 0.1)
            charges.append({"q": q, "r": np.array([x, y, z])})

    Qtot = sum(c["q"] for c in charges)
    rc = sum(c["q"] * c["r"] for c in charges) / (Qtot if abs(Qtot) > 1e-12 else 1.0)
    p = np.zeros(3)
    Qij = np.zeros((3, 3))
    for c in charges:
        q = c["q"]
        rrel = c["r"] - rc
        p += q * rrel
        r2 = np.dot(rrel, rrel)
        Qij += q * (3 * np.outer(rrel, rrel) - r2 * np.eye(3))
    if abs(Qtot) > 1e-12:
        Qij /= abs(Qtot)

    st.write(f"**Monopole Q = {Qtot:+.3e} C**")
    st.write(f"**Dipole p = [{p[0]:+.3e}, {p[1]:+.3e}, {p[2]:+.3e}] C·m**")
    st.write("**Quadrupole Tensor (normalized):**")
    st.dataframe(np.round(Qij, 3))

    show_m = st.checkbox("Show Monopole Field", True)
    show_d = st.checkbox("Show Dipole Field", True)
    show_q = st.checkbox("Show Quadrupole Field", True)

    extent = 6.0
    ngrid = 150
    X, Y = np.meshgrid(np.linspace(-extent, extent, ngrid), np.linspace(-extent, extent, ngrid))
    R = np.sqrt(X**2 + Y**2) + 1e-12
    V = np.zeros_like(X)

    if show_m:  V += kC * Qtot / R
    if show_d:  V += kC * (p[0]*X + p[1]*Y) / (R**3)
    if show_q:
        rx, ry = X, Y
        rQr = Qij[0,0]*rx**2 + 2*Qij[0,1]*rx*ry + Qij[1,1]*ry**2
        V += 0.5 * kC * rQr / (R**5)

    V = np.clip(V, -np.percentile(np.abs(V), 99), np.percentile(np.abs(V), 99))
    figM, axM = plt.subplots(figsize=(6,5))
    im = axM.imshow(V.T, origin="lower", extent=[-extent, extent, -extent, extent],
                    cmap="coolwarm", aspect="equal")
    axM.contour(X, Y, V, colors="k", linewidths=0.5, levels=12)
    axM.set_xlabel("x (m)"); axM.set_ylabel("y (m)")
    axM.set_title("Multipole Potential (z=0 plane)")
    figM.colorbar(im, ax=axM, label="Potential (V)")
    st.pyplot(figM, clear_figure=True)
