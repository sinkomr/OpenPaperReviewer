# Phase 3: Group E, Magnetometry

### E-01: E1 and E2 give similar results

**Claim (verbatim).** "Two samples, E1 and E2, were characterized under these conditions, yielding similar results." (Sec. V, p. 5)

**Internal evidence.** Figs. 6 and 7 differ widely in size. At 10 K and 5 T, E2 reads about 3.15 µB/Mn and E1 about 1.65; remanence along [100] about 0.6 and 0.25 µB/Mn; moment at 2000 Oe about 1.5 and 0.7. These are factors of about 2 to 2.4, far above reading errors of 0.1. The loop shapes are alike.

**Literature.** None.

**Alternatives.** Different samples, mounting, normalisation or substrate subtraction; the paper shows no test.

**Standard practice.** State normalisation and compare values (P-3, P-10).

**Reply considered.** The next page says E1 has "a ferromagnetic component smaller than that of E2" (Sec. V, p. 6), so "similar" can only mean the loop behaviour, which does hold. The size of the difference is not stated, and the abstract quotes one value without it.

**Strongest reading.** Both samples show hysteretic loops of similar shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7
- **Would settle it:** Repeat both samples with the same mounting and a stated volume normalisation.
- **Summary:** Loop shapes are alike, but the two samples differ by about a factor of two in moment and remanence per Mn at 10 K.

### E-02: Smaller surface explains E1

**Check.** A moment quoted per Mn atom already divides out sample area, so a smaller area cannot lower it unless the normalisation used a wrong area; both samples are described as 5 × 5 mm². No area or mass is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, Sec. V, Figs. 6, 7
- **Would settle it:** The measured areas and the normalisation used.
- **Summary:** Per-Mn values should not depend on area.

### E-03: Remanence is a lower bound

**Check.** Remanence below the aligned moment is normal for domains or anisotropy, so as a lower bound on the ferromagnetic moment of E2 it is reasonable; the same loops reach about 3.2 µB/Mn at 5 T. It assumes the film alone produces the signal after substrate subtraction (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** A remanence is a lower bound on the aligned moment, given the subtraction.

### E-04: Room-temperature remanence of 0.5 µB/Mn

**Claim (verbatim).** "Magnetic hysteresis loops instead evidence a ferromagnetic order with a remanent moment of ∼ 0.5 µB per Mn atom at room temperature" (Abstract)

**Internal evidence.** Fig. 6 at 300 K (E2) reads about 0.40 ± 0.05 µB/Mn; 0.5 is the 100 K value and 0.65 the 5 K value. No room-temperature loop for E1 is shown, and E1 is about half of E2 at 10 K (E-01). Hysteresis at 300 K in E2 is clearly shown.

**Literature.** Ref. [2] shows a 300 K loop only for its Ca-based superlattice [C-001].

**Alternatives.** The substrate correction itself has a hysteretic term that was fitted and subtracted, of unstated size; handling contamination can give room-temperature hysteresis in oxide-substrate measurements [C-007, C-008]. The large moment (2.2 µB/Mn at 5 T) makes it unlikely that contamination is the whole signal, but no bare-substrate loop is shown (P-4, P-12).

**Standard practice.** Raw data, reference substrate, uncertainty, normalisation.

**Strongest reading.** One sample shows a room-temperature remanence of about 0.4 µB/Mn.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Sec. V; C-007; C-008
- **Would settle it:** 300 K loops for both samples with raw data and the bare-substrate loop.
- **Summary:** Fig. 6 gives about 0.4 at 300 K in one sample; the other sample is weaker.

### E-05: Field-selected in-plane or out-of-plane remanence at room temperature

**Claim (verbatim).** "persisting either in-plane or out-of-plane depending on the applied field." (Abstract)

**Internal evidence.** The only comparison of the two field directions is Fig. 7, on E1, at 10 K, with remanences of about 0.25 and 0.13 µB/Mn. No out-of-plane data at room temperature appear anywhere.

**Literature.** None.

**Alternatives.** See E-06.

**Standard practice.** Loops along both axes at the temperature claimed.

**Strongest reading.** At 10 K, E1 shows remanence after field along a and along c; at 300 K, E2 shows in-plane remanence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7 caption; Sec. V
- **Would settle it:** 300 K loops along [001] and [100] on the same sample.
- **Summary:** Both directions are shown only at 10 K; at room temperature only in-plane data exist.

### E-06: Remanence lies along the applied direction

**Claim (verbatim).** "When the field was applied along [100], the remanent magnetization is along [100], and when the field was applied along [001], the remanent magnetization is along [001]." (Sec. V, p. 6)

**Internal evidence.** Fig. 7 shows a non-zero longitudinal remanence for each field direction. A standard longitudinal SQUID loop gives only the projection on the field axis; a moment tilted from a and c would give the same two numbers, so the direction of the remanence is not measured (the paper reports no transverse coil). Also, the a and c loops coincide at high field. For continuous magnetic layers of a film, the demagnetising field opposes out-of-plane magnetisation by up to M: with M ≈ 1 µB/Mn and about 5.7×10⁻²⁹ m³ per Mn, μ0M ≈ 0.2 T = 2000 Oe. The two loops differ much less than that shift would suggest (P-13), which the paper does not discuss beyond saying demagnetisation should matter.

**Literature.** Ref. [6]'s single LSMO film shows distinct [100] and [001] loops, saturating near 0.1 T and 2 T [C-002].

**Alternatives.** Randomly oriented or island-like moments, mounting tilt, or an isotropic extraneous signal.

**Standard practice.** Angle-dependent or vector magnetometry.

**Strongest reading.** A longitudinal remanence exists after magnetising along either axis at 10 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7; C-002
- **Would settle it:** Vector or rotating-sample magnetometry; demagnetisation analysis.
- **Summary:** Only the projection on the field axis is measured.

### E-07: Loop shape does not suggest domains

**Claim (verbatim).** "The shape of the hysteresis loops does not suggest the existence of magnetic domains." (Sec. VI, p. 7)

**Internal evidence.** The loops have remanence/(moment at 5 T) of about 0.2 (E2: 0.4/2.2 at 300 K, 0.65/3.25 at 5 K), coercive fields of a few hundred Oe and a gradual approach to saturation. This is the usual appearance of domain reversal and rotation, or of weakly coupled or superparamagnetic regions, and E-03 in Sec. V itself invokes domains.

**Literature.** None opened.

**Alternatives.** As above.

**Standard practice.** Domain imaging or minor-loop and time-dependence tests.

**Strongest reading.** The loops do not decide whether domains exist.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7; Sec. V
- **Would settle it:** Magnetic domain imaging.
- **Summary:** Low remanence with gradual saturation does not argue against domains.

### E-08: Field prepares a specific ground state

**Claim (verbatim).** "As a result, the system can be prepared in a specific ground state by an applied field, according to the orientation of the latter." (Sec. VI, p. 7)

**Internal evidence.** What is shown is history-dependent remanence, the definition of hysteresis. A ground state is the lowest-energy state; remanent states of 0.13-0.25 µB/Mn (about 4-7 % of 3.7 µB) with unmeasured direction (E-06) are metastable states, not a demonstrated ground state.

**Literature.** None.

**Alternatives.** Ordinary ferromagnetic hysteresis.

**Standard practice.** Energetics or relaxation data.

**Strongest reading.** The remanent state depends on magnetic history.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Time and temperature stability of the remanent states, with vector measurement.
- **Summary:** Shows hysteresis, not selection of a ground state.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-06
- Registry changes made in this phase: none
