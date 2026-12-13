# Group D: Resistivity and magnetoresistance

Re-read: Sec. II "Electrical transport measurements", Sec. III.C pp. 7–9, Fig. 4 (rendered at 220 dpi), Fig. 5, Fig. 7, Fig. 8.

Values read from Fig. 4 (µΩ cm, ±2): Sb flux ρxx 70.5/11.0, ρzz 58.5/8.7; Bi flux ρxx 136/33, ρzz 94/36.5; CVT ρxx 66/10.5, ρzz 124/18.5 (300 K / 1.8 K). These reproduce the RRR labels (6.4, 6.7; 4.1, 2.6; 6.3, 6.7).

### D-01: Metallic, no anomalies

**Check.** Fig. 4: all six curves decrease monotonically on cooling with no kink between 1.8 and 300 K, as stated; consistent with TN far above 300 K [C-004].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Sb-flux and CVT RRR comparable

**Check.** Fig. 4(a, c) labels: Sb flux ρzz 6.7, ρxx 6.4; CVT ρzz 6.7, ρxx 6.3; recomputed from the curves within ±0.3. "6.4" for CVT ρxx in the text vs "6.3" in Fig. 4(c) is a trivial inconsistency (P-3). No uncertainty is given, but RRR does not depend on geometric factors, so the comparison is robust for the two crystals shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: Bi flux higher residual resistivity, lower RRR

**Check.** Fig. 4(b): ρ(1.8 K) ≈ 33 (ρxx) and 36.5 (ρzz) µΩ cm vs 8.7–18.5 in the other crystals; RRR 4.0 and 2.6, recomputed ≈ 4.1 and 2.6. The lower RRR is geometry-independent; the higher absolute residual resistivity depends on the geometric factor, which for ρxx comes from a FIB device (Fig. 8) whose thickness is not given (P-28). The statement holds in both directions for this crystal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: "slightly lower" RRR for Bi flux

**Claim (verbatim).** "with the Bi-flux crystals exhibiting a slightly lower residual resistivity ratio (RRR) compared with the Sb-flux and CVT-grown crystals." (Sec. I, p. 2)

**Internal evidence.** Sec. III.C and Fig. 4 give RRR 4.0 and 2.6 for Bi flux against 6.3–6.7: a factor 1.6 lower in-plane and 2.6 lower along c. The abstract calls it "enhanced residual resistivity" and the Results "reduced RRR values". "Slightly" is inconsistent with the paper's own numbers and with its other descriptions; no conclusion changes.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Consistent description across sections (P-3).

**Strongest reading.** The Bi-flux crystal has a substantially lower RRR.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Sec. I p. 2 vs Sec. III.C p. 7 and Fig. 4(b)
- **Would settle it:** Rewording the Introduction to match Fig. 4.

### D-05: Enhanced residual scattering in the Bi-flux crystal

**Claim (verbatim).** "These differences suggest enhanced residual carrier scattering in the Bi-flux-grown samples, potentially associated with growth-dependent disorder or compositional variations." (Sec. III.C, p. 7)

**Internal evidence.** Two observations point the same way: a lower, geometry-independent RRR in both current directions (D-03) and a smaller MR in both configurations (D-12). By Kohler-type scaling (MR depends on B/ρ0, as [28] finds for CrSb [C-002]), a larger ρ0 gives a smaller MR at fixed field, so the two observations are mutually consistent. The ρzz data come from the bulk needle, so the low RRR is not only an effect of FIB damage on the ρxx device (which the paper acknowledges as a possible contribution).

**Literature.** RRR and MR covary across CrSb crystals from several laboratories: RRR 3.7 with MR 8 % [C-001], RRR 8.9 with MR 52.6 % at 7 T [C-004], and the paper's own second Sb-flux crystal with RRR 10.8 and MR ≈ 90 % (Fig. 7).

**Alternatives.** (i) FIB-induced damage in the ρxx device: excluded for ρzz, which is bulk. (ii) A conducting second phase or inclusions (e.g. Bi metal) altering current paths: not excluded, since no composition or inclusion check is reported (A-04). (iii) Microcracks raising ρ0: would also lower RRR; not excluded. All are forms of extrinsic scattering or inhomogeneity, so they do not contradict the claim as written, which is about scattering; they bear on its cause ("disorder or compositional variations"), which is hedged and untested.

**Standard practice.** P-8, P-19: the cause would be tested with composition and defect measurements on the same crystal; optional for the claim as hedged.

**Strongest reading.** The Bi-flux crystal measured has stronger residual (elastic) scattering than the Sb-flux and CVT crystals measured; its cause is not identified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 5(b, e); C-001; C-002; C-004

### D-06: Resistivity anisotropy as plotted

**Check.** Fig. 4: Sb flux ρxx > ρzz at all T (ratio ≈ 1.2); Bi flux ρxx > ρzz above ~50 K with a crossing near 50 K; CVT ρzz > ρxx at all T (ratio ≈ 1.9). This describes the plotted curves correctly. Whether the anisotropy is intrinsic or geometric is D-07.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-07: Growth-dependent resistivity anisotropy

**Claim (verbatim).** "Interestingly, the resistivity exhibits a distinct growth-dependent anisotropy." (Sec. III.C, p. 7)

**Internal evidence.** The temperature-dependent part Δρ = ρ(300 K) − ρ(1.8 K), which in a metal is dominated by phonon scattering and is normally much less sensitive to sample quality than ρ0, is for ρzz ≈ 50 (Sb), 58 (Bi) and 106 µΩ cm (CVT), and for ρxx ≈ 60 (Sb), 103 (Bi, FIB device) and 56 µΩ cm (CVT). The outliers are exactly the two measurements with the hardest geometry: ρzz of a CVT plate whose c axis is out of plane (so a ~1 mm bar along c needs an unusually thick plate; plate thickness and bar dimensions are not given) and ρxx of the micron-scale FIB device. In the CVT crystal the ratio ρzz/ρxx is ≈ 1.9 at 300 K and ≈ 1.8 at 1.8 K, i.e. a nearly constant factor, as a geometric-factor error would produce. An intrinsic, band-structure (Fermi-velocity) anisotropy would also scale both parts, but it would then have to change from about 0.8 (Sb flux, ρzz/ρxx) to 1.9 (CVT) between crystals whose a differ by < 0.06 % and c by < 0.4 %. No uncertainty is given for any dimension or resistivity (P-16, P-28), and only one bar per direction per method is shown.

**Literature.** CVT CrSb crystals from another laboratory show in-plane and cross-plane resistivities "almost coinciding" with RRR ≈ 3.7 [C-001], i.e. no ρzz ≈ 2ρxx anisotropy.

**Alternatives.** (i) Geometric-factor errors (thickness, contact spacing, finite contact width), which would produce a constant-ratio offset: not excluded. (ii) Non-uniform current in a short or thick bar, or misaligned voltage contacts (P-31): not excluded. (iii) Cracks or intergrowths along one direction in one crystal: not excluded. (iv) Genuine growth-dependent anisotropy: possible but not distinguished from (i)–(iii).

**Standard practice.** A resistivity anisotropy comparison between samples needs dimensional uncertainties, preferably several bars per direction, or a method less sensitive to geometry (Montgomery or van der Pauw-type measurements on one specimen) (P-28, P-31, P-36).

**Strongest reading.** The plotted resistivities differ in anisotropy between the three crystals; that this reflects the growth route, and not geometric or current-distribution errors, is not shown, and an outside CVT crystal shows nearly isotropic resistivity.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 (values above), Sec. II bar dimensions; C-001
- **Would settle it:** ρxx and ρzz measured on the same specimen of each crystal (Montgomery method) or on several bars per direction, with dimensional uncertainties propagated.

### D-08: Positive, nonsaturating MR, quadratic at low field

**Check.** Fig. 5(a–f): MR positive at all temperatures, rising without saturation to 9 T; at low fields the curves are parabolic. Consistent with [29] and [28] [C-003, C-002].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-09: Orbital, multicarrier MR

**Check.** Positive non-saturating MR is the usual orbital (Lorentz) signature and [29] establishes multicarrier conduction in CrSb [C-003]; the sentence says only "consistent" and "compatible", which is what the data support.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-10: MR values for Sb-flux and CVT

**Check.** Read from Fig. 5 at 1.8 K and 9 T: (a) Sb ≈ 20 %, (c) CVT ≈ 20 %, (d) Sb ≈ 16 %, (f) CVT ≈ 17 %, matching the text.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-11: Comparable to earlier reports and theory

**Check.** [28] reports MR up to 27 % at 10 K and 9 T [C-002]; [29] "exceeding 30%" at low temperatures [C-003]; [30] compares Boltzmann-theory MR with experiment [C-004]. The paper's 16–20 % is of the same order but at the low end; "comparable" is fair. [30]'s own experimental MR (52.6 % at 7 T) is larger, consistent with its higher RRR.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-12: Bi-flux MR values

**Check.** Fig. 5(b) ≈ 8.5 % and Fig. 5(e) ≈ 3.5 % at 1.8 K, 9 T, matching the text. The I ∥ a value comes from the FIB device.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-13: MR magnitude sensitive to growth-dependent scattering

**Claim (verbatim).** "Thus, while the qualitative field and temperature dependences of MR remain similar across the different growth methods, its magnitude is sensitive to growth-dependent electronic scattering processes." (Sec. III.C, p. 8)

**Internal evidence.** The first half holds (Fig. 5). For the second half, the MR magnitude does track residual scattering across the four crystals shown: RRR 2.6–4.0 → MR 3.5–8.5 %; RRR 6.3–6.7 → 16–20 %; RRR 10.8 → ≈ 90 % (Fig. 7). But the largest spread is within one growth method: the two Sb-flux crystals differ by a factor ~5 in MR and ~1.6 in RRR (Figs. 4(a), 5(d), 7), more than the difference between Sb-flux and Bi-flux crystals. With one crystal per method in the main comparison and no count of how many crystals were measured (P-13, P-36), the data do not show that the scattering is set by the growth method rather than by the individual crystal.

**Literature.** CVT crystals from three laboratories span RRR 3.7 to 8.9 and MR 8 % to 52.6 % [C-001, C-002, C-004]: MR and RRR vary strongly within one growth route.

**Alternatives.** Crystal-to-crystal variation within each route (shown in Fig. 7 and in the literature); a device effect for the Bi-flux in-plane data (FIB). Neither is excluded as the source of the between-method difference.

**Standard practice.** Several crystals, ideally from several growth runs, per method, with the spread reported (P-36, P-37).

**Strongest reading.** MR magnitude scales with residual scattering (RRR) across the crystals measured; the measured Bi-flux crystal has both the lowest RRR and the smallest MR; whether this is characteristic of the Bi-flux route is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, 7; C-001; C-002; C-004
- **Would settle it:** RRR and MR for several crystals from several growth runs of each method, with the within-method spread compared with the between-method difference.

### D-14: Second Sb-flux crystal

**Check.** Fig. 7 shows one additional Sb-flux crystal with RRR = 10.8, MR ≈ 90 % at 1.8 K and 9 T (I ∥ c, field in plane) and a strongly nonlinear ρxz, as stated. "A subset" implies more than one such crystal, but only one is shown and the number is not given (P-15).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-15: Sensitive to growth method and to sample-to-sample variation

**Claim (verbatim).** "These observations suggest that the electronic transport properties of CrSb are sensitive not only to the growth method but also to sample-to-sample variations within a given growth technique" (Sec. III.C, p. 9)

**Internal evidence.** The within-method part is shown (Fig. 7 vs Figs. 4–6). The growth-method part rests on one crystal per method and is not separated from the within-method variation (see D-13).

**Literature.** As for D-13 [C-001, C-002, C-004].

**Alternatives.** As for D-13.

**Standard practice.** P-36, P-37.

**Strongest reading.** Transport properties vary substantially between crystals, including within the Sb-flux route; a growth-method dependence is not separated from that variation.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, 7
- **Would settle it:** As for D-13.

## Group D summary

- Verdicts: 11 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-07, D-08, D-13, D-15 (F-01, F-02)
- Registry changes made in this phase: none
