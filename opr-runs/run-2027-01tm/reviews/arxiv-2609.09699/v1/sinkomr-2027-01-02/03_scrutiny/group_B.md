# Group B: Hall and magnetization measurements

### B-01: Finite hysteretic Hall signal in the xy geometry

**Claim (verbatim).** "Notably, we observe a H-nonlinear σyx ≈ 12 Ω−1 · cm−1" (p. 3, Fig. 2b)

**Internal evidence.** Figs. 2b,d and S2e,f show a reproducible hysteresis loop in ρxy at 300 and 350 K for H along z, absent at 250 K. Fig. S2e shows a zero-field value of about ±2 μΩ cm. With ρxx ≈ 400 μΩ cm (Fig. 6g), 2×10^-6 Ω cm/(4×10^-4 Ω cm)^2 ≈ 12 Ω^-1 cm^-1, matching the quoted value.

**Literature.** Earlier B-type and Bridgman crystals give a field-linear ρxy [C-004].

**Alternatives.** That the signal is a projection of the in-plane Hall response is treated under B-02; it does not change that the signal is measured.

**Standard practice.** One crystal, no stated number of samples or contact sets (P-15, P-20).

**Strongest reading.** A hysteretic Hall voltage of this size is measured in the nominal xy geometry.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, S2e,f
- **Summary:** The loop is shown at two temperatures; whether it is intrinsic σyx is judged in B-02.

### B-02: The xy signal is intrinsic, not an artifact

**Claim (verbatim).** "Angle- and temperature-dependent measurements confirm that σyx with large hysteresis is an intrinsic response rather than an artifact" (p. 3)

**Internal evidence.** The argument is that in-plane fields switch the Hall signal at 0.10–0.14 T (Fig. S2b,c), far below the 0.8 T of the xy loop, and that the xy loop vanishes below TN2 (Fig. S2d).

**Literature.** Symmetry forbids σxy in the coplanar state [C-005]; Li et al. see a field-linear ρxy without hysteresis [C-004].

**Alternatives.** Mixing needs two angles. The amplitude needs the plane of the current and voltage contacts inclined by α to the kagome plane (crystal cut or contact placement): the measured resistivity then contains sin α of the in-plane Hall response. The coercivity needs the field at θ from c, whose in-plane part switches the in-plane order at H = Hc,in/sin θ. A field tilt alone, with contacts exactly in the kagome plane, gives nothing. Hc,in = 0.10–0.14 T gives θ ≈ 7–10° for 0.8 T. The xy loop (ρ ≈ ±1.7–2 μΩ cm, Figs. 2d, S2e, against 7–10 for ρxz, ρzy) needs α ≈ 10–17°. Figs. S2b,c themselves show a hysteretic loop of about ±1 μΩ cm in the xy contacts with H in the plane, where the paper's coplanar symmetry gives zero: read as mixing, α ≈ 6–9°, and the paper does not explain it. One cut error of about 10°, with H normal to the plate, would give α ≈ θ and roughly both numbers. The signal would also vanish below TN2, with σzx and σyz. The estimate assumes sharp switching; no tilt is shown to have occurred.

**Standard practice.** No alignment tolerance, no field-tilt dependence of the out-of-plane loop (only H at 0° and 90° within the plane), no second crystal or swapped leads (P-7, P-19, P-20).

**Strongest reading.** A hysteretic signal is seen in the xy geometry; its origin as a symmetry-forbidden σyx is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. S2, p. 3
- **Would settle it:** Measure on two or more re-cut and re-contacted crystals, tilting H about two axes: mixing gives Hc ∝ 1/sin of the field angle from c and an amplitude that follows the contact geometry, not the crystal.
- **Summary:** The stated tests do not exclude mixing of σzx and σyz into the xy contacts, and the in-plane-field loops in Fig. S2b,c suggest some is present.

### B-03: Size relative to other components

**Check.** 12/40 = 30% of σzx and 12/55 = 22% of σyz (Fig. 2b), so "approximately 20% of σzx" is low by a third.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Quote both ratios.
- **Summary:** About 20% of σyz but 30% of σzx.

### B-04: σzx nearly twice earlier values

**Claim (verbatim).** "At 300 K, we found a sizable σzx ≈ 40 Ω−1 · cm−1 [Fig. 2(b)], nearly twice the previously reported values" (p. 3, Fig. 2b)

**Internal evidence.** Fig. 2b shows σzx ≈ 40 ± 3 Ω^-1 cm^-1 at 300 K; ρAF_xz ≈ 7 μΩ cm with ρxx ≈ 400 μΩ cm gives about 40.

**Literature.** For the same component (H ∥ y), Ikhlas et al. report about 50 Ω^-1 cm^-1 at 300 K [C-001], and Li et al. (the paper's [18]) about 40–55 (Fig. 3, read from the plot) [C-011]. Kuroda et al. report 40 and 42 for the other in-plane component, σzy [C-002]. Nakatsuji et al. report about 20 [C-003].

**Alternatives.** Differences between crystals in composition or resistivity could explain modest differences; they do not produce a factor of two over [C-001] or [C-011].

**Standard practice.** A comparison with the literature should cover the best reported values (P-11).

**Why not headline.** The abstract says only "enhanced"; that wording is registered separately as B-13, and this factor-of-two comparison appears in the body.

**Strongest reading.** σzx here is about twice the 2015 report and no larger than later reports.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-011; C-003; paper: Fig. 2b
- **Would settle it:** A table of 300 K σzx and σyz with composition, resistivity and geometry across the cited works.
- **Summary:** Two of the cited sources report σzx at 300 K equal to or above 40 Ω^-1 cm^-1.

### B-05: Narrow hysteresis of σzx and σyz

**Check.** Fig. 2b shows loops of width about 0.1–0.2 T and Fig. 6a,b matching loops in M. Nakatsuji et al. report switching by a few hundred oersted [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loops in Hall and magnetization agree.

### B-06: AHE vanishes below TN2

**Claim (verbatim).** "the anomalous Hall response of Mn3 Sn is confined to the inverse-triangular phase, TN2 < T < TN1 , and vanishes upon entering the amplitude-modulated conical magnetic phase below TN2" (p. 3, Fig. 6d–f)

**Internal evidence.** Fig. S2d: ρxy at 250 K is linear. Fig. 6d–f: no loop at 220 K, but ρzy has noise of about ±10 μΩ cm and ρxz about ±3 μΩ cm, comparable to the 300 K signals (±10 and ±7 μΩ cm), so the bound on zy is weak. Fig. 6a,b show no remanent moment at 250 K.

**Literature.** Sung et al. found the Hall resistivity of Sn-flux crystals drops by two orders of magnitude below 275 K [C-007]; this is not cited. Yano et al. report a non-hysteretic AHE at 100–200 K in flux whiskers with an Mn2−xSn surface layer [C-012].

**Alternatives.** Noise hiding a residual signal in zy.

**Standard practice.** Averaged or antisymmetrized data with an upper bound would normally be given (P-12, P-16).

**Strongest reading.** The hysteretic AHE disappears below TN2, with a loose numerical bound for ρzy.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d–f, Fig. S2d; C-007
- **Summary:** The disappearance agrees with earlier work; the noise in two panels limits the bound.

### B-07: Largest ρH, lowest carrier density

**Check.** Fig. 2e compares four other works only. It mixes temperatures ([37] reports 4.2 μΩ cm at 200 K [C-004]) and places [37] near 1.45×10^22 cm^-3 where that source states 1.14×10^22. The carrier density about 10–20 times below these works is not discussed, and no fit values are given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; C-004
- **Would settle it:** State temperatures, fit ranges and uncertainties, and compare with a wider set.
- **Summary:** Holds against the plotted set only, and the plot has at least one misplaced value.

### B-08: Hall signal not proportional to M

**Check.** Fig. 2c shows loops that are not linear in M and Fig. 2d a residual after subtraction. R0 and Rs values and the fit procedure are not given (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The non-proportionality is visible directly in Fig. 2c.

### B-09: Distinct from earlier zero ρAF_xy

**Check.** Li et al. report a ρxy perfectly linear in field [C-004]; Fig. 2d shows a loop. This compares signals, not their origin (B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The earlier report has no loop where this one does.

### B-10: Coercivity of 0.8 T

**Check.** Figs. 2b,d and S2e show switching near 0.7–1 T, against about 0.1–0.2 T for the in-plane geometries.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The larger coercive field is visible.

### B-11: Distinct origin of σyx

**Claim (verbatim).** "All these results indicate a distinct origin of σyx from that of σyz or σzx" (p. 3)

**Internal evidence.** The argument rests on the larger coercivity, and on M∥z being free of hysteresis (Fig. 6c) while the other directions are hysteretic.

**Literature.** No source bears on it directly.

**Alternatives.** Mixed-in in-plane order, switched by a slightly tilted field, gives a larger apparent coercivity (B-02 estimate). Its projected remanent moment, sin 10° ≈ 17% of the in-plane jump, would appear in M∥z only if the magnetometry sample were tilted the same way; magnetometry uses a separate mount, whose alignment is not stated.

**Standard practice.** Same-mount magnetization and transport, or angle dependence (P-19).

**Strongest reading.** The xy loop differs in coercivity from the in-plane loops; a distinct physical origin is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 6c
- **Would settle it:** The tilt-angle series of B-02.
- **Summary:** The two observations offered are also expected from a misaligned measurement.

### B-12: Earlier B-type measurements

**Check.** Reference [27] is a theoretical study of Weyl electrons and magnetic defects, not a measurement [C-008]. The measurements attributed to B-type samples are reported in [20] [C-003] (abstract only).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** Cite the experimental works for each component.
- **Summary:** One of the two citations offered for the measurements is a theory paper.

### B-13: Enhanced σzx and σyz

**Claim (verbatim).** "together with enhanced σzx and σyz, in the inverse-triangular phase below TN1 ≈ 440 K" (p. 1, abstract)

**Internal evidence.** Fig. 2b: σzx ≈ 40 and σyz ≈ 55 Ω^-1 cm^-1 at 300 K. No other temperature inside the phase is converted to conductivity, and no reference value is named in the abstract.

**Literature.** σzx is about twice the 2015 value of 20 [C-003] but not above about 50 [C-001] or 40–55 [C-011] at 300 K. σyz ≈ 55 is above the 40–42 of Kuroda et al. [C-002] but not above about 60 in Li et al. [C-011].

**Alternatives.** Differences in resistivity, composition or geometry between crystals.

**Standard practice.** An enhancement needs a named baseline and uncertainties (P-11, P-16).

**Strongest reading.** Both components are large and above the 2015 report on B-type crystals, the baseline the introduction names (p. 2); neither exceeds the best cited 300 K values.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, p. 2; C-001; C-002; C-003; C-011
- **Would settle it:** A stated baseline and a table of 300 K values with composition and resistivity.
- **Summary:** Enhanced over the 2015 report only; later cited reports give σzx and σyz as large or larger.

## Group B summary

- Verdicts: 6 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04, B-06
- Registry changes made in this phase: none
