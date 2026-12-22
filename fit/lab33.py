import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chi2

def fun(x, m, q):
    return m * x + q

name = "R3_fit.txt"

data = np.genfromtxt(
    name,
    skip_header=1,
    names=["x", "y", "sigma_x"]
)

x = data["x"]
y = data["y"]
sigma_x = data["sigma_x"] # V potenziale
sigma_y = 1e-6 * (y * 1350 + 2 * 180) * (1 / np.sqrt(3)) # I corrente

m_stima = (y[-1] - y[0]) / (x[-1] - x[0])

def is_sigma_V_negligible(m_stima, sigma_x, sigma_y):
    contributo_V = np.abs(m_stima) * sigma_x
    rapporto = contributo_V / sigma_y
    return np.max(rapporto)

print("rapporto V/I = ", is_sigma_V_negligible(m_stima, sigma_x, sigma_y))

popt, pcov = np.polyfit(
    x, y, deg=1,
    w=1 / np.sqrt(sigma_y**2 + (m_stima * sigma_x)**2),
    cov='unscaled'
)
m, q = popt
sigma_m, sigma_q = np.sqrt(np.diag(pcov))

res = y - fun(x, m, q)
pull = res / sigma_y
chi2_obs = np.sum(pull**2)
dof = len(data) - 2
chi2_red_obs = chi2_obs / dof

p_value = chi2.sf(chi2_obs, dof)

R = 1 / m
uR = sigma_m / m**2

print("==============================================================\n")
print("m: ", m, " +- ", sigma_m)
print("q: ", q, " +- ", sigma_q)
print("==============================================================\n")
print(f"Chi2_red_obs = {float(chi2_red_obs):.4f}")
print(f"p value = {float(p_value):.4f}")
print("==============================================================\n")
print(f"R = {R:.1e} +- {uR:.1e}")
print(f"m = {m:.1e} +- {sigma_m:.1e}")

# ======================= PARTE GRAFICA =======================

# Crea una retta continua per un fit visivamente più pulito
x_fit = np.linspace(np.min(x), np.max(x), 300)

fig, (ax1, ax2) = plt.subplots(
    2, 1,
    figsize=(9, 5.5),
    sharex=True,
    gridspec_kw={"height_ratios": [2.2, 1], "hspace": 0.08}
)

# --- Grafico superiore: Caratteristica I-V ---
ax1.plot(
    x_fit, fun(x_fit, m, q),
    color="#b2182b", linewidth=1.4,
    label=(
        rf"Fit lineare ($R = {R:.0f} \pm {uR:.0f}\,\Omega$)" "\n"
        rf"$m = {m:.1e} \pm {sigma_m:.1e}$" "\n"
        rf"$q = {q:.1e} \pm {sigma_q:.1e}$"
    ),
    zorder=2
)
ax1.errorbar(
    x, y, yerr=sigma_y,
    fmt="o", color="black", ecolor="gray",
    markersize=4.5, elinewidth=1.2, capsize=0,
    label="Dati sperimentali",
    zorder=3
)

ax1.set_title(r"Caratteristica $I$-$V$ e analisi dei residui ($R_3$)", fontsize=11)
ax1.set_ylabel(r"Corrente $I$ (mA)", fontsize=10)
ax1.grid(True, linestyle="--", alpha=0.5, linewidth=0.7)
ax1.legend(loc="upper left", frameon=True, fontsize=9)

# --- Grafico inferiore: Residui ---
ax2.axhline(0, color="#b2182b", linestyle="--", linewidth=1.0, zorder=1)
ax2.errorbar(
    x, res, yerr=sigma_y,
    fmt="o", color="tab:blue", ecolor="gray",
    markersize=4.5, elinewidth=1.2, capsize=0,
    zorder=3
)

ax2.set_ylabel(r"Residui $I - I_{\mathrm{fit}}$ (mA)", fontsize=10)
ax2.set_xlabel(r"Tensione $V_{A/0}$ (V)", fontsize=10)
ax2.grid(True, linestyle="--", alpha=0.5, linewidth=0.7)

# Adatta i margini lasciando respiro attorno al titolo
fig.subplots_adjust(left=0.12, right=0.96, top=0.90, bottom=0.12)
plt.show()