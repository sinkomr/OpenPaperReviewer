# Group D: Tunneling spectroscopy

Re-read before this group: p. 5; Fig. 3e, 3g–i.

### D-01: broad partial gap within ±50 mV consistent with the CDW

**Claim (verbatim).** "In a monolayer MoTe2/hBN/graphite tunnel junction, the normal-state differential conductance (dI/dV) exhibits a broad partial gap within ±50 mV, consistent with the stripe-CDW state (Fig. 3g)." (p. 5)

**Internal evidence.** Fig. 3g: at 5–9 K, dI/dV is V-shaped, falling from ≈5.5 µS at ±40 mV to ≈3.5 µS at zero bias. Spectra are shown only from 1.6 to 9 K; no spectrum above TCDW (~80 K) is shown, so the feature is not tied to the CDW by its temperature dependence. The tunneling device's crystal orientation and CDW are not characterized.

**Literature.** In epitaxial monolayers the 5b charge order opens a partial gap of ~0.14 eV [C-003], larger than ±50 mV; the substrates and doping differ.

**Alternatives.** A V-shaped zero-bias suppression is common in disordered 2D conductors (electron–electron interaction anomaly) and in junctions with a band gap such as the ~7 meV gap reported in [C-002]. Neither is excluded.

**Standard practice.** An energy gap attributed to an ordered phase is normally followed through the ordering temperature (P-43; P-9).

**Strongest reading.** The normal-state tunneling conductance has a broad V-shaped suppression within about ±50 mV at 5–9 K, which a CDW gap could produce, among other causes.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g; C-003
- **Would settle it:** Tunneling spectra from 9 K to above 100 K showing the ±50 mV suppression closing at TCDW.

### D-02: superconducting gap of 1.6 meV below ~7 K

**Claim (verbatim).** "Upon cooling below about 7 K, a narrow superconducting gap with sharp coherence peaks emerges at low bias, and the gap magnitude at base temperature is estimated to be 1.6 meV (Supplementary Note 2)." (p. 5)

**Internal evidence.** Fig. 3g: a sharp dip with peaks at a few mV appears at 1.6–4 K and is absent at 7–9 K. Fig. 3i (1.6 K): coherence peaks at about ±1.7–2 mV, consistent with Δ ≈ 1.6 meV after broadening. The fitting method is in Supplementary Note 2 (absent), so the uncertainty cannot be checked (P-44). Ratio check: 2Δ/kBTc = 3.2 meV / (0.0862 meV/K × 7 K) ≈ 5.3, a strong-coupling value.

**Literature.** STM on epitaxial monolayers found gaps of 1.27 and 1.91 meV with Tc ≈ 6.0 K and 2Δ1/kBTc ≈ 4.9 [C-003]; point-contact spectroscopy on exfoliated monolayers gave Δ(0) ≈ 2.4–2.8 meV and Δ/kBTc,onset ≈ 3.7–4.3 [C-002]. The value here is in the same range.

**Alternatives.** A proximity gap from a superconducting contact is excluded because graphite is not superconducting at these temperatures.

**Strongest reading.** As stated; the 1.6 meV value is plausible and consistent with earlier work, though its uncertainty is not given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g, 3i; C-002; C-003

### D-03: tunneling zero-bias conductance and Tc change weakly with doping, like transport

**Claim (verbatim).** "Gate-dependent spectra at 1.6 K show that the zero-bias conductance and onset Tc change only weakly with doping (Figs. 3h–i and Fig. S10), consistent with the weak doping dependence of the a-axis onset Tc in d.c. transport (Fig. 3e)." (p. 5)

**Internal evidence.** Fig. 3h–i: over VBG = −5 to +5 V, the gap and zero-bias conductance (~1 µS) change little; the −5 V spectrum is shifted up overall. The onset Tc versus gate is only in Fig. S10 (absent). Device 3 has a single back gate (inset, Fig. 3g) through an unstated hBN thickness, so the carrier-density range reached is not given; Device 1 reached about ±1.6×10¹³ cm⁻² with dual gates (Fig. 3e axis). Without the density range the "consistent with transport" comparison cannot be made on equal terms (P-34). Fig. 3e itself supports the weak doping dependence of the a-axis onset (~6–7 K across the density range; Fig. 3f midpoints ≈5.5, 4.8 and 5.3 K for pristine, n- and p-doped).

**Strongest reading.** In the tunneling device, the 1.6 K spectrum changes little over ±5 V of back gate, and in transport the a-axis onset changes little over the full density range; whether the tunneling device reached the densities where transport becomes phase-coherent is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e–f, 3g inset, 3h–i; Fig. S10 not supplied
- **Would settle it:** The carrier density reached in Device 3 (hBN thickness or Hall/quantum-oscillation calibration) and Fig. S10.

### D-04: doping restores transverse coherence rather than changing the pairing scale

**Claim (verbatim).** "Thus, electrostatic doping mainly restores transverse phase coherence rather than substantially changing the pairing scale along the stripe direction." (p. 5)

**Internal evidence.** Transport alone supports a weak change of the pairing scale: the a-axis onset and midpoint temperatures change by under 1 K across doping (Fig. 3e–f), while zero resistance appears only at strong hole doping. The tunneling support is limited by the unknown density range (D-03). That what is restored is specifically "transverse" coherence relies on the quasi-1D picture (C-05); the data show that global coherence appears, in both directions.

**Alternatives.** Doping could reduce inhomogeneity or a band gap [C-002] and so increase coherence without any transverse/longitudinal distinction.

**Strongest reading.** Doping changes the superconducting onset temperature little while producing global zero-resistance coherence (at hole doping), i.e. it acts mainly on coherence rather than on the pairing scale.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3e–f, 3h–i; C-002
- **Would settle it:** Direction-resolved superfluid-stiffness or b-axis fluctuation measurements versus doping, with the tunneling density range stated.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
