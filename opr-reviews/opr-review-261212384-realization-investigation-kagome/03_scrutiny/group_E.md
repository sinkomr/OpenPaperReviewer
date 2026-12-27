# Group E: Time-reversal partners and nonlinear susceptibility (Sec. 2.4)

Passages re-read: Sec. 2.4, pp. 10-12; Fig. 6(c-h) (viewed as an image). Reference [39] read in full (arXiv version).

### E-01: P-6′m2′ allows a zero-field χ(1) despite zero magnetization

**Check.** [C-003] gives the symmetry-allowed components for MSG P-6′m2′ (187.212): χ(1)bbb = −χ(1)aab = −χ(1)aba = −χ(1)baa, all depending on one parameter. A primed MSG of this kind can forbid a net moment while allowing an odd-in-field response of third rank. The claim as written follows.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Only one component, χ(1)bbb; response "exclusively" for H//b

**Claim (verbatim).** "only a single nonvanishing nonlinear susceptibility component, χ(1)bbb, meaning a finite nonlinear response occurs exclusively when the magnetic field is applied along the b-axis." (Sec. 2.4, p. 11)

**Internal evidence.** No derivation is shown.

**Literature.** The cited analysis [C-003] lists four non-zero components, "χbbb = −χaab = −χaba = −χbaa ≡ χb", and gives the in-plane angular dependence χφ = cos φ (cos² φ − 3 sin² φ) χb (φ measured from b). This vanishes for H//a (φ = ±π/2) and at φ = ±30°, ±150°, but is non-zero for other in-plane directions, not only for H//b.

**Alternatives.** "Single independent parameter" would be correct; "single non-vanishing component" and "exclusively along b" are not.

**Standard practice.** Not applicable.

**Strongest reading.** χ(1) has one independent parameter; along the crystal axes it is non-zero for H//b and zero for H//a.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003 (Eq. (2) and angular dependence)
- **Would settle it:** Replace with the full tensor (four related components) and the angular dependence from [39].

### E-03: Ice-rule single-spin flips make the b-axis third-order correlation non-zero

**Check.** [C-003] argues that from the ground state, ice-rule-allowed single flips can raise the net spin along b by +2 but none lowers it by −2, so the two time-reversed ground states respond differently; a rough estimate gives χ(1)b ≈ 0.78 μB/Ho/T² at 4 K, "of the same order of magnitude as the experimental values". The count of "six" flips is in [39]'s table S2, which was not available. The argument matches the source.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Zero-field hysteresis in M and its derivatives below T2

**Check.** Fig. 6(c-e) shows M(H) loops near zero field at 3-8 K with no remanence and opposite-sign d2M/dH2 branches at H = 0; Fig. 6(h) shows the coercive field falling from about 0.8 T at 2.5 K to about 0.12 T at 10 K and reaching zero near 11.5 K. [C-003] gives the same values. Sweep rate and remanent-field correction are not stated (P-53, P-55); with coercive fields of 0.1-0.8 T a remanent field of order mT would not change the observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Magnetostriction shows a "nearly identical hysteretic signature"

**Claim (verbatim).** "the field derivative of the relative length change ΔL/L and its field derivative d(ΔL/L)/dH, i.e., magnetostriction λb, along the b-axis also exhibits nearly identical hysteretic signature, as shown in Fig. 6(f-g)." (Sec. 2.4, p. 11)

**Internal evidence.** The caption of Fig. 6(g) states that the increasing-field data set was "obtained through antisymmetric operation of the H decreasing dataset". Only the decreasing sweep was measured. The displayed loop is therefore constructed by assuming λb(H↑) = −λb(−H↓), not observed as two sweeps. What the measured sweep does show is anomalies asymmetric about zero field at the same fields as the magnetization coercive fields (Fig. 6(h), stars).

**Literature.** [C-003] describes the same construction in its caption and states that the λb curves "give almost the same coercive fields as that from the M(H) and dM/dH curves".

**Alternatives.** If the symmetry assumption failed (for example through a drift or a domain population that is not time-reversal symmetric), the constructed loop would misrepresent the up-sweep.

**Standard practice.** Hysteresis is normally shown with both sweep directions measured (P-10, P-55).

**Strongest reading.** The measured down-sweep λb shows anomalies at the fields where M shows hysteresis; a measured up-sweep loop is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(g) caption; Fig. 6(h)
- **Would settle it:** Show the measured increasing-field λb sweep.

### E-06: χ(1) vanishes for H//a

**Check.** No H//a data are shown in this paper. The cited source [C-003] states that its Fig. S7 shows, for H//a below 10 K, "zero χ(1) with no hysteresis", as required by the mirror plane. The statement is supported by the source's text; the figure itself was not available.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: Time-reversal partners resolved and selected by χ(1) (headline)

**Claim (verbatim).** "Although the time-reversal partners in HoAgGe exhibit zero net magnetization and are indistinguishable via conventional magnetic measurements, they can be resolved and selected by a nonlinear magnetic susceptibility tied to the kagome ice rule." (Abstract)

**Internal evidence.** Fig. 6(c-e): M is zero at zero field on both sweeps while d2M/dH2 at zero field has opposite signs for the two sweep histories; the loop closes at T2 (Fig. 6(h)). The sign of χ(1) thus records which partner the field history left, and a field along b selects it.

**Literature.** [C-003] reports the data and the symmetry and microscopic arguments (E-01, E-03); the H//a null (E-06) acts as a control. Similar field selection of time-reversed antiferromagnetic domains by odd-order responses is established in other systems, which [73]-[84] cite (not opened).

**Alternatives.** (i) Domain-wall pinning or metastability at the first-order metamagnetic transitions: at 2.4 K [C-003] notes the hysteresis merges with the 1/6-plateau boundary near 0.8 T, but at 6-10 K the coercive fields (0.12-0.3 T) are far below the plateau fields, so the low-field hysteresis is not explained by the plateau transition. (ii) Instrumental remanent field: too small relative to the coercive fields (E-04). (iii) "Tied to the kagome ice rule": shown by a model argument (E-03), not by a measurement that isolates the ice rule; this is the expected level of evidence for a mechanism.

**Standard practice.** Field-history protocols and sweep rates are not stated (P-54, P-55); a direct domain probe would strengthen but is not required.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-10), E-07 (H-03)
- Registry changes made in this phase: none
