# Group F: Sharp transitions and edge transport in PIP1

### F-01: Flux-independent features are intrinsic isospin transitions

**Check.** Fig. 4d shows vertical features at n ≈ −2.96, −2.73 and −2.62 (±0.02) that do not move with µ₀H over ±3 mT, which shows that they are not interference features. Attributing them to transitions of the BLG itself is reasonable; the paper's own "speculate" for their enhanced contrast (p. 6) is a separate matter. "Disperse with density and displacement field (see Supplemental Information)": Fig. S5 gives zero-bias maps at 24 values of D, but the features are not tracked in it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, S5, p. 6
- **Would settle it:** the positions of the sharp edges plotted against D from the Fig. S5 data.
- **Summary:** Flux independence is shown; the dispersion with D is not.

### F-02: Josephson interference constrains symmetry and reveals sub-dominant orders

**Check.** The constraint half is covered by E-01 to E-03. The second half ("reveal other subtle sub-dominant orders") rests on the paragraph on p. 6, which says "we speculate" that valley polarization enhances contrast; no sub-dominant order is identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** a second probe of one of the sharp transitions (for example in the quantum-oscillation frequencies).
- **Summary:** The constraint part is partly shown; the "reveal sub-dominant orders" part is speculation.

### F-03: Odd lobes missing, centre and later lobes of equal height

**Check.** Fig. 4b (n = −2.90 × 10¹¹ cm⁻², dV/dI 430–470 Ω) shows zero-bias minima at µ₀H ≈ 0 and ±2.2 ± 0.2 mT with similar depth, and Fig. S7b gives I_c lobes of ≈ +0.30 nA (centre) and ≈ −0.27 to −0.29 nA (sides), equal to ≈ 10 %. A uniform junction has a first side lobe of ≈ 0.22 of the centre. The signal is small (modulation ≈ 40 Ω, under 10 %) but clear above the noise in these maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Equal-height lobes at 0 and ±2.2 mT are visible in Fig. 4b and S7b.

### F-04: Non-uniform current, predominantly along the edges

**Claim (verbatim).** "These two features both suggest a non-uniform current distribution, with supercurrent transport occurring predominantly along the edges of the sample [37, 64]." (p. 6)

**Check.** Equal lobe heights and a missing odd lobe fit a two-arm (SQUID-like) distribution; for edge-only current the central lobe width falls to Φ₀, against 2Φ₀ for uniform current [C-004], and an even–odd alternation with I_c ∝ |cos(eΦ/ħ) + f| for small f in an edge-channel junction [C-005]. That is a different system (helical edges of a quantum spin-Hall insulator) with the same pattern form. Other two-region distributions (two hot spots, domain walls) give the same lobes. The reconstruction at n = −2.90 puts the peaks at ±0.55 µm, 0.45 µm inside the ±1 µm ends of the lead; the reconstruction at n = −2.40 in the same figure is nearly flat (dip to ≈ 0.92). "Edges of the sample" is therefore an interpretation (resolution: F-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 5–6, Fig. 4b,c, S7; C-004; C-005
- **Would settle it:** a scanned-probe image of the current, or the edge-localization checked with a junction of different lead length.
- **Summary:** Non-uniform current is shown; that it flows along the edges is one of several two-region readings.

### F-05: Two in-phase regions 1.1 µm apart

**Check.** For two equal arms separated by d in a lead of flux-focused width W_eff, the lobe period is ΔB = Φ₀/(d·W_eff). From ΔB = 2.2 ± 0.2 mT: d = 2.07 mT µm²/(2.2 mT × W_eff) = 1.34, 1.1 or 0.94 µm for W_eff = 0.7, 0.86 or 1.0 µm (my calculation). The caption's 1.1 µm needs W_eff ≈ 0.86 µm; the value used (W + 2λ, SI p. 13) is not stated. Including the ΔB reading, the separation is about 1.1 µm with an uncertainty of order ±0.3 µm that the paper does not give. "In-phase" is built into the inversion by sign alternation and a real, symmetric J(y). The field window (±3 mT) limits the resolution to about 0.4 µm in y (my estimate), comparable to the 0.45 µm offset of the peaks from the lead ends. For n ≥ −2.60 the central dip "depends on the sign placement" (SI p. 13).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c, SI pp. 12–13; calculation in 07_verification.md
- **Would settle it:** the W_eff used, the reconstruction repeated with the alternative sign placements, and an uncertainty on the spacing.
- **Summary:** Two peaks are found; the 1.1 µm spacing depends on an unstated W_eff and carries about ±0.3 µm.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03
- Registry changes made in this phase: none
