# Phase 3: Group E, Mechanism and confounds

### E-01: Selective suppression of the strongest channels

**Claim (verbatim).** "demonstrating selective suppression of the most strongly dissipative defect channels" (Abstract, p. 1; Secs. IV C, VI)

**Internal evidence.** 'Suppression' means that individual defects, or the population, changed under treatment. The data compare different devices after treatment only; no defect or qubit is followed. The effect rests on the upper tail of a skewed distribution that is not statistically resolved in the per-qubit loss (D-02), and the tail pattern is mixed in matched junction areas (E-07).

**Literature.** [C-002] and [C-003] report coherence or loss improvements after ABAA on other devices; neither measures this selectivity.

**Alternatives.** Sampling of rare strong defects between two device sets (strongly coupled modes are rare, [C-001]); chip or cooldown differences.

**Standard practice.** Paired measurements and controls (P-28).

**Strongest reading.** The trimmed set has somewhat fewer large fitted loss strengths in pooled histograms.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Figs. 5, 11; C-001
- **Would settle it:** Before-and-after spectroscopy of the same junctions with enough qubits to resolve the tail.
- **Summary:** A between-sample difference in a sparse tail does not show suppression.

### E-02: Defects weakened rather than removed

**Claim (verbatim).** "preferentially suppresses the coupling strength (v⊥ ) of the most strongly dissipative defects rather than physically eliminating the microscopic defect states from the dielectric tunnel barrier" (Sec. IV C, p. 7)

**Internal evidence.** No defect is tracked. An unchanged candidate count (C-02) is equally compatible with defects removed and created, shifted in or out of the window, or counts set by the thresholds. v is never extracted; no defect is located in the tunnel barrier (surface and parasitic-junction defects also couple).

**Literature.** [C-004] finds defects at interfaces as well as in junctions; [C-008] simulates ABAA and suggests frequency shifts of soft modes out of the qubit band.

**Alternatives.** Removal plus self-normalised counting; frequency shifts; ordinary sample differences.

**Standard practice.** Field or strain tuning to locate defects; paired data.

**Strongest reading.** Not established beyond the group differences already described.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Figs. 3, 5; C-004; C-008
- **Would settle it:** Extract g for individual defects before and after treatment on the same devices.
- **Summary:** Neither v nor defect identity is measured.

### E-03: Intrinsic attenuation of the coupling matrix element

**Claim (verbatim).** "this suppression represents an intrinsic physical attenuation of the microscopic interaction matrix element v⊥ rather than a superficial artifact of defect linewidth broadening or thermal scrambling" (Sec. V, p. 8)

**Internal evidence.** The argument is that I depends only on v in the weak-coupling Lorentzian. That holds for one isolated weakly coupled TLS (A-08). The tail is described as the most strongly coupled, where the condition is not checked. 'Thermal scrambling' changes which defects are in the window and their v, and the integral formula cannot exclude it; no before-and-after or thermal-cycle control exists. The fitted A and gamma are not reported.

**Literature.** [C-001] shows thermal cycling rearranges defects.

**Alternatives.** Different devices with different defect draws; linewidth effects on the thresholded sum.

**Standard practice.** Thermal-cycle control on untreated devices (P-9).

**Strongest reading.** Within the model, a lower I for one TLS would mean a lower v.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Appendix A; Sec. V; C-001
- **Would settle it:** Report g and linewidth distributions, with a thermal-cycle-only control.
- **Summary:** A model identity cannot exclude sampling or thermal rearrangement.

### E-04: Strong channels have lower activation barriers

**Claim (verbatim).** "strongly dissipative defect channels—which typically reside in regions of high local strain or elevated electric field concentration—exhibit a lower activation barrier for bias-induced structural reconfiguration" (Sec. V, p. 8)

**Internal evidence.** Offered as what the tail depletion 'indicates'. No strain, field or barrier is measured, and no source is cited for where such defects reside.

**Literature.** [C-001] links strong coupling to intense electric fields, which concerns coupling, not activation barriers. [C-008] does not report barriers by coupling strength.

**Alternatives.** Any of the alternatives in E-01.

**Standard practice.** Should be worded as a hypothesis.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Sec. V
- **Would settle it:** Atomistic or field-dependent experiments linking barrier to coupling.
- **Summary:** Speculation stated as indicated by the data.

### E-05: Area offsets come from device allocation

**Claim (verbatim).** "these sub-3% dimensional offsets arise purely from the non-uniform allocation of test devices across design targets rather than from the annealing process itself" (Appendix F, pp. 12-13)

**Internal evidence.** The two sets contain different design areas in different numbers (Fig. 10, balance trace), which gives a mean-area difference of the stated size; the linear offsets are 1.6-1.7% (area about 4%, 0.056 vs 0.058 um^2). ABAA acts on the barrier.

**Literature.** [C-002] describes ABAA as an electrical treatment of the barrier.

**Alternatives.** Fabrication differences between chips would also give offsets; 'purely' is not tested.

**Standard practice.** Comparison within one design would settle it.

**Strongest reading.** The offsets are plausibly from the mix of designs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Appendix F; Fig. 10; C-002
- **Summary:** Consistent with the design mix and with how ABAA acts.

### E-06: Loss strength does not correlate with area

**Claim (verbatim).** "defect loss distributions remain stationary across design categories, exhibiting no systematic correlation with SQUID area (r = −0.01 for 1d-drf, r = −0.06 for 2d-cv)" (Appendix F, p. 13; Fig. 10)

**Internal evidence.** Fig. 10 prints r = -0.01 (p = 0.76, n = 1994) and r = -0.06 (p = 0.091, n = 893), matching the text. The range of areas is narrow (0.052-0.065 um^2), and medians differ between designs by more than an order of magnitude in places (0.0641 um^2), so the statement is limited to a linear trend.

**Literature.** [C-001] reports that the number of strongly coupled modes per GHz scales with junction area over a much wider range; it is not used here as evidence on loss strength.

**Alternatives.** Not applicable.

**Standard practice.** Adequate for a linear-trend statement.

**Strongest reading.** No linear correlation of I with area over this range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 10
- **Summary:** Printed correlations match and are small.

### E-07: Depletion reproduced within matched junction areas

**Claim (verbatim).** "The systematic depletion of high-dissipation defects (ITLS > 1011 Hz2 , negative differential ratio) is consistently reproduced within isolated junction geometries" (Fig. 11 caption, p. 13; also Secs. IV C, V, Appendix F)

**Internal evidence.** Lower panels of Fig. 11, above 10^11 Hz^2: 0.0545 um^2, about +0.1 and +0.6 (1D), 0 and +0.15 (2D); 0.0579 um^2, -0.1 then +0.4 (1D), -0.1 and -0.15 (2D); 0.0588 um^2, -0.55 then +0.2 (1D), -1, -0.5, then +1 (2D). The ratios use raw counts. The top trace of Fig. 10 gives each design's overall balance of fits (about -0.1/-0.2, 0.0/+0.2 and -0.2/-0.4 for 1D/2D). Measured against it, in 10^11-10^12 Hz^2 the 0.0579 and 0.0588 designs show a deficit of trimmed fits in both pipelines (small for 0.0579 in 1D), while 0.0545 shows an excess. The highest, sparse bins often change sign. Fig. 10 also shows a higher trimmed median at 0.0545 um^2. The other six designs contain one treatment only.

**Literature.** None.

**Alternatives.** The pooled difference can partly come from the design mix or from individual devices. Against this, fitted loss strength shows no linear trend with area (E-06).

**Standard practice.** Matched comparisons with per-design device numbers and per-device normalisation (P-7).

**Strongest reading.** A deficit of strong fits appears in two of the three matched designs, mainly in 10^11-10^12 Hz^2; the third shows an excess. It is not consistent across geometries, and no test is given.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 11 lower panels; Fig. 10
- **Would settle it:** Give per-design device numbers and per-qubit tail fractions with intervals.
- **Summary:** Two of three matched designs show a deficit of strong fits; the third shows an excess.

### E-08: Loss reduction proven to be driven by annealing

**Claim (verbatim).** "By ruling out fabricated junction geometry as a confound, we prove that this loss reduction is driven by annealing-induced weakening of the most strongly coupled defect channels" (Sec. I, p. 2)

**Internal evidence.** The argument needs a resolved loss difference (D-02), exclusion of geometry (E-07) and exclusion of other group differences. The first two do not hold. The paper states nothing about chips, wafers, cooldown dates, assignment to treatment or before-treatment data, so even a resolved difference could not be assigned to annealing.

**Literature.** [C-003] compared tuned and untuned qubits from the same wafer; that design is not reported here.

**Alternatives.** Wafer, chip, cooldown, packaging and time-dependent TLS differences.

**Standard practice.** Randomised or paired design (P-28).

**Strongest reading.** ABAA may reduce strong-TLS loss; these data do not decide it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02, E-07
- **Basis:** paper: Secs. II-IV; Appendix F
- **Would settle it:** A randomised split of qubits on the same chips, measured before and after.
- **Summary:** No design feature isolates annealing, and the supporting steps fail.

### E-09: Background coherence not degraded

**Claim (verbatim).** "does not degrade the intrinsic transmon coherence" (Appendix E, p. 11; Fig. 9)

**Internal evidence.** Median off-resonance T1 is 85 us (untrimmed) and 91 us (trimmed), with overlapping per-qubit spreads in Fig. 9. No test is given, but the data show no degradation.

**Literature.** [C-002] and [C-003] find no degradation after ABAA.

**Alternatives.** Selection of channels by the same threshold defines 'off-resonance'.

**Standard practice.** Adequate for a no-degradation statement.

**Strongest reading.** No degradation of median background T1 is seen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; C-002
- **Summary:** Medians are no lower in the trimmed set.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
