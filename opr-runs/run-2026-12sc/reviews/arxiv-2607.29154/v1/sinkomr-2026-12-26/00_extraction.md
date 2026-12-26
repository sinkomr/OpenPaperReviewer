# 00 Extraction

## 1. Bibliographic header

- Title: Origins of microwave losses in superconducting circuits made with silicon-on-insulator substrates
- Authors (as printed): Simon Messelot, Nicolas Aparicio, Kazi Rafsanjani Amin, Eric Eyraud, Bruno Fain, Mikaël Cassé, Guillaume Jourdan, Fabrice Nemouchi, Sébastien Hentz, Frédéric Gustavo, François Lefloch, Nicolas Roch, Jérémie J. Viennot, Julien Renard
- Preprint: arXiv:2607.29154v1 [cond-mat.mes-hall], submitted 31 July 2026; 25 pages, 4 figures. Publicly available.
- Notices: none on the arXiv listing (https://arxiv.org/abs/2607.29154v1). No ancillary files listed.

## 2. Abstract (verbatim)

"Silicon-on-insulator technology is widely used to fabricate silicon based devices, from advanced transistors to photonic circuits or nanomechanical systems. Integrating low loss superconducting quantum circuits with silicon-on-insulator substrates enables to couple the advantages offered by the mature silicon technology to the exquisite sensitivity of superconducting circuits. The natural approach, inherited from research in superconducting microwave devices, is to use a substrate made with highly resistive silicon, known for its low level of microwave losses. In this work, using superconducting microwave resonators, we show that counterintuitively, standard resistivity silicon-on-insulator substrates perform better than high resistivity silicon-on-insulator substrates at cryogenic temperatures. In the latter case, the presence of a parasitic sheet conduction at the interface between bulk silicon and silicon oxide acts as the dominant loss mechanism. This parasitic sheet can be suppressed using substrates with intentionally induced traps. In such substrates, losses are ultimately limited by the dielectric losses of the silicon oxide layer. These substrates offer interesting perspectives for the development of superconducting nanoelectromechanical systems. First, the release, i.e. the removal of the silicon oxide, could be limited to the moving parts, thereby maintaining the mechanical integrity of the rest of the device. Additionally, such structure would enhance heat evacuation into the bulk of the substrate which is an issue in current devices such as microwave-to-optics converters."

## 3. Figures, tables, equations

- Table I (p5): HR Bulk 4000 Ω·cm; HR SOI 75/200 nm, handle 2000 Ω·cm; Std SOI 88/145 nm, 10 Ω·cm; Trap-rich 75/200 nm, 5800 Ω·cm; top Si ≈10 Ω·cm; all p-type.
- Fig. 1 (p6): stacks, micrograph, S21 fits. CPW width 10 µm, gap 2 µm. Trap-rich dip -17.1 dB.
- Eq. 1 (p6): notch fit. Eq. 2 (p7): <n> = P_in Q²/(ħπ² f_r² Q_c). Eq. 3 (p8): TLS loss. Eq. 4 (p12): thermal quasiparticles.
- Fig. 2 (p8): Qi and Δfr against <n> at 25 mK. Std SOI about 3.7e3 to 4.6e3; HR SOI about 1.0e3 to 2.1e3; trap-rich about 2.2e4 to 5.5e4; HR bulk 2.4e5 to 3.9e6. Qc = 5300 and Qc+ = 58000 in the caption.
- Table II (p9): trap-rich Qi,sat 19000±4000, nc 48±24, β 0.17±0.04, Qi,other >100000; trap-rich Qc+ 28000±1000, 37±8, 0.27±0.01, 190000±30000; HR bulk 245000±9000, 20±3, 0.81±0.03, 5.8e6±0.9e6.
- Fig. 3 (p11): Qi and Δfr against T (25–500 mK), low and high power, with model curves and empirical exp(-T/TX) lines.
- Table III (p18): dominant mechanisms at 300 K and 25 mK.
- Fig. 4 (p14): Poisson–Schrödinger simulations, 300 K and 20 K; ρ_eff against Qox. Threshold ≈1e11 cm⁻² (Std), ≈1e10 cm⁻² (HR).
- Text values: Tc = 3.7 K, R_N = 26.0 Ω/sq, Lk = 9.7 pH/sq (DC), 9.95 pH/sq (from f_r), f0 = 10.88 GHz, α = 78.7 % (p5–6); Δ0/h fit 95 GHz against BCS 132 GHz (p12); EM simulation Qi = 23000 for tanδ(SiO2) = 3e-4 (p15); ρ_eff 33 kΩ·cm (Std) and 10 kΩ·cm (HR) (p17).

## 4. Methods

- 75 nm PVD TiN over 5 nm Ti on 300 mm wafers, DUV lithography and dry etch; identical process on four substrates (p4).
- λ/4 CPW hanger resonators, fr ≈ 5.02 GHz, dilution refrigerator, 25 mK, VNA S21 (p5).
- Fit with Eq. 1 [30]. Two coupling designs for some substrates.
- Samples: abstract names three SOI types (standard, high-resistivity, trap-rich). Methods and results: HR bulk, HR SOI, Std SOI, trap-rich SOI. Conclusion: the three SOI types. Figures show one trace per substrate, two for trap-rich (two Qc).
- Simulations: 1D Poisson–Schrödinger (Ndop 1e21 and 3e18 m⁻³), Sonnet EM.
- Unstated: number of devices, chips, wafers and cooldowns measured; input-line attenuation and power calibration; thermometry/dwell for temperature sweeps; participation ratios and tanδ values used in the EM model; how Qi,other for HR bulk was bounded.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

"openly available from the Zenodo repository" https://doi.org/10.5281/zenodo.21676679 (p19). Opened in this run: raw databases, fitted CSV files, analysis notebook, simulation tables (CC BY 4.0).

## 7. Headline claims

| Claim | Where | Tier |
|---|---|---|
| Std SOI performs better than HR SOI at cryogenic temperature | Abstract | 2 |
| PSC is the dominant loss in HR SOI | Abstract, p18 | 2 |
| Trap-rich substrates suppress the PSC | Abstract | 1 |
| Trap-rich losses are limited by SiO2 dielectric loss | Abstract, p15, p18 | 2 |
| Std SOI is limited by losses in the doped Si | p4, p18 | 2 |
| Trap-rich Qi > 2e4, 5 and 20 times better | p15, p18 | 1 |

## 8. Open questions

- Q-1 How many resonators per substrate were measured? (p5)
- Q-2 Is Eq. 2 missing a factor of 2? (p7)
- Q-3 Do the data exclude Eq. 3 for standard SOI? (p10)
- Q-4 Do the trap-rich model curves in Fig. 3 use Qi,other? (p12)
- Q-5 Is Δ0/h = 95 GHz consistent with Tc = 3.7 K? (p12)
- Q-6 Is there "no clear trend" in HR SOI Δfr? (p13)
- Q-7 Does ρ_eff integrate resistivity or conductivity? (p14)
- Q-8 Do the inferred Qox values carry information beyond the depletion threshold? (p17)
- Q-9 Does [51] predict Qi more than ten times above the measured standard-SOI value? (p17–18)
- Q-10 Does [39] report silicon-oxide loss? (p15)
- Q-11 Qc+ is given as 53000 (p7) and 58000 (p7, Fig. 2).

No text addressed to a reviewer or AI system was found.
