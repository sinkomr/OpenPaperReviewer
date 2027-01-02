# Group C: Raman mapping

### C-01: A1 map follows the KPFM domains

**Claim (verbatim).** "The spatial map of the out-of-plane A1(H) mode position reproduces the same triangular organization resolved by KPFM" (Results, pp. 6-7; Fig. 3)

**Internal evidence.** By eye Fig. 3b shows oblique streaks more than separate triangles, and the contrast is about 0.5 cm-1 on a 3 cm-1 colour scale. This review therefore cross-correlated the two published panels (rasterized at 600 dpi; luminance; monolayer, circles and outlier pixels masked; high-pass filtered; translation and rotation searched). The maximum is r = 0.50 at zero rotation, at the offset that also aligns the flake edge. The streaks are quasi-periodic, so it is not isolated: other shifts reach 0.48 (about half overlap) or 0.42 (at least 70% overlap). Mirrored and 180°-rotated controls give |r| up to 0.17. The edge registration is what singles out the peak. KPFM-bright areas have the lower A1 position. The two marked spectra differ by about 0.6 cm-1 (±0.3).

**Literature.** No cited work is needed for the observation itself.

**Alternatives.** Topographic or focus effects are unlikely given the flat flake. Doping and strain origins of the A1 modulation remain open (see C-03); they do not affect the observation.

**Standard practice.** A co-registered overlay or correlation coefficient, the map step and integration time, and the per-pixel fit uncertainty would be expected (P-10, P-17). The 60 s integration quoted for spectra would mean about 82 h for 4900 pixels (4900 x 60 s), so the map setting is evidently different or unstated.

**Strongest reading.** As written: the A1 position map carries the same oblique triangular organization, more weakly than the KPFM image.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b
- **Summary:** At the edge-aligned offset the published panels correlate with r = 0.50; other shifts along the streaks reach 0.42 to 0.48.

### C-02: No comparable correlation in other components

**Check.** Fig. S7b-d maps of E(L), E(H) and A1(L) show no visible domain pattern. The A1(L) map is dominated by noise, as the SI says, and the E maps are coarse on their colour scales, so this is an absence of visible correlation and not a bound on one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7
- **Summary:** No domain pattern is visible in the other maps, within their noise.

### C-03: Doping cannot fully account

**Claim (verbatim).** "suggests that local doping variations alone cannot fully account for the observed domain contrast." (Results, p. 7)

**Internal evidence.** The argument is that the domains correlate with A1(H) and not with A1(L), which is "more strongly associated with substrate-induced electronic effects". But the A1(L) peak is weak (Fig. S7a, about 10 to 15 counts above a background of 660 with noise of a few counts) and the SI attributes the dispersion of its map to fit uncertainty. A null in that map cannot separate the two explanations.

**Literature.** In monolayer MoS2 the A1 mode is the doping-sensitive one: it softens by 4 cm-1 at 1.8e13 cm-2 electrons while E2g moves about 0.6 cm-1 [C-002]. A modulation seen in A1 and not in E is therefore what a carrier-density variation would give. Linear scaling, 0.5/4 x 1.8e13, gives about 2e12 cm-2 (order of magnitude; monolayer data applied to the top layer of a bilayer).

**Alternatives.** Carrier redistribution between domains, including that induced by the stacking polarization itself, would modulate A1. Nothing measured excludes it.

**Standard practice.** Strain and doping are normally separated with correlated A1 and E positions [C-010] (P-25, P-26); not done.

**Strongest reading.** The A1 modulation is an optical signature of the domains. It does not argue against a doping contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7a,d; C-002
- **Would settle it:** A pixel-wise A1 versus E correlation analysis, or measurements on a domain sample transferred off the metal with domains intact.
- **Summary:** The A1 mode is the doping-sensitive one and the A1(L) null is noise-limited.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
