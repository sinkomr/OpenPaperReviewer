# Phase 3: Group C, Hall effect and its analysis

### C-01: Hall hump below TN

**Claim (verbatim).** "Remarkably, ρxz exhibits a clear hump-like anomaly below ∼3 T during the magnetization process for T < TN." (Sec. V, Fig. 3a)

**Internal evidence.** Fig. 3a,b show the bump directly in ρxz, about 0.3 µΩ cm on a total near 1.25 µΩ cm at 1.1 T; it also appears in a second crystal (Fig. 3d inset).

**Literature.** Saraswati et al. report a low-field Hall hump in the same geometry, much larger in size [C-006].

**Alternatives.** Admixture of ρzz through contact misalignment would follow the field dependence of the magnetoresistance; antisymmetrization is not stated (P-18). The bump's sign change near 1.9 T, unlike ρzz(H), argues it is not purely admixture.

**Standard practice.** State antisymmetrization; show raw ±H data.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** The 2 K Hall curve departs visibly from a straight line below 3 T.

### C-02: Normal Hall coefficient and carrier sign

**Check.** Refitting the extracted 2 K points over 4-7 T gives 0.735 µΩ cm/T. This corresponds to n = 1/(R0 e) = 8.5e20 cm^-3 in a single-band reading. The wiring polarity and antisymmetrization are not stated, and a two-band contribution is not tested (P-20).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The positive high-field slope of about 0.73 µΩ cm/T indicates net hole conduction, given the stated sign convention of the setup.

### C-03: Constant-RS model cannot fit the hump

**Check.** Refit of the extracted points: R0H + S M leaves a remainder of +0.32 and −0.15 µΩ cm for any S and R0 chosen from 4-7 T. The statement holds for a constant S only; see C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** R0H plus a constant times M does not reproduce the measured curve.

### C-04: Three-term decomposition with constant RS

**Claim (verbatim).** "The topological Hall resistivity is extracted as ρT xz = ρxz − ρN xz − ρA xz." (Sec. V, Eq. (1), Fig. 3b)

**Internal evidence.** Fig. 4a (same field and current directions) shows ρ(H)/ρ(0) rising to 1.55 at 0.6 T and falling to 0.19 at 7 T. The decomposition fixes RS from 4-7 T, where ρ is smallest, and applies it at 1 T, where ρ is about 7 times larger.

**Literature.** The anomalous Hall resistivity is written ρAH = a(M)ρxx + b(M)ρxx² [C-001, Eq. 2.14]; Kimbell et al. list the assumptions under which Hall contributions add simply, including negligible magnetoresistance for multiple channels [C-002].

**Alternatives (calculation).** Data points extracted from Figs. 3b, 3c and 4c (2 K), figure figures/hall_ahe_models.png. Largest |remainder|: constant RS (paper, 4-7 T) 0.32, or 0.28 fitted over 0-7 T; R0H + a r M, r = ρ(H)/ρ(0), fitted over 0-7 T, 0.16; R0H + b r² M, 0-7 T, 0.09; all two-coefficient. RMS 0.108 (paper), 0.104, 0.053, 0.043. With the skew-type form calibrated on 4-7 T, as the paper calibrates its own, the 1.1 T remainder is about −0.34 instead of +0.32. All three fit 4-7 T to 0.005 µΩ cm or better, because r stays at 0.19-0.20 there. The same extrapolation of the r² form gives about −4.4, larger than ρxz itself, so ρzz² is a poor stand-in or the window cannot fix the coefficient. Assumptions: the MR of Fig. 4 applies to the Hall crystal; ρzz stands for the resistivity that enters (ρxx for H∥ab was not measured); the full-range fits assume no topological term. None of these forms is claimed to be the right one.

**Standard practice.** Test RS ∝ ρ and ∝ ρ² (P-19).

**Strongest reading.** The remainder after a constant-RS subtraction, which is not identified as a topological term.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 4a; C-001
- **Would settle it:** Measure ρxx, ρzz and ρxz on one crystal and redo the subtraction with the conductivity tensor and ρ-dependent AHE terms.
- **Summary:** RS is held constant although ρzz changes by a factor of about 8 over the sweep, and the anomalous Hall resistivity depends on the longitudinal resistivity.

### C-05: Pronounced topological Hall effect

**Claim (verbatim).** "Electrical transport measurements reveal a pronounced topological Hall effct in the antiferromagnetic state with H ∥ ab and I ∥ c" (Abstract; title; Sec. V)

**Internal evidence.** The only evidence is the remainder of Eq. (1) (Fig. 3b-e) and its presence in a second crystal, analysed the same way.

**Literature.** Kimbell et al. [C-002] state that Hall anomalies of this shape are ambiguous and can arise without a topological term. Saraswati et al. also report a THE in EuAuAs, about ten times larger, also from a high-field-scaled subtraction [C-006]; agreement on the existence of a hump is not agreement on its origin.

**Alternatives.** (1) ρ-dependent anomalous Hall effect: not excluded, see C-04. (2) Field-dependent intrinsic AHE from band reconstruction as the moments cant: not excluded. (3) Multi-band ordinary Hall effect with field-dependent mobility: not excluded. (4) Longitudinal admixture: antisymmetrization not stated.

**Standard practice.** P-19, P-21: a ρ-aware subtraction and independent evidence of noncoplanar order.

**Reply from the paper.** The remainder vanishes above Hs, appears in S2 and follows M(H). The first is built into any fit calibrated above Hs; S2 is analysed the same way; ρ-scaled terms also follow M. The full-range ρ-scaled fits still leave 0.09-0.16 µΩ cm, so a topological part is not ruled out; it is not shown.

**Strongest reading.** ρxz is not proportional to R0H + const·M below about 3 T for H∥ab (C-01, C-03).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 3b, Fig. 4a; C-001; C-002
- **Would settle it:** A ρ-dependent AHE analysis on one crystal, plus neutron or resonant x-ray evidence for a noncoplanar state in the 0.5-3 T window.
- **Summary:** The signal is a subtraction remainder from a model that ignores the large magnetoresistance; other ordinary forms shrink or reverse it.

### C-06: Size and sign change of the extracted signal

**Claim (verbatim).** "ρT xz changes sign from 0.32 µΩ cm at 1.1 T to -0.15 µΩ cm at 2.2 T, and vanishes at the saturation field" (Sec. V, Fig. 3c)

**Internal evidence.** Extracted points give +0.319 µΩ cm at 1.1 T and −0.146 near 2.3 T. The remainder is near zero above about 3.3 T. No uncertainty is given; the second crystal gives +0.21 and −0.11.

**Literature.** Not needed.

**Alternatives.** Size and sign depend on the AHE model (C-04).

**Standard practice.** Uncertainty from R0, RS and geometry.

**Strongest reading.** These are the remainder of Eq. (1) for crystal S1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** As C-04.
- **Summary:** The numbers reproduce as a constant-RS remainder but are not established values of a topological Hall resistivity.

### C-07: Maximum quoted in the introduction

**Check.** Fig. 3c,d peak at 0.319 µΩ cm (vector points).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; Sec. V
- **Summary:** The plotted maximum and Sec. V give 0.32, not 0.35.

### C-08: Comparable to MnSi

**Claim (verbatim).** "the magnitude of ρT xz reaches to 0.32 µΩ cm at 1.1 T, which is comparable to that of MnSi [21]" (Sec. V)

**Internal evidence.** 0.32 µΩ cm = 320 nΩ cm.

**Literature.** Neubauer et al.: 'we find Δρxy ≈ 4.5 ± 1 nΩcm' [C-004]. 320/4.5 = 71.

**Alternatives.** MnSi under pressure shows larger values, but [21] is the ambient-pressure A phase.

**Standard practice.** Compare with the value in the cited work.

**Strongest reading.** 0.32 µΩ cm is much larger than the MnSi A-phase value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Correct the sentence.
- **Summary:** The cited MnSi value is about 4.5 nΩ cm, some 70 times smaller.

### C-09: Comparable to FeGe films

**Check.** Gallagher et al. report 94.8 nΩ cm at 5 K for a 36 nm film and up to about 1 µΩ cm at higher temperature [C-005]; order-of-magnitude agreement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited FeGe films span about 0.1 to 1 µΩ cm, which includes 0.32.

### C-10: Agreement of Hall signal with magnetization derivatives

**Claim (verbatim).** "reveal that the field-dependent evolution of ρT xz, M(H), and its second derivative are all consistent" (Sec. V, Fig. 3c)

**Internal evidence.** Fig. 3c(iii) has one minimum near 1.05 T, at the positive peak; at 1.9 T (sign change) and 2.3 T (dip) the curve is smooth apart from a weak shoulder.

**Literature.** None needed.

**Alternatives.** Any term built from M and a smooth ρ(H) would also correlate with M.

**Standard practice.** A quantitative relation, not visual alignment.

**Strongest reading.** The positive peak coincides with the strongest curvature of M(H).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** State the expected relation and test it.
- **Summary:** The d²M/dH² minimum lines up with the positive peak, but nothing in M or its derivative marks the negative dip or sign change.

### C-11: Signal confined to the ordered state

**Claim (verbatim).** "whereas the THE signal disappears above AFM transition temperature in EuAuAs" (Sec. V)

**Internal evidence.** Vector points of Fig. 3d: maximum 0.319 (2 K), 0.282 (4 K), 0.225 (5 K), 0.203 (6 K), 0.025 (8 K) µΩ cm. The second crystal also shows a 6 K hump. Fig. 3e colours extend to about 7 K. The paper's own TN from susceptibility is 5.7 K (B-01).

**Literature.** TN = 6 K in independent studies [C-003].

**Alternatives.** The 6.8 K of the Fig. 1e caption for I∥c would put 6 K below TN, but the same figure labels that curve 5.5 K (A-06), and 6.8 K is not a susceptibility or heat-capacity value.

**Standard practice.** Data at several temperatures just above TN.

**Reply from the paper.** Fig. 1e labels 6.8 K for I∥c and Sec. V calls 8 K close to TN. Neither is a susceptibility value for this crystal, and an in-plane field would not be expected to raise TN; the 0.3 K margin still leaves Medium confidence.

**Strongest reading.** The remainder is largest well below TN, survives to at least 6 K, and is nearly gone at 8 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. 2a; C-003
- **Would settle it:** Measurements at 6, 6.5, 7 and 7.5 K on the crystal whose TN is measured.
- **Summary:** At 6 K, above the quoted TN of 5.7 K, the extracted signal is still 0.20 µΩ cm, 64 % of its 2 K value.

### C-12: Reproduced in a second crystal

**Claim (verbatim).** "sample S2 exhibits a similar hump-like anomaly and temperature dependence, which further support our experimental results" (Sec. V, Fig. 3d inset)

**Internal evidence.** S2 peaks at 0.21 against 0.32 µΩ cm in S1 at 2 K. At H = 0 the S2 curves read −0.063 (4 K), −0.046 (5 K) and +0.029 (6 K) µΩ cm.

**Literature.** Saraswati et al. describe antisymmetrizing ρyx [C-006]; Neubauer et al. likewise [C-004].

**Alternatives.** An offset of this kind can come from longitudinal admixture or from processing; ferromagnetic remanence is not expected in this antiferromagnet above the 0.6 T hysteresis range at zero field.

**Standard practice.** P-18.

**Strongest reading.** A similar low-field anomaly is present in two crystals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d inset; C-004
- **Would settle it:** Antisymmetrized data for both crystals, with the raw ±H curves.
- **Summary:** The shape repeats, but the size is a third smaller and S2 is nonzero at zero field, where an antisymmetrized Hall signal vanishes.

### C-13: Precedents attributed to spin textures

**Claim (verbatim).** "Similar anomalies in ρxy(H) have been observed in other magnetic topological materials, such as GdPtBi [48], Gd2PdSi3 [23], and EuCd2As2 [49, 50], where they were attributed to the THE arising from noncoplanar spin textures." (Sec. V)

**Internal evidence.** None; this is a statement about the literature.

**Literature.** Gd2PdSi3: skyrmion THE [C-011]. GdPtBi: anomalous Hall effect from avoided crossings or Weyl points [C-007]. EuCd2As2: Xu et al. attribute the unconventional term to Berry curvature and say a real-space contribution can neither be pinned down nor excluded [C-009]; Roychowdhury et al. ascribe their THE to band-structure changes from spin canting [C-008]. See 04_references/.

**Alternatives.** These momentum-space explanations are themselves alternatives for the present data.

**Standard practice.** Cite for what the source concludes.

**Strongest reading.** Non-monotonic Hall responses occur in these materials; one is attributed to a skyrmion lattice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007; C-008; C-009
- **Would settle it:** Reword the sentence.
- **Summary:** Only Gd2PdSi3 fits; the GdPtBi and EuCd2As2 works attribute their signals mainly to Berry curvature of the band structure.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04, C-05, C-06, C-11
- Registry changes made in this phase: none
