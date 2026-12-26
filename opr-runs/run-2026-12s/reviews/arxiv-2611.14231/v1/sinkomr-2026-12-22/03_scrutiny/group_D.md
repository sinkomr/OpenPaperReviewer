# Group D: Devices

### D-01: lift-off and FIB both work

**Check.** Fig. 5(a,b) shows a lift-off device (D1) and a FIB device (D2), both 15 µm, reaching zero resistance; a second stated lift-off device (D3, Fig. 5c, S16a) also superconducts, as do three further microbridges (D4-D6, Fig. 6; patterning route not stated). The claim is one of compatibility, that films survive either route, and this is shown. FIB rests on one device and lowers Tc by 6-8 K, which the paper reports; p. 10 says the comparison is meant to demonstrate compatibility and that relative influence needs more devices.

**Defence pass (Phase 7).** The earlier verdict (Partially Supported, Major: one device per route, not proof of compatibility) asked for yield, which the claim does not assert. p. 10 and Figs. 5-6 answer it: Supported, as feasibility and not as a yield or process-window statement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a-c, 6, p. 10
- **Summary:** Devices made by both routes superconduct, which shows feasibility, not yield.

### D-02: FIB device Tc lower by about 8 K

**Check.** From Fig. 5(b): half-height near 77 and 71 K (6 ± 2 K), onset of finite resistance near 60 and 52 K (8 ± 2 K). No Tc definition is given; the parent films' R(T) are not shown. The paper says more devices are needed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** State the criterion and measure the same film before and after FIB.
- **Summary:** Difference is 6-8 K depending on the criterion.

### D-03: a planar Josephson junction

**Claim (verbatim).** "We further translate these optimized films into micro-devices to assess fabrication-induced effects, via micro-bridges as well as a planar Josephson junction." (Abstract)

**Internal evidence.** D3 is a constriction about 1.5 µm long (width not stated). Evidence: R(T), and Ic(B) at 55 K with a smooth decline from 113.5 to about 104 µA carrying ripples of a few tenths of µA to about 1 µA. No Shapiro steps, no current-phase measure; V(I) at 55 K has no zero-voltage step (Fig. S16a). p. 11 concedes that identifying a Fraunhofer response needs more.

**Literature.** Constriction junctions behave as Josephson elements when bridge dimensions are comparable with ξ; above L ≈ 3.5 ξ the current-phase relation is multivalued [C-010]. ξ in the CuO2 plane of Bi-2212 is a few nm (recollection, not used for the verdict).

**Alternatives.** Flux-flow in a long constriction, accidental grain-boundary junctions in a multiphase film, or vortex entry with field can all modulate the voltage onset; none is excluded (P-6, P-22).

**Standard practice.** Shapiro steps or clear periodic modulation with a zero-voltage state (P-21).

**Strongest reading.** A patterned constriction whose V(I) changes weakly and non-monotonically with field.

**Defence pass (Phase 7).** The paper calls D3 'Dayem-bridge-like' (p. 10) and concedes that identifying a Fraunhofer response needs more (p. 11); Fig. S16a shows a zero-voltage state with a sharp step near 110 µA at 2 K. A step at one field and temperature does not show Josephson behaviour, no field dependence at 2 K is analysed, and the abstract calls the device a junction without reservation. Critical kept.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 5c,d, S16; C-010
- **Would settle it:** Microwave Shapiro steps at several frequencies on D3, and Ic(B) of an unconstricted control bridge.
- **Summary:** No signature separates the device from a long, inhomogeneous constriction.

### D-04: switching current at each field

**Claim (verbatim).** "the switching current Ic, defined as the current at which the device switches from the superconducting to the resistive state, was extracted at each field." (p. 10)

**Internal evidence.** The definition requires an abrupt change from zero voltage to resistive. At 55 K, V(I) rises smoothly from near zero current (Fig. S16a bottom); the V(I,B) map shows smooth contours. Only the 2 K trace shows a step. No voltage criterion or threshold is given.

**Literature.** None needed.

**Alternatives.** The plotted 'Ic' is probably a threshold or derivative feature, whose meaning is not defined.

**Standard practice.** State the criterion and show V(I) with the extracted points (P-2, P-21).

**Strongest reading.** Some feature of V(I) near 105-114 µA was tracked with field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10, Fig. S16a, Fig. 5d
- **Would settle it:** Publish the extraction criterion and raw V(I,B).
- **Summary:** The 55 K data show no switching from a superconducting state.

### D-05: reproducible 4 mT oscillations

**Claim (verbatim).** "The resulting Ic(B⊥) [Fig. 5 (d)] exhibits reproducible oscillations with a characteristic field period of approximately ∆B ≃ 4 mT" (p. 10)

**Internal evidence.** Reading Fig. 5(d): minima near −9.2, −3.0, +4.0, +9.2 mT (±0.3); side maxima near ±5 and ±10 mT. Spacings are about 5-7 mT on each side (central minima 7 mT apart, which for a Fraunhofer central lobe would mean a period of 3.5 mT). One sweep is shown, so reproducibility is not demonstrated.

**Literature.** None needed.

**Alternatives.** Vortex entry or hysteresis; no repeat or reverse sweep excludes them.

**Standard practice.** Repeated and both-direction sweeps (P-14).

**Strongest reading.** Weak symmetric ripples spaced about 5 mT.

**Defence pass (Phase 7).** The distances from the central maximum to the first minima (about 3.0 and 4.0 mT) are compatible with a scale near 4 mT; the successive minima further out are 5-6 mT apart, and there is one sweep. Verdict and severity kept.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d
- **Would settle it:** Repeat up and down sweeps over more periods.
- **Summary:** Features are about 5 mT apart and a single sweep is shown.

### D-06: active area smaller than the constriction

**Claim (verbatim).** "the measured ∼ 4 mT periodicity indicates that the electrically active weak-link area is smaller than the optically defined constriction area." (p. 11)

**Internal evidence.** Φ0/4 mT = 0.52 µm² is arithmetically right. The constriction's area is never given; the comparison is with a hypothetical 1 µm². A thin-film junction across a strip of width W ≪ Pearl length in perpendicular field has ΔB ≈ 1.84 Φ0/W², set by W alone [C-011]; e.g. 5 mT gives W ≈ 0.87 µm, with no 'active area' below the geometry implied.

**Literature.** Clem 2010 [C-011].

**Alternatives.** The period reflects strip geometry and screening, not a reduced area.

**Standard practice.** Use the planar thin-film relation and give W and λ (P-23).

**Strongest reading.** The ripple spacing sets a length scale of order 1 µm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-011; paper: Eqs. 2-4
- **Would settle it:** State W; compare with 1.84 Φ0/W².
- **Summary:** The bulk area relation is the wrong one and the area compared against is not stated.

### D-07: phase-coherent weak link at 55 K

**Claim (verbatim).** "The observation of a field-modulated switching current at temperatures as high as 55 K provides evidence for phase-coherent weak-link transport in the patterned sputtered BSCCO film" (p. 11)

**Internal evidence.** Rests on D-03, D-04. The ripples are symmetric about zero field and ride on a smooth background that dominates the modulation (about 8 % total).

**Literature.** As D-03 [C-010].

**Alternatives.** Vortex dynamics in a superconducting constriction also give field structure.

**Standard practice.** An interference or ac-Josephson test (P-21).

**Strongest reading.** A field-dependent, weakly structured current threshold exists at 55 K.

**Defence pass (Phase 7).** The wording is 'provides evidence', and p. 11 says an unambiguous identification needs more. The evidence offered still does not distinguish phase coherence from other field effects. Critical kept, confidence Medium.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-03, D-04
- **Basis:** paper: Figs. 5d, S16
- **Would settle it:** Shapiro steps at 55 K.
- **Summary:** Coherent interference is not distinguished from other field effects.

### D-08: size dependence

**Check.** Tc 68, 63, 60 K for 100, 50, 5 µm: an 8 K spread, as large as the FIB/lift-off difference the paper calls suppression, so 'largely stable' is loose. ΔTc (Fig. S17) is 7.14 (100 µm), 7.04 (50 µm), 13.34 K (5 µm): broadening appears only at 5 µm. One device per width (P-14, P-15).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. S17
- **Would settle it:** Several devices per width.
- **Summary:** Lower Tc and broader transition at 5 µm; no trend in width between 100 and 50 µm.

### D-09: two-month air stability

**Claim (verbatim).** "Importantly, we demonstrate their air-stability for extended periods of time (2 months)." (Abstract)

**Internal evidence.** Fig. 6(b): D4, R/R(120 K) on day 1 and day 60; the curves differ by about 1-2 K near the foot. Normalization hides any change of resistance. Storage conditions are not given. One 100 µm device; its patterning route is not stated (P-14).

**Literature.** None needed.

**Alternatives.** A wide device is the least sensitive to edge degradation; narrow or FIB devices were not retested.

**Standard practice.** Absolute R, storage conditions, and more than one device.

**Strongest reading.** One 100 µm device kept nearly the same normalized transition over 60 days.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Would settle it:** Absolute R(T) of narrow and FIB devices after 60 days in stated conditions.
- **Summary:** Shown for one wide device in normalized resistance.

### D-10: advantage over exfoliated devices

**Check.** No exfoliated device is measured and no source is cited; the films were not compared under equal exposure (P-5).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 12
- **Would settle it:** Cite or measure an exfoliated comparison.
- **Summary:** Comparison is asserted without data.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
