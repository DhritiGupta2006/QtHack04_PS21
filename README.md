# ⚛ Quantum Protocol & Algorithm Visual Simulator
**Problem No. 21 — Phase 1**

---

## Setup & Run

### Step 1 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Run the app
```bash
streamlit run app.py
```

The app opens automatically at **http://localhost:8501**

---

## Features

### Quantum Physics Engine (NumPy)
- Full complex-number qubit math: |ψ⟩ = α|0⟩ + β|1⟩
- Normalized state vector with complex amplitudes α, β
- Exact unitary gate matrices: H, X, Y, Z, S, T
- Rotation gates: Rx(θ), Ry(θ), Rz(θ) with degree slider
- Probabilistic measurement collapse using Born rule

### Interactive Bloch Sphere (Plotly 3D)
- Full 3D interactive sphere — drag to rotate
- Live state arrow updates after each gate
- State trail showing evolution path
- Axis labels: |0⟩, |1⟩, |+⟩, |−⟩, |i⟩, |-i⟩
- Bloch coordinates computed from formulas: x=2Re(αβ*), y=2Im(αβ*), z=|α|²-|β|²

### Algorithm Demonstrations
- **Quantum Coin Flip**: H|0⟩ → 50/50 random measurement
- **Quantum Interference**: H-Z-H → constructive/destructive interference
- **Phase Kickback**: H-S-T-H → phase accumulation
- **Hadamard Sandwich**: H-X-H = Z gate equivalence

### Measurement & Statistics
- Single measurement with state collapse visualization
- Run N trials (10–1000) and see histogram
- Convergence to theoretical probabilities

### Theory Tab
- Qubit state representation
- Bloch sphere mapping formulas
- Gate matrices reference table
- Algorithm circuit explanations

---

## File Structure
```
quantum_simulator/
├── app.py            ← Main Streamlit application
├── requirements.txt  ← Python dependencies
└── README.md         ← This file
```

---

## Tech Stack
- **Python 3.9+**
- **Streamlit** — Web UI framework
- **NumPy** — Complex matrix math (quantum engine)
- **Plotly** — Interactive 3D Bloch sphere + charts
