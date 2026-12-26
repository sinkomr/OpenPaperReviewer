# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Disentangling geometric contributions to critical current oscillations in ring-shaped Josephson junction arrays
- **Authors (as printed):** D.H. Wielens, S.B. Reintsema, T.S. Reintsema, G. Wiersma, M. Lankhorst, C.M.M. Rosário, C. Li, A. Brinkman
- **Affiliation (as printed):** MESA+ Institute, University of Twente, The Netherlands (one author with present addresses in Porto and at the International Iberian Nanotechnology Laboratory, Portugal)
- **Venue:** arXiv preprint, cond-mat.supr-con
- **Identifier:** arXiv:2612.10985 (DOI 10.48550/arXiv.2612.10985, pending registration per the abstract page)
- **Version reviewed:** v1, submitted 7 Dec 2026; the PDF is dated December 8, 2026. 31 pages: 8 pages main text, 4 figures, then 23 pages of supplementary material (Appendices A–K, Figs. S1–S11) bound into the same PDF.
- **Public:** yes (arXiv).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2612.10985, opened 2026-12-12) shows v1 only, comment "8 pages, 4 figures + 23 pages of supplementary material", no journal reference, no ancillary files, and no correction, withdrawal or retraction notice.

## 2. Abstract (verbatim)

"Ring-shaped Josephson junction arrays can be used as interferometric devices to detect fractional charges which are coupled to vortices at the interface with a topological insulator due to axion electrodynamics. In our previous work [Nanotechnology, 32, 435001 (2021)] we demonstrated how vortices occupying the central hole of the array lead to an additional low-field modulation of the critical current as a function of the applied magnetic field. The device fabrication with topological flakes hampered the detection of many oscillation periods which are required to disentangle topological and trivial oscillations. In this work, we fabricate Josephson junction arrays of different sizes on deposited thin films of the topological insulator and thin films of gold as a reference material. We carefully investigate oscillations in different magnetic field regimes and attribute them to the different geometric areas of our samples. While the devices do not show signs of any topological signals, the results provide a framework for the analysis of complex-shaped Josephson junction array devices."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I. Introduction | p. 1 | History of JJAs; axion-electrodynamics proposal for e/4 charges bound to vortices in TI-based JJAs [15–17]; previous work [18] on exfoliated BSTS flakes; motivation for thin-film devices. |
| II. Device geometry and fabrication | pp. 1–2, Fig. 1 | N×N Nb islands with an M×M hole, R rings; 10 nm MBE BST or ~110 nm sputtered Au films on Al2O3; e-beam lithography, 60 nm Nb + 2 nm Pd, lift-off. |
| III. Simulations of ring-shaped arrays | pp. 2–3, Fig. 2 | pyJJAsim RCSJ simulations (βL = 0) of small arrays with and without a hole, all vortex configurations; crossover from hole-only to plaquette vortices; Δf ∼ M⁻² for hole-only vortices. |
| IV. Measurement setup | pp. 3–4 | Triton 200 dilution refrigerator; TI devices at ~30 mK, Au devices at 0.5–1 K; lock-in dV/dI or AWG sawtooth + digitizer IV curves; Keithley 2400 for magnet current. |
| V. Low- and high-field oscillations | pp. 4–6, Fig. 3, Eq. 1 | High-field fractional-frustration peaks in an Au N=40, M=20 device; low-field oscillation period 0.44 G; effective hole size Neff (Eq. 1) plus flux focusing gives 0.42 G; device series in Fig. 3c. |
| VI. Intermediate-field oscillations | p. 6, Fig. 4 | dV/dI maps of four devices; plateau in Ic(B), partially superconducting states, extra switching transitions; tentative explanations (βL, weak spots, flux focusing). |
| VII. Conclusions | pp. 6–7 | Three regimes; effective hole size plus flux focusing; no topological signals. |
| Notes [28], [29] | pp. 7–8 | Justification for 0/1 vortex per plaquette; computing cost. |
| Suppl. A | S pp. 2–3 | RCSJ equations used in pyJJAsim; topological effects not included. |
| Suppl. B | S p. 4, Fig. S1 | Simulated hole-only oscillation period vs M⁻² for N = M + 10. |
| Suppl. C | S pp. 5–6, Fig. S2 | Measurement wiring. |
| Suppl. D | S pp. 7–12, Fig. S3, Eqs. S1–S31 | Analytic derivation of the effective hole size Neff for SQUID, single ring and multiple rings. |
| Suppl. E | S pp. 13–15, Figs. S4–S5 | COMSOL flux-focusing map; geometric flux-focusing area Aff (Eqs. S1–S3). |
| Suppl. F | S p. 16, Fig. S6 | SEM images of nine devices. |
| Suppl. G | S p. 17, Fig. S7 | Low-field Ic(B) for the nine devices with extracted ΔB. |
| Suppl. H | S p. 18, Fig. S8 | Intermediate-field dV/dI maps for the nine devices. |
| Suppl. I | S p. 19, Fig. S9 | Geometric inductance of a plaquette, 1.9 pH. |
| Suppl. J | S pp. 20–21, Fig. S10 | Simulated Ic(f) of an N=40, M=20 array (hole-only vortices); kink in the envelope. |
| Suppl. K | S p. 22, Fig. S11 | Au N=66, M=46 device with ~50 oscillations; simulations vs βL. |

## 4. Figures, tables and equations

- **Fig. 1:** schematic, 3D render and SEM of an array; sets geometry (N, M, R, a). Island radius 75 nm, separation 50 nm in panel (c).
- **Fig. 2a:** simulated Ic(f) for 2×2 to 5×5 arrays without a hole (βL = 0). Background for plaquette physics.
- **Fig. 2b:** N=5, M=2, all configurations by nhole; supports the 4/5 drop at f=0, nhole symmetry, nhole=1 peak at f≈0.13.
- **Fig. 2c:** N=6, M=3, including hole-only (black) curve; supports the crossover claim and "8 oscillations reduced to 4".
- **Fig. 3a:** lock-in dV/dI(I, B) of Au N=40, M=20 at 500 mK over −110 to +30 mT, dashed lines at fractional f; supports B0 = 51.7 mT agreement.
- **Fig. 3b:** extracted Ic(B) of the same device over ±10 G with rescaled simulation regions; supports low-field period 0.44 G and the low/intermediate-regime division.
- **Fig. 3c:** measured and predicted ΔB vs M for the device series (R = 10) with a/M² guide line; main evidence for the Atot = Aff + Aeff model across devices.
- **Fig. 4:** dV/dI maps over ±15 G for Au and TI devices with N=40/M=20 and N=54/M=34; supports intermediate-regime features (plateau, partial switching, extra oscillations).
- **Eq. 1:** Neff = [(1/R)Σ 1/Nk²]^(−1/2); Aeff = (Neff·a)².
- **Fig. S1:** simulated Δf (nhole 0→1) vs M⁻², N = M+10; supports "Δf ∼ M⁻² for M ⪆ 10".
- **Fig. S2:** wiring schematic.
- **Fig. S3 / Eqs. S1–S31:** derivation of Neff.
- **Fig. S4:** COMSOL map of field excess (log colour scale, %) around leads and array.
- **Fig. S5 / Eqs. S1–S3 (App. E):** flux-focusing area Aff in terms of lead dimensions L, W and angle α.
- **Fig. S6:** SEM images of devices (a) TI 36/16, (b) TI 38/18, (c) TI 40/20, (d) TI 44/24, (e) TI 50/30, (f) Au 54/34, (g) TI 70/50, (h) Au 40/20, (i) TI 54/34.
- **Fig. S7:** low-field Ic(B) per device with ΔB insets: (a) 0.36, (b) 0.46, (c) 0.44, (d) 0.42, (e) 0.22, (f) 0.19, (g) none ("no oscillations"), (h) 0.44, (i) 0.19 G.
- **Fig. S8:** intermediate-field dV/dI maps per device.
- **Fig. S9 / Eq. S1 (App. I):** current density between islands; plaquette inductance 1.9 pH.
- **Fig. S10:** simulated Ic(f) N=40, M=20 (hole-only), kink at f≈0.012; panel (b) nhole=5 at f=0.0098, panel (c) nhole=8 at f=0.0144.
- **Fig. S11:** (a) measured Ic(B) of Au N=66, M=46 at 500 mK with nvortices=0 at B=−1.67029 G, 34 at −6.01396 G, 49 at −7.95481 G; (b) simulated Ic(f) for βL = 0 to 1.

## 5. Methods summary

- **Samples:** Al2O3 substrates; either 10 nm (Bi1−xSbx)2Te3 (BST) by MBE (details deferred to Ref. [19]; x not stated) or ~110 nm sputtered Au. Nb islands (60 nm, 2 nm Pd cap) by e-beam lithography and lift-off. Lattice constant a = 200 nm stated for the N=40, M=20 Au device; island radius 75 nm and separation 50 nm in Fig. 1c. R = 10 for the device series (N = 2R + M). Nine devices shown in Figs. S6–S8 plus one Au N=66, M=46 device in Fig. S11. The total number fabricated and measured is not stated ("many different devices").
- **Instruments:** Oxford Instruments Triton 200; lock-in dV/dI; Agilent 33220A sawtooth (~17 Hz) through QuTech IVVI S4c current source; M2d voltage amplifier; NI PXI digitizer (named as PCI-5992 in the main text, PXI 5922 in App. C); magnet driven by Keithley 2400 SMU. RC filters ~70 kHz cutoff.
- **Temperatures:** TI devices at base (~30 mK, "typically"), Au devices 0.5–1 K. Thermometer and electron temperature not stated.
- **Processing:** Ic extracted from averaged oscilloscope IV traces (criterion/threshold not stated); dV/dI by numerical differentiation plus 5-point smoothing in current (App. H); simulation x-axis rescaled in Fig. 3b (scale factor not stated); ΔB extraction method from Ic(B) not stated (peak spacing, FFT or fit not specified); no uncertainties on ΔB.
- **Simulations:** pyJJAsim RCSJ, βL = 0 unless stated, homogeneous junctions; all configurations for small arrays; hole-only vortex configurations for large arrays. COMSOL magnetostatic (mfnc) model for flux focusing with leads as perfect diamagnets and islands non-superconducting.
- **Analytic model:** Neff from summing Ic of independent concentric rings (App. D); Aff from lead geometry (App. E), lead dimensions L, W and angle α not given numerically.
- **Field calibration:** magnet field-to-current calibration and remanent-field correction not described; Fig. S11a shows the central maximum at B ≈ −1.67 G.
- **Statistics:** none; no uncertainties on any extracted period.

## 6. Supplementary material

The supplement (Appendices A–K) is bound into the PDF and was read in full. The arXiv page lists no ancillary files. Not available: raw data; the "theoretical prediction" inputs per device (L, W, α and resulting Aff); the simulation scaling factor used in Fig. 3b. The code is said to be at the pyJJAsim GitHub repositories [20], [S7].

## 7. Data and code availability

No data availability statement. Code: pyJJAsim at https://github.com/martijnLankhorst/pyjjasim and a modified version at https://github.com/DaanWielens/pyjjasim (Ref. [S7]). No analysis scripts or COMSOL models are provided.

## 8. Headline claims

1. Hole vortices produce additional low-field Ic oscillations, with a crossover to plaquette-vortex entry that limits the number of periodic oscillations (Sec. III, Fig. 2c; Conclusions). Tier 2.
2. High-field Ic peaks at fractional frustration f = p/q with B0 = Φ0/a² = 51.7 mT agree with prediction despite the hole (Sec. V, Fig. 3a). Tier 1.
3. The low-field period (0.44 G for Au N=40, M=20) does not scale with the hole area but with Atot = Aff + Aeff (Sec. V, Eq. 1). Tier 2.
4. The effective hole size from concentric rings, Eq. 1 (Neff = 29.63 for M = 20) (Sec. V; App. D). Tier 2.
5. Measured periods match the predicted ones for all devices except one disordered outlier (Sec. V, Fig. 3c). Tier 2.
6. Intermediate-field regime: plaquette-vortex entry causes multiple switching transitions; features most prominent for large inductance or heavy disorder (Sec. VI, Conclusions). Tier 2.
7. The devices show no signs of topological signals (Abstract). Tier 2.
8. The results provide a framework for analysing complex-shaped JJA devices / are crucial for interferometric detection of fractional charges (Abstract, Conclusions). Tier 2.

Note added in Phase 7: in the registry, items 3–5 (the specific effective-area model and its comparisons) are recorded as components of a single headline claim, the abstract's "attribute them to the different geometric areas of our samples" (D-12), because the abstract's attribution can stand in a narrower form if they fail. See 07_verification.md.

## 9. Open questions

- Q-1. Fig. 3c plots measured ΔB at M = 18 (two points, ≈0.60 and ≈0.30 G), 20, 24 (≈0.30 G), 30, 34, 46 and 50 (≈0.12 G), but Fig. S7, said to supply these points, gives M=16: 0.36 G; M=18: 0.46 G; M=24: 0.42 G; M=50: no oscillations. Which values are correct?
- Q-2. The main text calls the outlier "{M = 18, ΔB = 0.3 Gauss}" and points to the device of Fig. S6(b), whose Fig. S7(b) inset says ΔB = 0.46 G. Which is right?
- Q-3. The analytic Neff (Eq. 1) gives an effective area about 2.2× the hole area for N=40, M=20, but the paper's own RCSJ simulations (Fig. S1; Fig. S10 labels f = 0.0098 at nhole = 5 and f = 0.0144 at nhole = 8; Fig. S11b) give periods close to the hole area. Does the numerical model support Eq. 1?
- Q-4. What are L, W and α for each device, and the resulting Aff? Without them the "theoretical prediction" in Fig. 3c cannot be recomputed.
- Q-5. Recomputing Eq. 1 for M = 20, R = 10 with ring sides 22…40 gives Neff ≈ 29.36, not 29.63. Which ring sides were used?
- Q-6. How was ΔB extracted from each Ic(B) trace, and what is its uncertainty?
- Q-7. By what factor was the simulation x-axis rescaled in Fig. 3b?
- Q-8. The main text calls βL of the Au devices "significant", and App. K says "βL > 1 is also consistent with ... Sec. I", but Sec. I gives only L ≈ 1.9 pH. With the measured array Ic (≈580 µA spread over tens of parallel rows), βL = 2πLIc/Φ0 appears to be of order 0.1. What junction Ic and inductance give βL > 1?
- Q-9. App. I opens "In the main text we write that the geometric inductance of a plaquette is about 2 pH", but the main text gives no such number.
- Q-10. The fig. 3c caption says the guide line "does not take the explicit effective areas and flux focusing effects into account", while the text says the a/M² fit "incorporates the effective area of Eqn. 1 and the flux focusing effects as a constant within the prefactor". Which is meant?
- Q-11. Reference [16] is given as "arXiv:2025.06334v2 (2026)", which is not a valid arXiv identifier.
- Q-12. The digitizer is named NI PCI-5992 (main text) and PXI 5922 (App. C).
- Q-13. How was the field at the sample calibrated, and how was the remanent offset (central maximum at −1.67 G in Fig. S11a; centre offsets in Figs. S7) handled when extracting periods?
- Q-14. How many devices were fabricated and measured, and how were the shown ones chosen?
- Q-15. Fig. 4's caption speaks of "numerically computed differential resistance maps" — numerically differentiated measured maps (App. H), not simulations. Is that the meaning?
- No text addressed to reviewers or AI systems was found.

## 10. Summary

The authors fabricate square Josephson junction arrays of Nb islands with a large central hole on thin films of a topological insulator (BST) and of gold, and measure how the array's critical current varies with a perpendicular magnetic field. They distinguish three regimes. At high fields (tens of mT) peaks appear at fractional flux per plaquette, as in ordinary arrays. At low fields (below a few gauss) the critical current oscillates as vortices enter the central hole; the period is shorter than the hole area alone implies, and the authors explain it with an "effective hole size" from treating the array as concentric rings plus flux focusing by the current leads. In between, vortices enter the array itself and produce aperiodic and plateau-like features. Numerical simulations of the junction network support the picture qualitatively. No topological signature is seen, and the work is offered as a framework for analysing such devices.
