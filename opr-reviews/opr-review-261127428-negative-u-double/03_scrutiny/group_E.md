# Group E: Modelling and ground-state character

### E-01: Spectra reproduced by an attractive two-site Hubbard model

**Claim (verbatim).** "The observed transport spectra are reproduced by simulations within an attractive two-site Hubbard model" (Abstract; p. 6: "In all cases the calculations are in excellent agreement with the experimental observations.")

**Internal evidence.** Fig. 3b,e,h show QmeQ Pauli-master-equation results with the Table III parameters next to Fig. 3a,d,g. The topology matches: one anticrossing at B = 0, the (1,1)-containing honeycomb at 3 T, and the doubling with field from ~1 T. What is not reproduced or not tested: (i) linewidths and amplitudes (theory peaks are much narrower, Fig. 3f; conductance in arbitrary units, Fig. 3b on a log scale; Γ "not quantitatively fitted"); (ii) the zero-field gap: with t = 80 µeV, |U| = 35 µeV, W = 0 the model's own formula gives Δ02−20 ≈ 144 µeV, while the data give 109 µeV (D-02); (iii) the parameters (α, t, U, offsets dE) were extracted from the same diagrams, and W = tSO = 0 were fixed, so agreement is in part built in; (iv) the lead-dot coupling configuration is not stated (B-05). No residuals or quantitative comparison of line positions are given. S10 shows a U > 0 simulation for B = 0 only; the discriminating comparison is the field evolution (Fig. 3g,h), which agrees qualitatively.

**Literature.** QmeQ's Pauli approach is lowest order in lead tunnelling [C-006]; the simulation uses ΓL,R = 1.5 × 10⁻³ t and T = 40 mK, within that regime. Experimental lines (γ ~ 100 µeV) are far broader than Γ and kBT in the model, so the model does not capture the broadening mechanism.

**Alternatives.** A model with nonzero W, or different |U| per dot (C-04), was not compared; it might fit equally well or better.

**Standard practice.** Quantitative overlays of line positions, a goodness-of-fit measure, and a comparison with competing parameter sets (P-7, P-25, P-29).

**Strongest reading.** The attractive two-site model with the extracted parameters reproduces the qualitative structure of the stability diagrams and their field evolution; quantitative agreement, and a test independent of the fitted parameters, are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-h; S5 (Δ02−20 = 109 µeV); S6 formula; S9 Table III; C-006
- **Would settle it:** Overlay of measured and simulated transition lines with residuals, and a fit with W and per-dot U free, including the zero-field gap.

### E-02: Paired weight exceeds (1,1) weight in the model ground state

**Check.** Recomputed for the half-filled two-site Hubbard model, D = 1/2 − U/(2·sqrt(U² + 16t²)); at U/t = −0.44, D ≈ 0.555 and P11 ≈ 0.445, matching Fig. 4b (P11 ≈ 0.45 at δ = 0; P02 ≈ P20 ≈ 0.28). For any U < 0 with W = 0, D > 1/2, so the inequality holds by construction within the model with the stated parameters. As a model statement it is correct.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: Ground state dominated by localized pairs

**Claim (verbatim).** "the device realizes an attractive regime in which the ground state at zero detuning is dominated by a hybridized configuration of localized electron pairs." (Introduction, p. 2; also Fig. 4c caption)

**Internal evidence.** The model gives D ≈ 0.55 vs 0.50 for U = 0 (E-02): the paired weight exceeds the non-interacting value by about 5 percentage points. The Discussion itself says the state "is neither a localized electron pair nor a conventional singly occupied DQD state" (p. 7). The result also assumes W = 0; W is unconstrained at the scale of |U| (D-04), and W < 0 of order |U| would remove the pair preference.

**Literature.** Not applicable.

**Alternatives.** As D-04.

**Strongest reading.** In the model with W = 0, the pair weight slightly exceeds the (1,1) weight (≈ 55:45); "dominated" overstates this, and the device's ground-state composition is not measured.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 4b,c; p. 7
- **Would settle it:** A bound on W and a measurement sensitive to charge distribution at δ = 0 (e.g. charge sensing).

### E-04: |U|/t ≈ 0.4 ± 0.1; substantial hybridization

**Claim (verbatim).** "the comparatively small value |U|/t ≈ 0.4 ± 0.1 realized here places the device in a regime of substantial hybridization, and the resulting ground state is neither a localized electron pair nor a conventional singly occupied DQD state." (p. 7)

**Internal evidence.** Recomputed: 35/80 = 0.44, relative error sqrt((8/35)² + (10/80)²) = 0.26, so 0.44 ± 0.11; agrees. The inputs carry the problems of C-05 and D-02: using the QD2 BP values (1.1-2 T) gives |U| ≈ 95-178 µeV and |U|/t ≈ 1.2-2.2. The qualitative conclusion survives that range: at |U|/t = 2 the model gives D ≈ 0.72, still strongly hybridized and far from the U/t ≫ 1 regime of Table II.

**Literature.** Not applicable.

**Alternatives.** As C-05.

**Strongest reading.** |U|/t is of order one or below, placing the device in a strongly hybridized regime; the value 0.4 ± 0.1 is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: p. 5; S5; Fig. S5b
- **Would settle it:** Per-dot |U| with realistic uncertainty (see C-05).

### E-05: Conventional DQDs have U/t ~5-10 or larger

**Check.** Table II lists U/t from 8 upward for the cited devices (CNT ≈ 10, InAs ≈ 20, Si/SiGe from 8), and diverging values where t → 0; the statement is a fair summary, "∼5" being a little below the smallest tabulated value. The underlying records (Refs. 38-46) were not opened beyond Ref. 38's metadata and Ref. 40's abstract [C-007].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: GaAs row of Table II

**Claim (verbatim).** "[38] GaAs 0.5 — 10–22 10–20 —" (Table II, S8)

**Internal evidence.** From the row's own entries, U/t = 0.5 meV / (10-22 µeV) = 23-50, not 10-20. A factor-of-two convention (using 2t) would give 11-25, closer but still not the tabulated range. The row disagrees with itself.

**Literature.** Ref. 38's record matches; its content was not opened, so which entry is wrong is not determined.

**Alternatives.** A different t convention for this row, not stated.

**Strongest reading.** U/t for the GaAs device is ≫ 1, which is what the comparison needs.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Would settle it:** Recheck U, t and U/t for Ref. 38 and state the t convention.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: E-03 marked headline: no (it appears in the Introduction and a caption, not in the abstract or conclusion; the abstract's paired-ground-state statement is C-09).
