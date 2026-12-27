# Phase 3: Group B, magnetization and anisotropy

### B-01: Out-of-plane easy axis

**Check.** Fig. 2(b) saturates within about 0.3 T at low temperature while Fig. 2(a) stays well below the OOP value at 4 T at every temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a,b)
- **Summary:** OOP saturates at low field; IP does not reach the OOP value by 4 T.

### B-02: Saturation moment

**Check.** The low-temperature plateau is 2.3 ± 0.05 µB/f.u.; 2.3/1.205 = 1.91. Sample mass, its uncertainty and any background subtraction are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Summary:** 2.3 µB per formula unit divided by 1.205 gives 1.9.

### B-03: Coercive field

**Claim (verbatim).** "The coercive field was determined to be approximately 300 Oe, indicating relatively soft magnetic behavior" (p. 7)

**Internal evidence.** Fig. 2(b) is too coarse to read 0.03 T. The measurement temperature is not stated.

**Literature.** The preprint of ref. [31] reports negligible coercivity for x = 0.202 and 0.223 crystals [C-003].

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Low-field loops with temperature stated.
- **Summary:** Evidence is in Fig. S4, not supplied, and no temperature is given.

### B-04: Itinerant origin of reduced moment

**Claim (verbatim).** "The difference suggests that the magnetic moments in the system are not fully localized, which is consistent with itinerant magnetism" (pp. 7–8)

**Internal evidence.** 1.9 µB against an assumed 3.0 µB ionic value. The mean Cr charge for Cr1.205Te2 with Te2− is +3.3, for which the spin-only value is about 2.7 µB.

**Literature.** Bigi et al. [C-004] report in Cr1+δTe2 (δ = 0.25–0.50) intercalant moments nearly perpendicular to the host-layer moments, which lowers the c-axis moment.

**Alternatives.** Non-collinear order (which the paper itself invokes for spin fluctuations), covalency. Metallicity does not select among them.

**Strongest reading.** The ordered c-axis moment is below the ionic value; itinerancy is one possible reason.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: p. 7
- **Would settle it:** Neutron diffraction, or XMCD with a paramagnetic-state Curie–Weiss moment.
- **Summary:** A reduced ordered moment can also come from canted or antiparallel Cr sublattices, which are not excluded.

### B-05: Curie temperature

**Check.** M(T), ρ(T) and AC χ agree near 226 K. How T_C was defined and its uncertainty are not stated. The preprint of ref. [31] reports 172 K for x = 0.202 crystals grown by a different method [C-003]; see F-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c,d,e)
- **Summary:** Three probes show a transition near 226 K.

### B-06: ZFC approaches zero

**Claim (verbatim).** "the ZFC magnetization progressively decreases and approaches nearly zero" (p. 8; Fig. 2(c))

**Internal evidence.** In Fig. 2(c), axis from 0 to 10 ×10⁻³ emu, the ZFC curve ends at 3.5 ± 0.2 and the FC curve at 9.7 ± 0.2; the ratio is 0.36.

**Alternatives.** None: the figure is read directly.

**Strongest reading.** ZFC falls on cooling to about one third of the FC value at 2 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** Correct the sentence, or show the data in which ZFC approaches zero.
- **Summary:** ZFC at 2 K is about 3.5 against FC 9.7 (10^-3 emu), over a third of FC.

### B-07: Compensated metastable state

**Claim (verbatim).** "the persistence of a nearly compensated magnetic state under applied field suggests the existence of metastable and non-uniform spin configurations" (p. 8)

**Internal evidence.** The premise fails (B-06). The argument that 500 Oe exceeds the 300 Oe coercive field assumes that coercivity, whose temperature is not stated, holds down to 2 K, and ignores demagnetization.

**Alternatives.** Thermally activated domain-wall pinning with coercivity rising on cooling gives the same smooth ZFC curve. Nothing excludes it.

**Strongest reading.** The sample is history dependent below T_C at 500 Oe.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-06
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** M(H) loops and coercivity from 2 to 226 K, and ZFC/FC at several fields.
- **Summary:** There is no nearly compensated state, and domain pinning explains a ZFC deficit.

### B-08: Bifurcation onset at 170 K

**Claim (verbatim).** "This bifurcation effect becomes pronounced below approximately 170 K. The onset of this bifurcation coincides with the temperature range in which LTEM measurements reveal the formation of magnetic skyrmions" (p. 8)

**Internal evidence.** FC − ZFC in Fig. 2(c), read from pixel positions (10^-3 emu, ±0.1): about 0.34 at 200 K, 0.28 at 170–180 K, 0.37 at 150 K, 0.8 at 100 K, 1.8 at 50 K. The growth below about 160–170 K is real but gradual, with no sharp onset; a small splitting already exists up to T_C. LTEM first shows textures at 215 K (p. 10), and zero-field cooling gives only stripes.

**Alternatives.** Smooth growth of pinning on cooling.

**Strongest reading.** The ZFC–FC difference grows on cooling below roughly 170 K. A link to skyrmion formation is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); Fig. 3(c)
- **Would settle it:** Plot FC − ZFC against temperature with a stated onset criterion.
- **Summary:** The splitting does grow below about 170 K, but gradually; its link to skyrmions, imaged from 215 K under field, is not shown.

### B-09: Skyrmions formed on zero-field cooling

**Claim (verbatim).** "Once these skyrmion states are formed during zero-field cooling, they require fields larger than 500 Oe to fully polarize, thereby producing the observed bifurcation." (p. 8)

**Internal evidence.** Page 10: when cooled without field "the system only exhibits stripe-like domains"; skyrmions need a field applied during cooling. Fig. 3(b) shows stripes at 120 K, 0 Oe.

**Alternatives.** Pinned stripe domains explain a low ZFC moment without skyrmions.

**Strongest reading.** The ZFC state is a multidomain stripe state.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10; Fig. 3(b)
- **Would settle it:** LTEM of a zero-field-cooled lamella warmed in 500 Oe, matching the magnetometry protocol.
- **Summary:** The paper's own zero-field-cooled LTEM shows only stripe domains, no skyrmions.

### B-10: Anisotropy field above 7 T

**Claim (verbatim).** "The in-plane (hard-axis) magnetization curves indicate a large anisotropy field exceeding 7 T across the measured temperature range" (p. 12; Fig. 2(a))

**Internal evidence.** Fig. 2(a) is plotted to about ±4 T, although Sec. V.D states sweeps to 7 T; the higher-field data are not shown. A uniaxial hard axis with coherent rotation gives M = Ms·H/Hk below Hk. At 200 K (Ms ≈ 1.8 µB/f.u.) and Hk = 7 T this predicts 0.39 µB/f.u. at 1.5 T; the plot shows about 1.05. At 100 K (nearly linear, about 0.8 at 2 T) a value of several tesla is compatible.

**Alternatives.** Misalignment, canted intercalant moments or a second phase could bend the curve; then a single Hk is not defined.

**Standard practice.** Stated fit or area method on data reaching saturation (P-28).

**Strongest reading.** The in-plane moment stays below the out-of-plane moment to 4 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** In-plane M(H) to saturation, or torque magnetometry, at several temperatures.
- **Summary:** Curves stop near 4 T, no extrapolation is shown, and the 200 K shape does not fit a single hard axis with that field.

### B-11: Ku independent of temperature

**Claim (verbatim).** "indicating the intrinsic anisotropy energy, Ku, remains constant in this temperature range" (p. 12)

**Internal evidence.** The paper uses Ku ≈ ½µ0MsHk and states Ms rises from 1.5 to 1.96 µB/Cr between 200 and 100 K. A constant Hk would then raise Ku by 31%. The IP curves at 100 and 200 K also differ strongly (0.8 against 1.15 µB/f.u. at 2 T).

**Alternatives.** Ku may rise on cooling, as is usual for a ferromagnet.

**Strongest reading.** Not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); p. 12
- **Would settle it:** Ku(T) from the area method or torque at several temperatures.
- **Summary:** Ku is not extracted at any two temperatures, and with the paper's formula a constant Hk and a 31% larger Ms would raise Ku.

### B-12: Anisotropy comparable to dipolar energy

**Claim (verbatim).** "yields Ku ∼ 10^6 J/m3. This places the system in a regime where anisotropy and dipolar energies are comparable" (p. 12)

**Internal evidence.** Recomputed: V = 632.7 Å³, 9.64 Cr per cell, 2.0 µB/Cr gives Ms = 2.83×10⁵ A/m. ½µ0Ms² = 5.0×10⁴ J/m³. With µ0Hk = 7.5 T, ½MsBk = 1.06×10⁶ J/m³, reproducing Ku. The ratio Ku/(½µ0Ms²) is about 21. Even with Hk = 1.5 T at 200 K (B-10) it is about 6.

**Strongest reading.** With the stated values the film is strongly in the perpendicular-anisotropy regime; stripes and bubbles occur there too.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 12
- **Would settle it:** Restate the regime with Q = Ku/(½µ0Ms²), using a measured Ku.
- **Summary:** The paper's own numbers give Ku about twenty times the dipolar energy density.

### B-13: Ms growth and 70% dipolar increase

**Check.** At 200 K about 1.8 µB/f.u. = 1.5 µB/Cr; (1.96/1.5)² = 1.71. The stated 100 K value is slightly above the 1.9 quoted on p. 7, within reading error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Summary:** Values match the plot and (1.96/1.5)^2 = 1.71.

### B-14: Keff reduction drives balance

**Claim (verbatim).** "Consequently, the effective anisotropy Keff = Ku − 1/2 µ0Ms2 is reduced at lower temperatures, shifting the balance of interactions towards dipolar contributions." (p. 12)

**Internal evidence.** ½µ0Ms² goes from 2.8×10⁴ J/m³ (1.5 µB/Cr) to 4.8×10⁴ J/m³ (1.96 µB/Cr), a change of 2×10⁴ J/m³ against Ku ≈ 10⁶ J/m³.

**Alternatives.** Temperature dependence of Ku or exchange stiffness, or the fall of H/Ms at fixed applied field on cooling.

**Strongest reading.** The dipolar energy density grows on cooling; its effect on Keff is negligible at the stated Ku.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 12
- **Would settle it:** Measured Ku(T) and A(T), giving wall energy and characteristic length l = σ/(µ0Ms²) at each temperature.
- **Summary:** The change in the dipolar term is about 2% of Ku, so Keff barely changes unless Ku does, and Ku was not measured.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 5 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-05, B-12, B-14
- Registry changes made in this phase: none
