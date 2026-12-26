# Phase 3: Group F, Upper critical field

### F-01: Hc2 of PrNiO2 reaches 35 T

**Check.** The point at t = 0.60 is 35.1 T, about 2.5 times the Pauli value of 13-14 T. Raw high-field R(T,H) curves are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** 35 T is far above either Pauli value given.

### F-02: Pauli line value

**Claim (verbatim).** "The black dashed line represents the Pauli limit of PrNiO2 samples HP = 1.86 × T c,50% = 14.18 T." (Fig. 4 caption)

**Internal evidence.** Vector position of the dashed line: 13.2 T, which would mean Tc,50% = 7.1 K; 14.18 T means 7.6 K.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** P-12, P-13.

**Strongest reading.** HP is 13-14 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** State Tc,50% and redraw.
- **Summary:** The line is drawn at 13.2 T, not 14.18 T.

### F-03: Upturn from Pauli pair-breaking

**Claim (verbatim).** "the out-of-plane Hc2 is much smaller and shows a low-temperature upturn, possibly reflecting Pauli-paramagnetic pair-breaking effects [25]" (p.5)

**Internal evidence.** The upturn is visible. The perpendicular field reaches about 11 T, below the Pauli value.

**Literature.** Ref. [25] (preprint version) excludes an FFLO state and discusses interlayer coupling, spin-density-wave or multiband origins [C-013]. It does not attribute the upturn to Pauli pair-breaking, and states that "the spin paramagnetic effect is negligible when H k c (or much smaller than H k ab)".

**Alternatives.** Multiband superconductivity, weak links, rare-earth moments.

**Standard practice.** A model fit before naming a mechanism.

**Strongest reading.** An upturn is observed; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-013
- **Would settle it:** A two-band fit or other test of the upturn's origin.
- **Summary:** Pauli pair-breaking lowers Hc2, and the cited work does not attribute the upturn to it.

### F-04: Anisotropy 68

**Claim (verbatim).** "reaches approximately 68 near T c,50%" (p.5)

**Internal evidence.** From Fig. 4b (vector): t = 0.60: 35.1/2.9 = 12; 0.70: 29.4/2.0 = 14; 0.80: 22.9/1.3 = 17.5; 0.89: 13.5/0.49 = 28. A value near 68 needs points within a few per cent of Tc, where the fields are about 1 T or less. In 2D Ginzburg-Landau theory, Hc2 parallel goes as (1-t)^1/2 and perpendicular as (1-t), so gamma diverges as (1-t)^-1/2 and has no single value "near Tc". No uncertainty is given.

**Literature.** Comparison works quote about 6-10 near Tc [C-013].

**Alternatives.** Small errors in Tc move gamma strongly there.

**Standard practice.** P-21, P-3.

**Strongest reading.** gamma is at least 12-28 for t = 0.6-0.89.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** gamma against T/Tc with the temperature of the 68 value and its uncertainty.
- **Summary:** The ratio runs from 12 at T/Tc = 0.6 to tens only very close to Tc, so 68 depends on the point chosen.

### F-05: Much stronger anisotropy than the doped dome

**Claim (verbatim).** "is further distinguished by a remarkably stronger upper-critical-field anisotropy" (Abstract; Fig. 4b)

**Internal evidence.** Pr0.8Sr0.2NiO2 points in Fig. 4b give gamma = 1.8 (t = 0.59), 2.2 (0.74) and 3.3 (0.89); PrNiO2 gives 12, about 15 and 28. The contrast, a factor of about 7, does not depend on the near-Tc value of F-04.

**Literature.** The comparison data use the same 50 % criterion [C-010].

**Alternatives.** Different films and laboratories; granularity can lower the perpendicular field (the low-field broadening of Fig. 1c).

**Standard practice.** Same-laboratory comparison would be better (optional).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-010
- **Summary:** At equal reduced temperature the parent films are several times more anisotropic than the Pr0.8Sr0.2 data.

### F-06: Coherence length and comparison

**Claim (verbatim).** "the in-plane coherence length is extracted to be ξab (0) = 6.23 nm, larger than that reported for optimally doped IL-nickelates (ξab (0) = 2 − 4 nm) [7, 8, 26, 28]" (p.5)

**Internal evidence.** Phi0/(2 pi xi^2) = 8.5 T for xi = 6.23 nm, below the about 11 T measured at t = 0.16, so it comes from a near-Tc linear slope that is not described.

**Literature.** Ref. [7] reports 4.59 nm for La1-xCaxNiO2 at x = 0.23 [C-008], outside "2-4 nm"; ref. [26] reports 2.75 nm [C-015].

**Alternatives.** Not applicable.

**Standard practice.** P-3, P-7.

**Strongest reading.** xi_ab is larger than typical doped-film values of about 3-5 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; C-008
- **Would settle it:** State the fit range, Tc used and uncertainty.
- **Summary:** 6.23 nm exceeds the cited values, but one cited work gives 4.59 nm, and the fit range and uncertainty are absent.

### F-07: Superconducting thickness 3.56 nm

**Claim (verbatim).** "The analysis further yields an effective superconducting layer thickness of dsc = 3.56 nm" (p.5)

**Internal evidence.** The 2D-GL relation Hc2 parallel(0) = sqrt(12) Phi0/(2 pi xi d) with xi = 6.23 nm, d = 3.56 nm gives 51 T, consistent with 35 T at t = 0.6. Because paramagnetic effects only lower Hc2, an orbital thickness inferred this way is an upper bound.

**Literature.** Not applicable.

**Alternatives.** Spin-orbit scattering and Pauli limiting.

**Standard practice.** P-3. The paper itself says it is not a precise microscopic thickness.

**Strongest reading.** The superconducting layer is no thicker than the film; the number is indicative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p.5
- **Would settle it:** An angle dependence or a fit including paramagnetic and spin-orbit terms.
- **Summary:** The formula is orbital-only while the in-plane field is far above the Pauli value, so the thickness is model-dependent.

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05
- Registry changes made in this phase: none
