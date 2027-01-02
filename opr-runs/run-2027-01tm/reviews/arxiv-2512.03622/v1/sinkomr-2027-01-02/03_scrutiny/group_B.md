# 03 Scrutiny, group B: Optics, band alignment and phase diagram

### B-01: A-A region reproduces known FM and FCI behaviour

**Claim (verbatim).** "The dispersion of the ν=1 and 2/3 states agrees with expected Chern number C= 1 and 2/3, according to the Streda formula" (p.3-4; ED Fig. 3c,d)

**Internal evidence.** The PL feature at ν = 1 is visible. Over 0-5 T the 2/3 line moves only about 0.03 in ν while the PL features near 2/3 are several times wider; the derivative map is dominated by vertical structure of similar strength elsewhere. No fitted slope or uncertainty is given.

**Literature.** FCI at ν = 2/3 in ~3.7° tMoTe2 is established [C-001, C-002].

**Alternatives.** C = 1 or C = 0 at 2/3 would differ by about 0.01-0.02 in ν at 5 T, within the feature width.

**Standard practice.** A fitted slope with uncertainty (P-25). (P-6, P-25)

**Strongest reading.** The A-A region shows ferromagnetism at 1, 2/3 and 1/2 and features consistent with an FCI at 2/3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 3c,d
- **Would settle it:** Fitted Streda slopes with errors, or transport on the A-A region.
- **Summary:** ν = 1 follows its line; C = 2/3 is not resolved from the PL map.

### B-02: A-AB magnetic response differs

**Check.** Fig. 1f shows weak MCD near 2/3 and a faint maximum near 1/2, unlike Fig. 1e; ED Fig. 4a (at ν = 0.7) shows A-A hysteresis and none in A-AB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; ED Fig. 4a
- **Summary:** Maps show the contrast; the line scan is at 0.7 rather than 2/3.

### B-03: Contrast reflects the B layer

**Claim (verbatim).** "the sharp contrast in their magnetic response reflects that the low-energy physics in the first moiré band is significantly affected by the nearby B layer" (p.4)

**Internal evidence.** Both regions come from one flake and gate stack (ED Fig. 1), and the difference is large.

**Literature.** DFT in [C-005] also finds that an added B layer splits the A-A valence bands.

**Alternatives.** Local disorder, strain or angle difference between the two optical spots. A single spot per region does not exclude these, but the asymmetry in E expected from the added layer argues for the layer.

**Standard practice.** Several spots per region would make this firmer; optional. (P-6, P-8)

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e,f
- **Summary:** Same-chip comparison; the region with the extra layer behaves differently.

### B-04: B band is remote

**Claim (verbatim).** "the higher-energy band from the B layer acts as a remote band for the first moiré band" (p.3; Fig. 1c,d)

**Internal evidence.** Fig. 1d places the B-layer maximum below the A-A top band; Fig. 2 shows a finite threshold field before holes enter B.

**Literature.** [C-005] finds the top isolated K-valley bands of A-AB come from the two A layers with negligible B contribution. It also finds a Γ-valley band from A2 and B layers about 20 meV below, with about 5 meV direct gap at 3.89°, which the paper's DFT discussion and K-valley model do not address.

**Alternatives.** A Γ-valley band close to the first K band could also act as a remote band.

**Standard practice.** DFT settings are not given (optional for this claim).

**Strongest reading.** The claim as written; the Γ-valley band is a caveat for the model in group D.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Fig. 2; C-005
- **Summary:** DFT and the gate-field phase diagram agree for the K-valley bands.

### B-05: Layer-transfer phase diagram

**Claim (verbatim).** "This boundary (denoted by the red solid line in Fig. 2c) corresponds to the threshold of E-field (Ec) above which the holes start to transfer from the A-A bilayer to the B layer." (p.4; Fig. 2a-c)

**Internal evidence.** Three independent signatures agree: the Rxx step at low field, the change from vertical to diagonal Landau stripes at 10 T, and the reflectance contrast boundaries. The wording 'above' is sign-inverted: transfer occurs at fields more negative than the boundary.

**Literature.** Method standard for layer-polarized moiré devices.

**Alternatives.** None that fits all three signatures.

**Standard practice.** Adequate. (P-13)

**Strongest reading.** The claim, read as the threshold beyond which transfer occurs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b,d,e
- **Summary:** Transport boundary, Landau-level slopes and exciton features agree.

### B-06: Charge-transfer gaps

**Claim (verbatim).** "Therefore, we estimate ΔC(1/2)≈8 meV, ΔC(2/3)≈6 meV and ΔC(1)≈3 meV." (p.5)

**Internal evidence.** With De = 0.16 e·nm, 8, 6 and 3 meV correspond to thresholds of about 50, 38 and 19 mV/nm, consistent with the boundaries in Fig. 2d,e to within roughly 25%. No uncertainties; they assume the gap closes linearly from E = 0 after offset removal.

**Literature.** Standard electrostatic estimate.

**Alternatives.** Interaction-driven shifts of the boundary with filling.

**Standard practice.** State the thresholds used and an uncertainty (optional). (P-3, P-4)

**Strongest reading.** Order-of-magnitude gaps of a few meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, ED Fig. 5
- **Summary:** Values follow from De and the boundary fields; no uncertainties are given.

### B-07: Heavier first moiré band

**Check.** ED Fig. 6c (5 T) shows oscillations only where B carriers are present. A heavier mass is the expected reading; a shorter scattering time in the moiré band would give the same and is not separated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 6c
- **Summary:** Consistent with a flat band; disorder could also contribute.

### B-08: States lie in the first moiré band

**Claim (verbatim).** "these TEC states emerge within the first moiré valence band prior to any charge transfer to the B layer" (Abstract; p.5-7)

**Internal evidence.** The 1/2 and 0.53 cuts, at −5.7 and −7.4 mV/nm, lie inside the A1+A2 window of Fig. 2e (about +3 to −25 mV/nm at ν = 1/2). The 2/3 cut, at +9.7 mV/nm, has no optical boundary at that filling; it lies inside the window of the schematic Fig. 2c, between the ν = 1 (about +50 to −12) and ν = 1/2 values. This judges only where the features occur, not whether they are TECs (C-02, C-03).

**Literature.** Consistent with [C-005].

**Alternatives.** Partial B occupation near a boundary; the optical boundaries are measured at 1.6 K at a separate spot.

**Standard practice.** Adequate. (P-13)

**Strongest reading.** The claim as to location of the features.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,e; Fig. 3
- **Summary:** The fields used lie in the A1+A2 region.

## Group B summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-08
- Registry changes made in this phase: none
