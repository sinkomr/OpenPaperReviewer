# Group E: Interaction scales, comparison and significance

### E-01: Dipolar scales

**Claim (verbatim).** "the estimated dipolar scales ED /kB (∝ µ2sat /r3 ) are approximately 18.1 and 248 mK, respectively." (Sec. III D, p. 8)

**Internal evidence.** Recomputed with E = mu0 (M_sat mu_B)^2 / (4 pi r^3): 18.0 and 248 mK, matching the paper. The cited work [40] uses a different prescription (2 mu_eff^2 with the free-ion moment) [C-007], which gives about 0.22 K (Yb) and 0.69 K (Gd), roughly 12 and 3 times the quoted values (computed here), so "following Ref. [40]" is only approximate.

**Literature.** [C-007].

**Alternatives.** Prefactor, moment convention and lattice sum change the scale.

**Standard practice.** P-4, P-14.

**Strongest reading.** 18 and 248 mK as nearest-neighbor mu_sat^2/r^3 scales.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III D; C-007
- **Would settle it:** State the formula and prefactor.
- **Summary:** Arithmetic is right; the formula differs from the cited one.

### E-02: Yb near interaction limit

**Check.** The measured zero-field scale (gap 0.19 K) is about ten times the dipolar estimate, so closeness of 30 mK to 18 mK is not the test; an internal-field estimate from the 0.19 K gap also lands near 27 mK. That an interaction scale limits the minimum is plausible; that it is the 18 mK dipolar one is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III D, Fig. 3(a)
- **Would settle it:** Isentropes from corrected entropy curves.
- **Summary:** An interaction limit is plausible, but the dipolar number is not its test.

### E-03: Thermodynamic analysis explains ADR

**Claim (verbatim).** "thermodynamic analysis based on magnetic entropy and interaction scales accounts for the distinct ADR performance of the two compounds." (Abstract)

**Internal evidence.** The qualitative contrast is in the data: the Gd zero-field specific heat peaks near 0.4 K and releases 11.75 J/(mol K) above 0.17 K, against a Yb anomaly at or below 0.08 K with 1.47. The quantitative analysis that the abstract refers to (entropy curves, ΔS_M, calculated minima) is wrong (C-09, C-11), and the Gd interaction argument rests on theta (B-07).

**Literature.** No outside source needed.

**Alternatives.** Ordinary paramagnet thermodynamics with S = 1/2 versus 7/2 and different internal fields explains the contrast.

**Standard practice.** P-7, P-10.

**Strongest reading.** Gd has a larger low-temperature interaction or splitting scale and a larger entropy reservoir than Yb, which fits its higher minimum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-09, C-11
- **Basis:** paper: Fig. 3, Fig. 4
- **Would settle it:** Corrected entropy analysis that predicts both minima from measured C(T, H).
- **Summary:** Only the qualitative contrast survives; the quantitative analysis is flawed.

### E-04: Correlation of temperature, entropy, scale

**Claim (verbatim).** "our results establish a clear correlation between the attainable cooling temperature, magnetic entropy, and interaction scale in rare-earth ADR materials." (Conclusion, p. 9)

**Internal evidence.** Two compounds give two points. The interaction scales used are the dipolar estimate and a contradicted theta, and no functional relation or third material is tested.

**Literature.** Trade-off between entropy density and ordering scale is already discussed in the Yb borate work [C-003].

**Alternatives.** Spin size and single-ion properties differ along with interaction scale, so they are not separated.

**Standard practice.** P-11, P-16.

**Strongest reading.** The pair illustrates the known trade-off between entropy and minimum temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Sec. IV
- **Would settle it:** A series of compounds with quantified scales and corrected entropies.
- **Summary:** Two materials illustrate, but do not establish, a correlation.

### E-05: Volumetric entropy comparison

**Check.** Recomputed from crystal data: Yb 5.18 nm^-3 and 49.6 mJ/(K cm3); Gd 5.08 nm^-3 and 146 (the paper uses 5.0 and 144). Literature entries agree with Tokiwa, Arjun, Klinger and Jesche [C-003 to C-006] within rounding (Klinger lists 139 for KBaGd(BO3)2 against 192 used here). These are ground-multiplet capacities, not entropy usable from 2 K and 6 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table V; C-003; C-004; C-005; C-006
- **Summary:** Arithmetic and checked literature values agree.

### E-06: Anhydrous framework

**Check.** The formula contains no water and the powders are calcined in air at 880-980 °C. The robustness that the paper attaches to the same phrase is judged under E-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Summary:** Composition and synthesis show an anhydrous compound.

### E-07: Chemically robust platform

**Claim (verbatim).** "These results identify K3 Ln(PO4 )2 as a chemically robust platform for rare-earth-tunable solid-state ADR." (Abstract)

**Internal evidence.** No stability test is reported: no exposure to air, humidity, vacuum or thermal cycling, and no repeat diffraction after the ADR runs. Synthesis in air shows thermal stability during calcination, not long-term inertness; handling of the starting mixtures in a glovebox is described.

**Literature.** The structure report [31] notes the "hygroscopic nature of many of the double phosphates" in this family, with crystal degradation for the Er, Dy, Sm and Y members; it reports nothing of the kind for Yb or Gd [C-010]. Comparable work states stability on exposure to air and heating for its own compound [C-003].

**Alternatives.** Alkali-rich phosphates could take up moisture; nothing in the paper excludes it.

**Standard practice.** P-11.

**Strongest reading.** An anhydrous phosphate platform that demagnetizes to the stated temperatures; its chemical robustness is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. II, III D, IV; C-010
- **Would settle it:** XRD and ADR performance after air and vacuum exposure and thermal cycling.
- **Summary:** Platform stands; "chemically robust" has no stability measurement.

### E-08: Applications in ADR stages

**Check.** Access to about 30 mK rests on one reading with no uncertainty (D-01), 0.2 mK below the "30 mK" line. Suitability of Gd as a precooling stage is a proposal; no multistage test is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III D, Fig. 4
- **Would settle it:** A two-stage demonstration and calibrated thermometry.
- **Summary:** Plausible applications; no stage test, and sub-30 mK is marginal.

### E-09: Rb3Yb precedent

**Check.** The abstract of Guo et al. reports no long-range order down to 50 mK in Rb3Yb(PO4)2 [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The cited abstract states the absence of order to 50 mK.

## Group E summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
