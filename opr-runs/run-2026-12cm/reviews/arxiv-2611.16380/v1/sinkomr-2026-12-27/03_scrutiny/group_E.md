# 03 Scrutiny, group E: Compact model

### E-01: 0.4% agreement

**Claim (verbatim).** "Resistance in both HRS and LRS agree with the experiment data to better than 0.4%." (Sec. 3.3, Fig. 4b)

**Internal evidence.** Pixel readings of Fig. 4b, simulation/experiment current: HRS 0.81 (-0.7 V), 0.76 (-0.5 V), 0.77 (-0.2 V), 0.55 (+0.2 V), 0.42 (+0.5 V), 0.31 (+0.8 V), 0.23 (+1.0 V); LRS 1.10 to 1.28. The disagreement is 10-30% for the LRS and up to a factor of four for the HRS.

**Literature.** None needed.

**Alternatives.** A single-voltage comparison could agree better; the voltage is not stated.

**Standard practice.** Residuals or a stated metric.

**Strongest reading.** The LRS agrees within about 30%; the HRS only at negative bias within a factor of 1.3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Residual plot.
- **Summary:** Plotted curves differ by up to a factor of four.

### E-02: Simulation shows tunnelling

**Claim (verbatim).** "The numerically simulated curve with inputs from experimental observations show remarkable coincidence with the experimental observed switching curves indicating the presence of intermediate dynamic tunneling mechanism" (Conclusion)

**Internal evidence.** The fit has free parameters for each feature (k_j sets Vset via Eq. 9; Vp and m set the spike position and width; Rs the LRS; A_j the height). The curves also disagree (E-01), and the simulation has a second spike and set step near -1.1 V with no counterpart in the data.

**Literature.** Chung et al. give a vacancy-filament compact model with fitted rate constants and no tunnelling between two filaments [C-001]; ref. 43 reports Poole-Frenkel and space-charge leakage in superlattices [C-002].

**Alternatives.** A fit with a term inserted at the observed position would match for any cause of the spike.

**Standard practice.** A model that predicts an untrained observation (P-15).

**Strongest reading.** A phenomenological model with fitted terms reproduces the general loop shape for one 25 nm sweep in part.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Table S2; C-001
- **Would settle it:** Predict spike position or height under a changed sweep rate or temperature, then measure.
- **Summary:** A fitted term cannot indicate the mechanism it assumes.

### E-03: Spikes in both curves

**Claim (verbatim).** "both simulation and experiment showcases a current spike marked by grey circle" (Sec. 3.3, Fig. 4c)

**Internal evidence.** Near -0.8 V both curves show an excursion. The second circle, near -1.07 V, is only on the simulation; the experiment has no feature there.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** One spike is common to both.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** State that the second simulated spike is not observed.
- **Summary:** Second circled spike is simulation only.

### E-04: Filament carrier density

**Claim (verbatim).** "This high carrier concentration supports the claim in the above section that though pristine SMTO is lightly doped (2%), CFs are localized" (Sec. 3.3)

**Internal evidence.** The densities are chosen so that Eq. 2 puts the peak at the measured voltage, so they are not independent evidence. Recomputed: with Nref = 1e20 cm^-3 (a value the paper does not give), Eq. 1 gives ξ = 0.550 eV (4.92e21), 0.657 eV (6.03e21) and 1.07 eV (1.04e22); Vp = 0.4025 and 0.540 V, matching Table S2. Table S2 lists ξa = 0.657 eV for both junctions, which is wrong for junction 2. N/Nref is about 50-100, a range where the two-term degeneracy expansion is doubtful (reviewer judgement).

**Literature.** Ref. 41 not opened.

**Alternatives.** Any spike voltage can be matched by choosing N and α.

**Standard practice.** An independent carrier-density measurement.

**Strongest reading.** Within the assumed model, the fit needs densities of 1e21-1e22 cm^-3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 1-2; Table S2
- **Would settle it:** Independent transport data on the LRS.
- **Summary:** Densities are fit outputs, not evidence.

### E-05: Model as documented

**Claim (verbatim).** "An iterative fitting was carried out between experimental and simulation data to derive the device conduction parameters and were tabulated in Table S2." (Sec. 3.3, Table S2)

**Internal evidence.** As printed, Eq. 7 is A x e^(m(1-x)) with m = 1.47e4: at 0.8 V this is about 1e37 A, far above anything plotted. The text's description (Esaki form raised to m) implies A (x e^(1-x))^m, which gives a spike about 16 mV wide. κ = 1.619 nm^-1 with φ = 0.20 eV corresponds to m* = 0.5 me; the listed 1.8 and 1.6 me give 3.07 and 2.90 nm^-1. g_tun is 0.6 nm on p. 19 and in the Fig. 6 caption, 0.80 nm in Table S2; the tabulated windows 39.9 and 51.7 mV follow from 0.80 nm via Eq. 11 (recomputed). Vset = 0.819 and 1.101 V follow from Eq. 9.

**Literature.** None needed.

**Alternatives.** Typographical errors, with a correct code behind them; no code is given. The printed exponent would also move the peak from x = 1 to 1/m, against the text.

**Standard practice.** Code release (P-1).

**Strongest reading.** Eqs. 9 and 11 reproduce the tabulated set voltages and windows; Eq. 7 and κ as documented do not reproduce the simulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 7-8; Table S2; p. 19
- **Would settle it:** Publishing the simulation code.
- **Summary:** Printed equation and parameters are inconsistent.

### E-06: Simulated thickness dependence

**Claim (verbatim).** "Upon increasing the thickness in Figure 6(a), the magnitude of resistance in both HRS and LRS were found to increase. Interestingly, this observation coincides with experimental results" (Sec. 3.3, Fig. 6a)

**Internal evidence.** The simulation covers 20 to 30 nm. The paper compares with Fig. 2: at -0.5 V the LRS current falls from 25 to 110 to 870 nm in both cycles, and the HRS current in the first cycle (not at cycle 1000 between 110 and 870 nm). First readings in Fig. 8 give HRS rising with thickness except at 220 nm. At 0.1 V in Figs. S4b and S5b neither state is monotonic (HRS 5.8 to 1.35 kΩ from 25 to 54 nm; LRS 63 to 27 Ω).

**Literature.** None needed.

**Alternatives.** One device per thickness; drift of the 25 nm device.

**Standard practice.** Simulate the measured thicknesses and overlay.

**Strongest reading.** Measured resistance is broadly higher in thicker films, not monotonically, over a range far from the simulated one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-c; Fig. 8; Figs. S4b, S5b
- **Would settle it:** Simulate the measured thicknesses and overlay.
- **Summary:** Measured resistance rises broadly but not monotonically, far outside the simulated 20 to 30 nm.

### E-07: Role of tunnelling gap

**Claim (verbatim).** "However, the magnitude of tunneling current spike is proportional to the onset tunneling gap and decides the set voltage." (Sec. 3.3, Fig. 6b)

**Internal evidence.** In Fig. 6b the set jumps sit at the same voltages for g_tun = 0.6, 0.8 and 1.2 nm, and the peak heights rise only slightly (roughly a quarter for a doubling of g_tun, not in proportion). Eq. 9 for Vset does not contain g_tun; only the window width (Eq. 11) does.

**Literature.** None needed.

**Alternatives.** The authors may mean the window before Vset; p. 22 offers the variability account only as a hypothesis, and Sec. 4 does not rest on it.

**Standard practice.** None.

**Strongest reading.** g_tun changes the voltage width of the tunnelling window, not Vset.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b; Eq. 9
- **Would settle it:** Correcting the statement and the variability hypothesis built on it.
- **Summary:** Figure and equation show set voltage independent of the gap; spike height is not proportional to it.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
