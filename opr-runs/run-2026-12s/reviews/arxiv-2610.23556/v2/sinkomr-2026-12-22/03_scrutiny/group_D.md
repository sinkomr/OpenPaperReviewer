# Phase 3: Group D, Neutron diffraction

### D-01: D10+ gain

**Check.** No D10 data are shown here. Ref. [6] reports a gain of about 2.5 on a different film and reflection [C-002]. The stated maximum of 160 counts/min differs by about 10 % from Fig. 5 (1775 per 10 min) and the Fig. 4 caption (5400 per 30 min).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** The paired (0 0 12) scans.
- **Summary:** The comparison scans are not shown; ref. [6] reports a similar gain.

### D-02: The four AFM models are eliminated

**Claim (verbatim).** "The absence of signal at (0 0 5/2) eliminates the model 4." (Sec. IV, p. 4 (with the three parallel bullets for models 2, 8, 6))

**Internal evidence.** The four scans of Fig. 4 show no peak at the half-integer positions, and the smallest drawn curve (150 counts) is about ten times the error bar (about ±12), so a peak of the drawn size would have been seen. Because both (1 0 1/2) and (1 0 5/2) were measured, a swap of the model 6 and 8 labels (C-05) does not by itself undo their elimination. Two things do limit it. The assumed moment is not stated, so the moment excluded is unknown: intensity scales as m², and a rough structure-factor estimate (assumption: λ = 2.36 Å, Lorentz factor, no absorption or footprint correction) puts Table I's in-plane values at m ≈ 2-4 µB depending on the reflection and z set, so an ordered moment of about 1 µB would give only roughly 10-45 counts above background, close to the noise. And the (0 0 5/2) points lie within about ±2 counts of 39 while their error bars are about ±10 and counting statistics at 39 counts give about ±6 (P-11); the paper states no processing that would produce this. The other three panels scatter about as expected.

**Literature.** None needed.

**Alternatives.** A smaller moment, short correlation along c (broad, weak peaks), or order with in-plane propagation (not modelled) would also give no sharp peak.

**Standard practice.** State the moment upper limit per model (P-14), counting times and raw data (P-6).

**Strongest reading.** Long-range (0, 0, 1/2)-type order of the four drawn patterns with moments comparable to the assumed (unstated) value is excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Table I, Fig. 3
- **Would settle it:** Upper limits on the ordered moment per model from refit of the raw scans with stated counting times.
- **Summary:** Nulls exclude large ordered moments; the excluded size is not stated and the predictions have errors.

### D-03: No other peaks on 00l

**Check.** Fig. 5 is flat at half-integer positions over l ≈ 0.8-5.8 and 6.3-7.2. It does not show l = 0-0.8, about 7.2-11.8, or the (0 0 6) peak the text cites (only its tail), so "except ... 0 0 6 and 0 0 12" rests partly on data not shown. No detection limit is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** The full scan including (0 0 6), with a stated limit.
- **Summary:** Flat over the ranges shown; parts of the line and the (0 0 6) peak are not shown.

### D-04: Most non-zero-Q antiferromagnetism ruled out

**Claim (verbatim).** "Neutron diffraction reveals no antiferromagnetic at non-zero wavevector Bragg peaks, ruling out most antiferromagnetic configurations with a non zero wave vector Q." (Abstract)

**Internal evidence.** The measurements are at half-integer l on (0 0 l) and (1 0 l): propagation (0, 0, 1/2) relative to the 24.1 Å period. Order with in-plane propagation (C-type, G-type, or stripe arrangements within an MnO2 plane) was not measured; in-plane ferromagnetism was assumed ("we restricted ourselves"). Moments along b and non-collinear states were not modelled.

**Literature.** Ref. [6], citing earlier work, notes coexisting ferromagnetic and antiferromagnetic phases in LSMO films thinner than 3 nm [C-002]; each LSMO block here is about 1.1 nm. Huijben et al. mention an earlier proposal of a C-type antiferromagnetic interface structure and report no sign of it in their films down to 5 unit cells [C-003]; each LSMO block here is 3 unit cells, below that range.

**Alternatives.** Those untested structures.

**Standard practice.** Survey or targeted scans at the other propagation vectors, with limits (P-5).

**Reply considered.** Sec. III restricts the models to ferromagnetic (a,b) planes because of in-plane double exchange. The abstract and Sec. VI state the exclusion without that restriction.

**Strongest reading.** No sharp reflections from four collinear structures with in-plane ferromagnetic planes and period 48.2 Å, at moments near the assumed one (D-02).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, Figs. 3-5; C-002; C-003
- **Would settle it:** Scans at (1/2 0 l) and (1/2 1/2 l) with moment limits.
- **Summary:** Only k = (0,0,1/2) structures with ferromagnetic planes were tested.

### D-05: Diffuse intensity too weak to detect

**Claim (verbatim).** "due to the thinness of the layers, this intensity would be too weak to be detected experimentally." (Sec. IV, p. 4)

**Internal evidence.** Asserted, with no estimate of the diffuse or rod intensity against the Fig. 5 background (about 150-200 counts per 10 min).

**Literature.** None.

**Alternatives.** Also, a ferrimagnetic trilayer (+ − +) would cap the net moment at one third of saturation, about 1.2 µB/Mn, whereas E2 reaches about 3.2 µB/Mn at 5 K and 5 T; a field-independent ferrimagnet of this kind is then not what the 5 K data show (moments may rotate in 5 T).

**Standard practice.** A simulation of the diffuse signal.

**Strongest reading.** Uncorrelated thin trilayers would give broad, weak scattering.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** A calculated rod intensity with counting statistics.
- **Summary:** No estimate is given for the claimed undetectability.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
