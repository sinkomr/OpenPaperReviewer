# Group B: Bulk bands, (001) surface

### B-01: Electron pocket at M-bar only

**Check.** Fig. 2a and Supp. Fig. 4 show near-E_F weight at M-bar and none at Γ-bar, as expected when both M and L project to M-bar.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The spectra show the stated pocket and its absence at Γ-bar.

### B-02: Bulk gap values

**Claim (verbatim).** "is 135 meV, 77 meV, 48 meV, 17 meV, 29 meV, and 137 meV for the crystals with I contents of 0%, 25%, 50%, 62%, 80%, and 100%, respectively" (p. 3)

**Internal evidence.** The paper defines the gap between the half-maximum edges, ΔB = (x_CB − w_CB/2) − (x_VB + w_VB/2). Recomputed from Supp. Table 1 (meV):

| x | peak separation x_CB − x_VB | (w_CB + w_VB)/2 | edge gap | stated |
|---|---|---|---|---|
| 0 | 210.1 | 75.2 | 134.9 | 135 |
| 0.25 | 192.6* | 115.7 | 77* | 77 |
| 0.50 | 137.7 | 89.2 | 48.4 | 48 |
| 0.62 | 144.6 | 128.8 | 15.8 | 17 |
| 0.80 | 143.7 | 115.4 | 28.3 | 29 |
| 1.00 | 249.4 | 113.0 | 136.4 | 137 |

*The printed x=0.25 valence centre, −22.9 meV, gives −129 meV. A value near −229 meV reproduces 77 meV and matches the fitted peak in Supp. Fig. 5b, so it is a misprint.

An edge-to-edge value is a separation between linewidths, not a band gap: it shrinks when peaks broaden even if the band positions do not move. The 62% minimum comes from widths. Peak centres are 138, 145 and 144 meV apart at x = 0.5, 0.62 and 0.8. The paper's own STS gaps for x=0, 0.28 and 0.22 eV (Supp. Fig. 13), lie near the 210 meV peak separation, not near 135 meV.

**Literature.** ref. [21] reports about 0.3 eV for α'-Bi4Br4 [C-001].

**Alternatives.** Widths can reflect disorder, kz broadening or the fit's extra components. No measurement separates these.

**Standard practice.** Fig. 4d draws error bars on the gaps, said to come from the EDC fits (read from the plot, about ±5 to ±11 meV; 17 ± 7 at 62% against 29 ± 9 at 80%), but no numbers, derivation, background or Fermi-edge treatment are given (P-2, P-5). One photon energy, although k⊥ broadening of up to about 0.1 Å⁻¹ is typical [C-009] and the (001)-normal zone is only about 0.33 Å⁻¹ long (2π/(c sin 107°), c = 2.01 nm), with M and L half of it apart (P-9).

**Authors' reply.** The edge definition is stated openly (p. 3, Fig. 2 caption), and the centre separations do narrow from 210 to about 140 meV. The conclusions, however, use the dip at 62% and a closing, which the centres do not show.

**Strongest reading.** The numbers are reproducible half-maximum edge separations (one table entry misprinted, 62% off by 1 meV).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. Table 1, Supp. Figs. 5, 13
- **Would settle it:** Gaps from peak or leading-edge positions with uncertainties, at several photon energies, with the linewidths reported separately.
- **Summary:** These are linewidth-edge separations; fitted peak centres show no minimum near 62%.

### B-03: Gap closing and inversion near 70%

**Claim (verbatim).** "This nonmonotonic trend in the gap value implies possible gap closing and band inversion at the critical point near 70% I concentration." (p. 3)

**Internal evidence.** The trend is that of edge gaps (B-02). The fitted centre separations fall from 210 meV (x=0) to 138 meV (x=0.5), stay at 144–145 meV at 0.62 and 0.8, and rise to 249 meV at x=1, which is a different phase (α). They show no approach to zero. No sample between 0.62 and 0.8 was measured by ARPES. DFT on an ordered cell does find a parity change by x=0.75 (B-05), with a smallest sampled gap of 10.7 meV (Fig. R14), and the (100) spectra change at Z-bar between 0.62 and 0.8 (C-03).

**Literature.** Gap size alone does not establish inversion; parity does [C-003].

**Alternatives.** Broadening from Br/I disorder would give the same minimum in edge gap without any closing.

**Standard practice.** Needs gaps from band positions (P-10), photon-energy dependence (P-9) and samples bracketing the transition.

**Strongest reading.** An inversion between x=0.62 and 0.8 is plausible: DFT predicts one and the Z-bar surface spectrum changes. The ARPES bulk-gap trend does not show a closing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Table 1, Fig. R14
- **Would settle it:** Band-position gaps at several compositions between 0.62 and 0.85 and at several photon energies.
- **Summary:** Calculation and surface spectra suggest an inversion; the measured gap trend does not show closing.

### B-04: Resistance indicates a closed gap

**Claim (verbatim).** "the 73% I concentration sample is the only one with metallic behavior … which indicates that the bulk gap is possibly closed and agrees well with the gap size trend" (p. 3)

**Internal evidence.** Supp. Fig. 6 shows one metallic curve. The supplement says the resistance is governed by carrier doping, a Lifshitz transition and hopping, that gaps from it "can not be directly correlated" with ARPES, and that the metallic curve gives only a hint. The conduction band lies below E_F in the ARPES fits, so the samples are electron doped.

**Literature.** Not needed.

**Alternatives.** A different halogen-vacancy density gives metallic behaviour with an open gap. Nothing excludes it; no carrier density or replicate crystal is reported.

**Standard practice.** Hall density and several crystals (P-8).

**Strongest reading.** The x=0.73 crystal measured is metallic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Note 5, Supp. Fig. 6
- **Would settle it:** Hall carrier density and several crystals per composition near 0.73.
- **Summary:** Metallic transport in doped crystals does not show gap closing, as the supplement itself says.

### B-05: DFT band inversion at x=0.75

**Check.** Supp. Fig. 7b,c gives parity labels that change at L for one ordered Bi4(Br0.25I0.75)4 cell, as claimed. It is a semilocal-functional result for an ordered substitution, with a gap of about 11 meV (Fig. R14), small compared with the usual uncertainty of such gaps; other halogen arrangements were not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated calculation shows the parity change for one ordered cell.

### B-06: Gap reaches zero at x≈0.73

**Claim (verbatim).** "With further increased I content, 𝛥𝐵 continually decreases and reaches zero at the critical point of I content around 0.73 (labelled by the green ball)." (p. 5)

**Internal evidence.** No ARPES data exist at 0.73. The zero in Fig. 4d is a point placed on a dashed curve, at the composition of the metallic resistance sample (B-04). The measured edge gaps are 17 meV at 0.62 and 29 meV at 0.8; the DFT minimum is 10.7 meV at 0.75 (Fig. R14).

**Literature.** Not needed.

**Alternatives.** An avoided or disorder-smeared transition, or a minimum at another x.

**Standard practice.** A measured or bracketed critical composition with uncertainty (P-2, P-7).

**Strongest reading.** If there is an inversion, it lies somewhere between 0.62 and 0.8.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d, Fig. 2, Fig. R14
- **Would settle it:** ARPES (with pump or K dosing if needed) on crystals at 0.70–0.76.
- **Summary:** Neither experiment nor calculation shows a zero gap at 0.73.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05
- Registry changes made in this phase: none
