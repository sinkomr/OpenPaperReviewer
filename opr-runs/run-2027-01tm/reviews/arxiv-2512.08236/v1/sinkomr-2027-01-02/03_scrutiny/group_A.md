# Phase 3: Group A: Material and electronic structure

### A-01: Dirac phase at 73% I

**Claim (verbatim).** "a Dirac semimetal phase can be realized at the critical point of around 73% I concentration (Fig. S1 and Fig. S2), which has been demonstrated by the Dirac cones (labelled by black arrow) in both of the ARPES spectra in Fig. 2c and density functional theory (DFT) calculation" (Results, p. 3; Fig. 2c,d)

**Internal evidence.** Fig. 2c shows intensity reaching toward E_F at M-bar with the Dirac point only labelled; no crossing of two branches is resolved, and no EDC or gap bound is given (resolution <15 meV, p. 8). Methods put the calculated gap closing at x = 0.78, against x = 0.73 for the crystal, and then name Bi4(Br0.22I0.78)4.

**Literature.** The companion work [C-010], read as its arXiv version, places the critical point near x = 0.73 from the gap trend and metallic resistance, and says the bulk gap is "possibly closed"; its DFT puts the inversion at x = 0.75.

**Alternatives.** A small gap (of order 10-30 meV) or a surface-sensitive shift would look the same in Fig. 2c; nothing in the main text excludes it.

**Standard practice.** A Dirac-point claim normally shows the crossing or bounds the gap (P-9).

**Strongest reading.** At x = 0.73 the gap is small or closed, consistent with VCA calculations that close it near x = 0.75-0.78.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d; p. 9; C-010
- **Would settle it:** ARPES energy-distribution cuts through M with a fitted gap upper bound, on the transport crystals.
- **Summary:** A near-gapless dispersion is shown; that the gap is zero is not resolved by the data in the main text.

### A-02: Ideal Dirac semimetal

**Claim (verbatim).** "only the bands originated from the Bi p orbits locate near the Fermi surface, evidencing Bi4(Br0.27I0.73)4 can be an ideal material platform to manipulate and investigate the multiple Weyl modes proposed in Fig. 1" (Results, p. 3)

**Internal evidence.** The DFT bands (Fig. 2d) show no trivial pocket, but also a second conduction-band minimum near -0.07 eV at M, which the text says a field will push away (p. 3) without showing it at the fields used. The 2.94 T oscillation frequency implies a far smaller pocket than a Dirac point 0.14 eV below E_F gives (see A-03).

**Literature.** [C-010] reports the same system from ARPES and DFT; it does not add a bulk Fermi-surface measurement.

**Alternatives.** The conducting states in transport could be a different or much smaller pocket than the surface ARPES suggests (band bending, inhomogeneous doping).

**Standard practice.** One Fermi-surface measurement that agrees between techniques (P-9, P-17).

**Strongest reading.** The calculated low-energy bands are Bi-p derived with no separate trivial pocket.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: Fig. 2c,d; p. 5; Fig. 4b
- **Would settle it:** Bulk-sensitive measurement of all Fermi-surface pockets (quantum oscillations for several field directions against calculation).
- **Summary:** Calculations show only Bi-p Dirac bands near E_F; the transport Fermi surface is not shown to be the one described.

### A-03: Dirac point 0.14 eV below E_F

**Claim (verbatim).** "there is a n-type doping effect in this quasi-1D system due to the vacancies of halide elements, 36 resulting in the DP locating at 0.14 eV below 𝐸F at zero magnetic field" (Results, p. 5; Fig. 2c)

**Internal evidence.** Calculation (this review). Onsager: extremal area S = 2*pi*e*F/hbar = 2*pi*(1.60e-19 C)(2.94 T)/(1.05e-34 J s) = 2.8e16 m^-2 = 2.8e-4 A^-2 (circular radius 0.0095 A^-1). For E_F - E_D = 0.14 eV and even the steepest velocity read in Fig. 2c (about 3.3 eV A, +-30%), k_F >= 0.14/3.3 = 0.042 A^-1 in every direction, so S >= pi k_F^2 = 5.6e-3 A^-2 and F = hbar S/(2*pi*e) >= 58 T, about 20 times the observed 2.94 T. Assumption: a roughly particle-hole-symmetric cone; the conclusion survives a factor of 2 in velocity. The paper's Figs. 3d,e also place E_F only 0.02 eV from the crossings. The vacancy origin rests on [36], a study of Bi4Br4, not opened.

**Literature.** No outside source is needed for the Onsager relation (textbook; not opened in this run).

**Alternatives.** ARPES may see a band-bent surface while the bulk E_F is near the node; or the 2.94 T oscillation may come from a minority pocket or surface-related region. The paper addresses neither.

**Standard practice.** Cross-check of Fermi level between ARPES, Hall density and quantum oscillations (P-17).

**Strongest reading.** The cleaved (001) surface is electron doped with spectral features implying a node about 0.14 eV below E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Fig. 4b; Figs. 3d,e
- **Would settle it:** A carrier density and multi-angle SdH frequencies from the transport crystals, compared with the calculated Fermi surface at the same E_F.
- **Summary:** Holds at most for the ARPES surface; transport quantities in the paper indicate a much smaller bulk Fermi pocket.

### A-04: E_F approaches the Dirac point with field

**Claim (verbatim).** "With increasing magnetic field, the energy difference between 𝐸F and DP becomes small due to the increased degeneracy of Landau bands." (Results, p. 5)

**Internal evidence.** No figure or equation supports the statement. The calculations include no Landau levels (p. 5, p. 9), yet Figs. 3d,e evaluate the Hall response with E_F at +0.02 eV on an axis where the crossings lie near zero, not at +0.14 eV.

**Literature.** None cited.

**Alternatives.** Calculation (order of magnitude): at fixed density, emptying 0.12 eV of states needs the lowest Landau band to absorb all carriers at far smaller momentum; that happens only if the density is that of a few-meV pocket, which contradicts the 0.14 eV starting point.

**Standard practice.** Chemical potential from charge neutrality (P-11).

**Strongest reading.** In the quantum limit E_F can move toward the node; by how much here is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; Figs. 3d,e; p. 9
- **Would settle it:** A self-consistent chemical potential from a Landau-level calculation at fixed carrier density, from 0 to 9 T.
- **Summary:** No calculation or data show E_F moving from 0.14 eV to 0.02 eV.

### A-05: Calculated gap closing

**Claim (verbatim).** "Our calculations reveal that a gap closing occurs at the M point for x = 0.78 as shown in Fig. S3, indicating an ideal DSM around Bi4(Br0.22I0.78)4, consistent with the experiments." (Methods, p. 9)

**Internal evidence.** Fig. S3 was not available. The companion work reports inversion at x = 0.75 [C-010]. The x used for the band structures in Figs. 2-5 is not stated.

**Strongest reading.** VCA puts the closing somewhere near x = 0.75-0.8.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 9; C-010
- **Would settle it:** Fig. S3 and a statement of the x used for Figs. 2d, 3 and 5.
- **Summary:** The evidence is in the unavailable supplement; the x value differs from the crystal (0.73).

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
