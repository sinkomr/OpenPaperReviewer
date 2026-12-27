# Group B: Magnetization and susceptibility

### B-01: Dominant antiferromagnetic interactions and pronounced anisotropy

**Claim (verbatim).** "Magnetic measurements reveal dominant antiferromagnetic interactions and pronounced anisotropy" (Abstract; Sec. III.B, III.E; Fig. 2)

**Internal evidence.** Antiferromagnetic: negative θCW for all three directions (Fig. 2c), a maximum of χ(T) at 2.4–3.0 K at 0.1 T that moves down and is suppressed with field (Fig. 2d–f), and M(H) that saturates near 6–7 T (Fig. 2a), all of which are expected for antiferromagnetic correlations. Anisotropy: at 2 K, M(9 T) = 3.12 ± 0.05, 2.50 ± 0.05 and 2.10 ± 0.05 µB for H∥a, H⊥a,c and H∥c (read from Fig. 2a), and the low-field dM/dH anomalies appear only for H∥a and H∥c (Fig. 2b); these differences are far larger than the reading uncertainty.

**Literature.** Co2+ magnets with a spin–orbit-coupled doublet are commonly anisotropic [12–18 in the paper, not read]; [32] reports the same type of Curie–Weiss analysis with the same caveat about crystal-field splitting [C-002].

**Alternatives.** The sign of θCW alone can be changed by crystal-field and spin–orbit effects (B-03), but the low-temperature curves independently support antiferromagnetic correlations. The anisotropy could in part reflect misalignment or different samples; the orientation precision is not given.

**Standard practice.** Several orientations, field-dependent χ and M (done). Orientation accuracy and sample masses are not reported (P-5, P-18).

**Strongest reading.** The data show antiferromagnetic correlations at low temperature and a marked anisotropy of M(H) and χ(T), as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a–f
- **Summary:** The low-temperature χ(T) and M(H) curves show antiferromagnetic correlations and strong orientation dependence.

### B-02: Effective S = 1/2 Co2+ moments

**Claim (verbatim).** "...pronounced anisotropy among effective S = 1/2 Co2+ moments." (Abstract; title; Sec. III.C, III.E)

**Internal evidence.** At 2 K, M approaches 2.1–3.1 µB, so g_eff = 2M_sat is 4.2–6.2 for a doublet; the zero-field entropy between 2 and 9.57 K is 84 % of R ln 2 (C-02) with an uncounted part below 2 K (C-03). The paper does not present crystal-field levels, ESR or neutron spectroscopy.

**Literature.** The effective doublet of octahedral Co2+ at low temperature is the premise of the Co2+ literature the paper cites ([12–18]; not read). [32] observes a deviation from Curie–Weiss below 100 K that its authors attribute to splitting of the crystal-field ground state [C-002].

**Alternatives.** A moment with S = 3/2 and g = 2 would saturate near 3 µB (the paper's H∥a value) but would carry R ln 4 = 11.5 J mol-1 K-1 of entropy, so the entropy up to 9.57 K (4.85) does not by itself exclude it; the shape of M(H) and the g anisotropy are what point to the doublet.

**Standard practice.** A Kramers doublet is always present for d7; the claim concerns the gap to excited levels. The paper does not estimate it, and the Curie constants at 100–300 K are 1.4–2.0 times what the low-temperature doublet g-values give (calculation in B-04), so the "effective" description holds only at low temperature.

**Strongest reading.** Below about 10–20 K the data are consistent with a ground-state doublet of g_eff ≈ 4–6; the temperature range of validity is not established.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 3d
- **Summary:** Low-temperature M(H) and entropy are consistent with an effective doublet at T ≲ 10 K; the range of validity is not shown.

### B-03: Curie–Weiss temperatures

**Claim (verbatim).** "The resulting Curie–Weiss temperatures are θCW = −21.22(14) K, −39.4(3) K, and −45.5(1) K for H ∥ a, H ∥ c, and H ⊥ a, c, respectively." (Sec. III.B, p. 3; Fig. 2c)

**Internal evidence.** Fits over 100–300 K at 0.1 T (Sec. II.C). Fig. 2c's label reads "−21.2(14) K" where the text reads "−21.22(14) K", so the parenthetical uncertainty is ±0.14 or ±1.4 K depending on which is meant. The quoted uncertainties are statistical for one window; no fit-window dependence is shown, and the paper does not say whether a temperature-independent term χ0 (core diamagnetism and Van Vleck) was included. I checked the plausibility of the fit curves: the Curie–Weiss expression with the printed θ and µeff gives χ(300 K) = 0.016, 0.010 and 0.013 emu mol-1 Oe-1 for H∥a, H∥c and H⊥a,c, in agreement with the curves of Fig. 2c within the reading uncertainty.

**Literature.** [32] fits 100–300 K with an explicit χ0 term and says the result "weakly depends on the fitting temperature range", and sees deviations from Curie–Weiss below 100 K attributed to crystal-field splitting [C-002].

**Alternatives.** Values depend on window, on χ0 and on the mole normalization (via µeff).

**Standard practice.** Window sensitivity and χ0 (P-3, P-10, P-22).

**Strongest reading.** The fits to 100–300 K give θCW between −21 and −46 K for the three directions, with the quoted uncertainties valid for that window only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Sec. II.C
- **Would settle it:** The fit repeated over several windows (with and without χ0), with the table of resulting θCW and µeff.
- **Summary:** The fit outputs are consistent with the curves; the uncertainty has one window and the text and figure label disagree on its size.

### B-04: Effective moments larger than high-spin Co2+

**Claim (verbatim).** "The corresponding effective magnetic moments are µeff = 6.45(1)µB , 5.15(2)µB , and 5.93(1)µB , respectively." (Sec. III.B, p. 3; Fig. 2c)

**Internal evidence.** The paper says these exceed the high-spin value and attributes the excess to orbital contribution. Calculations: the orientation average is sqrt[(6.45² + 5.15² + 5.93²)/3] = 5.87 µB. The Hund's-rule value for completely unquenched L = 3, S = 3/2 with g = 2 at T much larger than the spin–orbit splitting is sqrt(4S(S+1) + L(L+1)) = sqrt(27) = 5.20 µB; the J = 9/2 ground multiplet alone gives 6.63 µB. So 6.45 µB for H∥a is close to the largest value possible for the free ion, and the average is above 5.20 µB. Cross-check with the same paper: for an S = 1/2 doublet, g_eff = 2M_sat (Fig. 2a) gives µeff = 0.866 g_eff = 5.40, 3.64 and 4.33 µB for H∥a, H∥c and H⊥a,c, so the fitted Curie constants are 1.42, 2.00 and 1.88 times the doublet values.

**Literature.** [32] reports µeff,100–300K ≃ 5.5 µB for CaCoV2O7 [C-002].

**Alternatives.** (i) Excited crystal-field levels populated at 100–300 K contribute, which is expected but then θCW and µeff are not ground-doublet quantities (see D-05). (ii) Mole normalization: the crystal masses are not given; µeff scales as the square root of the normalization, so an overestimate of 20–40 % in χ per mole would lower 6.45 to 5.3–5.7 µB. (iii) A χ0 term not included.

**Standard practice.** Report the masses, χ0, and the fit-window dependence (P-4, P-5, P-13).

**Strongest reading.** The fitted moments are large, in part from excited-level and orbital contributions; their uncertainty from normalization and window is not given and the 6.45 µB value (H∥a) lies at the free-ion limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2c; C-002
- **Would settle it:** Sample masses and the fits repeated with χ0 over several windows.
- **Summary:** The fitted moments exceed the high-spin value as stated; 6.45 µB is near the free-ion limit and the normalization uncertainty is not given.

### B-05: Anisotropic g tensor

**Claim (verbatim).** "the detectable orientation dependence of both θCW and µeff indicates an anisotropic g tensor of Co2+" (Sec. III.B, p. 3)

**Internal evidence.** µeff differs by 25 % between H∥a and H∥c, and the saturation moments differ in about the same ratio (3.12 : 2.10 against µeff² 41.6 : 26.5 → 1 : 0.64, M_sat 1 : 0.67), which supports an anisotropic effective g. The orientation dependence of θCW (−21 to −46 K) indicates anisotropy of exchange, g and crystal field together, so "indicates an anisotropic g tensor" is one reading, not the only one. Crystal-to-crystal normalization and orientation are not documented.

**Literature.** Standard for Co2+ [not read].

**Alternatives.** Anisotropic exchange; crystal-field-induced temperature dependence of the Curie constant in the 100–300 K window.

**Standard practice.** Whether the same crystal was used for all orientations (P-18).

**Strongest reading.** The ground-state g-values are anisotropic (g_eff ≈ 6.2, 4.2, 5.0 from M_sat); the orientation dependence of θCW is not assigned to g.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2c
- **Summary:** g anisotropy is supported by M_sat and µeff; the θCW anisotropy is not attributable to g alone.

### B-06: Saturation near 9 T

**Claim (verbatim).** "approaches saturation near 9 T to 2 - 3 muB , close to the expected spin-only saturation moment" (Sec. III.B, p. 3; Fig. 2a)

**Internal evidence.** Fig. 2a gives 3.12, 2.50 and 2.10 ± 0.05 µB, flattening above about 6–7 T. "The expected spin-only saturation moment" is not defined: for the effective S = 1/2 of the title it is g/2 = 1 µB at g = 2; for S = 3/2 and g = 2 it is 3 µB. The values are 2.1–3.1, which for S_eff = 1/2 means g_eff of 4.2–6.2 and not "spin-only".

**Literature.** none needed beyond the standard relation M_sat = gS.

**Alternatives.** Orbital contribution and Van Vleck terms add to the moment.

**Standard practice.** State the expected saturation moment and how it was obtained (P-13, P-16).

**Strongest reading.** M(2 K, 9 T) is 2.1–3.1 µB and nearly saturated; "close to the expected spin-only" value is not meaningful for an effective S = 1/2 with g_eff > 4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** The saturation values read from Fig. 2a are as stated; the "spin-only" comparison does not fit an effective S = 1/2.

### B-07: Low-field dM/dH anomalies

**Check.** Fig. 2b shows peaks in dM/dH at about ±1.1 T and ±2.2 T for H∥a (0.73 ± 0.03 µB/T at the first, against 0.40 at zero field) and at about ±1.7 T for H∥c, with a smooth plateau for H⊥a,c, as described. The up and down sweeps separate near ±1 T for H∥a, and the H⊥a,c curve has a spike at zero field; neither is mentioned. The shape (minimum at zero field, peaks at 1–2 T) is also what a metamagnetic or spin-flop transition of an ordered antiferromagnet gives (see D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The description matches Fig. 2b; sweep splitting and the zero-field spike are not discussed.

### B-08: "Broad maximum" of the susceptibility

**Claim (verbatim).** "the susceptibility increases upon cooling and exhibits a broad maximum at low temperatures under relatively weak magnetic fields." (Sec. III.B, p. 3; Fig. 2d–f)

**Internal evidence.** At 0.1 T the maxima are at 3.0, 2.9 and 2.4 K (±0.1) for H∥a, H∥c and H⊥a,c, and the data end at 2 K. Below the maximum χ drops by 30 % (H∥a: 0.298 to 0.21), 18 % (H∥c: 0.21 to 0.172) and 5 % (H⊥a,c: 0.285 to 0.27) within about 1 K; the maximum is within 0.4–1.0 K of the lowest measured temperature, so only a short falling branch is recorded. For 2–4 T and H∥a the curves have no maximum above 2 K. "Broad" is a description of a maximum whose low-temperature side is sampled over 1 K only.

**Literature.** none beyond [29] for broad features in a short-range-ordered system [C-001].

**Alternatives.** A cusp at an ordering temperature of 2.4–3 K with strongly anisotropic drop (largest for the field along the easy axis).

**Standard practice.** Data well below the maximum (P-23).

**Strongest reading.** χ(T) at low field has a maximum at 2.4–3.0 K, steeper than a broad correlation maximum on its low-temperature side for H∥a, and no maximum above 2 K at 2–4 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d–f
- **Would settle it:** χ(T) to 0.05 K or lower.
- **Summary:** A maximum at 2.4–3.0 K is shown; its breadth cannot be judged from data that end 0.4–1 K below it, and the drop at 0.1 T is steep.

### B-09: Maximum attributed to antiferromagnetic short-range correlations

**Claim (verbatim).** "Such behavior is associated with antiferromagnetic short range correlations, which is further supported by the heat capacity data in the next section." (Sec. III.B, p. 3)

**Internal evidence.** The heat capacity has a maximum at 2.2 K, close to the lowest measured temperature (D-04), and the paper's own argument for short-range rather than long-range character is its breadth (D-02). Susceptibility maxima of this kind are associated with antiferromagnetic correlations; they also occur at an ordering transition with the field along the easy axis.

**Literature.** [29] separates short-range order from order by neutron diffraction [C-001].

**Alternatives.** Antiferromagnetic order at 2.2–3 K.

**Strongest reading.** The maxima indicate antiferromagnetic correlations; whether they are short-range is decided in D-01 and D-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 2d–f, Fig. 3a inset; C-001
- **Would settle it:** A probe of the correlation length below 2 K (neutron diffraction, muon spin relaxation).
- **Summary:** Antiferromagnetic correlations are shown; "short range" is not.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04 (D-05); B-06 (B-02); B-07 (E-01); B-08, B-09 (D-01)
- Registry changes made in this phase: none
