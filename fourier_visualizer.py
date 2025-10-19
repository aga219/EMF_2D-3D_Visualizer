import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Fourier Transform Demo", layout="wide")
st.title("📈 Fourier Transform — Time and Frequency Domains")

# === Generate time-domain signal ===
t = np.linspace(-2*np.pi, 2*np.pi, 1000)
square = np.sign(np.sin(t))   # square wave signal

# === Fourier Transform ===
f = np.fft.fftfreq(len(t), d=(t[1] - t[0]))
F = np.fft.fftshift(np.fft.fft(square))
F_mag = np.abs(F) / np.max(np.abs(F))

# === Figure setup ===
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))

# --- Left: Time domain ---
ax1.plot(t, square, color="royalblue", linewidth=2)
ax1.set_xlabel("Time (t)")
ax1.set_ylabel("Amplitude  s(t)")
ax1.set_title("Time-Domain Signal")
ax1.axhline(0, color="gray", linewidth=0.8)
ax1.set_xlim(-2*np.pi, 2*np.pi)
ax1.set_ylim(-1.5, 1.5)
ax1.text(0, 1.3, r"$s(t) = \sin(\omega t) + \frac{1}{3}\sin(3\omega t) + \frac{1}{5}\sin(5\omega t) + ...$",
         ha="center", fontsize=9, color="black")

# --- Right: Frequency domain ---
markerline, stemlines, baseline = ax2.stem(
    np.fft.fftshift(f), F_mag, basefmt=" ", linefmt="r-", markerfmt="ro"
)
plt.setp(stemlines, linewidth=1.5)
plt.setp(markerline, markersize=5)
ax2.set_xlabel("Frequency (ω)")
ax2.set_ylabel("|S(ω)|")
ax2.set_title("Frequency-Domain Spectrum")
ax2.axhline(0, color="gray", linewidth=0.8)
ax2.set_xlim(-5, 5)
ax2.set_ylim(0, 1.1)
ax2.text(0, 0.95, r"$S(\omega) = \int s(t)e^{-i\omega t}\,dt$", ha="center", fontsize=10, color="black")
ax2.text(0, 0.85, r"$s(t) = \frac{1}{2\pi}\int S(\omega)e^{i\omega t}\,d\omega$", ha="center", fontsize=10, color="black")

plt.tight_layout()
st.pyplot(fig)

# === Explanation ===
st.markdown("""
### 🧠 Interpretation
- **Left:** time-domain square wave (built from odd sine harmonics)
- **Right:** frequency-domain spikes at odd multiples of ω
- **Equations:** show the forward and inverse Fourier transforms connecting them
""")

st.caption("ConceptLens Fourier Visualization — Hackathon Edition 🚀")
