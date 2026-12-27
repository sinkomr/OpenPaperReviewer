# Group B: Element-resolved magnetism and TC

### B-01: Fe and Ni maps anticorrelate

**Check.** Fig. 3d reaches about −0.16 at short range and returns to zero near 400 nm, far outside the plotted bars. One flake region (4 µm field) is analysed (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-d
- **Summary:** Fig. 3d shows a negative cross-correlation of about −0.16 at short distance.

### B-02: Fe-domain length of 200 nm

**Claim (verbatim).** “Radially averaged autocorrelation analysis gives a characteristic Fe-domain length scale of ∼200 nm (Fig. 3(c)), consistent with Fe-rich domain size determined previously by STEM [48].” (Sec. III, p. 4, Fig. 3c)

**Internal evidence.** Fig. 3c: the Fe autocorrelation falls to zero near 210 nm. Supplement Sec. 2 gives an Fe FWHM of 75 nm and says the FWHM lengths are similar to STEM and STM domain sizes. STM domains are ~100 nm.

**Literature.** The opened main text of [48] shows nanoscale domains but states no domain length [C-001].

**Alternatives.** Zero crossing, FWHM and decay length differ by factors of 2–4; no definition is chosen on physical grounds.

**Standard practice.** State one length definition and use it throughout (P-6).

**Strongest reading.** Compositional contrast has a correlation length of order 100 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: supplement Sec. 2; C-001
- **Would settle it:** One defined domain-size estimator applied to XPEEM, STEM and STM.
- **Summary:** 200 nm is where the autocorrelation reaches zero; the supplement compares a 75 nm FWHM with STEM instead.

### B-03: Magnetization follows Fe-rich regions

**Claim (verbatim).** “The Fe L3 XMCD map is positively correlated with the Fe L3 XAS map, implying that magnetization is larger in the Fe-rich domains (Fig. 3(h)).” (Sec. III, p. 5, Fig. 3h)

**Internal evidence.** Fig. 3h: correlation about +0.07 at short range. Spatially integrated Fe dichroism reverses between L3 (about −16%) and L2 (Fig. S4), so Fe moments are polarized. But the supplement states that stripes and circular dichroism are present at the Fe pre-edge (Figs. S7c, S10a), enhanced on edge. The map is pre-edge divided; the supplement reports that after this division Fe stripes stay sharp and Ni stripes vanish (Fig. S10c,d).

**Literature.** None needed.

**Alternatives.** A signed correlation of CD with XAS intensity is what a residual multiplicative or background term would give; domains of both signs would correlate with |CD| rather than CD unless one sign dominates in remanence. Topography and residual illumination are filtered at 400 nm but not otherwise tested.

**Standard practice.** Show that the contrast reverses with magnetization or between L3 and L2 pixel by pixel, and vanishes off resonance (P-9, P-3).

**Strongest reading.** Fe has a net dichroic signal, and the on-edge CD pattern is weakly correlated with Fe-rich regions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3h; paper: Figs. S4, S7, S10
- **Would settle it:** Pixel-resolved L3 and L2 CD maps (or maps after reversed magnetization) correlated with composition, with the pre-edge map subtracted.
- **Summary:** A small signed correlation exists, but dichroic stripes also appear below the Fe edge and intensity-dependent artefacts are not excluded.

### B-04: No Ni magnetization

**Claim (verbatim).** “The absence of detectable magnetization on the Ni-sublattice is corroborated by density functional theory (DFT) calculations on Ni5 GeTe2 which has a non-ferromagnetic ground state” (Sec. III, p. 4)

**Internal evidence.** Ni CD maps show no stripes; the autocorrelation decays within ~20 nm. The integrated Ni CD is not zero (Fig. S4) and the supplement says it cannot be used quantitatively. Fig. 7 gives 0.31–0.35 µB on a Ni atom substituted into Fe6GeTe2. Ni5GeTe2 is a model of a Ni end member, not of Ni in either domain.

**Literature.** [48] reports decreasing moment with Ni and calls Ni nonmagnetic [C-001].

**Alternatives.** A small ferromagnetically aligned Ni moment below the noise of the map.

**Standard practice.** A quantified upper limit on the Ni moment from sum rules (P-2, P-9).

**Strongest reading.** No spatially correlated Ni dichroism is resolved above noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; paper: Fig. 7; paper: Fig. S4
- **Would settle it:** Bulk-sensitive Ni L2,3 XMCD with field reversal and sum-rule analysis.
- **Summary:** No correlated Ni CD is resolved, but this is a sensitivity limit; the paper's own DFT gives Ni about 0.3 µB inside the Fe-rich host.

### B-05: The precipitate as the high-TC phase

**Claim (verbatim).** “we demonstrate that Fe6 GeTe2 mesoscale precipitates in Ni-substituted Fe5 GeTe2 are responsible for the record high-TC among bulk vdW ferromagnets.” (Sec. VII, p. 11 (also Abstract, Sec. III))

**Internal evidence.** Magnetic evidence: remanent XPEEM at 109 K (B-03). ARPES and STM are at 4–15 K, XRD at 300 K. Nothing distinguishes a phase ordering to 478 K from one ordering at a few hundred kelvin, both magnetic at 109 K. The text argues from 'magnetic primacy' at 109 K to TC.

**Literature.** [48] Fig. 4: TC already about 395 K at x=0.19 and about 410 K near x=0.3, in the region labelled single-phase Fe-rich, with no Ni-rich precipitates; phase separation starts near x=0.36 where TC peaks [C-001]. [48] also notes the Fe-rich layer spacing tracks TC, which supports an Fe-rich origin, and states that the preserved Fe-rich domains maintain the robust TC in the two-phase region; both are correlations or inference.

**Alternatives.** The TC enhancement may come mainly from electron doping and Fe(1) filling in the homogeneous alloy, as [48] discusses, with precipitation incidental.

**Standard practice.** Element- or phase-resolved magnetism above the competing TC values (P-3, P-5).

**Strongest reading.** At 109 K the Fe dichroism of x=0.36 crystals is associated with Fe-rich regions; with [48], it is plausible that these regions carry the highest TC.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III; paper: Figs. 3, 4, 5; C-001
- **Would settle it:** Temperature-dependent XPEEM or MFM up to ~500 K on the same flake, correlating the last surviving magnetic contrast with composition.
- **Summary:** No measurement shown tests TC or temperature dependence; magnetic imaging is at 109 K only, and [48] shows high TC already in single-phase crystals below x=0.36.

### B-06: Volume fraction peaking at x=0.36

**Claim (verbatim).** “The nominal saturation moment reflects the relative volume fraction of Fe-rich domains, which peaks at pc = 0.36, then decreases with further Ni-substitution.” (Sec. III, p. 5)

**Internal evidence.** The paper shows no volume fraction or moment-versus-x data.

**Literature.** [48] Fig. 3e: saturation moment per f.u. about 9.5–10.6 µB at x=0, 8 µB at 0.19, 7 µB at 0.36, 5.5 µB at 0.40; 'decreases approximately linearly' with Ni. Its Fig. 4 labels x<0.3 Fe-rich single phase [C-001].

**Alternatives.** Per Fe atom the moment (calculation: moment over Fe count) also has no robust peak at 0.36. If 'peaks' meant the onset of the two-phase region, the Fe-rich fraction is maximal at x=0, not 0.36, so the reading does not rescue it.

**Standard practice.** Cite the data as reported (P-6).

**Strongest reading.** The moment falls as Ni rises; above 0.36 the Fe-rich fraction presumably falls too.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Measured Fe-rich volume fraction versus x.
- **Summary:** [48] shows the saturation moment falling from about 10 µB at x=0 with no peak at 0.36, and no Ni-rich phase below about 0.36.

### B-07: TC independent of volume fraction

**Claim (verbatim).** “TC , however, is independent of this volume fraction when the Fe-rich domains are mesoscopic in size, allowing TC to remain above 400 K until 70% Ni-substitution [48].” (Sec. III, p. 5)

**Internal evidence.** No data on volume fraction or domain size versus x.

**Literature.** [48] Fig. 4 shows TC ≈ 405 K (as grown) and ≈ 385 K (cycled) at x≈0.71, falling from 478 K at 0.36 [C-001]. TC is therefore not constant over the two-phase region.

**Alternatives.** TC may follow the changing Fe-rich composition.

**Standard practice.** Volume fraction and composition versus x.

**Strongest reading.** TC stays near or above 400 K up to x≈0.7 (as grown).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Domain fractions and compositions at several x with TC.
- **Summary:** No volume fraction is measured at any composition, so independence is not shown; the 'above 400 K to 70%' part roughly matches [48].

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
