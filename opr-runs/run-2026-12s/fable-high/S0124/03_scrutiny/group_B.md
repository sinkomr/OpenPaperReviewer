# Group B: Surface oxide (XPS)

### B-01: 70% oxidized, 30% metallic Co at the as-received surface

**Claim (verbatim).** "At the initial surface (0 s), the Co 2p spectrum is dominated by oxidized Co (780 eV), accounting for approximately 70% of the fitted Co signal, while the metallic component (778.1 eV) contributes about 30%." (Sec. 3.1.3, p. 4)

**Internal evidence.** Fig. 5a plots 71 and 29 at.% at 0 s (± 2), matching the text. Fig. 5b shows the fit of the same surface: a narrow metallic line at 778.2 ± 0.2 eV and a much broader Co 2p3/2 component whose maximum is at 781.2 ± 0.2 eV, not 780 eV, with satellites. Integrating the plotted components by pixel gives the metallic line about 10% (7–15%) of the fitted Co 2p3/2 area, whether or not the satellite is counted with the oxide. The metallic line's share of the two summed peak heights is 25–29% (its height is about 0.4 of the oxide line's). So the 30% in the text agrees with the peak heights in Fig. 5b and not with the areas, by this reading. The reading is crude: the curves overlap and the cumulative fit hides part of the main component. No peak-area table, fit constraints or line shapes are given, and no metallic 2p1/2 component appears in the fit.

**Literature.** [48] is the cited source for the Co chemical states; it was confirmed only as a record [C-017].

**Alternatives.** The 0 s point of Fig. 5a may come from a different (snapshot) acquisition than Fig. 5b. The paper does not say.

**Standard practice.** Composition from XPS uses peak areas with stated backgrounds and line shapes (P-8, P-22); the areas behind a number that feeds a derived thickness are normally tabulated (P-9).

**Strongest reading.** The as-received surface is dominated by Co²⁺ with a minority metallic signal. The size of the minority, 30% or nearer 10%, is not fixed by what is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a (0 s), Fig. 5b fitted components
- **Would settle it:** the fitted peak areas, line shapes and backgrounds of Fig. 5b, and whether Fig. 5a at 0 s is the same spectrum.
- **Summary:** Co²⁺ dominates, but the fit drawn in Fig. 5b gives the metallic line about 10% of the area; 30% matches its share of the peak heights.

### B-02: Oxidation confined to the top surface

**Claim (verbatim).** "X-ray photoelectron spectroscopy shows oxidation confined to the top surface" (Abstract; Sec. 3.1.3, p. 4)

**Internal evidence.** Fig. 5a, for the tCo = 10 nm stack: the oxide component is 71 at.% at 0 s and zero at every later etch step, through the top Co layer, the Ir layer and into the bottom Co layer (to 630 s). The profile does not reach the Si substrate and plots only Co and Ir species; O 1s is not shown. One stack was profiled.

**Literature.** Ar⁺ bombardment chemically reduces cobalt oxides during XPS depth profiling [C-004], so a missing oxide signal after sputtering is weaker evidence than it looks.

**Alternatives.** (a) Oxide below the surface reduced by the beam before detection. For buried Co/Ir interfaces grown without breaking vacuum there is no reason to expect oxide, so this matters little. (b) Oxide at the Si/Co interface from residual surface oxide on the substrate: not probed, since the profile stops before Si. (c) Oxidation along grain boundaries below the first 2.5 nm step: not excluded at this depth resolution, but it would not change the statement that the oxide is a top-surface feature.

**Standard practice.** A profile of O 1s alongside Co 2p, continued into the substrate, is the usual demonstration (P-24). Its absence is a note here: the claim that the Co²⁺ signal is found only at the as-received surface is what Fig. 5a shows.

**Strongest reading.** In the 10 nm stack, oxidized Co is detected only at the air-exposed surface. That is the claim as written, for the stack measured; the extension to the other stacks is judged in B-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-004
- **Summary:** In the one stack profiled, Co²⁺ appears only at the as-received surface; the substrate interface was not reached.

### B-03: 1.1 nm of Co consumed, oxide about 2 nm thick

**Claim (verbatim).** "about 1.1 nm of Co forms a CoO-rich layer about 2 nm thick" (Abstract; Sec. 3.1.3, p. 4)

**Internal evidence.** The estimate recomputes. A uniform-overlayer formula, d = λ ln(1 + R·Iox/Imet), with λ = 1.2 nm, Iox/Imet = 70/30 and R = 1.76 (the ratio of Co atom densities in metal and CoO) gives d = 1.2 nm × ln(5.11) = 1.96 nm, and 1.96/1.76 = 1.11 nm of consumed Co. The paper does not print the formula, R or the emission angle, and gives no uncertainty. The result moves with each input:

- Intensity ratio. If the metallic share is 10%, as the areas in Fig. 5b suggest (B-01), d = 1.2 nm × ln(16.8) = 3.4 nm and the consumed Co is 1.9 nm.
- Mean free path. d is proportional to λ. The cited tabulation is for elemental solids, not CoO, and its abstract quotes a 12% RMS difference from the predictive formula [C-003]: about ± 0.25 nm on d.
- Model. A uniform flat overlayer is assumed [C-002] on a nanocrystalline film; carbon contamination and a hydroxide component are not treated.
- One stack (10 nm) was measured.

The depth profile bounds the oxide only loosely: it is gone after the first 45 s step, which the paper equates to about 2.5 nm of metal.

**Literature.** The abstract of [46] confirms a single-measurement uniform-overlayer method and limits it to about three mean free paths (3.6 nm here) [C-002]; a 3.4 nm result would sit at that limit. [47] is used outside the materials it tabulates [C-003].

**Alternatives.** Not applicable to a derived number; the question is its uncertainty.

**Standard practice.** P-3, P-4, P-22, P-23: a derived thickness that sets a headline number should carry the uncertainty of its inputs.

**Strongest reading.** The 10 nm stack carries a Co²⁺-rich surface layer of order 1.5–3.5 nm that has consumed roughly 1–2 nm of Co. The value 1.1 nm is the low end of that range, not a measured quantity with a known error.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1.3; Fig. 5a, 5b; C-002; C-003
- **Would settle it:** the fitted Co 2p areas with the overlayer formula and its inputs written out, an angle-resolved measurement or a cross-section TEM image of the oxide, on a thin stack as well as the 10 nm one.
- **Summary:** The estimate recomputes to 1.96 nm and 1.11 nm, but has no uncertainty; plausible inputs give 1–2 nm of consumed Co.

### B-04: A Co²⁺-rich surface layer, consistent with CoO, above metallic Co

**Claim (verbatim).** "Together, the depth profile and the Co 2p spectrum show a Co2+-rich surface layer, consistent with CoO [48], above metallic Co." (Sec. 3.1.3, p. 4)

**Internal evidence.** Fig. 5b shows a main 2p3/2 component near 781 eV with a strong satellite about 5–6 eV above it and the matching 2p1/2 pair, the usual signature of high-spin Co²⁺, next to a metallic line at 778.2 eV. Fig. 5a shows metallic Co alone after the first etch step.

**Literature.** [48] was not opened beyond its record [C-017], so the binding-energy comparison is from the paper's statement. The wording "consistent with" does not exclude Co(OH)2, which also contains Co²⁺.

**Alternatives.** Hydroxide or mixed oxide-hydroxide instead of CoO. This matters for the magnetic argument, since the exchange-bias reading needs antiferromagnetic CoO (E-03), but not for this claim as worded.

**Standard practice.** An O 1s spectrum would separate oxide from hydroxide. Optional for this claim.

**Strongest reading.** The surface layer is Co²⁺-rich and lies on metallic Co, as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, 5b
- **Summary:** The Co 2p line shape with strong satellites shows Co²⁺ over metal; CoO against hydroxide is not separated, and not claimed.

### B-05: All stacks assumed to carry a similar oxide, tested against the magnetization

**Claim (verbatim).** "Since all stacks were stored and handled in the same way, we assume that they carry a similar oxide, and we test this assumption against the magnetization in Sec. 3.2.1." (Sec. 3.1.3, p. 4)

**Internal evidence.** The test in Sec. 3.2.1 is the sentence that "the 2 and 10 nm stacks both lack about 2.6 nm of magnetic Co" (C-09, which holds). Magnetometry gives one number per stack, the total inactive Co. It cannot separate an oxide term from interface terms, so equal totals for two stacks do not show equal oxides. The totals are also not equal across the series: from the paper's MS values and M0 = 1422 emu cm⁻³, the four stacks lack 2.6, 3.5, 4.0 and 2.7 nm at 300 K (C-05). Oxidation of a 2 nm layer that is nearly consumed need not proceed as on a 10 nm layer.

**Literature.** None needed.

**Alternatives.** A thickness-dependent oxide; a different oxide on films with different grain structure. Not examined.

**Standard practice.** P-18, P-20: a quantity used for every sample is measured on more than one, at least on the two ends of the series.

**Strongest reading.** The assumption is reasonable as a starting point and is stated as one. The test offered for it does not test it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.1.3; Sec. 3.2.1; Fig. 7a
- **Would settle it:** the same Co 2p measurement on the 2 and 4 nm stacks.
- **Summary:** XPS was done on one stack; total moment cannot isolate the oxide term, and the totals differ between stacks.

### B-06: The Si/Co interface taken as sharp

**Claim (verbatim).** "the HF-cleaned Si/Co interface, which we take as sharp" (Sec. 3.1.3, p. 4)

**Internal evidence.** No measurement in the paper probes this interface. The TEM films were grown on carbon grids and, as the paper says, show "not the Si/Co interface"; the XPS profile ends inside the bottom Co layer; XRR was not fitted for layers. The paper's own introduction says the opposite is expected: the bottom layer "grows on HF-etched Si, where Co–Si intermixing is expected [20]", and "interdiffusion creates magnetically disordered interfacial regions [14, 20]" in such multilayers (p. 1).

**Literature.** The abstract of [15], which the paper cites for Co/Si multilayers, reports interlayer mixing and a solid-state alloying reaction in Co/Si [C-007]. [20] was confirmed only as a record [C-019].

**Alternatives.** A reacted, magnetically inactive Co–Si region at the bottom of the bottom layer. If it is as thick as the oxide's 1.1 nm, the two layers have equal magnetic thickness; if thicker, the bottom layer is the thinner one.

**Standard practice.** P-7, P-14: an assumption that decides a headline number is measured, or its effect is bounded.

**Strongest reading.** Nothing is established about this interface. The assumption contradicts the expectation stated on page 1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.1.3, p. 4, against Sec. 1, p. 1; C-007
- **Would settle it:** cross-section TEM with elemental mapping of a stack on Si, or the magnetic moment of single Co layers on Si as a function of thickness.
- **Summary:** Asserted with no measurement, and at odds with the introduction's statement that Co–Si intermixing is expected.

### B-07: Co/Ir interfaces broadened by intermixing

**Claim (verbatim).** "the Co/Ir interfaces, broadened by intermixing (Fig. 5a)" (Sec. 3.1.3, p. 4)

**Internal evidence.** Fig. 5a has one mixed point at each Co/Ir interface (39/61 at 180 s; 73/27 at 405 s) between runs of exactly 100 and 0. With etch steps of about 2.5 nm of Co, one mixed point is what a perfectly sharp interface would also give. Two paragraphs earlier the paper lists three causes for the overlap: "Co–Ir intermixing, interface roughness and sputter-induced atomic mixing".

**Literature.** None needed.

**Alternatives.** Roughness, sputter mixing and the finite step, all named by the paper or evident from the figure. Nothing separates them from intermixing.

**Standard practice.** Interface width is normally taken from a fitted XRR profile or cross-section imaging (P-29).

**Strongest reading.** The profile is compatible with intermixed interfaces and equally with sharp ones. A dead layer at the Co/Ir interfaces is inferred from the magnetization (C-05), not from this profile.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a; Sec. 3.1.3, p. 4
- **Would settle it:** a layer-resolved XRR fit or a cross-section composition profile.
- **Summary:** One mixed point per interface at 2.5 nm steps cannot distinguish intermixing from roughness or sputter mixing, as the paper itself notes.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (C-05, C-06, C-07, E-03), B-05 (C-06, C-07, E-03), B-06 (C-06)
- Registry changes made in this phase: none
