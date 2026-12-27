# Group C: Tip-height-dependent decay rate

Re-read for this group: pp. 5–7, Fig. 2(a) and 2(b) rendered at 250 dpi, Fig. 1(b).

Values read from Fig. 2(b), used throughout: κ/κN ≈ 0.95–1.0 from −25 to −14 mV; ≈1.05–1.15 from −14 to −6 mV; minima ≈1.05–1.1 near ±4.5 mV; peaks ≈1.7 near ±3.5 mV; ≈2.1–2.25 for |Vb| ≲ 2.5 mV with a spike to ≈2.45 at 0 mV; on the positive side ≈1.15 at +6 mV, ≈1.0 near +10 mV, ≈0.88–0.9 at +14 mV, ≈0.85 at +25 mV. The outer dashed lines are at about ±14 mV.

Values read from Fig. 2(a) at the closest approach (−140 pm): ≈19 µS at −25 mV, ≈22 µS at −13 mV, ≈27 µS at +17 mV. With G0 = 2e²/h = 77.48 µS, these are 0.25 G0, 0.28 G0 and 0.35 G0.

### C-01: Exponential z-dependence

**Check.** Exponential decay of tunnelling conductance with gap width is textbook (Tersoff–Hamann [34], [35], record only [C-012]). Fig. 2(a) shows conductance rising monotonically on approach at all biases. The fits themselves (Fig. S6) are not supplied, so the quality of the exponential over the full 140 pm, which reaches 0.25–0.35 G0, is not visible; that question is taken up in C-06.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: κ/κN near 1 above ~13 meV, near 2 below ~6 meV

**Claim (verbatim).** "As shown in Figure 2(b), the normalized decay rate κ/κN remains close to unity above approximately 13 meV but increases at lower energies, reaching nearly twice its normal-state value below approximately 6 meV." (p. 6)

**Internal evidence.** Fig. 2(b) shows this: κ/κN is 0.85–1.0 above 14 mV and reaches 2.1–2.25 inside ±2.5 mV. The rise is not monotonic (minima near ±4.5 mV), but the sentence only says it reaches about 2 somewhere below 6 meV. The caption puts the boundary at ±13 mV while the dashed lines sit at about ±14 mV (P-16). The gray band is not defined (P-38).

**Literature.** Same qualitative shape as Pb in refs. [29], [30] [C-001, C-002].

**Alternatives.** The observation itself is a plotted result; its meaning is judged in C-04 to C-08.

**Standard practice.** Uncertainty and fitting interval should be stated (P-3, P-37); missing, but the qualitative observation is plain.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: κA/κN ≈ 2 in the weak-transmission limit

**Check.** Ref. [30] states that in the tunnelling limit Andreev conductance is fourth order in the coupling and normal conductance second order, "leading to a normalized ratio κ/κ0 = 2" [C-002]; ref. [29] gives the same via (TN)^(m+1) for m reflections [C-001]; ref. [37] treats the full weak-to-strong crossover [C-004]. The statement is correct as a statement about the weak-transmission limit. Whether the present data are in that limit is C-06.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Crossover from quasiparticle tunnelling to Andreev reflection

**Claim (verbatim).** "This behavior is consistent with a crossover from conventional single-quasiparticle tunneling to Andreev reflection." (p. 6)

**Internal evidence.** κ/κN ≈ 1 at high bias and ≈2 deep inside the zero-conductance region (Fig. 2b), where Fig. 1(b) shows no quasiparticle conductance.

**Literature.** This is the pattern refs. [29], [30] report for Pb, with κ/κ0 "approximately 2 inside the gap" [C-002]. Ref. [30] also notes that "observation of κ/κ0 increasing to a maximum of 2 inside the gap identifies the origin of the gap as being most likely due to superconductivity" [C-002].

**Alternatives.** A non-superconducting gap (charge order) would not raise κ above κN in the tunnelling limit; this is the argument of [30]. Nothing in the paper suggests such a gap here.

**Standard practice.** A control in the normal state (T > Tc) or on a normal metal with the same tip would show κ/κN = 1 at all biases (P-6). Not shown; optional for a "consistent with" statement.

**Strongest reading.** As written, for the deep-gap region.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Negligible quasiparticle DOS below ~6 meV

**Claim (verbatim).** "The strongly suppressed differential conductance below approximately 6 meV indicates a negligible density of available quasiparticle states." (p. 6)

**Internal evidence.** In Fig. 1(b) at 0.3 K the conductance is zero within the line width only for |Vb| ≲ 4 mV. At ±4.5–5 mV there is a peak of ≈0.1–0.15 µS against a normal level of ≈0.55–0.85 µS (roughly 15–25%), and at +6 mV the conductance is ≈0.35 µS (≈45% of the +20 mV level). In Fig. 2(a) the ±5 mV peaks reach ≈4 µS at closest approach, again a sizeable fraction of the ≈20 µS normal level. So between about 4.5 and 6 meV the quasiparticle-like conductance is not negligible.

**Literature.** Ref. [37]: in the weak-tunnelling limit, a fully gapped superconductor "is signaled by zero conductance in the interval |eV| < Δmin" [C-004]. Here that interval ends near 4–4.5 meV.

**Alternatives.** The 4.5–6 meV conductance could itself be Andreev-enhanced; but the spectra of Fig. 1(b) at low conductance are close to the weak-tunnelling limit, where they measure the DOS.

**Standard practice.** Define the onset criterion (P-33).

**Strongest reading.** Quasiparticle DOS is negligible below about 4–4.5 meV at this location.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Fig. 2(a); C-004
- **Would settle it:** a stated onset criterion applied to the 0.3 K spectra, with the conductance at ±5 and ±6 mV as a fraction of the normal state.

### C-06: Nearly constant κ/κN ≈ 2 at small separations, Andreev-dominated

**Claim (verbatim).** "Therefore, at small tip–sample separations, the conductance exhibits a nearly constant normalized decay rate κ/κN ≈ 2, consistent with Andreev reflection dominating the tunneling response." (p. 6)

**Internal evidence.** The sentence follows the statement about "below approximately 6 meV" and refers to Region I. In Fig. 2(b) κ/κN is not constant across Region I: ≈2.1–2.25 (spike 2.45) for |Vb| ≲ 2.5 mV, ≈1.7 near ±3.5 mV and ≈1.05–1.1 near ±4.5 mV. Fig. 2(b) is the only κ curve shown; whether a different fitting interval at "small separations" (Fig. S7) gives a constant value cannot be checked. The junction reaches 0.25–0.35 G0 (computed above), and the conductance at which "small separations" begins is not given (Q-1).

**Literature.** Ref. [30] finds that the tunnelling-limit maximum is κ/κ0 = 2 and that near contact "the center of plateau far exceeds the maximum value of κ/κ0 = 2 ... reaching up to κ/κ0 = 2.7", while "at the edges of the superconducting gap, the κ/κ0 reduces below 1" [C-002]. Ref. [31], by the same group, states that "higher-order processes generally enhance the TAR signal when GN exceeds approximately 0.1G0" [C-003]. Ref. [29]'s calculation gives κ/κN "from near 0 to about 3, across the superconducting gap" [C-001]. Values above 2 at zero bias and a dip toward 1 just inside the gap edge, as in Fig. 2(b), are therefore what these sources associate with near-contact, higher-order Andreev processes rather than with the weak-transmission picture of C-03.

**Alternatives.** (i) Near-contact higher-order processes (above). (ii) Resonant enhancement at a gap edge near 4.5 meV, which lowers κ/κN without quasiparticle tunnelling dominating [C-001]. Nothing in the paper separates them.

**Standard practice.** Report G/G0 over the fitting range and κ/κN for intervals restricted to G ≲ 0.1 G0 (P-15, P-37).

**Strongest reading.** Deep inside the gap (|Vb| ≲ 2.5 mV) κ/κN ≈ 2.1–2.25 in the plotted fit, consistent with Andreev-dominated transport with some higher-order contribution; it is not constant across 0–6 meV.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 2(b); C-002; C-003
- **Would settle it:** κ/κN versus bias for fitting windows binned by junction conductance in units of G0 (Fig. S7 with G/G0 axes).

### C-07: Fully open gap with minimum of order 6 meV

**Claim (verbatim).** "Together, these observations are consistent with a fully open SC gap whose minimum magnitude is of order 6 meV, although the measurement is weighted by the tunneling matrix elements." (p. 6)

**Internal evidence.** "Fully open" is well supported at this location: conductance is zero within the line width for |Vb| ≲ 4 mV at 0.3 K (Fig. 1b), with no V-shaped residual. The minimum magnitude is less clear. The first quasiparticle-like feature, a peak at ±4.5–5 mV, appears in both the spectra (Figs. 1b, 2a) and the κ/κN curve (dip near ±4.5 mV, Fig. 2b). In a fully gapped superconductor the smallest gap sets the conductance onset (C-05), which here is about 4–4.5 meV, and a peak at ±5 mV is the kind of feature the paper elsewhere declines to assign. "Of order 6 meV" encloses this only loosely; no uncertainty is given (P-3).

**Literature.** ARPES minimum on the electron pockets ≈8 meV [C-005], measured at 5 meV resolution; ref. [20] reports a "gap bottom with nearly zero tunneling conduction ... of 5 meV wide" [C-006]. The paper does not discuss why its 6 meV minimum is below the ARPES minimum.

**Alternatives.** The ±5 mV peaks could be in-gap states from distant defects rather than a gap edge; the paper does not argue this and Fig. 1(b) is said to be defect-free.

**Standard practice.** A defined criterion and an uncertainty on the bound (P-33, P-4).

**Strongest reading.** A fully open gap at this location, with quasiparticle states setting in at about 4–5 meV.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Fig. 2(a), Fig. 2(b)
- **Would settle it:** an explicit onset criterion with uncertainty applied to spectra at several defect-free locations.

### C-08: Region II carries both Andreev and quasiparticle contributions

**Claim (verbatim).** "Between 6 and 13 meV (Region II), the normalized decay rate evolves toward the conventional quasiparticle tunneling limit, suggesting contributions from both tunneling processes." (p. 6)

**Internal evidence.** In Region II κ/κN is ≈1.05–1.15 on the negative side. On the positive side it falls from ≈1.15 at +6 mV to ≈1.0 near +10 mV and ≈0.9 by +14 mV, so from about +10 to +13 mV it is at or below 1. The excess over 1 is therefore at most ≈15% and confined to about 6–10 meV on the positive side. In Region III, which the paper takes as pure quasiparticle tunnelling, κ/κN varies between ≈1.0 at −25 mV and ≈0.85 at +25 mV, a spread of the same size. No uncertainty is given for κ/κN, and no criterion is given for placing the boundary at 13 meV (drawn at ≈14 mV).

**Literature.** Ref. [29]'s model shows κ/κN between about 0 and 3 within a gap, with resonant Andreev tunnelling near the gap edge giving values near or below 1 [C-001]. Ref. [31] states that the κ/κN spectrum is "a weighted average" whose weights "depend on both the superconducting order parameter and the coupling strength" [C-003]. A value slightly above 1 is thus not specific to a mixture of Andreev and quasiparticle currents.

**Alternatives.** (i) The bias asymmetry that gives 0.85–1.0 in Region III, of unknown origin, could equally give 1.05–1.15 in Region II. (ii) Near-contact gap-edge effects [C-002]. (iii) Bias-dependent tip states.

**Standard practice.** Uncertainty on κ/κN and a stated criterion for the boundaries (P-3, P-21, P-33).

**Strongest reading.** κ/κN exceeds 1 by up to ≈15% between about 6 and 10–14 meV, a difference comparable to the unexplained variation above 14 meV.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); C-001; C-003
- **Would settle it:** κ/κN with uncertainties at several locations and fit windows, and the same analysis at T > Tc, showing that the 6–13 meV excess exceeds the normal-state spread.

### C-09: 6–13 meV as a gap-edge crossover region

**Claim (verbatim).** "We therefore interpret the 6–13 meV interval as a SC gap-edge crossover region rather than assigning individual spectral peaks to distinct gap magnitudes." (p. 7)

**Internal evidence.** The lower end of the gap-edge region is visible in the spectra (C-05, C-07) but starts near 4.5 meV rather than 6 meV. The upper end at 13 meV rests on κ/κN (C-08). κ/κN ≈ 1 above 13 meV only shows that quasiparticle current dominates there; in a multiband superconductor, quasiparticle current from sheets with smaller gaps would dominate even if another sheet had a larger gap, so κ alone does not exclude gap edges above 13 meV, such as the 15–17.5 meV peaks of refs. [20], [22] [C-006, C-007].

**Literature.** The ARPES maximum of ≈13 meV [C-005] agrees with the upper end; this is outside support, not support from the present method.

**Alternatives.** As in C-08.

**Standard practice.** As C-08.

**Strongest reading.** The gap-edge region begins around 4.5–6 meV; an upper end at 13 meV is consistent with ARPES but not established by the decay-rate data.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: Fig. 2(b), Fig. 1(b); C-005
- **Would settle it:** as for C-08, plus a model calculation of κ/κN for a multiband gap with a 15–17 meV component.

### C-10: Robustness across locations and fitting intervals

**Claim (verbatim).** "The characteristic energy scales and overall bias dependence of the normalized decay rate are reproduced at different surface locations and over different fitting intervals (Figures S7, S8), supporting the robustness of this interpretation." (p. 7)

**Internal evidence.** All in Figs. S7 and S8, not supplied. The number of locations is not stated (P-20, P-41).

**Literature.** Not needed.

**Alternatives.** Not checkable.

**Standard practice.** Several locations, tips and preferably films.

**Strongest reading.** Cannot be stated.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, Figs. S7, S8 (not supplied)
- **Would settle it:** Figs. S7 and S8 with the number of locations and the G/G0 range of each fitting interval.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-06, C-07, C-08, C-09, C-10 (E-01, E-03)
- Registry changes made in this phase: none
