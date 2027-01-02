# Group C: Tensile behaviour

### C-01: Yield and tensile strength after ageing

**Claim (verbatim).** "The aged condition exhibits a YS of 1264–1285 MPa, which is slightly higher than that of the as-built condition. In contrast, the UTS decreases to 1349–1362 MPa after ageing."

**Internal evidence.** Table 2, recomputed: YS 1241 ± 14 to 1272 ± 11 MPa (mean ± sample SD, n=3; difference 31 MPa, Welch t = 2.9, p ≈ 0.05); UTS 1460 ± 28 to 1355 ± 7 MPa (difference -105 MPa, t = -6.3, p ≈ 0.02). The curves in Fig. 7a-b agree with the table.

**Literature.** Another study reports a strength rise on direct ageing of LPBF Ti-6242 (1437 to 1510 MPa, ductility 5 to 1.4 %) [C-003]; the paper does not discuss the difference.

**Alternatives.** Build-to-build or position effects could move YS by tens of MPa; the number of builds is not stated.

**Standard practice.** Three specimens per condition is usual (P-11).

**Strongest reading.** For these specimens UTS fell by about 105 MPa and YS rose by about 30 MPa.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2, Fig. 7a-b
- **Summary:** Table values separate the two conditions.

### C-02: Young's modulus increase

**Claim (verbatim).** "Young’s modulus also increases after ageing, from 110–119 GPa in the as-built condition to 118–122 GPa in the aged condition."

**Internal evidence.** Table 2: 114.0 ± 4.6 and 120.0 ± 2.0 GPa; the ranges overlap; Welch t = 2.1 on 2.7 degrees of freedom, p ≈ 0.14.

**Literature.** None needed.

**Alternatives.** Extensometer seating, alignment and the fitting window change tensile-test moduli by several per cent (unverified judgement).

**Standard practice.** Modulus is normally measured by a dedicated procedure with unload cycles or ultrasonics; the fit method is not given (P-2, P-3).

**Strongest reading.** The aged mean is 6 GPa higher, within the scatter of three tests.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2
- **Would settle it:** Ultrasonic or repeated load-unload modulus measurements on both conditions.
- **Summary:** The difference is not resolved from scatter.

### C-03: Higher work-hardening rate in the aged condition

**Claim (verbatim).** "in this regime the aged condition maintains a slightly higher work hardening rate than the as-built condition."

**Internal evidence.** Fig. 7c (test 3 only): θ is flat at ≈1.18×10^5 MPa (aged) and ≈1.11×10^5 MPa (as-built) from zero true stress to ≈1050 and ≈850 MPa. These are 118 and 111 GPa, the Young's moduli of the two specimens (Table 2, test 3: 118 and 110 GPa). The plateau is elastic loading, not work hardening, although the Methods say θ was computed from true stress-true plastic strain. Between ≈850 and ≈1190 MPa the aged θ is higher because the as-built curve has already left its elastic line and the aged one has not; above the crossing at ≈1190 MPa the aged θ is lower. The claim is about the initial plateau, where both are elastic.

**Literature.** Kocks-Mecking analysis is defined on plastic flow (unverified judgement; not needed, since the paper's Methods say the same).

**Alternatives.** None: the plateau values equal the moduli.

**Standard practice.** The elastic part must be removed before θ is interpreted (P-13).

**Strongest reading.** The aged specimen stays elastic to a higher stress. Above ≈1200 MPa its θ is lower than the as-built θ.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 7c; Table 2 (test 3 moduli); Methods p. 4
- **Would settle it:** θ recomputed against true plastic strain for all six tests.
- **Summary:** The plateau is the elastic modulus, not a work-hardening rate.

### C-04: Earlier Considère point

**Claim (verbatim).** "the θ-σtrue curve reaches the Considère criterion sooner and at a lower σtrue than in the as-built condition."

**Internal evidence.** θ = σ lies at θ ≈ 1.4×10^3 MPa, indistinguishable from the axis on Fig. 7c; the curves reach it at ≈1400 (aged) and ≈1530 MPa (as-built). Fig. 7b also shows the aged load maximum at a somewhat smaller strain than Fig. 7a.

**Literature.** [49] not opened.

**Alternatives.** Fracture before necking would matter if the maximum were not reached; the engineering curves show a broad maximum.

**Standard practice.** Only one test per condition is analysed (P-11).

**Strongest reading.** For the test-3 pair the aged specimen reaches its load maximum at lower true stress.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a-c
- **Summary:** Holds for the pair analysed.

### C-05: UTS minus YS

**Check.** Recomputed from Table 2: (194+233+230)/3 = 219 MPa and (77+82+90)/3 = 83 MPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2
- **Summary:** Arithmetic agrees.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, C-01, D-01, E-06
- Registry changes made in this phase: none
