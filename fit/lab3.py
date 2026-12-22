import math
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy.stats import chi2 
from scipy import odr

def fun(x, m, q):
    return  m*x + q

data = np.genfromtxt(
    "R3_fit.txt",
    skip_header=1,
    names=["x", "y", "sigma_x"]
)

x = data["x"]
y = data["y"]
sigma_x = data["sigma_x"] # V potenziale
sigma_y = 1e-6*(y * 1350 + 2 * 180) * (1/np.sqrt(3)) # I corrente

m_stima = (y[-1] - y[0])/(x[-1] - x[0])

def is_sigma_V_negligible (m_stima, sigma_x, sigma_y):
    contributo_V = np.abs(m_stima) * sigma_x
    rapporto = contributo_V/sigma_y
    return np.max(rapporto)

print("rapporto V/I = ", is_sigma_V_negligible(m_stima, sigma_x, sigma_y))

popt, pcov = np.polyfit(x, y, deg=1, w=1/np.sqrt(sigma_y**2 + (m_stima * sigma_x)**2), cov='unscaled')
m, q = popt
sigma_m, sigma_q = np.sqrt(np.diag(pcov))


res = y - fun(x, m, q)
pull = res / sigma_y
chi2_obs = np.sum(pull**2)
dof = len(data) - 2
chi2_red_obs = chi2_obs / dof

p_value = chi2.sf(chi2_obs, dof)

R = 1/m
uR = sigma_m/m**2

print("==============================================================\n")
print("m: ", m, " +- ", sigma_m)
print("q: ", q, " +- ", sigma_q)
print("==============================================================\n")

print(f"Chi2_red_obs = {float(chi2_red_obs):.4f}")
print(f"p value = {float(p_value):.4f}")
print("==============================================================\n")

print(f"R = {R:.1e} +- {uR:.1e}")
print(f"m = {m:.1e} +- {sigma_m:.1e}")

#parte grafica

fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.8))
axes[0].scatter(x, y, color="tab:red", label="data")
axes[0].errorbar(x, y, sigma_y, fmt='o', color="tab:red")
axes[0].grid(True)
axes[0].plot(x, fun(x, m, q), color="tab:green", label="fit")
axes[0].legend()

axes[1].axhline(0, color="red", linestyle="--", linewidth=2, label="Media simulata")
axes[1].grid(True)
axes[1].scatter(x, pull, label="pull")
axes[1].errorbar(x, pull, sigma_y, fmt='o', color="tab:blue")
axes[1].axhspan(-1, 1, color="tab:gray", alpha=0.16)
axes[1].legend()

plt.tight_layout()
plt.show()