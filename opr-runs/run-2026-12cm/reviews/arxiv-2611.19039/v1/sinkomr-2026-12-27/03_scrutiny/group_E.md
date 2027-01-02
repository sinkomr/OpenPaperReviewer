# Phase 3: Group E, Calculations, Fermi level and mechanism

### E-01: The inset exceeds 40 S/cm again near 0.5 eV, and the window itself is unjustified

**Claim (verbatim).** "Projecting this experimental value onto the zero-temperature AHC spectrum σxy(ε) … yields two degenerate candidate Fermi energies within the energy window of + 0.2 to +0.5 eV" (Results, p. 7)

**Internal evidence.** The inset rises to about 50 S/cm at 0.5 eV, so 40 S/cm is also crossed near 0.49 eV. The ±1 eV spectrum in Ext. Data Fig. 4c crosses that level at other energies too. Why only 0.2-0.5 eV is searched, far above the computed EF = 0, is not explained.

**Alternatives.** Energies near EF = 0 or below should be tested.

**Standard practice.** P-18.

**Strongest reading.** Two peak energies near 0.248 and 0.447 eV give about 40 S/cm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b inset; Ext. Data Fig. 4c
- **Would settle it:** All solutions of σxy(ε) = 40 S/cm over the full window, each tested against αxy(T).
- **Summary:** The inset exceeds 40 S/cm again near 0.5 eV, and the window itself is unjustified.

### E-02: No αxy/T(T) curve at 0.2480 eV is shown

**Claim (verbatim).** "while ε1 = 0.2480 eV yields a monotonic, sign-invariant profile" (Results, p. 8)

**Internal evidence.** Fig. 3d's inset and Ext. Data Fig. 6 show only energies near 0.447 eV. Ext. Data Fig. 5 shows three temperatures against energy, on a scale that does not establish a full T dependence at 0.248 eV.

**Strongest reading.** None beyond the statement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d; Ext. Data Figs. 5, 6
- **Would settle it:** The computed curve at 0.2480 eV.
- **Summary:** No αxy/T(T) curve at 0.2480 eV is shown.

### E-03: The paper's simulated curve changes sign near 65-80 K, not 210 K, and is about 2.5 times larger

**Claim (verbatim).** "the simulated thermal trajectory at ε2 = 0.4473 eV captures both the precise compensation temperature 210 K and the absolute quantitative magnitude of the high-temperature peak" (Results, p. 8; Fig. 3 caption)

**Internal evidence.** Inset of Fig. 3d: sign change near 65 ± 10 K; -1.9e-3 A/(m K²) near 300 K. Experiment: zero near 205-210 K; -0.78e-3 near 350 K (about -0.69e-3 at 300 K). Ratio about 2.5-2.8. Ext. Data Fig. 6 gives zero near 70 K at 0.4478 eV and no more than about 115 K at any energy shown. Ext. Data Fig. 5 shows the opposite sign (+0.0018 at 200 K, 0.4473 eV) to Figs. 3d and 6.

**Alternatives.** Magnetization reduction near TC is not in a rigid-band calculation and cannot move a 70 K crossing to 210 K without being computed.

**Standard practice.** P-8, P-9.

**Strongest reading.** The calculation near 0.447 eV can produce a positive-to-negative change of αxy on warming at a much lower temperature. Even this qualitative agreement is insecure while Fig. 5 has the opposite sign.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3d inset; Ext. Data Figs. 5, 6
- **Would settle it:** A recomputed curve that overlays the data, with the sign convention of Fig. 5 reconciled.
- **Summary:** The paper's simulated curve changes sign near 65-80 K, not 210 K, and is about 2.5 times larger.

### E-04: Both constraints fail: αxy(T) does not match and the composition points the other way

**Claim (verbatim).** "we unequivocally pin the actual Fermi level of our as-grown Co2TiGe at EF = 0.4473 eV" (Results, p. 8)

**Internal evidence.** The pinning rests on E-01 to E-03 and C-04. A rigid +0.447 eV shift from the computed Fermi level is very large for a near-stoichiometric crystal, and no independent probe is used.

**Alternatives.** The computed band positions, or EF near 0, or a different magnetization state.

**Standard practice.** P-18.

**Strongest reading.** 0.447 eV is one rigid-shift value at which σxy matches.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Fig. 3d inset; Ext. Data Fig. 3a
- **Would settle it:** ARPES or quantum oscillations, or composition-resolved DFT.
- **Summary:** Both constraints fail: αxy(T) does not match and the composition points the other way.

### E-05: Only one of the two near-flat bands is about that narrow

**Claim (verbatim).** "the calculated electronic structure unveils a topologically non-trivial crossing embedded within weakly dispersive flat bands characterized by an ultranarrow bandwidth (W ≈ 10 meV)" (Results, p. 9)

**Internal evidence.** Read from Fig. 4a: one band spans about 0.44-0.46 eV, the other about 0.45-0.50 eV, and only along one chosen path. No definition of W is given.

**Strongest reading.** Weakly dispersive bands of order 10-50 meV width lie near 0.45 eV along this path.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4a
- **Would settle it:** Bandwidth over the full zone.
- **Summary:** Only one of the two near-flat bands is about that narrow.

### E-06: Wilson loops support nodes of charge ±1 for one pair; the text also calls the feature a gapped avoided crossing

**Claim (verbatim).** "this flat-band manifold hosts 8 symmetry-related pairs of magnetic Weyl nodes possessing opposite chiralities" (Results, p. 9)

**Internal evidence.** One pair is shown. Ext. Data Fig. 4 calls the hot spot 'an avoided band crossing driven by SOC', and the Fig. 4a inset shows gaps. Node coordinates are given only as hot spots, without gap values.

**Literature.** Chang et al. list Co2TiGe Weyl nodes at -0.285 and 0.315 eV (U = 0, [001] magnetization), none at 0.447 eV [C-005]; settings differ.

**Strongest reading.** At least one pair of charge ±1 crossings exists near the hot spot.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4c; Ext. Data Fig. 4 caption; S5; C-005
- **Would settle it:** Gap and chirality for all 16 points.
- **Summary:** Wilson loops support nodes of charge ±1 for one pair; the text also calls the feature a gapped avoided crossing.

### E-07: An energy-momentum cut shows surface states, not an open arc on a constant-energy surface

**Claim (verbatim).** "these nodes project distinct, open topological Fermi arcs onto the semi-infinite (010) cleavage surface" (Results, p. 9; Fig. 4b)

**Internal evidence.** Fig. 4b plots surface dispersion along one line. A Fermi arc is a curve in surface momentum at fixed energy; no constant-energy map is shown.

**Strongest reading.** Surface states run between the projected points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** A constant-energy surface map at the node energy.
- **Summary:** An energy-momentum cut shows surface states, not an open arc on a constant-energy surface.

### E-08: It vanishes at -5 meV but keeps about one third of the peak at +5 meV

**Claim (verbatim).** "this singular Berry curvature collapses precipitously within an ultraconfined energy window of merely ±5 meV around the crossing apex" (Results, p. 9)

**Internal evidence.** Peaks about 0, -3.9e5 and -1.3e5 Å² along one path. Ext. Data Fig. 4 shows a different peak value (-2.8e4) on another path.

**Strongest reading.** The hot-spot curvature on this path is strongly energy dependent on a 5 meV scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-f
- **Would settle it:** 
- **Summary:** It vanishes at -5 meV but keeps about one third of the peak at +5 meV.

### E-09: The computed AHC peak is tens of meV wide and barely changes over ±5 meV

**Claim (verbatim).** "This sharp energy localization microscopically generates the quasi-δ-function AHC resonance at +0.4473 eV and fundamentally dictates the onset of BANE" (Results, p. 9)

**Internal evidence.** Insets: σxy rises from about -50 at 0.405 eV to +40 at 0.447 and falls to -10 at 0.474; its values at 0.4426 and 0.4526 eV differ little. That is not a delta-like resonance. S5 local-region fractions are 65.8%, 84.6%, 105.4% as the box grows: not converged, so the hot spots' share is not fixed. The Ext. Data Fig. 4 caption puts EF on steep slopes, while the insets put it at the summit.

**Alternatives.** Broad background curvature, which the text itself mentions.

**Standard practice.** P-9.

**Strongest reading.** The hot spots contribute appreciably to σxy near 0.447 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-f insets; S5
- **Would settle it:** Converged decomposition of σxy(ε) into hot-spot and background parts.
- **Summary:** The computed AHC peak is tens of meV wide and barely changes over ±5 meV.

### E-10: The calculation does not reproduce the behaviour it is said to explain

**Claim (verbatim).** "First-principles calculations attribute this behavior to the interplay between flat bands and Weyl nodes" (Abstract)

**Internal evidence.** The attribution depends on the Fermi level of E-04 and on the curve of E-03. Fig. 4 shows features of the bands, not that they cause the measured sign change.

**Alternatives.** Competition of αxy with σxy Sxx, temperature-dependent magnetization, extrinsic terms.

**Standard practice.** P-11.

**Strongest reading.** The band structure has flat bands and topological crossings that can give a sign-changing αxy at some energies.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-03, E-04
- **Basis:** paper: Fig. 3d inset; Fig. 4
- **Would settle it:** A calculation at an independently fixed EF that reproduces αxy(T).
- **Summary:** The calculation does not reproduce the behaviour it is said to explain.

### E-11: No chemical potential as a function of temperature is computed or measured

**Claim (verbatim).** "thermal depopulation shifts the chemical potential across the band edge, inverting the sign of ∂σxy/∂ε via the Mott relation" (Abstract)

**Internal evidence.** Ext. Data Fig. 6 evaluates αxy/T at fixed energies; no µ(T) from charge neutrality and no DOS integration is given. A sign change at fixed µ can come from Fermi-window averaging of a structured σxy(ε), with no shift of µ.

**Alternatives.** Thermal broadening at fixed µ; temperature-dependent exchange splitting.

**Standard practice.** P-11.

**Strongest reading.** Finite-temperature averaging of σxy(ε) can change the sign of αxy.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: Methods p. 11; S4; Ext. Data Fig. 6
- **Would settle it:** µ(T) computed from the DOS and compared with the required shift.
- **Summary:** No chemical potential as a function of temperature is computed or measured.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 4 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-11
- Registry changes made in this phase: none
