# Phase 3: Group D, Detached region

### D-01: different response at second edge

**Claim (verbatim).** "A longer-lived oscillation is observed near the sample edge, whereas the fast wave is not resolved. Most strikingly, the pulse leading the slower wavefront propagates without dispersion at nearly the same group velocity" (p. 5, Fig. 4b)

**Internal evidence.** Fig. 4b and fig4b.mp4 show a slow dark front and no resolved fast wave. My slant-stack of the video gives 1.25 km/s, with a broad range of 1.0-1.7 km/s. Signal-to-noise is visibly lower than in Fig. 4a.

**Literature.** None.

**Alternatives.** Lower dose or different defocus could hide the fast wave.

**Standard practice.** Dispersion needs an f(q) fit with errors (P-2).

**Strongest reading.** The second region behaves differently and has a slow front near 1.2 km/s; absence of dispersion cannot be shown at this noise level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, video fig4b
- **Would settle it:** Higher-dose data and a fitted ridge.
- **Summary:** Speed reproduces; 'without dispersion' is not resolvable.

### D-02: close agreement with free plate

**Claim (verbatim).** "Close agreement with the observed wave pattern is obtained for a free-standing 90 nm-thick TaS2 plate (Fig. 4b, right), with the same defocus as before." (p. 6)

**Internal evidence.** Ext. Fig. 2b (right), read to about ±1 %: from 0 to 60 ps the data are near −5 % and the simulation near +6 %, opposite in sign; after about 400 ps the data are 0 to +6 % and the simulation −4 to 0 %. Agreement is fair from about 80 to 250 ps. The simulated fluence is 2.61 mJ/cm² against 13.62 measured, a factor of 5.2, attributed to 'likely' pump misalignment (p. S4), so amplitude is not tested. Methods say each geometry used the 'independently measured local thickness' (p. 14), but no measurement of the second region is shown; the AFM map is captioned as covering the supported region.

**Literature.** Constants from [C-002].

**Alternatives.** A partly bonded or supported plate of other thickness might match equally; none is shown.

**Standard practice.** A goodness-of-fit comparison between geometries with a stated thickness measurement (P-12, P-14).

**Reply considered.** 'Observed wave pattern' (p. 6) may mean the space-time map of Fig. 4b, where the slow front's slope agrees and no fast wave stands out. That is the narrower statement accepted here; 'close agreement' does not extend to the time trace of the same region.

**Strongest reading.** The free-plate model reproduces the slope of the slow front and a middle time window, not the whole pattern.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Ext. Data Fig. 2b; p. S4; Ext. Data Fig. 2 caption
- **Would settle it:** AFM of the second region, and residuals for free and bonded models at one stated fluence.
- **Summary:** Simulation and data have opposite sign for the first 60 ps.

### D-03: A0 identification

**Claim (verbatim).** "identifies the dominant propagating feature as the fundamental antisymmetric A0 mode, which is nearly nondispersive over the experimentally accessed wavevector range." (p. 6, Fig. 4f)

**Internal evidence.** For a free 90 nm plate my calculation gives a lowest mode with phase speed 1.1-1.15 km/s and group speed 1.2 km/s for q = 4-10 µm⁻¹, so nearly nondispersive is right for the model. In Fig. 4f the strongest measured weight is near q = 2 µm⁻¹ and 2 GHz, the simulated near 5 µm⁻¹ and 6 GHz. A free-plate A0 bends quadratically at very small q, so 'linear through the origin' can hold only over the resolved range.

**Literature.** Constants from [C-002].

**Alternatives.** A slow drift or static-offset term could produce the low-q weight.

**Standard practice.** Ridge fit with errors (P-2).

**Strongest reading.** The data are compatible with A0 of a free plate; the measured branch is not sharp enough to fix it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f
- **Would settle it:** Fitted experimental ridge against free and bonded curves.
- **Summary:** Compatible with A0, but measured and simulated weight peak at different q.

### D-04: detachment revealed by dispersion

**Claim (verbatim).** "Measured dispersion relations, interpreted through elastodynamic modelling, distinguish substrate-supported and locally detached regions, revealing how interfacial contact shapes propagation." (Abstract)

**Internal evidence.** The two regions differ visibly. My calculation shows the geometries are in principle distinguishable: at q = 5.7 µm⁻¹ the lowest mode has phase speed 1.1 km/s free and 1.5-1.7 km/s bonded (70-90 nm). But the measured second-region map (Fig. 4f) is diffuse, its model disagrees in part (D-02), the thickness is stated as measured (p. 14) but the measurement is not shown, and detachment has no independent check. Group speeds in the two regions are alike, as the text says.

**Literature.** None.

**Alternatives.** Weak or patchy bonding, a different thickness, an interfacial gap or contamination layer, or different excitation could change the response.

**Standard practice.** Independent evidence of a gap (cross-section, AFM, contact-resonance) and alternative models (P-4, P-14).

**Strongest reading.** The regions respond differently, and the second is consistent with reduced substrate contact.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,f; Ext. Data Fig. 2b
- **Would settle it:** FIB cross-section through the second region, plus model comparison over thickness and interface stiffness.
- **Summary:** Consistent with reduced contact; not independently verified or discriminated.

### D-05: 13 GHz breathing modes

**Check.** v_c/2d = 2.38 km/s / (2 × 90 nm) = 13.2 GHz; my mode calculation gives 13.0 GHz at small q. This is a statement about the model; it does not test the 90 nm thickness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4f, p. 6
- **Summary:** Matches the thickness resonance of the modelled plate.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
