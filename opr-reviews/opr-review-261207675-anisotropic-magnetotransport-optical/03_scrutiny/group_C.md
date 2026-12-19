# Group C: Angular magnetoresistance

Passages re-read: III.C (pp. 5-6), IV (p. 9), V (p. 10), Fig. 3 (zoomed), Fig. S4 (zoomed), Fig. S5, Fig. 2(b),(c), Fig. 1(d) inset.

A symmetry point used in several blocks below: with the current along [010] and B rotating in the (010) plane, B ∥ [001] (θ = 0°) and B ∥ [100] (θ = 90°) are related by the four-fold (−4) axis along [010] of the point group −43m, combined with Onsager's relation ρ_yy(B) = ρ_yy(−B) (with the field-induced magnetization reversing with B). For an ideal, homogeneous cubic crystal in this geometry ρ_yy(θ) therefore has period 90°: a two-fold (cos 2θ) component is forbidden, in the paramagnetic state at least. This is a matter of crystal symmetry and needs no outside source.

### C-01: AMR geometry

**Claim (verbatim).** "electric current is applied along the [010] direction while the magnetic field is rotated in the (010) plane. In this measurement configuration, magnetic field remains perpendicular to the direction of current." (III.C, p. 5)

**Internal evidence.** The schematic in Fig. 3(a) shows I along [010] and B in the [001]-[100] plane, θ measured from [001], matching the text. The Fig. 3 caption says B rotates "in the (001) plane", which would contain [010] and bring B parallel to I; the SI list of figures describes Fig. S4 as "I ∥ [100] and B rotates in (100) plane". Polar plots use θ, the text φ.

**Literature.** Not applicable.

**Alternatives.** Not applicable; the question is which description is right. The schematic and text agree, and the data (no LMR-like rise at any angle in Fig. S4) fit B ⊥ I.

**Standard practice.** One consistent description of the geometry in text, caption and SI (P-3, P-5).

**Strongest reading.** The geometry is as stated in the text and schematic; the caption and the SI list are wrong.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3(a) and caption; SI p. 1 list
- **Would settle it:** Correcting the Fig. 3 caption and the SI list.

### C-02: Two-fold dominant at low field, higher-order components at high field

**Check.** Fig. 3(b)-(m) and Fig. S4(a),(b) show both a 180°-periodic and a 90°-periodic component. At 4 K the low-field pattern is mainly two-fold and lobes at 0°/180° grow with field; at 2 K the 2-3 T pattern already has a sizeable four-fold part (C4 ≈ −0.07 vs C2 ≈ −0.09 to −0.13 mΩ cm, Fig. S4(c)). As an observation of the components, the claim holds. Whether the two-fold component is intrinsic is a separate matter (see the symmetry note above, C-07 and E-06).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Eq. (2) fits the data well over the whole field range

**Claim (verbatim).** "The solid lines in Figs. S4(a) and (b) [35] show that this expression reproduces the experimental data reasonably well over the entire field range." (III.C, p. 5)

**Internal evidence.** At 4 K and at 2 K up to 4 T the fits in Fig. S4 follow the data closely. At 2 K, 5-9 T, they miss systematically: at 9 T the data have notched maxima at 90°/270° and sharp extra peaks near 0°/180° (about 4.35 mΩ cm) with flat shoulders near 135°-160°, none of which a cos 2θ + cos 4θ form can follow; at 5 T the data are flat near 0°-45° where the fit dips. Residuals are not shown. Whether ϕ2 and ϕ4 were free or fixed is not stated, and C2, C4 have no uncertainties (P-31). Eq. (2) is written for Δρ/ρ0 (dimensionless), but C2 and C4 are plotted in mΩ cm.

**Literature.** None cited.

**Alternatives.** Higher harmonics (six- and eight-fold) at 2 K high fields, as the sharp features suggest.

**Standard practice.** Residuals, stated constraints on the phases, and uncertainties for C2 and C4 (T-MODEL-FITTING 4, 6, 7).

**Strongest reading.** Eq. (2) describes the data at 4 K and at 2 K up to about 4 T; at 2 K above 4 T it captures only the leading harmonics.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4(a)
- **Would settle it:** Showing residuals and adding higher harmonics, with the phases' treatment stated.

### C-04: C4 changes sign near 4 T at 2 K (four-fold part of the sentence)

**Claim (verbatim).** "At 2 K, the two-fold component and four-fold component exhibits a pronounced evolution with magnetic field. In particular, both component changes sign around 4 T" (III.C, p. 5; abstract: "both of which change sign near magnetic field of 4 T at 2 K"). This block judges the four-fold part; the two-fold part is C-09 (split in Phase 7, because the two parts take different verdicts).

**Internal evidence.** Fig. S4(c), the figure the text cites, plots C4 (left axis) and C2 (right axis) at 2 K. C4 goes from about −0.07 mΩ cm (2-3 T) through about 0 (4 T) to +0.24 mΩ cm (9 T): a sign change near 4 T, consistent with the four-fold maxima moving from about 45° to 0°/90° in Fig. 3(b)-(g). Sec. IV states "the sign reversal of the four-fold contribution around 4 T". Whether a sign change of C4 is defined at all depends on the phase ϕ4 being fixed, which is not stated; the 45° shift of the four-fold maxima supports a genuine sign change if ϕ4 = 0.

**Literature.** Not applicable.

**Alternatives.** None for the observation itself; its interpretation is C-06 to C-08.

**Standard practice.** Uncertainties on C4 and the treatment of ϕ4 should be given (P-3, P-13, P-31); they are not, but the change from about −0.07 to +0.24 mΩ cm is large compared with the scatter of the points.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-09: C2 changes sign near 4 T at 2 K (two-fold part of the sentence)

**Claim (verbatim).** "At 2 K, the two-fold component and four-fold component exhibits a pronounced evolution with magnetic field. In particular, both component changes sign around 4 T" (III.C, p. 5; abstract: "both of which change sign near magnetic field of 4 T at 2 K"). This block judges the two-fold part (split from C-04 in Phase 7).

**Internal evidence.** In Fig. S4(c), C2 takes the values about −0.085, −0.125, −0.12, −0.14, −0.145, −0.143 mΩ cm at 2, 3, 4, 5, 7, 9 T: negative at every field, with its right-hand axis running from −0.08 to −0.15 and no zero. The polar plots agree: at every field from 2 to 9 T the 2 K pattern has its larger lobe along θ = 90° rather than 0° (Fig. 3(b)-(g)). Sec. IV mentions only "the sign reversal of the four-fold contribution", so the paper is internally inconsistent.

**Literature.** Not applicable.

**Alternatives.** None: the paper's own figure shows no sign change of C2.

**Standard practice.** Consistent statements across abstract, text and figure; uncertainties on C2 (P-3, P-13, P-31).

**Strongest reading.** The two-fold component stays negative at all fields at 2 K; only its magnitude grows, from about 0.085 to 0.145 mΩ cm, mostly between 2 and 3 T.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S4(c); Fig. 3(b)-(g); Sec. IV p. 9 ("sign reversal of the four-fold contribution")
- **Would settle it:** A table of C2 and C4 with uncertainties at 2 K, and correction of the abstract and Sec. III.C.

### C-05: At 4 K, C4 positive at all fields

**Check.** Fig. S4(d) shows C4 rising from about +0.06 to +0.31 mΩ cm between 2.4 and 9 T with no sign change, as stated; Fig. 3(o) agrees.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: Same field scale in MR and AMR implies an intimate connection

**Claim (verbatim).** "Remarkably, this field coincides with the field above which the magnetoresistance starts to follow and upward trend from its maximum magnitude. The recurrence of the same characteristic field scale ... points to an intimate connection between the anisotropic transport properties and the field-dependent evolution of the electronic state." (III.C, p. 5)

**Internal evidence.** At 2 K, the C4 zero crossing (about 4 T, Fig. S4(c)) and the TMR minimum (about 4 T, Fig. 2(b)) coincide. At 4 K, however, the TMR has the same minimum near 4 T (Fig. 2(b): the 2 K and 4 K curves almost overlap), but C4 does not change sign (Fig. S4(d)) and C2 keeps its sign at both temperatures. The coincidence is therefore found at one temperature only, out of the two at which AMR was measured, and with one of the two components. The LMR turns up nearer 3 T at 2 K (Fig. 2(c)). With two coarse field grids (2, 3, 4, 5, 7, 9 T), "the same field" is a coincidence within about ±1 T.

**Literature.** None cited.

**Alternatives.** (1) The TMR minimum has an ordinary explanation (saturation of the negative magnetic MR and growth of positive orbital MR; see B-07), and the four-fold AMR at 2 K could change through the field-driven change of the Dy moment configuration (AFM to polarized near 3 T, A-09) without a band change. (2) The two-fold component is forbidden by cubic symmetry in this geometry (note at top) and must come from sample shape, current distribution, misorientation or strain; its field dependence is then not evidence about the electronic state. A demagnetizing-field difference between B along [001] and [100] is one candidate (μ0M ≈ 1 T at 6 μB/f.u., recomputed with a ≈ 6.5 Å; C-007), though it would predict a C2 sign change at the TMR minimum, which is not seen, so the source of C2 remains open. Nothing in the paper tests either alternative.

**Standard practice.** A control in which the claimed connection should be absent (e.g. AMR at T well above T_N) and the same field scale at several temperatures (P-6, P-7, P-8).

**Strongest reading.** At 2 K the four-fold AMR changes sign near the field of the TMR minimum; at 4 K the TMR minimum persists without the AMR sign change, so the two are not shown to be linked.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-09
- **Basis:** paper: Fig. 2(b) (2 K and 4 K); Fig. S4(c),(d); Fig. 1(d) inset; C-007
- **Would settle it:** AMR and MR at several temperatures between 2 and 10 K on the same crystal, showing whether the C4 sign change tracks the MR minimum, plus AMR on a second crystal of different shape.

### C-07: Field-induced change of the electronic structure near the AFM to spin-polarized crossover

**Claim (verbatim).** "suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime." (Abstract; IV p. 9; V p. 10: "An additional feature appears near 4 T in the AFM state")

**Internal evidence.** The evidence offered is C-04, C-09 and C-06. C-04 (the C4 sign change) stands; C-09 (the C2 sign change) is contradicted. The AFM state at 2 K is suppressed above about 3 T (Fig. 1(d) inset), so "near 4 T in the AFM state" (Sec. V) conflicts with the paper's own heat capacity; the abstract's "near the crossover" is closer to the data. The MR feature near 4 T is also present at 4 K, above T_N (Fig. 2(b)), so it is not tied to the AFM crossover. No band-structure quantity is measured as a function of field (no quantum oscillations, no field-dependent Hall density shown).

**Literature.** None cited for this inference.

**Alternatives.** Field-induced reorientation and polarization of the Dy moments changes magnetic scattering and its anisotropy (through the 4f quadrupole and CEF), which alters AMR without any change of the band structure. The two-fold AMR is extrinsic by symmetry (note at top). Nothing in the paper excludes these.

**Standard practice.** A measurement that distinguishes a band change from a scattering change, such as quantum oscillations or carrier densities from constrained Hall fits as a function of field (P-7, P-29, P-30, P-32).

**Strongest reading.** At 2 K the four-fold AMR changes sign near 4 T, close to the field where the AFM order is suppressed; this is consistent with a field-driven change in the magnetic state, and a change of the electronic structure is one possible but untested reading.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-09, C-06
- **Basis:** paper: Fig. 1(d) inset; Fig. 2(b); Fig. S4(c),(d)
- **Would settle it:** Shubnikov-de Haas or Hall-density measurements across 3-5 T at 2 K compared with 4-10 K.

### C-08: The common field indicates Fermi-surface reconstruction

**Claim (verbatim).** "The fact that the same characteristic field appears in two independent transport measurements suggests that another mechanism likely the reconstruction of Fermi surface becomes important in this field range." (V, p. 10)

**Internal evidence.** Rests on C-06 (not shown to be a linked field scale) and B-12 (Hall fits that do not establish reconstruction). MR and AMR are not independent measurements in the sense of independent physics: both are ρ_xx of the same crystal at the same fields, and the TMR is the θ = 0° cut of the AMR.

**Literature.** None cited.

**Alternatives.** As for B-07 and C-07: saturation of magnetic scattering plus orbital MR; field-driven change of the 4f configuration.

**Standard practice.** Fermi-surface reconstruction is demonstrated by quantum oscillations, ARPES, or robust carrier-density changes (P-7, P-8).

**Strongest reading.** A field scale near 4 T appears in ρ_xx at 2 K; its origin is not identified.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-06, B-12
- **Basis:** paper: Fig. 2(b); Fig. S4(c),(d); S3
- **Would settle it:** Quantum oscillations above and below 4 T at 2 K showing a change in frequencies.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate (9 claims after the Phase 7 split of C-04)
- Claims that other groups depend on: C-02 (E-06), C-06 and C-08 (F-02)
- Registry changes made in this phase: none. In Phase 7, C-04 was split into C-04 (C4, Supported) and C-09 (C2, Contradicted), and the severities of C-06, C-07, C-08 and C-09 were set to Critical (see 07_verification.md).
