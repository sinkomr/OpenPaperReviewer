# Phase 3: Group C, Superconductivity

### C-01: Tc does not change

**Claim (verbatim).** "Low-temperature resistivity measurements show virtually no change Tc with pressure" (Introduction, p. 1; Fig. 4)

**Internal evidence.** Zero-field midpoints from the plotted curves are 0.97 and 0.955 K, a change of −0.015 K against a 10-90 % width of up to 0.18 K.

**Literature.** Ref. [18] reports dTc/dP = +0.044 K/GPa, that is +0.09 K over this range [C-001]. It is a different, metallic sample.

**Alternatives.** A thermometry offset between cool-downs is not discussed; it would have to cancel a real shift.

**Standard practice.** Two pressures only are shown at low T.

**Strongest reading.** The midpoint Tc is the same to within a few hundredths of a kelvin at 0 and 2.08 GPa.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); C-001
- **Summary:** Midpoints differ by about 0.015 K.

### C-02: The transition broadens

**Check.** The zero-field 10-90 % width grows from 0.09 to 0.18 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** The width doubles.

### C-03: Hc2(0) falls from 2.24 to 1.39 T

**Claim (verbatim).** "Extrapolating to 0 K yields Hc2 (0) = 2.24 T at 0 GPa and Hc2 (0) = 1.39 T at 2.08 GPa, showing a considerable suppression of the upper critical field under pressure." (Sec. III, p. 3, Fig. 4(b); abstract)

**Internal evidence.** The midpoints at 0.5 T move from 0.71 to 0.64 K with equal zero-field Tc, so the suppression is visible without any fit. Linear fits give 2.27 and 1.39 T from my midpoints. The 1 T point at 2.08 GPa is an extrapolation; dropping it gives about 1.5 T, a 33 % rather than 38 % reduction. No uncertainty is quoted. The text says the field is in-plane 'with the current'; the sketch shows it in-plane and perpendicular.

**Literature.** Ambient 2.24 T agrees with the in-plane 2.2 T of ref. [8], which is above the 1.5 T of ref. [3] and attributed there to surface superconductivity [C-004, C-002]. Ref. [18] saw Hc2 rise with pressure [C-001].

**Alternatives.** Field misalignment between runs matters, since ref. [8] finds about 30 % lower Hc2 with field normal to the plane; the paper reports no remounting.

**Standard practice.** Quote uncertainties (P-2).

**Strongest reading.** In this geometry Hc2 is lower at 2.08 GPa by about a third.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-004
- **Summary:** The suppression is visible in the raw transitions; its size is 33-38 % with no quoted uncertainty.

### C-04: Coherence lengths

**Check.** ξ = sqrt(Φ0/2πHc2) with Φ0 = 2.07 × 10^-15 Wb gives 12.1 nm for 2.24 T and 15.4 nm for 1.39 T. The two values are interchanged. A larger Hc2 means a shorter ξ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III formula and Hc2 values
- **Would settle it:** Swap the values and redo C-05.
- **Summary:** The two values are swapped.

### C-05: Hc2 drop would need a heavier mass of 0.12 me

**Claim (verbatim).** "we find that the observed suppression of Hc2 would require m∗2.08 GPa ≈ 0.12 me , which is considerably larger than the mass obtained from the QOs." (Discussion, p. 5)

**Internal evidence.** With ξ² = ħ²/(2m*|α|) (the paper prints ħ, not ħ², under the root) and Hc2 ∝ 1/ξ², Hc2 ∝ m*|α|. At fixed α a lower Hc2 needs a lighter mass, by the factor 1.39/2.24 = 0.62: 0.047 me from the paper's 0.075, or 0.13 me from the 0.21 of B-04. The printed 0.12 = 0.075 × (15.4/12.1)² is what the swapped values of C-04 give. The clean-limit BCS estimate Hc2 ∝ (m* Tc/k_F)² also goes down with m*.

**Literature.** None cited.

**Alternatives.** Holding α fixed is itself an assumption.

**Standard practice.** Check the direction of the scaling (P-8).

**Strongest reading.** The measured mass does not change enough to account for the drop; that conclusion, which the passage draws on p. 5, survives.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; paper: p. 3
- **Would settle it:** Redo the estimate with the values in the right order.
- **Summary:** The scaling runs the other way: a lower Hc2 needs a mass smaller by 0.62, not 0.12 me; the measured mass still does not explain the drop.

### C-06: Hc2 drop fits more orbital pair breaking

**Claim (verbatim).** "On the other hand, we do observe a nearly 40% decrease in Hc2 , which is more in line with an increase in orbital pair-breaking." (Discussion, p. 5)

**Internal evidence.** The size, 38 %, follows from C-03. No calculation links it to scattering.

**Literature.** For nodeless order parameters, nonmagnetic scattering raises the Hc2 slope at Tc; with line nodes, which ref. [4] reports for YPtBi [C-010], the slope can fall, but in the d-wave case calculated this is pair breaking that also suppresses Tc [C-006].

**Alternatives.** Loss of surface-enhanced superconductivity (C-07), field alignment, or a changed band structure. Scattering with an unchanged Tc is not shown to give a 38 % drop.

**Standard practice.** Compare dHc2/dT and Tc with a disorder model (P-13).

**Strongest reading.** Hc2 falls while Tc does not; the mechanism is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-006
- **Would settle it:** Disorder-dependent Hc2 calculation for the proposed pairing state, or Hc2 with field normal to the surface at both pressures.
- **Summary:** No model shows that added scattering lowers Hc2 this much at unchanged Tc; for nodeless pairing it would raise it.

### C-07: Surface superconductivity suppressed by pressure

**Check.** Ref. [8] reports enhanced in-plane Hc2 and reads it as surface superconductivity [C-004]; the 2.08 GPa value (1.39 T) is near the 1.5 T of ref. [3]. The sentence is conditional on a suggestion the paper introduces with 'tempting', and no angle dependence under pressure is measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Hc2 anisotropy (in-plane against out-of-plane) at both pressures.
- **Summary:** A hypothesis consistent with the data but not tested.

### C-08: Contrast with earlier pressure study

**Check.** Ref. [18] reports Tc rising at 0.044 K/GPa and an unchanged transition width, with Bc2 curves moving up with pressure [C-001]. This work sees neither. The samples differ (metallic there, low-density here).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 4
- **Summary:** The contrast with ref. [18] is as stated.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: splits or merges, or none: none
