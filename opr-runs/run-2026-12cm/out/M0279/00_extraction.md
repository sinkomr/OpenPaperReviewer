# Phase 0: Extraction

## 1. Bibliographic header

- Title: Reflection phase of a Kondo quantum dot probed by Fabry–Pérot interferometry
- Authors: D. Fossion, V. Champain, S. Mohapatra, A. Cavanna, U. Gennser, D. Mailly, B. Hackens, L. Jansen, X. Jehl, S. De Franceschi, B. Brun-Barrière, H. Sellier
- Server: arXiv:2612.11011v1 [cond-mat.str-el], submitted 7 Dec 2026. Publicly available. 13 pages with supplement.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2612.11011v1), read in this run.

## 2. Abstract

"The transmission phase of a Kondo-correlated quantum dot is universal: it locks close to π/2 in the local-moment regime, as dictated by the Friedel sum rule. Its reflection counterpart, which governs the behavior of a Kondo impurity embedded in a larger coherent circuit, has remained essentially unexplored. Here we probe the reflection phase of a GaAs/AlGaAs quantum dot in the Kondo regime by coupling one of its reservoirs to an electronic Fabry–Pérot cavity. In contrast with the transmission phase, this reflection phase is not universal: it acquires an additional contribution controlled by the tunnel-barrier asymmetry, so that the phase accumulated across the valley is predicted to be 0 for ΓR < ΓL and 2π for ΓR > ΓL. Measurements performed for coupling ratios ΓR/ΓL between 0.15 and 3 reproduce these two limiting values. Between them, however, the accumulated phase evolves continuously over almost a decade in barrier asymmetry, instead of jumping between the two extremal values as the zero-temperature scattering description requires."

The listing abstract is the same.

## 3. Figures and equations

- Fig. 1 (p. 2): device; stability diagram; diamonds (U = 350 µeV, lever arm 0.0185); Kondo ridge; (f) zero-bias G along the valley (maximum ≈ 0.74 (2e²/h), flat top, read at 600 dpi ± 0.01) and derived ΓR/ΓL (≈ 0.07 to 8).
- Eq. 1 (p. 3): δr = δ + atan[(ΓR−ΓL)/(ΓR+ΓL) tan δ]. Eq. 2: dot–cavity transmission.
- Fig. 2 (p. 3): tight-binding model, U/Γ = 6.
- Fig. 3 (p. 4): (a–f) dG/dVcav maps at ΓR/ΓL = 0.15, 0.3, 0.7, 0.9, 1.2, 3; black lines at centre ± 10 mV; (g) raw fringe phase with drift lines fitted on the low-VDR side; (h) drift-subtracted phase over about ±34 mV. Read from (h), ± 0.1π: end-to-end change ≈ 0.05, 0.45, 1.15, 1.85, 1.95, 2.25 π.
- Fig. 4 (p. 5): (a) accumulated phase 0.04, 0.5, 1.1, 1.7, 1.7, 1.9 π against ΓR/ΓL; (b,c) conductance and phase at ratio ≈ 3 with model curves.
- Fig. S1 (p. 8): RF to conductance conversion. S2 (p. 8): cavity diamonds and fringes. S3 (p. 9): TK ≈ 850–1000 mK, Γ ≈ 320–380 µeV from Eq. S1. S4 (p. 10): fringe phase recovered from simulated maps. S5 (p. 11–12): raw maps and FFT.
- Eq. S3 (p. 9): occupation as a sum of two arctangents. Eq. S5: G ∝ Σ sin²δσ.

## 4. Methods

- One device, the same as in Ref. [24] (p. 1). 2DEG 100 nm deep, 2.5×10¹¹ cm⁻², 2.5×10⁶ cm²/Vs. Cavity ≈ 3.2 µm, Vmirror = −800 mV. Base temperature 50 mK. RF reflectometry at 370 MHz.
- Six gate configurations (VP = −520, −560, −630, −680, −700, −870 mV), one map each.
- Phase: FFT along Vcav, argument at the dominant frequency, unwrapped along VDR; straight line fitted on the low-VDR side subtracted (p. 4).
- ΓR/ΓL from G = (2e²/h)·4ΓLΓR/(ΓL+ΓR)² normalised to the maximum of G (p. 2–3).
- Left unstated: number of points and range of the drift fit; unwrapping rule; how the accumulated phase of Fig. 4a is computed; uncertainty on any phase, ratio, Γ or TK; electron temperature; repeat cool-downs or sweeps.

## 5. Supplementary material

Supplied in the same PDF (S1–S4). Ref. [25] is a placeholder ("Supplemental Material at ..."). The main text cites it for the finite-gate-range statement and for the failure of Γ ≃ 300 µeV to capture the phase (Fig. 4 caption); neither discussion is in the supplement.

The Zenodo record 10.5281/zenodo.24926851 (CC-BY-4.0, created 7 Dec 2026) holds a notebook and a QCoDeS database. Both were downloaded and read in this run. The notebook was read, not executed; the phase extraction was re-implemented independently with numpy.

## 6. Data and code availability

"The data that support the findings of this article are openly available at https://doi.org/10.5281/zenodo.24926851".

## 7. Headline claims

A-07 (Kondo-regime probe, tier 2), B-04 (0 or 2π in the model, tier 2), C-06 (measurements reproduce the limits, tier 3), D-01 (continuous crossover, tier 3), D-02 (strong dependence on asymmetry, tier 2), D-06 (model incomplete, tier 3), D-07 (reflection channel non-universal, tier 2), D-08 (unexplored, tier 2), B-01 (transmission-phase universality, tier 1).

## 8. Open questions

- Q-1: Does the accumulated phase depend on which side of the valley the drift is fitted? (p. 4)
- Q-2: Over what VDR window is "across the Kondo valley" taken, ±10 mV or ±35 mV? (p. 4–5)
- Q-3: How are the Fig. 4a values computed? They differ from the Fig. 3h end values. (p. 5)
- Q-4: Is the +π-sized step in curve f unambiguous under unwrapping? (p. 4)
- Q-5: How well is ΓR/ΓL determined where G/Gmax is near 1? (p. 2–3)
- Q-6: Do the fringe amplitudes follow |t|²|r| for the quoted ratios? (p. 4)
- Q-7: Is U/Γ ≈ 1 compatible with the local-moment picture and with comparison to U/Γ = 6? (p. 4, p. 9)
- Q-8: Which Γ and ratio do the model curves of Fig. 4b,c use? (p. 5)
- Q-9: Is "0 to π" in the introduction consistent with 0 to 2π elsewhere? (p. 1)
- Q-10: Is Eq. S3 correct with the principal branch of arctan? (p. 9)
