# Group C: Magnetic shielding

Re-read before writing: p. 4-5, Fig. 3a-c (rendered at 220 dpi), Fig. SM8, Methods (magnetisation).

Quantities recomputed for this group:

- Density check: La5Ni4O10, M = 1089.3 g/mol, Z = 2, V = 3.9608² × 32.752 = 513.8 Å3 gives ρ = 7.04 g/cm3, as stated.
- Mass from the stated dimensions: 200×200×100 µm3 = 4.0×10^-6 cm3 → 0.028 mg; 200×200×200 µm3 → 0.056 mg. The paper states 0.01-0.02 mg, and SM8 lists 0.009-0.041 mg.
- Demagnetising factor for a field along one 200 µm edge, from the cuboid formula N ≈ 4ab/[4ab + 3c(a+b)] of Prozorov and Kogan [C-005] (c along the field): 200×200×100 µm3 → N ≈ 0.31; a 200 µm cube → N = 0.39; a 200×200 µm2 platelet of the thickness implied by 0.01 mg (≈ 36 µm) → N ≈ 0.17. For a perfect diamagnet the measured 4πM/H is −1/(1−N), so the volume fraction is f ≈ |4πM/H| × (1−N): −0.65 becomes 0.40-0.54 and −0.85 becomes 0.52-0.71.

### C-01: Same Tc ≈ 18 K in every superconducting crystal

**Check.** Fig. 3c and SM8a,b,d show the diamagnetic onset of every superconducting crystal between about 17 and 19 K regardless of ampoule or mass, while the amplitude varies from −0.03 to −0.7. The observation holds for the 15-odd crystals shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Tc intrinsic to the fully reduced phase

**Claim (verbatim).** "indicating that Tc is an intrinsic property of the fully reduced phase rather than a parameter sensitive to processing details." (p. 4)

**Internal evidence.** The invariance of onset Tc while the volume fraction changes by a factor of ten (C-01) supports a single superconducting phase of fixed Tc that grows or shrinks with processing. That this phase is the "fully reduced" one is not shown (B-07 Partially Supported).

**Literature.** Ref. 15 [C-001] finds onset ≈ 18 K in reduced n = 5 as well; the paper itself raises that n = 4 and n = 5 could share "a similar oxidation state ... from partial reduction" (p. 7), which would make the SC phase not necessarily the fully reduced one.

**Alternatives.** A fixed-composition sub-volume (for example a particular partly reduced or locally ordered region) could set Tc in all crystals.

**Standard practice.** P-22.

**Strongest reading.** Tc is insensitive to processing, consistent with one superconducting phase of fixed composition; its identity with fully reduced La5Ni4O10 is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 3c, SM8, p. 7; C-001
- **Would settle it:** a correlation, crystal by crystal, of shielding fraction with measured oxygen content.

### C-03: Hc1 ≈ 1060 Oe from the M(H) loop

**Claim (verbatim).** "Field-dependent magnetization at 2 K shows a clear hysteresis loop (Fig. 3a), from which we estimate a lower critical field of Hc1 ≈ 1060 Oe" (p. 4)

**Internal evidence.** The method of extracting Hc1 is not described. In Fig. 3a the virgin curve reaches its minimum near 1000-1300 Oe; in a pinned type-II sample that extremum marks full flux penetration, not Hc1. Fig. 3b shows the ZFC 4πM/H of the same "optimal" crystal falling from about −0.85 at 10 Oe to −0.56 at 50 Oe and −0.35 at 100 Oe; in the Meissner state below Hc1(1−N) the shielding would be field-independent, so flux enters at fields of order tens of Oe. Fig. 3a's magnitude also looks inconsistent with ~60 % shielding: |m| ≈ 10 emu/cm3 at ~1300 Oe and an initial virgin slope of about −0.005 emu cm-3 Oe-1 are roughly 6-10 % of the ideal −1/4π = −0.080 emu cm-3 Oe-1 (Q-4). The units or normalisation may be wrong.

**Literature.** The text compares with "the value reported for La6Ni5O12 15"; Ref. 15 [C-001] estimates a lower critical field of approximately 950 Oe from its M(H) data, so the two values are indeed close; this agreement does not show that either extraction measures Hc1.

**Alternatives.** The 10-50 Oe field dependence could come from weak links between superconducting regions, leaving an intragrain Hc1 that is higher; the paper does not distinguish these.

**Standard practice.** P-15, P-23: Hc1 is normally taken from the first deviation from linear M(H) of the virgin curve, corrected for demagnetisation.

**Strongest reading.** The loop shows type-II superconductivity with pinning; the value of Hc1 is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 3b
- **Would settle it:** the low-field virgin M(H) with the deviation-from-linearity analysis and demagnetisation correction, with Fig. 3a's units checked.

### C-04: Superconducting volume fraction exceeds 60 %

**Claim (verbatim).** "In the optimally reduced samples, the superconducting volume fraction exceeds 60%, as estimated from the zero-field-cooled (ZFC) shielding signal (Fig. 3b) at 10 Oe." (p. 4; abstract: "a shielding fraction above 60%")

**Internal evidence.** Fig. 3b: the 10 Oe ZFC 4πM/H of one crystal reaches about −0.85 at 2 K; at 50 Oe the same crystal gives −0.56, and the three 0.01-0.012 mg crystals of SM8a give −0.55 to −0.63 at 50 Oe. No demagnetisation correction is applied; the paper states the factor is "minimal" (C-08), but for the stated dimensions it is 0.17-0.39 (recomputed above), giving corrected fractions of 0.40-0.54 at 50 Oe and 0.52-0.71 at 10 Oe. The volume used is mass/ρ, and the stated masses are inconsistent with the stated dimensions by a factor of 1.4-5.6 (C-10); how ~0.01 mg masses were weighed is not stated, so the normalisation carries an unknown error (P-25). ZFC shielding measures screening, not superconducting volume: a superconducting shell screens its interior. The paper's own picture of diffusion-limited reduction from the surface (C-06) is exactly the case where shielding overestimates volume. FC curves show almost no expulsion, consistent with strong pinning or a screening shell. "Optimal" crystals are a selection of the best of > 15 measured (P-44).

**Literature.** Demagnetising factors of cuboids [C-005]. Ref. 15 [C-001] reports ≈ 26 % shielding for n = 5.

**Alternatives.** Surface screening of a non-superconducting core; mass error. Partly excluded by the specific-heat fraction (D-04), which is independent of mass and geometry.

**Standard practice.** P-18 (volume, demagnetisation, field), P-25, P-44 (typical vs best).

**Strongest reading.** The smallest direct-reduced crystals show large ZFC shielding: raw −0.55 to −0.65 at 50 Oe (≈ −0.85 for one crystal at 10 Oe), which after a geometric correction corresponds to roughly 40-60 % (up to ~70 % at 10 Oe), an upper bound on superconducting volume; "above 60 %" holds only for the uncorrected best value.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; Fig. SM8a; p. 4; C-005
- **Would settle it:** measured dimensions of each crystal, a demagnetisation-corrected shielding fraction, and masses with stated balance precision.

### C-05: About −0.65 for 0.01 mg direct-contact crystals

**Check.** SM8a shows −0.55, −0.57 and −0.63 at 2 K (50 Oe) for the three crystals of 0.010-0.012 mg, i.e. about −0.6; the text's "about −0.65" is at the top of that range. The text refers to "Fig. 3d" for these data; the magnetisation panel is Fig. 3c (Fig. 3 caption also uses "d,e,f" twice). Consistency among the small crystals is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-06: Larger crystals show less, consistent with diffusion-limited reduction

**Claim (verbatim).** "larger crystals show a reduced volume fraction, consistent with the reduction depth being limited by diffusion and therefore sample-volume dependent." (p. 5)

**Internal evidence.** In ampoule 1 (SM8a) one larger crystal (0.041 mg) gives −0.31 against about −0.6 for 0.01 mg crystals. In ampoule 2 (SM8b) there is no monotonic trend with mass (0.014 mg −0.19, 0.015 mg −0.085, 0.037 mg −0.13). In ampoule 3 (SM8d) two 0.009 mg crystals differ (−0.70, −0.45). One large crystal does not establish a mass dependence, and no depth or spatial measurement tests diffusion.

**Alternatives.** Crystal-to-crystal variation in growth defects or NiO inclusions; normalisation error that varies with mass.

**Standard practice.** P-44.

**Strongest reading.** In one ampoule, one larger crystal shows about half the shielding of the small ones; this is consistent with, but does not show, diffusion-limited reduction.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SM8a,b,d
- **Would settle it:** shielding vs mass for several crystals of each size from one ampoule, or the shielding of a crystal before and after removing its surface layer.

### C-07: 130 h reduction suppresses shielding to about −0.2

**Check.** Fig. 3c (50 Oe) shows −0.19 for the 130 h crystal; SM8b shows −0.085 to −0.19 at 100 Oe for crystals of 0.014-0.037 mg. Note that SM8b was measured at 100 Oe, where Fig. 3b shows shielding is already lower than at 50 Oe, so the comparison with ampoule 1 in SM8 is not at equal field. The 50 Oe crystal in Fig. 3c supports the statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: Demagnetisation factor is minimal for in-plane field

**Claim (verbatim).** "because the crystals were measured with the field in the plane of the platelets, the associated demagnetization factor is minimal." (p. 4)

**Internal evidence.** The paper's stated dimensions, "typically 200×200×100–200 µm3" (p. 4), describe crystals with thickness 0.5-1 times the lateral size, not thin platelets. Fig. 3a inset shows a crystal on a quartz holder but gives no thickness.

**Literature.** For a perfectly diamagnetic rectangular cuboid, the effective demagnetising factor is N ≈ 4ab/[4ab + 3c(a+b)] with c along the field [C-005], and N = 0.39 for a cube. With the stated dimensions, N ≈ 0.31-0.39; even for the thinner platelet implied by the stated masses (≈ 36 µm) N ≈ 0.17. None is "minimal": they change the inferred fraction by a factor 1.2-1.6.

**Alternatives.** If the crystals were thin platelets, for example about 250×250×23 µm (≈ 0.01 mg), N would be about 0.1. The stated masses allow such a geometry; the stated thickness of 100-200 µm does not. Because the paper's dimensions and masses disagree (C-10), its own data do not fix N.

**Standard practice.** T-MAGNETOMETRY item 6 (P-18): state the factor and how it was obtained.

**Strongest reading.** In-plane field gives a smaller N than out-of-plane field; for the stated dimensions N is 0.31-0.39, for the platelet implied by the masses about 0.17, and only for a platelet thinner than about a tenth of its width would it fall to about 0.1. No value is given, so "minimal" is not established. (Verdict lowered from Contradicted in Phase 7, defence pass.)

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4 (stated dimensions); C-005
- **Would settle it:** measured dimensions of each crystal and the resulting N.

### C-09: Background subtraction from over-reduced crystals

**Check.** The method is stated, and SM8c shows that the over-reduced crystals give |4πM/H| < 0.002 at 100 Oe, so the subtracted background is small compared with the −0.1 to −0.85 signals. Subtracting other crystals' signals cannot remove a particular crystal's own Ni contribution, but at these fields its size is small. Raw, unsubtracted data are not shown (P-11).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-10: Crystal size and mass

**Claim (verbatim).** "typically 200×200×100–200 µm3 (Supplementary Information), corresponding to a mass of roughly 0.01-0.02 mg (ρ =7.04 g cm−3) per crystal." (p. 4)

**Internal evidence.** Recomputed: 200×200×100 µm3 at 7.04 g/cm3 is 0.028 mg; 200×200×200 µm3 is 0.056 mg. The stated mass range is lower than the stated dimensions imply by a factor of 1.4-5.6. The density is correct (recomputed from Table 1). The Supplementary Information cited for the dimensions does not give them. Masses of 0.009-0.041 mg (SM8) are near the resolution of common microbalances, and no balance or precision is stated. Since 4πM/H is computed from mass/ρ, a mass that is too low by this factor would inflate the shielding fractions by the same factor.

**Alternatives.** The crystals may be smaller than "typical" (the transport crystal in Fig. 4a inset is about 130×107 µm in-plane); then the dimensions, not the masses, are wrong.

**Standard practice.** P-25 (normalisation and its uncertainty).

**Strongest reading.** The crystals are of order 100-200 µm across and of order 0.01-0.05 mg; dimensions and masses as given are mutually inconsistent.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; Table 1 (density); Fig. SM8 (masses)
- **Would settle it:** measured dimensions and masses (with balance precision) for each crystal in Fig. 3 and SM8.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (D-10, D-09 via comparison), C-06, C-07 (G-05)
- Registry changes made in this phase: none
