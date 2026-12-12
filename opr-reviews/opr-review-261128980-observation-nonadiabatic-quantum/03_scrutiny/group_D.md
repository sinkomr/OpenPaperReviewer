# Group D: Blue-shift and ponderomotive energy

### D-01: Resonances blue-shifted from Δ/N

**Claim (verbatim).** "Notably, all the multiphoton-like resonances observed in the γK < 1 regime are systematically blue-shifted relative to the exact integer fractions of the equilibrium bandgap (Fig. 3a, d, g)." (p. 4)

**Internal evidence.** Step onsets read from Fig. 3, against Δ/N with Δ = 1.8 eV:
- Fig. 3a: onset about 0.62 eV against Δ/3 = 0.600 eV.
- Fig. 3d: about 0.40–0.41 eV against Δ/5 = 0.360 eV.
- Fig. 3g: about 0.35 eV against Δ/6 = 0.300 eV.

Multiplied by N, the total-energy offsets are about 0.06, 0.2–0.25 and 0.3 eV. Offsets of 40–50 meV per photon in Figs. 3d and 3g are two to five times the point spacing and are not in doubt. The 20 meV offset in Fig. 3a is close to the 20 meV point spacing and the 0.62 eV point is itself ambiguous. Because the total-energy offset grows with N (and field), it cannot be explained simply by Δ being slightly larger than 1.8 eV, which would give a constant N × offset. That is a point in favour of a field-dependent shift. The word "all" covers three resonances.

**Literature.** Δ = 1.8 eV is the optical gap of [22] [C-002], which is a gap read from the onset of σ1(ω) and not a sharp edge.

**Alternatives.** An onset defined as "about 1.8 eV" carries an uncertainty of perhaps ±0.05 eV. That uncertainty can account for the Fig. 3a offset but not for those in Figs. 3d and 3g.

**Strongest reading.** The steps near Δ/5 and Δ/6 lie clearly above Δ/N, by about 0.2 and 0.3 eV in total energy. The Δ/3 step lies marginally above.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Δ̃ = Δ + Ep [7]

**Check.** Kruchinin et al. [C-003] state "Ẽg = Eg + Up is the effective band gap in the presence of the driving field" and give Up = e²F0²(1 + β²)/(4mω0²) for an electron–hole pair in the effective-mass approximation (β = 0 for linear polarization). The paper's formula matches. The source also notes that Up is "well defined for nonparabolic bands" through a tight-binding expression. The paper uses the parabolic form, which is adequate here only approximately (D-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: m* ≈ 0.45 me from DFT [35]

**Claim (verbatim).** "a reduced effective mass m∗ ≈ 0.45me obtained from density functional theory [35]" (p. 5)

**Internal evidence.** S12 says the value comes from "representative bulk b-axis band-curvature masses m∗c = 3.94me and m∗v = 0.51me" [6] (= [35]); 3.94 × 0.51/4.45 = 0.452 me.

**Literature.** Lane & Zhu, Table II [C-004] (arXiv version read; the published record carries a 2022 publisher correction whose content was not reached) lists bulk (kz = 0) valence masses including Yy = 0.51 and conduction masses including Xy = −3.94. These are taken at different k-points (Y and X). The same table lists many heavier values, and the text says "the effective masses are significantly heavier than those found in Si ... exhibiting masses of 9-10 me on average". The paper's reduced mass is built from the lightest valence curvature in that table. The source does not identify Y and X with the crystallographic b axis in the passage read. The choice is defensible as the lightest-carrier limit, but it is a choice.

**Alternatives.** With a reduced mass of 1–2 me, still within the range in Table II, Ep would be 2–4 times smaller, and the predicted resonances would fall to about 0.37–0.38 eV for N = 5. They would then no longer match the observed 0.40–0.41 eV (D-05).

**Strongest reading.** 0.45 me is obtainable from the cited DFT table as the reduced mass of the lightest valence curvature with one conduction curvature. It is one value from a wide calculated range.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004 (Table II and text)
- **Would settle it:** A justification, from the band structure, of which masses govern carriers driven along b, or a sensitivity range for Ep.

### D-04: Ep ≈ 54, 210, 312 meV

**Check.** Recomputed with Ep = e²Eint²/(4m*ω²), m* = 0.45 me, Eint = Ea/2, and ω taken at the resonance:
- Fig. 3a: 14 MV/cm, 0.62 eV → 0.054 eV.
- Fig. 3d: 17.8 MV/cm, 0.40 eV → 0.209 eV.
- Fig. 3g: 19 MV/cm, 0.35 eV → 0.312 eV.

All three agree with the stated values. No uncertainty is given, although Ep ∝ E²/m* inherits the field-calibration uncertainty twice (A-06) and the mass choice (D-03) (P-4).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Predicted resonances "in quantitative agreement" with observed thresholds

**Claim (verbatim).** "These values predict renormalized resonance energies at 0.62 eV (∆˜/3), 0.4 eV (∆˜/5), and 0.35 eV (∆˜/6), in quantitative agreement with the experimentally observed thresholds." (p. 5)

**Internal evidence.** The arithmetic is correct: (1.8 + 0.054)/3 = 0.618, (1.8 + 0.209)/5 = 0.402, (1.8 + 0.312)/6 = 0.352 eV. The predictions agree with the step positions read in D-01 to within the 10–20 meV point spacing. But no uncertainty is attached to either side. If the fields carry a 15% error (A-06), Ep changes by about 30%, which shifts the N = 5 prediction by about 13 meV. If m* lies anywhere in the DFT range (D-03), the shift is tens of meV. The agreement therefore holds for the chosen inputs, and "quantitative" overstates what can be claimed without an error budget. The comparison also uses one field per photon order, so the field dependence of the threshold, which is the defining feature of a ponderomotive shift, is not tested (P-58).

**Strongest reading.** With m* = 0.45 me and Eint = Ea/2, the parabolic ponderomotive estimate reproduces the three step positions to within the point spacing.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; paper: Fig. 3a,d,g; C-004
- **Would settle it:** Photon-energy scans across one resonance (such as Δ̃/5) at three or more fields, showing the step moving as Ep ∝ E².

### D-06: The shift arises from the ponderomotive energy

**Claim (verbatim).** "This shift arises from the ponderomotive energy Ep acquired by electrons and holes in a strong electromagnetic field" (p. 4)

**Internal evidence.** The support is: the D-05 agreement; the growth of the total-energy offset with N and field (D-01); S6, which excludes the 2.22 eV peak as the reference energy (D-07); and the S11 Keldysh toy calculation, which shows resonances bending to higher frequency with field (Fig. S18a). The field dependence of the step position at fixed order is not measured. Each order is measured at one field, and field and photon energy change together between datasets. The Hubbard simulation in Fig. 4, the paper's main theory, shows a redshift, not a blueshift (E-06). The paper attributes the experimental blueshift to Ep and dismisses gap renormalization as minor in NiPS3 without showing it (E-07). In the S11 calculation γK is evaluated with the same band parameters as Ep, and in that picture the Fig. 3 data would sit at γK > 1 (C-03). The blueshift interpretation is cleanest in the multiphoton or near-crossover language. That is consistent with Keldysh theory, which says such shifts persist across the crossover [C-003].

**Alternatives.** (i) An effective onset above 1.8 eV: excluded for a constant offset (D-01), but not for an offset that grows with N. (ii) A transient blueshift of the gap from photo-induced magnetic changes, or band-filling: not discussed. (iii) Intermediate-resonance selection, with steps set by d–d levels plus additional photons: not discussed.

**Strongest reading.** The step positions are consistent with a ponderomotive blueshift computed from the paper's parameters. A ponderomotive origin is plausible, and supported by the Keldysh toy model, but not demonstrated by a field-dependent shift.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-01, D-05
- **Basis:** paper: Fig. 3a,d,g; paper: Fig. 4b; paper: S11 Fig. S18a; C-003
- **Would settle it:** The same as D-05: the step position at fixed order measured as a function of field.

### D-07: Step energies scale with the dressed 1.8 eV onset, not the 2.22 eV peak

**Check.** Eq. (21) recomputed: (2.22 + 0.054)/3 = 0.758, (2.22 + 0.21)/5 = 0.486, (2.22 + 0.312)/6 = 0.422 eV. All three lie above the observed steps, as stated. The N = 4 resonance of the 2.22 eV peak at 0.569 eV lies about 50 meV below the 0.62 eV step, as stated. S6's further remark that the N = 6 resonance of the 2.22 eV peak and the N = 5 resonance of the dressed onset nearly coincide (0.4095 against 0.4074 eV, at Ep ≈ 0.237 eV) is also arithmetically correct. The comparison is internally sound. It does not consider the 1.1 and 1.7 eV d–d levels [C-002].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06 (F-01, F-02)
- Registry changes made in this phase: none
