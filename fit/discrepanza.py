import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. DEFINIZIONE DEI DATI (sostituisci con i tuoi valori)
# ---------------------------------------------------------
etichette = ['DMM', 'Fit I-V Python', 'Fit I-V LabVIEW', 'Wheatstone']
x = np.arange(1, len(etichette) + 1)

# Valori misurati di resistenza [Ω]
R_mis = np.array([14932, 15000, 15300, 15000])

# Incertezze assolute sulle misure [Ω]
sigma_R = np.array([4, 9000, 500, 400])

# Valore nominale puro di riferimento [Ω]
R_nom = 15000

# ---------------------------------------------------------
# 2. CALCOLO DELLE DISCREPANZE (con numpy)
# ---------------------------------------------------------
discrepanza = R_mis - R_nom
discrepanza_rel_perc = (discrepanza / R_nom) * 100
compatibilita_z = np.abs(discrepanza) / sigma_R  # |R - R_nom| / sigma

print("Riepilogo discrepanze rispetto a R_nom =", f"{R_nom:.1f} Ω")
for nome, r, s, d, dp, z in zip(
    etichette, R_mis, sigma_R, discrepanza, discrepanza_rel_perc, compatibilita_z
):
    print(f"{nome}: R = {r:.1f} ± {s:.1f} Ω | ΔR = {d:+.1f} Ω ({dp:+.2f}%) | t = {z:.2f}")

# ---------------------------------------------------------
# 3. IMPOSTAZIONI GRAFICHE SCIENTIFICHE
# ---------------------------------------------------------
plt.rcParams.update({
    'font.size': 11,
    'axes.linewidth': 1.1,
    'xtick.direction': 'in',
    'ytick.direction': 'in',
    'xtick.top': True,
    'ytick.right': True,
})

fig, ax = plt.subplots(figsize=(8, 5), dpi=150)

# Retta rossa tratteggiata del valore nominale
ax.axhline(
    y=R_nom,
    color='red',
    linestyle='--',
    linewidth=1.8,
    label=fr'Valore nominale ($R_{{\mathrm{{nom}}}} = {R_nom:.1f}\ \Omega$)',
    zorder=2
)

# Punti sperimentali con barre di errore
ax.errorbar(
    x, R_mis, yerr=sigma_R,
    fmt='o',
    color='#1f77b4',
    ecolor='#1f77b4',
    markersize=7,
    capsize=5,
    capthick=1.5,
    elinewidth=1.5,
    label=r'Misure sperimentali ($R_i \pm \sigma_{R_i}$)',
    zorder=3
)

# Formattazione assi e titoli
ax.set_xticks(x)
ax.set_xticklabels(etichette)
ax.set_xlim(0.5, len(etichette) + 0.5)

# Margine automatico sull'asse y per non tagliare le barre di errore
y_min = np.min(R_mis - sigma_R)
y_max = np.max(R_mis + sigma_R)
margine = 0.25 * (y_max - y_min)
ax.set_ylim(min(y_min, R_nom) - margine, max(y_max, R_nom) + margine)

ax.set_xlabel('Metodo di misura', fontsize=12, labelpad=8)
ax.set_ylabel(r'Resistenza $R$ ($\Omega$)', fontsize=12, labelpad=8)
ax.set_title('Confronto tra misure di resistenza e valore nominale', fontsize=13, pad=12)

# Griglia leggera e legenda
ax.grid(True, which='major', linestyle=':', linewidth=0.8, alpha=0.7)
ax.legend(frameon=True, facecolor='white', edgecolor='lightgray', loc='best')

plt.tight_layout()
# Per salvare il grafico ad alta risoluzione per una relazione/tesi:
# plt.savefig('discrepanza_resistenze.pdf', bbox_inches='tight')
plt.show()