# Phase 0: extraction

## 1. Bibliographic header
- Title: Pulsed thermal annealing enables switching of chiral antiferromagnetic order with a sub-millitesla field in Mn3Sn
- Authors as printed: Xiaokang Li, Jing Zhang, Xiaodong Guo, Zengwei Zhu
- Venue: arXiv preprint (cond-mat.mtrl-sci); identifier arXiv:2605.23205; version reviewed v1 (22 May 2026). Publicly available.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2605.23205v1), which lists one version and no ancillary files.

## 2. Abstract (verbatim, as in the PDF; the listing agrees apart from TeX markup)
"The manipulation of antiferromagnetic (AFM) order is a central theme in modern spintronics. In this work, we achieve reliable switching of the chiral AFM state in the Weyl antiferromagnet Mn3Sn using a heat pulse combined with a very small magnetic field as small as 0.1 mT. By systematically measuring the anomalous Hall effect (AHE) in high-quality single crystals, we show that the field needed for switching decreases as the temperature approaches the Néel temperature TN, and vanishes at TN. Pulsed thermal annealing above TN followed by cooling in a tiny external field enables full and reproducible switching of the magnetic octupole order. Our results show that thermal softening (heating above TN to temporarily remove the magnetic anisotropy) is a key step that lowers the energy barrier to nearly zero. This allows an extremely weak directional field (like the effective field from spin–orbit torque in thin-film devices) to set the final magnetic state during cooling. We also provide a simple model to estimate the temperature rise in nanoscale devices under current pulses, giving practical guidance for device design. This work highlights that thermal effects are not a side issue but an important partner to spin torques, and suggests that future work should take both into account."

## 3. Figures, tables, equations
Values read from panels rendered at 400-600 dpi. AFM state is the Hall signal normalized to its saturated value.
- Fig. 1a (p. 2): heater chip on Cu post, thermocouple on sample (schematic).
- Fig. 1b (p. 2): isothermal loop of rho_zy at 250 K, B = ±300 mT; plateaus ±4 µΩ cm (±0.1); onset of reversal near +18 mT and -25 mT (±3); zero crossings near +37 and -40 mT (±5); full saturation needs about 200 mT.
- Fig. 1c (p. 2): B0(T). 18.1 mT (250 K), 16.2 (300), 4.8 (400), 2.8 (410), 0.9 (420), 0 (430, 440, 450); ±0.3 mT. PM shading begins near 428 K.
- Fig. 2a,b (p. 3): AHE and T versus t at +0.4 and -0.4 mT; T from 250 K to 438 K for about 10 s. State +0.91 to -0.89 (a), -0.91 to about +0.95 (b); about 0 on the plateau (±0.03).
- Fig. 2c (p. 3): state after annealing versus cooling field, one point per field. -0.6: 0.95; -0.5: 0.93; -0.4: 0.92; -0.3: 0.91; -0.2: 0.81; -0.1: 0.71; -0.05: 0.48; 0: -0.07; +0.05: -0.60; +0.1: -0.88; +0.2: -0.91; +0.3 to +0.6: -0.94 to -0.95 (±0.02). Panel title: "with pulsed magnetic annealing".
- Fig. 3a (p. 4): 438 K, +0.2 mT: state +0.78 to about 0 on the plateau to about -0.75 (±0.03).
- Fig. 3b (p. 4): 409 K, +0.2 mT: state +0.74; plateau +0.05 falling to -0.03; after cooling +0.47 relaxing to +0.39 (±0.03).
- Equations (p. 4, unnumbered): ΔT = J²ρ_eτ/(ρ_m C_p) and ΔT = J²AR_cτ/(ρ_m C_p δ). Inputs: ρ_e 150 µΩ cm, ρ_m 7.5 g/cm³, C_p 0.4 J/g K. Stated: ΔT ~5 K (J = 1e7 A/cm², 1 ns); TN needs J ≳ 1e8 A/cm² or τ > 100 ns; ΔT ≈ 1000 K (1 kΩ, (50 nm)², 1e7 A/cm², 1 ns, δ = 5 nm).

## 4. Methods
- Samples: "High-quality single crystals of Mn3Sn were grown using the Bridgman–Stockbarger method" (p. 2); "cut into bars of dimensions approximately 3 × 1 × 0.5 mm3" (p. 5). "high-quality single crystals" (abstract); "bulk single crystals" (conclusion). The number of crystals measured is not given.
- Geometry: B along x, current along z, voltage giving rho_zy. ±10 mA square wave; Keithley 2182A; PPMS, base 250 K.
- Heating: 22.2-24 mA for 10 s from a Keithley 6221 into a resistive heater; E-type thermocouple on the sample.
- Protocol: before the ±0.4 mT pulses, magnetize at ∓200 mT and ramp slowly to the target (Fig. 2 caption). Fig. 2c: field cycled 0 to +0.6 to -0.6 to 0 mT.
- Not stated: how the field at the sample was zeroed, calibrated or measured; PPMS magnet type and field-setting mode; number of repeats; how B0 was defined numerically; thermocouple calibration and temperature gradient; crystal composition and characterization; whether Fig. 2c points were each preceded by re-magnetization; how the Hall voltage is read and corrected while the heater is on.

## 5. Supplementary material
None supplied. The data statement refers to "Supplementary Materials"; arXiv lists no ancillary files and the text cites no supplementary item.

## 6. Data and code availability
Data "in the Article and its Supplementary Materials", additional data on request; no code statement.

## 7. Headline claims (with tier)
Switching with a heat pulse and 0.1 mT (2); B0 falls and vanishes at TN (1); full and reproducible switching by annealing in a tiny field (2); thermal softening is a key step (2); a weak SOT-like field can set the state (2); crossing TN is essential (2); switching in films cannot happen without heating (3); thermal model gives design guidance (2).

## 8. Open questions
- Q-1: What was the actual field at the sample at nominal 0.1 mT, given magnet remanence? (p. 2-5)
- Q-2: Why does the Hall signal fall to about zero during the 409 K pulse, below TN? (Fig. 3b)
- Q-3: Where are the up and down branches that show no hysteresis? (Fig. 2c)
- Q-4: How many times was each switching measurement repeated? (p. 3)
- Q-5: Why do initial states differ (0.91 in Fig. 2, 0.74-0.78 in Fig. 3)? (p. 3-4)
- Q-6: Do the thermal-model numbers follow from the equations? (p. 4)
- Q-7: Positive cooling field gives the "-1" state: how does this match "sign ... matching"? (p. 3)
- Q-8: Is B0 ≈ 18 mT the onset or the switching field? (Fig. 1b)
- Q-9: Is rho_e = 150 µΩ cm consistent with the crystals studied? (p. 4)
