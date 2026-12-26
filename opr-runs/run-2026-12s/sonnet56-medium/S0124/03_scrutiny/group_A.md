# Group A

### A-01: nanocrystalline, no secondary phase

**Check.** The GIXRD shows broad features and SAED shows Ir rings (Figs. 1, 4). The paper itself notes that hcp Co and CoO reflections overlap the Ir rings, and the claim is only that none was detected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1, 4
- **Summary:** No secondary phase is resolved, as stated, with the overlap limit disclosed.

### A-02: Scherrer size trend

**Check.** Fig. 2 reads 4.98 to 6.57 nm. No uncertainty is given, but the paper states that D is an effective lower bound from a composite peak, and only the trend is used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Values match Fig. 2 and their limits are stated.

### A-03: grain sizes by thickness

**Claim (verbatim).** "Lognormal fits yield median grain sizes of 4.7 nm (σ = 0.3) and 3.3 nm (σ = 0.2) for tCo = 6 and 2 nm, respectively." (p. 3, Fig. 4)

**Internal evidence.** Text and Sec. 3.2.3 give 4.7 nm for tCo = 6 nm. In Fig. 4 the histogram beside panel (a), which the caption calls 6 nm, reads Dc = 3.3 nm; the one beside (d), called 2 nm, reads 4.7 nm. So either the micrograph labels or the histograms are crossed. About 31 and 23 grains are counted (bar heights in Fig. 4c, f).

**Literature.** No outside source needed.

**Alternatives.** A labelling slip in the figure; the text may well be right. The figure cannot show which.

**Standard practice.** State which histogram comes from which image and the number of grains (P-8, P-9).

**Strongest reading.** Both stacks have median grain sizes of a few nanometres.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 and caption
- **Would settle it:** A corrected caption or panel order.
- **Summary:** Figure layout and text assign the two medians to opposite thicknesses.

### A-04: XRR thickness deviations

**Check.** Fig. 3 table: measured minus nominal is +2.1, +3.1, +0.9 and −0.4 nm for tCo = 2, 4, 6, 10 nm. "Reasonable agreement" for 6 and 10 nm and larger deviations for 2 and 4 nm follow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The stated pattern matches the table.

### A-05: cause of XRR deviations

**Claim (verbatim).** "Such deviations may be associated with surface oxidation and roughness of the film" (p. 4)

**Internal evidence.** The paper's own oxide estimate (2 nm of oxide replacing 1.1 nm of Co) adds only about 0.9 nm to the total thickness. The excesses at tCo = 2 and 4 nm are 2.1 and 3.1 nm, and the 10 nm stack shows none. Oxidation assumed equal in all stacks therefore cannot produce this pattern. Roughness is not quantified and no XRR layer model is fitted.

**Literature.** Refs [9], [43] were not opened.

**Alternatives.** Thickness calibration error, a different Co or Ir thickness than nominal, or a failure of the single-thickness fringe analysis. None is excluded. This matters because MS and δ appear to be computed from nominal volumes.

**Standard practice.** A layer-resolved Parratt fit giving each Co, Ir and oxide thickness (P-3).

**Strongest reading.** The thin stacks differ from nominal thickness by an unexplained amount. The sentence is hedged ("may be associated", p. 4) and no conclusion rests on the attribution, so its severity is Minor; the open sample volume is carried by B-07.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; Sec. 3.1.3
- **Would settle it:** Fit the XRR curves with a layer model and recompute MS with the fitted thicknesses.
- **Summary:** The stated oxide adds about 0.9 nm, not the 2–3 nm excess seen; layer thicknesses behind MS are unverified.

### A-06: oxide only at the top

**Claim (verbatim).** "X-ray photoelectron spectroscopy shows oxidation confined to the top surface" (Abstract; p. 4, Fig. 5)

**Internal evidence.** Fig. 5a: CoO is about 70 at.% at 0 s and zero at all 14 later etch points, through the Ir layer and into the bottom Co. Only the 10 nm stack was profiled; the paper says it assumes the others are alike.

**Literature.** No outside source needed.

**Alternatives.** Ar+ sputtering can reduce cobalt oxide and mix layers, which could hide small buried amounts; each step removes about 2.5 nm, so a thin interfacial oxide would be poorly resolved. No buried source of oxygen is expected for films deposited without breaking vacuum.

**Standard practice.** An O 1s profile and a non-sputtering cross-check would be useful but are optional (P-6).

**Strongest reading.** In the 10 nm stack no oxidized Co is detected below the first etch step.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** Depth profile shows oxidized Co only at the surface in the one stack measured.

### A-07: oxide thickness and consumed Co

**Claim (verbatim).** "about 1.1 nm of Co forms a CoO-rich layer about 2 nm thick" (Abstract; p. 4; Sec. 4)

**Internal evidence.** Sec. 3.1.3 takes 70% oxidized and 30% metallic Co (Fig. 5a also plots 29.5 and 70.5 at.% at 0 s) and gets d = 2 nm; 1.2 ln(1 + 1.76·70/30) = 1.96 nm, and 1.96/1.76 = 1.11 nm (arithmetic reproduces). But the fit shown in Fig. 5b does not give 30% metal. Integrating the plotted components (600 dpi raster, linear baseline) gives 2p3/2 areas of metal : oxide : satellite ≈ 16 : 151 : 43, a metal fraction of about 8% (10% without the satellite). A second digitization in Phase 7 gave 7–9%. With 8% the same formula gives d ≈ 3.7 nm and tox ≈ 2.1 nm; with 10%, 3.4 and 1.9 nm. No uncertainty is stated, and the fit model, baseline and settings are not given.

**Literature.** The overlayer method is cited to [46] [C-009], a study of oxide on aluminium (record only checked). The formula itself is standard.

**Alternatives.** The 30% of Fig. 5a and the fit of Fig. 5b may come from different quantification procedures; the paper calls 30% a share of "the fitted Co signal" and does not say. A different metal line shape would not raise 8% to 30% with the components as drawn.

**Standard practice.** State the peak model and areas, or use angle-resolved XPS, XRR or cross-section TEM to measure the oxide (P-2, P-10).

**Strongest reading.** A cobalt-oxide-rich surface layer a few nanometres thick is present; its thickness and the Co consumed are uncertain by about a factor of two (tox ≈ 1.1–2.1 nm).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; Sec. 3.1.3; C-009
- **Would settle it:** Tabulated XPS fit areas or a direct thickness measurement of the oxide.
- **Summary:** The plotted Co 2p fit implies about 8% metal, against the 30% used and plotted in Fig. 5a, which would nearly double the consumed Co.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06, A-07
- Registry changes made in this phase: none
