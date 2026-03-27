"""
Q-VIS Lab — Quantum Protocol & Algorithm Visual Simulator
Problem Statement 21 | QtHack04 Hackathon (Phase 1)

Enhanced Edition: Premium Bloch sphere, rich explanations,
State Preparation algorithm, polished UI.

Run:
    streamlit run app.py
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
import random
import math

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Q-VIS Lab | Quantum Visual Simulator",
    page_icon="⚛",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS — Futuristic Lab Theme (No emojis)
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;600;700;900&family=Exo+2:wght@300;400;500;600&display=swap');

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'Exo 2', sans-serif;
    background-color: #f0f4fa;
    color: #0f172a;
}

.stApp {
    background: linear-gradient(160deg, #eef2fc 0%, #e8eefa 40%, #f3f0ff 100%);
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #060d1e 0%, #0b1628 100%);
    border-right: 1px solid rgba(0,212,255,0.18);
    box-shadow: 4px 0 30px rgba(0,0,0,0.4);
}
[data-testid="stSidebar"] * { color: #c8e0f4 !important; }
[data-testid="stSidebar"] .stRadio label { 
    font-family: 'Share Tech Mono', monospace !important; 
    font-size: 0.82rem;
    letter-spacing: 0.5px;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    font-family: 'Orbitron', monospace !important;
    color: #00d4ff !important;
}

/* ── Headings ── */
h1, h2, h3 {
    font-family: 'Orbitron', monospace !important;
    color: #0b1220 !important;
    letter-spacing: 2px;
}

/* ── Neon Title ── */
.neon-title {
    font-family: 'Orbitron', monospace !important;
    color: #0b1220;
    text-shadow: 0 0 20px rgba(0,212,255,0.4), 0 0 40px rgba(0,212,255,0.15);
}

/* ── Cards ── */
.card {
    background: rgba(255,255,255,0.92);
    border: 1px solid rgba(15,23,42,0.08);
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 2px 24px rgba(0,0,0,0.06), 0 1px 3px rgba(0,0,0,0.04);
    backdrop-filter: blur(4px);
    margin-bottom: 12px;
}

.card-accent {
    background: rgba(255,255,255,0.92);
    border-left: 3px solid #00d4ff;
    border-radius: 0 16px 16px 0;
    padding: 18px 20px;
    box-shadow: 0 2px 24px rgba(0,212,255,0.06);
    margin-bottom: 12px;
}

/* ── Dark Visualization Panels ── */
.dark-panel {
    background: linear-gradient(145deg, #040b1a 0%, #071120 60%, #060e1c 100%);
    border: 1px solid rgba(0,212,255,0.2);
    border-radius: 18px;
    padding: 16px;
    box-shadow: 0 0 30px rgba(0,212,255,0.1), inset 0 1px 0 rgba(255,255,255,0.04);
    margin-bottom: 12px;
}

/* ── Buttons ── */
.stButton > button {
    font-family: 'Orbitron', monospace !important;
    font-size: 0.72rem;
    letter-spacing: 1.5px;
    border: 1px solid rgba(0,212,255,0.35);
    background: rgba(0,212,255,0.06);
    color: #0b1220;
    border-radius: 10px;
    width: 100%;
    padding: 8px 4px;
    transition: all 0.2s ease;
    font-weight: 600;
}
.stButton > button:hover {
    border-color: #00d4ff;
    color: #00d4ff;
    box-shadow: 0 0 18px rgba(0,212,255,0.3), 0 0 40px rgba(0,212,255,0.1);
    background: rgba(0,212,255,0.1);
    transform: translateY(-1px);
}

/* ── Metrics ── */
[data-testid="metric-container"] {
    background: white;
    border: 1px solid rgba(15,23,42,0.08);
    border-radius: 14px;
    padding: 12px 16px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.04);
}

/* ── Code ── */
code {
    background: rgba(0,212,255,0.07) !important;
    color: #0b3055 !important;
    font-family: 'Share Tech Mono', monospace !important;
    border-radius: 6px;
    padding: 2px 8px;
    font-size: 0.88em;
}

/* ── Info boxes ── */
.stAlert { border-radius: 12px !important; }
.stInfo { 
    background: rgba(0,212,255,0.06) !important;
    border-left: 3px solid #00d4ff !important;
    border-radius: 0 12px 12px 0 !important;
}

/* ── Divider ── */
hr { border-color: rgba(0,212,255,0.12) !important; }

/* ── Selectbox & Slider labels ── */
label { font-family: 'Share Tech Mono', monospace !important; font-size: 0.8rem !important; }

/* ── Status badges ── */
.badge {
    display: inline-block;
    background: rgba(0,212,255,0.1);
    border: 1px solid rgba(0,212,255,0.3);
    border-radius: 20px;
    padding: 2px 12px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.72rem;
    color: #0077aa;
    letter-spacing: 1px;
}

/* ── Step cards for algorithms ── */
.step-card {
    background: linear-gradient(135deg, #f8faff, #f0f6ff);
    border: 1px solid rgba(0,212,255,0.2);
    border-radius: 12px;
    padding: 14px 18px;
    margin-bottom: 8px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.82rem;
}

/* ── Gate history pill ── */
.gate-pill {
    display: inline-block;
    background: rgba(0,212,255,0.08);
    border: 1px solid rgba(0,212,255,0.25);
    border-radius: 20px;
    padding: 2px 10px;
    margin: 2px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.75rem;
    color: #0b3055;
}

/* ── Roadmap item ── */
.roadmap-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 14px;
    border-left: 2px solid rgba(124,58,237,0.4);
    margin-bottom: 8px;
    background: rgba(124,58,237,0.04);
    border-radius: 0 10px 10px 0;
    font-size: 0.88rem;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# QUANTUM ENGINE
# ─────────────────────────────────────────────

class QuantumState:
    """Single-qubit quantum state: |ψ⟩ = α|0⟩ + β|1⟩"""

    def __init__(self):
        self.psi = np.array([1+0j, 0+0j], dtype=complex)

    def init(self, basis: str):
        states = {
            "|0⟩":  np.array([1, 0], dtype=complex),
            "|1⟩":  np.array([0, 1], dtype=complex),
            "|+⟩":  np.array([1, 1], dtype=complex) / np.sqrt(2),
            "|−⟩":  np.array([1, -1], dtype=complex) / np.sqrt(2),
            "|i⟩":  np.array([1, 1j], dtype=complex) / np.sqrt(2),
            "|-i⟩": np.array([1, -1j], dtype=complex) / np.sqrt(2),
        }
        self.psi = states.get(basis, states["|0⟩"]).copy()
        self.normalize()

    def init_bloch(self, theta_deg, phi_deg):
        """Set state from Bloch sphere angles: θ (polar), φ (azimuthal)."""
        t = np.radians(theta_deg)
        p = np.radians(phi_deg)
        self.psi = np.array([
            np.cos(t / 2),
            np.exp(1j * p) * np.sin(t / 2)
        ], dtype=complex)
        self.normalize()

    def normalize(self):
        n = np.linalg.norm(self.psi)
        if n > 1e-12:
            self.psi /= n

    def apply(self, U):
        self.psi = U @ self.psi
        self.normalize()

    @property
    def alpha(self): return self.psi[0]

    @property
    def beta(self): return self.psi[1]

    @property
    def p0(self): return float(abs(self.alpha) ** 2)

    @property
    def p1(self): return float(abs(self.beta) ** 2)

    @property
    def bloch(self):
        a, b = self.alpha, self.beta
        x = 2 * (a * np.conj(b)).real
        y = 2 * (a * np.conj(b)).imag
        z = abs(a) ** 2 - abs(b) ** 2
        return float(x), float(y), float(z)

    @property
    def bloch_angles(self):
        """Return (theta_deg, phi_deg) for Bloch sphere angles."""
        a = self.alpha
        theta = 2 * np.arccos(min(abs(a), 1.0))
        theta_deg = np.degrees(theta)
        if abs(self.beta) < 1e-10:
            phi_deg = 0.0
        else:
            phi_rad = np.angle(self.beta) - np.angle(a)
            phi_deg = np.degrees(phi_rad) % 360
        return float(theta_deg), float(phi_deg)

    def measure(self):
        r = 0 if random.random() < self.p0 else 1
        self.psi = (np.array([1, 0], dtype=complex) if r == 0
                    else np.array([0, 1], dtype=complex))
        return r


# ─────────────────────────────────────────────
# GATE DEFINITIONS
# ─────────────────────────────────────────────

GATE_INFO = {
    "H": {
        "matrix": lambda: np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2),
        "desc": "Hadamard — Creates equal superposition. Rotates |0⟩ to |+⟩ (equator).",
        "rotation": "π rotation about the X+Z diagonal axis"
    },
    "X": {
        "matrix": lambda: np.array([[0, 1], [1, 0]], dtype=complex),
        "desc": "Pauli-X — Quantum NOT gate. Flips |0⟩↔|1⟩.",
        "rotation": "π rotation about the X-axis"
    },
    "Y": {
        "matrix": lambda: np.array([[0, -1j], [1j, 0]], dtype=complex),
        "desc": "Pauli-Y — Flips state and adds phase shift.",
        "rotation": "π rotation about the Y-axis"
    },
    "Z": {
        "matrix": lambda: np.array([[1, 0], [0, -1]], dtype=complex),
        "desc": "Pauli-Z — Phase flip. Rotates around Z-axis, changes relative phase.",
        "rotation": "π rotation about the Z-axis"
    },
    "S": {
        "matrix": lambda: np.array([[1, 0], [0, 1j]], dtype=complex),
        "desc": "S Gate — Applies π/2 phase to |1⟩ (Z^(1/2)).",
        "rotation": "π/2 rotation about the Z-axis"
    },
    "T": {
        "matrix": lambda: np.array([[1, 0], [0, np.exp(1j*np.pi/4)]], dtype=complex),
        "desc": "T Gate — Applies π/4 phase to |1⟩ (Z^(1/4)).",
        "rotation": "π/4 rotation about the Z-axis"
    },
}

def gate_Rx(theta_deg):
    t = np.radians(theta_deg)
    return np.array([
        [np.cos(t/2), -1j*np.sin(t/2)],
        [-1j*np.sin(t/2), np.cos(t/2)]
    ], dtype=complex)

def gate_Ry(theta_deg):
    t = np.radians(theta_deg)
    return np.array([
        [np.cos(t/2), -np.sin(t/2)],
        [np.sin(t/2), np.cos(t/2)]
    ], dtype=complex)

def gate_Rz(theta_deg):
    t = np.radians(theta_deg)
    return np.array([
        [np.exp(-1j*t/2), 0],
        [0, np.exp(1j*t/2)]
    ], dtype=complex)


# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────

def init_session():
    defaults = {
        "qs": QuantumState(),
        "history": [],
        "trail": [],
        "meas_results": [],
        "last_meas": None,
        "info_text": "Welcome to Q-VIS Lab. Initialize a state and apply quantum gates.",
        "info_detail": "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_session()
qs = st.session_state.qs


# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

def push_trail():
    x, y, z = qs.bloch
    st.session_state.trail.append((x, y, z))
    if len(st.session_state.trail) > 120:
        st.session_state.trail = st.session_state.trail[-120:]

def fmt_complex(c):
    sign = "+" if c.imag >= 0 else "−"
    return f"{c.real:+.4f} {sign} {abs(c.imag):.4f}i"

def fmt_prob(p):
    return f"{p*100:.2f}%"

def apply_gate(name):
    push_trail()
    qs.apply(GATE_INFO[name]["matrix"]())
    push_trail()
    st.session_state.history.append(name)
    theta, phi = qs.bloch_angles
    st.session_state.info_text = f"Applied {name} Gate. {GATE_INFO[name]['desc']}"
    st.session_state.info_detail = (
        f"Bloch angles: θ = {theta:.1f}°, φ = {phi:.1f}°. "
        f"P(|0⟩) = {fmt_prob(qs.p0)} · P(|1⟩) = {fmt_prob(qs.p1)}"
    )


# ─────────────────────────────────────────────
# PREMIUM BLOCH SPHERE VISUAL (Reference style)
# ─────────────────────────────────────────────

def make_bloch_figure(x, y, z, trail, height=520):
    fig = go.Figure()

    # ─────────────────────────────────────────────
    # 1. Transparent Premium Sphere
    # ─────────────────────────────────────────────
    u = np.linspace(0, 2*np.pi, 100)
    v = np.linspace(0, np.pi, 70)
    sx = np.outer(np.cos(u), np.sin(v))
    sy = np.outer(np.sin(u), np.sin(v))
    sz = np.outer(np.ones_like(u), np.cos(v))

    fig.add_trace(go.Surface(
        x=sx, y=sy, z=sz,
        colorscale=[
            [0, "rgba(0,20,60,0.18)"],
            [0.5, "rgba(0,140,255,0.10)"],
            [1, "rgba(0,212,255,0.08)"],
        ],
        opacity=0.28,
        showscale=False,
        hoverinfo="skip",
        lighting=dict(ambient=0.9, diffuse=0.2, specular=0.05, roughness=0.9),
    ))

    # ─────────────────────────────────────────────
    # 2. Dense Skeleton Grid (Full Coverage)
    # ─────────────────────────────────────────────
    t = np.linspace(0, 2*np.pi, 240)

    # Multiple latitude rings
    latitudes = np.linspace(-0.9, 0.9, 9)
    for z_lat in latitudes:
        r = np.sqrt(max(0, 1 - z_lat**2))
        fig.add_trace(go.Scatter3d(
            x=r*np.cos(t),
            y=r*np.sin(t),
            z=np.full_like(t, z_lat),
            mode="lines",
            line=dict(color="rgba(0,212,255,0.15)", width=1),
            hoverinfo="skip",
            showlegend=False
        ))

    # Multiple meridians
    for phi in np.linspace(0, np.pi, 12):
        fig.add_trace(go.Scatter3d(
            x=np.cos(phi)*np.sin(t),
            y=np.sin(phi)*np.sin(t),
            z=np.cos(t),
            mode="lines",
            line=dict(color="rgba(167,93,255,0.12)", width=1),
            hoverinfo="skip",
            showlegend=False
        ))

    # ─────────────────────────────────────────────
    # 3. Principal Axes
    # ─────────────────────────────────────────────
    axes = [
        ([-1.6,1.6],[0,0],[0,0],"rgba(0,212,255,0.9)"),
        ([0,0],[-1.6,1.6],[0,0],"rgba(167,93,255,0.9)"),
        ([0,0],[0,0],[-1.6,1.6],"rgba(16,185,129,0.9)")
    ]
    for ax in axes:
        fig.add_trace(go.Scatter3d(
            x=ax[0], y=ax[1], z=ax[2],
            mode="lines",
            line=dict(color=ax[3], width=4),
            hoverinfo="skip",
            showlegend=False
        ))

    # ─────────────────────────────────────────────
    # 4. State Trail (Fading)
    # ─────────────────────────────────────────────
    if len(trail) > 1:
        tx = [p[0] for p in trail]
        ty = [p[1] for p in trail]
        tz = [p[2] for p in trail]
        n = len(tx)
        for i in range(max(0, n-70), n-1):
            alpha = 0.05 + 0.6*(i-(n-70))/70 if n > 70 else 0.4
            fig.add_trace(go.Scatter3d(
                x=tx[i:i+2],
                y=ty[i:i+2],
                z=tz[i:i+2],
                mode="lines",
                line=dict(color=f"rgba(0,212,255,{alpha:.2f})", width=3),
                hoverinfo="skip",
                showlegend=False
            ))

    # ─────────────────────────────────────────────
    # 5. State Vector
    # ─────────────────────────────────────────────
    fig.add_trace(go.Scatter3d(
        x=[0, x],
        y=[0, y],
        z=[0, z],
        mode="lines",
        line=dict(color="rgba(0,212,255,1)", width=8),
        hoverinfo="skip",
        showlegend=False
    ))

    # Arrow tip
    fig.add_trace(go.Scatter3d(
        x=[x], y=[y], z=[z],
        mode="markers",
        marker=dict(size=10, color="#00d4ff",
                    line=dict(color="white", width=2)),
        hovertemplate=(
            "<b>Bloch Coordinates</b><br>"
            "x = %{x:.4f}<br>"
            "y = %{y:.4f}<br>"
            "z = %{z:.4f}<extra></extra>"
        ),
        showlegend=False
    ))

    # ─────────────────────────────────────────────
    # 6. Projection Crosshair Guides
    # ─────────────────────────────────────────────
    projections = [
        ([x,x],[y,y],[z,0]),
        ([x,x],[y,0],[0,0]),
        ([x,0],[y,y],[0,0]),
    ]
    for px,py,pz in projections:
        fig.add_trace(go.Scatter3d(
            x=px,y=py,z=pz,
            mode="lines",
            line=dict(color="rgba(0,212,255,0.25)", width=2, dash="dot"),
            hoverinfo="skip",
            showlegend=False
        ))

    # ─────────────────────────────────────────────
    # 7. Layout
    # ─────────────────────────────────────────────
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0,r=0,t=10,b=0),
        height=height,
        scene=dict(
            bgcolor="rgba(4,11,26,0.97)",
            xaxis=dict(range=[-1.6,1.6], showticklabels=False,
                       showgrid=False, zeroline=False, showspikes=False),
            yaxis=dict(range=[-1.6,1.6], showticklabels=False,
                       showgrid=False, zeroline=False, showspikes=False),
            zaxis=dict(range=[-1.6,1.6], showticklabels=False,
                       showgrid=False, zeroline=False, showspikes=False),
            aspectmode="cube",
            camera=dict(eye=dict(x=1.45,y=1.35,z=0.9)),
        ),
        uirevision="bloch"
    )

    return fig

def make_prob_figure(p0, p1):
    fig = go.Figure(data=[
        go.Bar(
            x=["|0⟩", "|1⟩"],
            y=[p0, p1],
            marker_color=["#00d4ff", "#a75dff"],
            text=[f"{p0*100:.1f}%", f"{p1*100:.1f}%"],
            textposition='auto',
        )
    ])
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=0, t=10, b=0),
        yaxis=dict(range=[0, 1.05], showgrid=False, zeroline=False, showticklabels=False),
        xaxis=dict(showgrid=False, zeroline=False),
        height=180,
        font=dict(color="#4a8aaa")
    )
    return fig

def make_hist_figure(results, title=None):
    if not results:
        c0, c1 = 0, 0
    else:
        c0 = results.count(0)
        c1 = results.count(1)
        
    total = c0 + c1
    p0 = c0 / total if total > 0 else 0
    p1 = c1 / total if total > 0 else 0
    
    fig = go.Figure(data=[
        go.Bar(
            x=["|0⟩", "|1⟩"],
            y=[c0, c1],
            marker_color=["#00d4ff", "#a75dff"],
            text=[f"Count: {c0}<br>{p0*100:.1f}%", f"Count: {c1}<br>{p1*100:.1f}%"],
            textposition='auto',
        )
    ])
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=0, t=30 if title else 10, b=0),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        xaxis=dict(showgrid=False, zeroline=False),
        height=200,
        font=dict(color="#4a8aaa")
    )
    if title:
        fig.update_layout(title=dict(text=title, font=dict(color="#c8e0f4", size=14), x=0.5))
    return fig


# ─────────────────────────────────────────────
# SIDEBAR NAVIGATION (No emojis)
# ─────────────────────────────────────────────

with st.sidebar:
    st.markdown("<h2 style='text-align:center;font-size:1.1rem;'>Q-VIS LAB</h2>", unsafe_allow_html=True)
    st.markdown(
        "<p style='font-family:Share Tech Mono;font-size:0.7rem;color:#4a7090;"
        "text-align:center;'>PS-21 · Phase 1 · QtHack04</p>",
        unsafe_allow_html=True
    )
    st.divider()

    page = st.radio(
        "Navigation",
        ["Home", "Qubit Playground", "Measurement Lab", "Algorithms Demo", "About"],
        label_visibility="collapsed"
    )

    st.divider()
    st.markdown("### Quick State")
    init_state = st.selectbox(
        "Initialize State",
        ["|0⟩", "|1⟩", "|+⟩", "|−⟩", "|i⟩", "|-i⟩"],
        label_visibility="collapsed"
    )

    if st.button("SET STATE"):
        qs.init(init_state)
        st.session_state.history = [f"INIT({init_state})"]
        st.session_state.meas_results = []
        st.session_state.last_meas = None
        st.session_state.trail = []
        push_trail()
        st.session_state.info_text = f"Initialized to {init_state}"
        st.session_state.info_detail = (
            f"P(|0⟩) = {fmt_prob(qs.p0)} · P(|1⟩) = {fmt_prob(qs.p1)}"
        )

    if st.button("RESET ALL"):
        qs.init("|0⟩")
        st.session_state.history = []
        st.session_state.meas_results = []
        st.session_state.last_meas = None
        st.session_state.trail = []
        push_trail()
        st.session_state.info_text = "Simulator reset to |0⟩."
        st.session_state.info_detail = ""

    st.divider()

    x_s, y_s, z_s = qs.bloch
    st.markdown(f"""
<div style='font-family:Share Tech Mono;font-size:0.72rem;color:#4a8aaa;line-height:1.8;'>
<b>STATE VECTOR</b><br>
α = {fmt_complex(qs.alpha)}<br>
β = {fmt_complex(qs.beta)}<br>
<br><b>PROBABILITIES</b><br>
P(0) = {fmt_prob(qs.p0)}<br>
P(1) = {fmt_prob(qs.p1)}<br>
<br><b>BLOCH COORDS</b><br>
x={x_s:.3f} y={y_s:.3f} z={z_s:.3f}
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# GLOBAL HEADER BAR
# ─────────────────────────────────────────────

x, y, z = qs.bloch
p0, p1 = qs.p0, qs.p1

st.markdown("""
<div style='display:flex;align-items:center;gap:16px;margin-bottom:4px;'>
  <span class='neon-title' style='font-size:1.35rem;'>Q-VIS LAB</span>
  <span class='badge'>PHASE 1</span>
  <span class='badge'>SINGLE-QUBIT</span>
  <span class='badge'>QtHack04 · PS-21</span>
</div>
<p style='font-family:Share Tech Mono;font-size:0.78rem;color:#475569;margin-top:2px;'>
Quantum Visual Simulator · State Preparation · Gates · Bloch Sphere · Measurement · Algorithms
</p>
""", unsafe_allow_html=True)
st.divider()


# ═══════════════════════════════════════════════════════════════
# PAGE: HOME
# ═══════════════════════════════════════════════════════════════
if page == "Home":
    col1, col2 = st.columns([1.55, 1], gap="large")

    with col1:
        st.markdown("""
<div class='card'>
<h3 style='margin-top:0;font-size:1rem;'>Problem Statement 21</h3>
<b>Quantum Protocol & Algorithm Visual Simulator</b>
<br><br>
Quantum computing uses superposition and interference to process information in ways that classical systems cannot.
However, quantum behavior is hard to understand using equations alone.
<br><br>
<b>Q-VIS Lab</b> provides an interactive environment where you can prepare a qubit state, apply unitary gates,
visualize evolution on the Bloch sphere, and observe measurement collapse.
<br><br>
<span style='font-family:Share Tech Mono;font-size:0.8rem;color:#0077aa;'>
STATE PREP → GATES → BLOCH EVOLUTION → MEASUREMENT COLLAPSE
</span>
</div>
""", unsafe_allow_html=True)

        st.markdown("### Key Concepts")
        cc1, cc2 = st.columns(2)

        concepts = [
            ("Qubit", "A two-level quantum system represented by complex amplitudes α and β."),
            ("Superposition", "A linear combination α|0⟩ + β|1⟩ that exists before measurement."),
            ("Measurement", "Collapses the qubit probabilistically using Born rule."),
            ("Quantum Gates", "Unitary matrices that rotate the state vector on the Bloch sphere."),
        ]

        for i, (title, desc) in enumerate(concepts):
            col = cc1 if i % 2 == 0 else cc2
            with col:
                st.markdown(
                    f"<div class='card'><b>{title}</b><br>"
                    f"<span style='font-size:0.85rem;color:#334155;'>{desc}</span></div>",
                    unsafe_allow_html=True
                )

        st.markdown("""
<div class='card-accent'>
<b>Pipeline:</b><br>
<span style='font-family:Share Tech Mono;font-size:0.82rem;'>
|ψ⟩ INIT → [H / X / Y / Z / S / T / Rx / Ry / Rz] → BLOCH SPHERE → MEASURE → |0⟩ or |1⟩
</span>
</div>
""", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='dark-panel'>", unsafe_allow_html=True)
        st.markdown("<p style='font-family:Share Tech Mono;font-size:0.75rem;color:#4a8aaa;text-align:center;margin:0 0 6px 0;'>CURRENT QUBIT STATE</p>", unsafe_allow_html=True)

        st.plotly_chart(
            make_bloch_figure(x, y, z, st.session_state.trail, height=430),
            use_container_width=True,
            config={"displayModeBar": False}
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown(f"""
<div class='card' style='text-align:center;'>
<span style='font-family:Share Tech Mono;font-size:0.9rem;'>
|ψ⟩ = <b>{fmt_complex(qs.alpha)}</b> |0⟩ + <b>{fmt_complex(qs.beta)}</b> |1⟩
</span><br>
<span style='font-size:0.8rem;color:#475569;'>
P(|0⟩) = {fmt_prob(p0)} · P(|1⟩) = {fmt_prob(p1)}
</span>
</div>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# PAGE: QUBIT PLAYGROUND
# ═══════════════════════════════════════════════════════════════
elif page == "Qubit Playground":
    st.markdown("## Qubit Playground")

    left, right = st.columns([1, 1.75], gap="large")

    with left:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("#### Gate Controls")

        gcol1, gcol2, gcol3 = st.columns(3)
        gates = list(GATE_INFO.keys())

        for idx, g in enumerate(gates):
            col = [gcol1, gcol2, gcol3][idx % 3]
            with col:
                if st.button(g, key=f"gate_{g}"):
                    apply_gate(g)

        st.divider()
        st.markdown("#### Rotation Gates")

        rx = st.slider("Rx (θ°)", -180, 180, 0, 5, key="sl_rx")
        ry = st.slider("Ry (θ°)", -180, 180, 0, 5, key="sl_ry")
        rz = st.slider("Rz (θ°)", -180, 180, 0, 5, key="sl_rz")

        if st.button("APPLY ROTATIONS"):
            push_trail()
            ops = []

            if rx != 0:
                qs.apply(gate_Rx(rx))
                st.session_state.history.append(f"Rx({rx}°)")
                ops.append(f"Rx({rx}°)")
            if ry != 0:
                qs.apply(gate_Ry(ry))
                st.session_state.history.append(f"Ry({ry}°)")
                ops.append(f"Ry({ry}°)")
            if rz != 0:
                qs.apply(gate_Rz(rz))
                st.session_state.history.append(f"Rz({rz}°)")
                ops.append(f"Rz({rz}°)")

            push_trail()

            theta, phi = qs.bloch_angles
            if ops:
                st.session_state.info_text = f"Applied rotations: {', '.join(ops)}"
                st.session_state.info_detail = (
                    f"Rotation gates perform unitary rotations of the Bloch vector. "
                    f"New angles: θ={theta:.1f}°, φ={phi:.1f}°."
                )
            else:
                st.session_state.info_text = "All rotation sliders are 0°. Move a slider then apply."
                st.session_state.info_detail = ""

        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown("<div class='dark-panel'>", unsafe_allow_html=True)
        st.markdown(
            "<p style='font-family:Share Tech Mono;font-size:0.72rem;color:#4a8aaa;"
            "text-align:center;margin:0 0 4px 0;'>BLOCH SPHERE — LIVE STATE</p>",
            unsafe_allow_html=True
        )

        st.plotly_chart(
            make_bloch_figure(x, y, z, st.session_state.trail),
            use_container_width=True,
            config={"displayModeBar": False}
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.divider()

    colA, colB, colC = st.columns([1.2, 1.2, 1.6], gap="medium")

    with colA:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("#### State Vector")

        st.markdown(f"""
<span style='font-family:Share Tech Mono;font-size:0.85rem;'>
|ψ⟩ = α|0⟩ + β|1⟩<br><br>
α = <code>{fmt_complex(qs.alpha)}</code><br>
β = <code>{fmt_complex(qs.beta)}</code><br><br>
|α|² = <b>{fmt_prob(p0)}</b><br>
|β|² = <b>{fmt_prob(p1)}</b>
</span>
""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with colB:
        st.markdown("<div class='dark-panel'>", unsafe_allow_html=True)
        st.markdown(
            "<p style='font-family:Share Tech Mono;font-size:0.72rem;color:#4a8aaa;margin:0 0 4px;'>PROBABILITIES</p>",
            unsafe_allow_html=True
        )
        st.plotly_chart(make_prob_figure(p0, p1), use_container_width=True,
                        config={"displayModeBar": False})
        st.markdown("</div>", unsafe_allow_html=True)

    with colC:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("#### Explanation Panel")

        st.info(st.session_state.info_text)
        if st.session_state.info_detail:
            st.caption(st.session_state.info_detail)

        if st.session_state.history:
            st.markdown("**Gate History:**")
            pills = " ".join(
                f"<span class='gate-pill'>{g}</span>"
                for g in st.session_state.history[-15:]
            )
            st.markdown(pills, unsafe_allow_html=True)
        else:
            st.markdown("<span style='color:#94a3b8;font-size:0.8rem;'>No gates applied yet.</span>",
                        unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# PAGE: MEASUREMENT LAB
# ═══════════════════════════════════════════════════════════════
elif page == "Measurement Lab":
    st.markdown("## Measurement Lab")

    col1, col2 = st.columns([1.2, 1], gap="large")

    with col1:
        st.markdown("<div class='dark-panel'>", unsafe_allow_html=True)
        st.markdown(
            "<p style='font-family:Share Tech Mono;font-size:0.72rem;color:#4a8aaa;margin:0 0 4px;'>PROBABILITY DISTRIBUTION</p>",
            unsafe_allow_html=True
        )
        st.plotly_chart(make_prob_figure(p0, p1), use_container_width=True,
                        config={"displayModeBar": False})
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("#### Single Measurement")

        c_btn, c_res = st.columns([1, 1])

        with c_btn:
            if st.button("MEASURE"):
                push_trail()
                r = qs.measure()
                push_trail()
                st.session_state.last_meas = r
                st.session_state.meas_results.append(r)

                st.session_state.info_text = (
                    f"Measurement result = |{r}⟩. State collapsed into computational basis."
                )
                st.session_state.info_detail = (
                    "This uses the Born Rule: probability is given by squared magnitude of amplitude."
                )

        with c_res:
            if st.session_state.last_meas is not None:
                lbl = f"|{st.session_state.last_meas}⟩"
                col_hex = "#00d4ff" if st.session_state.last_meas == 0 else "#a75dff"
                st.markdown(
                    f"<div style='background:rgba(0,0,0,0.04);border:2px solid {col_hex};"
                    f"border-radius:12px;padding:12px;text-align:center;font-family:Orbitron;"
                    f"font-size:1.5rem;color:{col_hex};margin-top:4px;'>{lbl}</div>",
                    unsafe_allow_html=True
                )

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("#### Multi-Trial Simulation")

        n_trials = st.slider("Number of trials", 10, 1000, 200, 10)

        if st.button("RUN TRIALS"):
            snap = qs.psi.copy()
            results = []

            for _ in range(n_trials):
                qs.psi = snap.copy()
                results.append(qs.measure())

            qs.psi = snap.copy()
            st.session_state.meas_results.extend(results)
            st.success(f"Completed {n_trials} trials.")

        if st.button("CLEAR RESULTS"):
            st.session_state.meas_results = []
            st.session_state.last_meas = None

        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='dark-panel'>", unsafe_allow_html=True)
        st.markdown(
            "<p style='font-family:Share Tech Mono;font-size:0.72rem;color:#4a8aaa;margin:0 0 4px;'>MEASUREMENT HISTOGRAM</p>",
            unsafe_allow_html=True
        )

        if st.session_state.meas_results:
            st.plotly_chart(
                make_hist_figure(st.session_state.meas_results),
                use_container_width=True,
                config={"displayModeBar": False}
            )

            total = len(st.session_state.meas_results)
            c0 = st.session_state.meas_results.count(0)
            c1 = st.session_state.meas_results.count(1)

            st.markdown(
                f"<p style='font-family:Share Tech Mono;font-size:0.75rem;color:#4a8aaa;text-align:center;'>"
                f"Total: {total} · |0⟩: {c0} ({c0/total*100:.1f}%) · |1⟩: {c1} ({c1/total*100:.1f}%)</p>",
                unsafe_allow_html=True
            )
        else:
            st.info("No trials yet. Click MEASURE or RUN TRIALS.")

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='dark-panel'>", unsafe_allow_html=True)
        st.markdown(
            "<p style='font-family:Share Tech Mono;font-size:0.72rem;color:#4a8aaa;margin:0 0 4px;'>BLOCH SPHERE (POST-MEASUREMENT)</p>",
            unsafe_allow_html=True
        )
        st.plotly_chart(
            make_bloch_figure(x, y, z, st.session_state.trail, height=320),
            use_container_width=True,
            config={"displayModeBar": False}
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("#### The Born Rule & Collapse")
        st.markdown("""
**Measurement postulate:**  
Measuring a qubit in state |ψ⟩ = α|0⟩ + β|1⟩ yields:

- |0⟩ with probability **P(0) = |α|²**
- |1⟩ with probability **P(1) = |β|²**

After measurement, the state collapses into a classical bit.
The relative phase is destroyed and cannot be recovered.
""")
        st.markdown("</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# PAGE: ALGORITHMS DEMO
# ═══════════════════════════════════════════════════════════════
elif page == "Algorithms Demo":
    st.markdown("## Algorithms Demo (Phase 1)")

    algo = st.radio(
        "Select Algorithm",
        ["Algorithm 1: Quantum Coin Flip", "Algorithm 2: Arbitrary State Preparation"],
        horizontal=True
    )

    st.divider()

    # ── Algorithm 1: Quantum Coin Flip ──────────────────────────
    if "Coin" in algo:
        st.markdown("""
<div class='card-accent'>
<b>Quantum Coin Flip</b><br>
<span style='font-family:Share Tech Mono;font-size:0.82rem;'>
Circuit: |0⟩ → H → Measure
</span>
</div>
""", unsafe_allow_html=True)

        a1, a2 = st.columns([1, 1.5], gap="large")

        with a1:
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.markdown("#### Step-by-Step Execution")

            steps_done = st.session_state.get("coin_steps", 0)

            st.markdown(f"""
<div class='step-card' style='border-left: 3px solid {"#00d4ff" if steps_done >= 1 else "#ccc"};'>
Step 1 — Initialize<br>
<span style='color:#00d4ff;'>|ψ⟩ = |0⟩</span><br>
Bloch vector points to North Pole.
</div>

<div class='step-card' style='border-left: 3px solid {"#a75dff" if steps_done >= 2 else "#ccc"};'>
Step 2 — Apply Hadamard (H)<br>
<span style='color:#a75dff;'>|ψ⟩ = |+⟩</span><br>
P(0) = P(1) = 50%. State moves to equator.
</div>

<div class='step-card' style='border-left: 3px solid {"#10b981" if steps_done >= 3 else "#ccc"};'>
Step 3 — Measure<br>
Born rule collapses to <span style='color:#10b981;'>|0⟩ or |1⟩</span><br>
Outcome is fundamentally random.
</div>
""", unsafe_allow_html=True)

            s1, s2, s3 = st.columns(3)

            with s1:
                if st.button("STEP 1: INIT"):
                    qs.init("|0⟩")
                    st.session_state.trail = []
                    push_trail()
                    st.session_state["coin_steps"] = 1
                    st.session_state.history = ["INIT(|0⟩)"]

            with s2:
                if st.button("STEP 2: APPLY H"):
                    qs.init("|0⟩")
                    push_trail()
                    qs.apply(GATE_INFO["H"]["matrix"]())
                    push_trail()
                    st.session_state["coin_steps"] = 2
                    st.session_state.history = ["INIT(|0⟩)", "H"]

            with s3:
                if st.button("STEP 3: MEASURE"):
                    if st.session_state.get("coin_steps", 0) < 2:
                        qs.init("|0⟩")
                        qs.apply(GATE_INFO["H"]["matrix"]())
                    push_trail()
                    r = qs.measure()
                    push_trail()
                    st.session_state.last_meas = r
                    st.session_state.meas_results.append(r)
                    st.session_state["coin_steps"] = 3

            st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.markdown("#### Multi-Flip Simulation")

            n_flips = st.slider("Number of flips", 10, 2000, 500, 10)

            if st.button("RUN N FLIPS"):
                results = []
                for _ in range(n_flips):
                    qs.init("|0⟩")
                    qs.apply(GATE_INFO["H"]["matrix"]())
                    results.append(qs.measure())

                st.session_state.meas_results = results

                qs.init("|0⟩")
                qs.apply(GATE_INFO["H"]["matrix"]())
                st.session_state["coin_steps"] = 2

                st.success(f"{n_flips} flips complete. Results converge near 50/50.")

            st.markdown("</div>", unsafe_allow_html=True)

        with a2:
            st.markdown("<div class='dark-panel'>", unsafe_allow_html=True)
            st.markdown(
                "<p style='font-family:Share Tech Mono;font-size:0.72rem;color:#4a8aaa;text-align:center;'>BLOCH SPHERE SNAPSHOT</p>",
                unsafe_allow_html=True
            )

            x_c, y_c, z_c = qs.bloch
            st.plotly_chart(
                make_bloch_figure(x_c, y_c, z_c, st.session_state.trail, height=360),
                use_container_width=True,
                config={"displayModeBar": False}
            )
            st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("<div class='dark-panel'>", unsafe_allow_html=True)
            if st.session_state.meas_results:
                st.plotly_chart(
                    make_hist_figure(st.session_state.meas_results, "Coin Flip Histogram"),
                    use_container_width=True,
                    config={"displayModeBar": False}
                )
            else:
                st.info("Run flips to see histogram.")
            st.markdown("</div>", unsafe_allow_html=True)

    # ── Algorithm 2: State Preparation ──────────────────────────
    else:
        st.markdown("""
<div class='card-accent'>
<b>Arbitrary Qubit State Preparation</b><br>
<span style='font-family:Share Tech Mono;font-size:0.82rem;'>
|ψ⟩ = cos(θ/2)|0⟩ + e^(iφ)·sin(θ/2)|1⟩
</span>
</div>
""", unsafe_allow_html=True)

        b1, b2 = st.columns([1, 1.5], gap="large")

        with b1:
            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.markdown("#### Bloch Sphere Angles")

            theta_deg = st.slider(
                "θ — Polar angle (°)", 0, 180, 90, 1,
                help="0° = |0⟩, 90° = equator, 180° = |1⟩"
            )
            phi_deg = st.slider(
                "φ — Azimuthal angle (°)", 0, 360, 0, 1,
                help="Relative phase between |0⟩ and |1⟩."
            )

            if st.button("PREPARE STATE"):
                push_trail()
                qs.init_bloch(theta_deg, phi_deg)
                push_trail()
                st.session_state.history.append(f"PREP(θ={theta_deg}°,φ={phi_deg}°)")
                st.session_state.info_text = f"Prepared state at θ={theta_deg}°, φ={phi_deg}°"
                st.session_state.info_detail = (
                    "θ controls probability distribution. φ controls relative phase."
                )

            st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.markdown("#### Computed State Vector")

            t_r = np.radians(theta_deg)
            p_r = np.radians(phi_deg)

            alpha_preview = np.cos(t_r / 2)
            beta_preview = np.exp(1j * p_r) * np.sin(t_r / 2)

            p0_preview = alpha_preview**2
            p1_preview = abs(beta_preview)**2

            st.markdown(f"""
<span style='font-family:Share Tech Mono;font-size:0.82rem;'>
α = cos(θ/2) = <code>{alpha_preview:.4f}</code><br>
β = e^(iφ)·sin(θ/2) = <code>{fmt_complex(beta_preview)}</code><br><br>

P(|0⟩) = cos²(θ/2) = <b>{fmt_prob(p0_preview)}</b><br>
P(|1⟩) = sin²(θ/2) = <b>{fmt_prob(p1_preview)}</b>
</span>
""", unsafe_allow_html=True)

            st.markdown("</div>", unsafe_allow_html=True)

        with b2:
            st.markdown("<div class='dark-panel'>", unsafe_allow_html=True)
            st.markdown(
                "<p style='font-family:Share Tech Mono;font-size:0.72rem;color:#4a8aaa;text-align:center;'>STATE PREVIEW</p>",
                unsafe_allow_html=True
            )

            px = np.sin(t_r) * np.cos(p_r)
            py = np.sin(t_r) * np.sin(p_r)
            pz = np.cos(t_r)

            st.plotly_chart(
                make_bloch_figure(float(px), float(py), float(pz), st.session_state.trail, height=420),
                use_container_width=True,
                config={"displayModeBar": False}
            )

            st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("<div class='dark-panel'>", unsafe_allow_html=True)
            st.markdown(
                "<p style='font-family:Share Tech Mono;font-size:0.72rem;color:#4a8aaa;text-align:center;'>PROBABILITY DISTRIBUTION</p>",
                unsafe_allow_html=True
            )

            st.plotly_chart(
                make_prob_figure(p0_preview, p1_preview),
                use_container_width=True,
                config={"displayModeBar": False}
            )

            st.markdown("</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# PAGE: ABOUT
# ═══════════════════════════════════════════════════════════════
elif page == "About":
    st.markdown("## About / Documentation")

    c1, c2 = st.columns([1.2, 1], gap="large")

    with c1:
        st.markdown("""
<div class='card'>
<h3 style='margin-top:0;font-size:1rem;'>Problem Statement 21</h3>
<b>Quantum Protocol & Algorithm Visual Simulator</b><br>
QtHack04 Hackathon — Phase 1<br><br>
This simulator demonstrates single-qubit evolution through unitary gates,
Bloch sphere visualization, and probabilistic measurement collapse.
</div>
""", unsafe_allow_html=True)

        st.markdown("""
<div class='card'>
<h3 style='font-size:1rem;'>Math Summary</h3>

<b>Qubit state:</b><br>
<code>|ψ⟩ = α|0⟩ + β|1⟩   where |α|² + |β|² = 1</code><br><br>

<b>Gate evolution:</b><br>
<code>|ψ'⟩ = U|ψ⟩   where U†U = I</code><br><br>

<b>Measurement (Born Rule):</b><br>
<code>P(0) = |α|²,   P(1) = |β|²</code><br><br>

<b>Bloch sphere mapping:</b><br>
<code>x = 2·Re(αβ*)</code><br>
<code>y = 2·Im(αβ*)</code><br>
<code>z = |α|² − |β|²</code><br><br>

<b>Bloch parameterization:</b><br>
<code>|ψ⟩ = cos(θ/2)|0⟩ + e^(iφ)·sin(θ/2)|1⟩</code>
</div>
""", unsafe_allow_html=True)

    with c2:
        st.markdown("""
<div class='card'>
<h3 style='font-size:1rem;'>Tech Stack</h3>
<span style='font-family:Share Tech Mono;font-size:0.82rem;'>
• Streamlit — UI & session state<br>
• NumPy — complex linear algebra<br>
• Plotly — Bloch sphere and charts<br>
• Python 3.9+ (no external QC libraries required)
</span>
</div>
""", unsafe_allow_html=True)

        st.markdown("""
<div class='card'>
<h3 style='font-size:1rem;'>Phase 1 Features</h3>
<span style='font-family:Share Tech Mono;font-size:0.82rem;'>
State initialization<br>
Standard gates (H, X, Y, Z, S, T)<br>
Rotation gates (Rx, Ry, Rz)<br>
Premium Bloch sphere visualization<br>
Probability charts and histogram<br>
Measurement simulation (single and multi-run)<br>
Quantum Coin Flip demo<br>
Arbitrary State Preparation demo<br>
Gate history log and explanation panel<br>
</span>
</div>
""", unsafe_allow_html=True)

        st.markdown("""
<div class='card'>
<h3 style='font-size:1rem;'>Future Work (Phase 2)</h3>
""", unsafe_allow_html=True)

        roadmap = [
            "Multi-qubit systems using tensor products",
            "Entanglement and Bell state visualization",
            "Quantum Teleportation protocol",
            "BB84 Quantum Key Distribution",
            "Noise models (bit-flip, phase-flip, depolarizing)",
            "Grover's Search algorithm",
            "Shor's algorithm (simplified educational version)",
            "Qiskit backend integration"
        ]

        for text in roadmap:
            st.markdown(
                f"<div class='roadmap-item'><span style='font-size:0.85rem;'>{text}</span></div>",
                unsafe_allow_html=True
            )

        st.markdown("</div>", unsafe_allow_html=True)