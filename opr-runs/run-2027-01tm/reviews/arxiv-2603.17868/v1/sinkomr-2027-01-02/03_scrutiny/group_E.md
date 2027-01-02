# Phase 3: Group E, Magnetotransport

### E-01: WAL cusps

**Check.** Both data sets show a positive cusp that weakens smoothly with temperature (3.6 % and 2.0 % at 1 T, 5 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a, SI Fig. 4
- **Summary:** Directly visible.

### E-02: Phase-coherent transport

**Claim (verbatim).** "Weak anti-localization signatures confirm phase-coherent transport in films on mica and SrTiO3" (Abstract)

**Internal evidence.** The low-field cusp, its temperature dependence and an HLN form that fits the curves all indicate quantum interference. My refit of the digitised curves reproduces the reported lφ within a few per cent.

**Literature.** WAL in Bi2Te3 films is established [C-009].

**Alternatives.** Classical magnetoresistance is parabolic near zero field and cannot make the cusp.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a; C-009
- **Summary:** The cusp and its temperature dependence establish phase coherence.

### E-03: HLN formula as printed

**Claim (verbatim).** "In two-dimensional systems the WAL correction to the classical Drude conductivity is described by the Hikami–Larkin–Nagaoka (HLN) model" (Sec. 3.3, p. 9; Eq. 3)

**Internal evidence.** Eq. 3 carries -alpha. The bracket is positive, so with alpha = -1/2 it gives a conductivity that rises with field, opposite to Fig. 6a. Eq. 5 gives a sheet conductance (t/rho, in S), though called conductivity.

**Literature.** Chiu and Lin write -alpha for ΔR/R0², which means +alpha for Δσ [C-004].

**Strongest reading.** HLN is the right model; the printed sign is wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3, Fig. 6a; C-004
- **Would settle it:** Correct Eq. 3.
- **Summary:** The sign of Eq. 3 contradicts the data and the stated alpha.

### E-04: Mica α close to -1

**Claim (verbatim).** "For the mica sample, the prefactor remains close to α ≈ −1 across the entire temperature range" (Sec. 3.3, p. 9; Fig. 6b)

**Internal evidence.** Refit of the Fig. 6a curves (vector paths) with sheet conductance t/rho = 8 nm / 1.693e-5 ohm m = 4.73e-4 S. Over +-1 T: alpha = -0.63 to -0.70, lφ = 88 to 30 nm, rms misfit 0.3-1 % of the signal. Over +-0.25 T: -0.77 to -1.18 up to 30 K, unstable above. The paper's lφ values are reproduced; its alpha of -0.89 to -1.10 is not for the full range. Hand check at 5 K, 1 T: ΔG = G(1/1.036 - 1) = -1.64e-5 S; HLN with alpha = -0.89 and lφ = 88 nm gives -2.19e-5 S, so alpha = -0.67. Assumes the 5 K zero-field resistivity applies at all temperatures.

**Literature.** None needed beyond the paper.

**Alternatives.** HLN is a low-field form and Sec. 2 says low-field curves were fitted. A second refit gives |alpha| = 0.75-0.93 up to 30 K over +-0.3 T and 0.8-1.6 over +-0.2 T, unstable at 40-50 K; no one window tried gives Fig. 6b. A different sheet resistance is also possible.

**Standard practice.** State the window and show fits with residuals (P-13).

**Strongest reading.** |alpha| is of order one (about 0.6-0.9 for windows of +-0.3 to +-1 T up to 30 K) with no clear temperature trend at full range; its closeness to 1 depends on an unstated window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Table 2, Eqs. 3-6
- **Would settle it:** The fit window, the zero-field sheet resistance at each temperature and plotted fits.
- **Summary:** Alpha is of order one but depends on an unstated window; a full-range fit gives about -0.65.

### E-05: SrTiO3 α trend and channels

**Claim (verbatim).** "This behavior suggests that the surface contribution gradually loses phase coherence with increasing temperature, while the bulk channel remains relatively robust" (Sec. 3.3, p. 10; Fig. 6b)

**Internal evidence.** The decline in |alpha| with temperature reproduces (full-range refit: -0.82 at 5 K to -0.55 at 50 K, about 1.2 times smaller than printed).

**Literature.** |alpha| counts coherently independent channels, which can merge or separate with temperature and gate [C-005]; it does not say which channel lost coherence.

**Alternatives.** Changing surface-bulk coupling, or a growing classical background.

**Strongest reading.** |alpha| falls with temperature on SrTiO3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, SI Fig. 4; C-005
- **Would settle it:** Gate-dependent or tilted-field measurements.
- **Summary:** The trend reproduces; the assignment to surface versus bulk does not follow from α.

### E-06: α ≈ -1 as bulk plus surface

**Claim (verbatim).** "likely reflects the combined contribution of a partially coherent bulk channel and a surface-derived channel, rather than two isolated surface states" (Sec. 3.3, p. 10)

**Internal evidence.** Nothing separates channels; the value of alpha itself is window-dependent (E-04).

**Literature.** Taskin et al. report α near -1/2 for Bi2Se3 films of 5 QL and more, whose surfaces are connected through bulk electrons [C-006]; that does not support reading α near -1 as bulk plus one surface channel. Steinberg et al. do read α near -1 in a gated Bi2Se3 film as a decoupled top surface plus the rest of the film [C-005], so the authors' reading is possible; there gating established it.

**Alternatives.** Two coupled or uncoupled channels of any origin.

**Strongest reading.** More than one channel may contribute.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, Table 2; C-005; C-006
- **Would settle it:** Gating or thickness series.
- **Summary:** Channel identity is not measured.

### E-07: Surface states observable to 50 K

**Claim (verbatim).** "Temperature-dependent measurements further suggest that surface-state contributions remain observable up to 50 K for the mica films, while they are increasingly masked by bulk conduction in the SrTiO3 samples due to their higher carrier densities" (Sec. 4)

**Internal evidence.** The sentence is hedged ("suggest"), and Sec. 3.3 cites [37] for a surface channel, but that work used gating. The introduction says WAL can also come from spin-orbit coupling in bulk channels. No measurement here (gate, tilted field, quantum oscillations, thickness series) separates surface from bulk. Alpha, the only input, depends on the fit window.

**Literature.** WAL arises in both bulk and surface states [C-005].

**Alternatives.** Purely bulk two-dimensional WAL in an 8-16 nm film explains a cusp up to 50 K.

**Standard practice.** A surface-selective probe is needed for a tier-3 statement (P-6).

**Strongest reading.** WAL persists to 50 K in both films.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: Sec. 1, Fig. 6b; C-005
- **Would settle it:** Dual-gate and tilted-field magnetotransport on both films.
- **Summary:** Nothing measured distinguishes surface-state WAL from bulk WAL.

### E-08: Dephasing exponent p

**Claim (verbatim).** "Fitting the experimental data yields p = 0.49 for the mica film and p = 0.56 for the SrTiO3 film, values characteristic of electron-electron interaction dominated dephasing" (Sec. 3.3, p. 10; Eq. 7, Fig. 6c)

**Internal evidence.** Eq. 7 defines lφ ∝ T^(-p/2). Fig. 6c: mica 88 nm at 5 K, 29.5 nm at 50 K, exponent log10(88/29.5) = 0.47; SrTiO3 96 to 27 nm, 0.55. These exponents are p/2, so p is about 1. With p = 0.5 as printed, the data would not match and the value would not be the 2D electron-electron one (p = 1).

**Literature.** None needed beyond the paper.

**Strongest reading.** lφ ∝ T^-0.5, consistent with 2D electron-electron dephasing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 7, Fig. 6c
- **Would settle it:** Correct p or Eq. 7.
- **Summary:** The quoted p is p/2 of the paper's own definition; the conclusion survives with p ≈ 1.

### E-09: 2D coherent channels from lφ(T)

**Claim (verbatim).** "This behavior is consistent with a significant contribution of two-dimensional conduction channels to the phase-coherent transport" (Sec. 3.3, p. 10)

**Internal evidence.** lφ falls close to T^-0.5 and exceeds the film thickness at all temperatures (27-96 nm against 8-16 nm), which places the films in the 2D interference limit.

**Literature.** None needed beyond the paper.

**Alternatives.** Mixed phonon and electron-electron dephasing could give a similar exponent; the wording only claims consistency.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Summary:** The exponent and lengths are consistent with 2D interference.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-07
- Registry changes made in this phase: none
