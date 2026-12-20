# Phase 3, Group E: Magnetism

Passages re-read: Results p. 9; Discussion p. 12; Fig. 3a to 3g (cropped at 400 dpi). Conversions use a molar mass of 2230 g/mol for Rh17S15, a density of 7.61 g/cm^3 (from a = 9.9093 Å [C-002]) and 5585 emu/mol per Bohr magneton.

### E-01: ZFC/FC bifurcation and a ZFC peak for x ≥ 0.27

**Check.** Fig. 3a shows, for x = 0.27, 0.34, 0.48 and 0.67 at 100 Oe, ZFC and FC curves that separate below a ZFC maximum labelled Tf = 2.7, 2.9, 3.2 and 7.0 K. This is the ordinary first signature of spin freezing and is how the sentence describes it ("a typical signature"). The same behaviour was reported for an earlier Fe-substituted sample [C-003]. A bifurcation alone does not distinguish a spin glass from blocking of clusters; that is judged in E-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3a shows the bifurcation and ZFC maxima at 2.7 to 7.0 K for the four compositions with x ≥ 0.27.

### E-02: Frequency-dependent ac peak as the hallmark of a spin glass

**Claim (verbatim).** "As the frequency increases, the peak shifts toward higher temperatures and its magnitude decreases. This is a hallmark feature of spin glass states" (Results, p. 9; Fig. 3b)

**Internal evidence.** Fig. 3b (x = 0.67 only) shows the χ' maximum moving from 6.9 ± 0.1 K at 19 Hz to 7.3 ± 0.1 K at 719 Hz, with decreasing height. The relative shift per decade is ΔTf/(Tf Δlog10 f) = 0.4/(7.0 × 1.58) = 0.036 (0.02 to 0.05 with the reading uncertainty). The paper does not compute it, covers 1.6 decades with four frequencies, shows no χ'' and no dynamic-scaling analysis, and shows ac data for one composition of four.

**Literature.** A recent survey stresses that several experimental properties together are needed "to solidly characterize canonical spin glass behavior" [C-011]. The earlier Fe-substituted sample showed the same frequency and field dependence [C-003]. The customary ranges of the shift parameter for canonical spin glasses, cluster glasses and superparamagnets were not checked against a source in this run; by recollection 0.036 lies above the canonical range, which is offered only as a flag.

**Alternatives.** Cluster-glass freezing or blocking of Fe-rich clusters also gives a frequency-dependent peak; the EDX maps do not resolve such clusters (A-02).

**Standard practice.** P-25. "Hallmark" is fair; identifying a spin glass as opposed to a cluster glass needs the shift quantified and one further test.

**Strongest reading.** The x = 0.67 sample shows frequency-dependent, glassy spin freezing near 7 K; its type is not determined, and for x = 0.27 to 0.48 only the dc signature is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-011; C-003
- **Would settle it:** ac susceptibility (χ' and χ'') over three or more decades for each composition, with a dynamic-scaling analysis.
- **Summary:** Frequency-dependent freezing is shown for x = 0.67 only, with a shift of about 0.036 per decade that the paper does not analyse; glassy freezing is established, its type is not.

### E-03: Ferromagnetism tuned by Fe into a spin glass from competing interactions

**Claim (verbatim).** "the ferromagnetism can be tuned via Fe substitution at the Rh sites, leading to a spin glass ground state induced by the competing ferromagnetic and antiferromagnetic exchange interactions" (Abstract; Introduction, p. 4)

**Internal evidence.** The sentence joins four assertions.

- Glassy spin freezing in Fe-doped samples: shown (E-01, E-02).
- "at the Rh sites": the paper states that "the specific Rh site substituted by Fe cannot be unambiguously determined" (p. 5), and shows no structural refinement that places Fe on Rh sites at all, as opposed to interstitial positions.
- "competing ferromagnetic and antiferromagnetic exchange interactions": no measurement in the main text addresses the sign or distribution of the interactions in the doped samples (no Curie-Weiss analysis of them is shown). It is asserted in the abstract and in the Introduction ("due to the competition between ferromagnetic and antiferromagnetic interactions") and nowhere argued.
- "the ferromagnetism can be tuned": the room-temperature signal is shown only as normalised curves (E-08), and whether it belongs to Rh17S15 is not established (E-09). The freezing at 2.7 to 7 K involves the Fe moments (the 2 K magnetisation is of order 0.6 μ_B per Fe at 0.5 to 1.5 T, from Fig. 3c: 0.45 emu/g at x = 0.27 and 0.95 emu/g at x = 0.67); nothing connects it to the 300 K hysteresis of the undoped crystals, a signal more than three orders of magnitude smaller per formula unit (10^-4 against 0.18 to 0.37 μ_B).

**Literature.** [C-003] attributes the spin-glass behaviour of its Fe-substituted sample to frustration of the RKKY interaction between randomly placed Fe moments together with disorder, that is, to the Fe moments themselves, without reference to a host ferromagnetism.

**Alternatives.** A dilute random-moment spin glass (or cluster glass) of the Fe dopants, independent of any magnetism of the host.

**Standard practice.** P-7, P-13: the abstract's causal chain should correspond to a measurement at each link.

**Strongest reading.** Fe-doped crystals with x ≥ 0.27 show glassy freezing of the Fe moments at 2.7 to 7 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b, 3c, 3f; Results p. 5, 9; Introduction p. 4; C-003
- **Would settle it:** Curie-Weiss analysis and absolute M(H) of each doped composition, and a diffraction refinement of the Fe site.
- **Summary:** Glassy freezing of Fe moments is shown; that it evolves from the host's ferromagnetism, that Fe sits on Rh sites, and that competing ferro- and antiferromagnetic exchange causes it are asserted without data.

### E-04: Coercive fields at 2 K

**Check.** Fig. 3c gives Hc = 290, 315, 350 and 1800 Oe for x = 0.27, 0.34, 0.48 and 0.67 at 2 K, as the sentence says. For the first three the measurement temperature is just below Tf (2.7 to 3.2 K), which is why their loops are narrow; this does not affect the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The values printed in Fig. 3c match the text.

### E-05: Weak ferromagnetism of the parent reported previously

**Check.** The cited work was opened (arXiv version of [19]). It reports that "the normal state of the heavy d-electron superconductor Rh17S15 is characterized by a weak ferromagnetism that persists up to room temperature", and assigns the moments to Rh: Curie-Weiss fitting gives an effective moment of 0.16 μ_B per Rh ion [C-001]. The sentence reports this accurately, with the qualifier "likely". Whether the source's reasoning excludes impurities is examined under E-09 and in `04_references/ref_19.md`; it does not change what the source says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited paper does report room-temperature weak ferromagnetism in Rh17S15 and attributes it to Rh moments.

### E-06: Hysteresis loop at 300 K with Hc = 75 Oe

**Check.** Fig. 3e shows an S-shaped M(H) curve for x = 0 at 300 K with a small opening at low field, labelled Hc = 75 Oe, on a vertical scale of 10^-4 emu/g. The observation is as stated. Its size, which the paper does not give: M = 4.4 × 10^-4 emu/g at 2.5 kOe, of which the saturating part is 2.5 ± 0.7 × 10^-4 emu/g, i.e. 1.0 × 10^-4 μ_B per formula unit or 6 × 10^-6 μ_B per Rh atom. Whether a background was subtracted is not stated for this figure (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3e shows the loop; its saturating part is about 2.5 × 10^-4 emu/g, or 10^-4 Bohr magneton per formula unit.

### E-07: MOKE loops corroborate the weak ferromagnetism

**Claim (verbatim).** "The presence of WFM is further corroborated by the magneto-optical Kerr effect (MOKE) measurements (Fig. 3g), where the Kerr rotation angle exhibits distinct hysteresis loops at 100, 200, and 300 K." (Results, p. 9; Fig. 3g)

**Internal evidence.** Fig. 3g shows three loops with half-widths of 50 to 80 Oe, in line with Hc = 75 Oe from magnetometry. The axis is "Kerr Intensity (a.u.)", not a rotation angle; there is no scale, no noise floor, and no measurement of a reference sample or of the x = 0.67 crystal (said to have no ferromagnetism). A Kerr measurement probes the surface layer within the optical penetration depth.

A size estimate: the bulk magnetisation is 2.5 × 10^-4 emu/g × 7.61 g/cm^3 = 1.9 × 10^-3 emu/cm^3, about 10^-6 of that of iron (217.6 emu/g [C-009] × 7.87 g/cm^3). If the Kerr signal scales with magnetisation, a uniform moment of this size gives a signal six orders of magnitude below iron's; that a camera-based set-up resolves loops then suggests a much larger local magnetisation at the surface than the bulk average. The estimate assumes proportionality and no known instrument sensitivity: it is a question for the authors, not a finding.

**Literature.** None cited for the technique.

**Alternatives.** A ferromagnetic surface layer, surface contamination, or inclusions near the surface.

**Standard practice.** P-6, P-12, P-17: a control sample and a calibrated axis.

**Strongest reading.** A hysteretic magneto-optical signal with a coercive field near that of the magnetometry is seen at the surface of an undoped crystal at 100 to 300 K. It corroborates that ferromagnetic material is present, not where it is.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g, 3e; C-009
- **Would settle it:** Kerr rotation in calibrated units on a freshly cleaved surface, with the same measurement on an x = 0.67 crystal and on a non-magnetic reference.
- **Summary:** Hysteretic Kerr loops are shown in arbitrary units without a control; they confirm a ferromagnetic signal at the surface, not that it is intrinsic or bulk.

### E-08: Room-temperature ferromagnetism weakens and disappears with x

**Claim (verbatim).** "With increasing x, the room-temperature WFM gradually weakens and eventually disappears for x = 0.67, where the M-H curve becomes linear, typical of a paramagnetic response (Fig. 3f)." (Results, p. 9; Fig. 3f)

**Internal evidence.** Fig. 3f plots M/M(2000 Oe): the x = 0 curve is S-shaped with a loop, the curvature decreases along the series, and x = 0.67 is a straight line. The figure shows ratios only. The doped samples carry Fe moments, whose paramagnetic magnetisation at 300 K grows with x and is linear in field; dividing by M(2000 Oe) then shrinks any fixed ferromagnetic component in proportion. For a sense of scale, 0.67 Fe per formula unit with an effective moment of 3 μ_B would give about 2.3 × 10^-3 emu/g at 2000 Oe and 300 K, nine times the saturating signal of the undoped crystal; with 1.25 μ_B per Fe (the value found in [C-003]) about 4 × 10^-4 emu/g. Depending on the Fe moment, which the paper does not report, a constant ferromagnetic component would or would not remain visible in a normalised plot. The absolute curves are needed and are not shown (P-9). The legend also gives 0.09 for the sample called 0.10 elsewhere.

**Literature.** [C-001] mentions the same observation as "data not shown here".

**Alternatives.** A ferromagnetic component of constant absolute size masked by a growing paramagnetic background.

**Standard practice.** P-8, P-9: absolute M(H) per gram, and the ferromagnetic part after subtraction of the linear term, for each x.

**Strongest reading.** As a fraction of the total moment at 2000 Oe, the non-linear, hysteretic part of M(H) at 300 K decreases with x and is not visible at x = 0.67.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f; C-003
- **Would settle it:** the un-normalised M(H) curves at 300 K for all six compositions.
- **Summary:** Only normalised curves are shown, so the figure establishes a falling share of the hysteretic signal, not a falling absolute ferromagnetic moment.

### E-09: Disappearance with doping confirms the ferromagnetism is intrinsic

**Claim (verbatim).** "This observation also confirms that the WFM in Rh17S15 is intrinsic rather than arising from magnetic impurities." (Results, p. 9)

**Internal evidence.** Four points, each from the paper's own figures.

1. Size. The saturating moment in Fig. 3e is 2.5 ± 0.7 × 10^-4 emu/g, i.e. 1.0 × 10^-4 μ_B per formula unit. Metallic iron has 217.6 emu/g at room temperature [C-009], so the whole signal equals that of 1.1 parts per million by mass of iron (range 0.8 to 1.5). The paper reports no purity of the starting materials and no trace analysis; its characterisation (EDX, EPMA, powder XRD) does not reach this level (A-05).
2. The inference. The observation is that a normalised loop fades as Fe is added (E-08). Even taken as an absolute decrease, this does not separate the two hypotheses: crystals of different composition come from different growths, and nothing ties the impurity content of one to another. No test is made in which the two hypotheses predict different outcomes, such as the same signal per gram in crystals from starting materials of different purity, or its survival after surface removal.
3. Two magnetic signals that cannot share one origin. The Discussion attributes a Curie-Weiss susceptibility to local Rh moments "of the order of 0.1 μ_B". The hysteretic moment is 6 × 10^-6 μ_B per Rh, four orders of magnitude smaller, and persists to 300 K. Moments that order ferromagnetically above 300 K do not at the same time follow a Curie-Weiss law below 300 K; the two signals must come from different populations, one of them at the 10^-5 level.
4. Controls. No impurity-free reference or non-magnetically doped crystal is measured (P-6).

**Literature.** The source of the claim, [C-001], gives the Curie-Weiss fit (C = 0.0553 emu K mol^-1 Oe^-1, θ = −41.8 K, antiferromagnetic in sign) and argues that impurities would need "an unphysical magnetic moment that is larger than 27μB per impurity" at one impurity per 10 formula units. Recomputed from that Curie constant, μ_eff = (8C/n)^(1/2) = (8 × 0.0553/0.1)^(1/2) = 2.1 μ_B per impurity, an ordinary value; 27 results from adding the 170 Rh moments linearly, whereas Curie constants add as the square of the moment. That argument concerns the Curie-Weiss term, not the hysteresis. The same source states that Rh of 99.99% purity was used, which allows impurities at up to 100 ppm, two orders of magnitude above what the hysteresis needs.

**Alternatives.** Parts-per-million ferromagnetic contamination (iron or iron oxide, in the bulk or on the surface); nothing in the paper excludes it.

**Standard practice.** P-24, P-6, P-7, P-11: for a tier-3 claim, a trace analysis and a control.

**Strongest reading.** A hysteretic signal of about 10^-4 μ_B per formula unit is present at 300 K in undoped crystals; its origin is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e, 3f; Results p. 9; Discussion p. 12; C-009; C-001
- **Would settle it:** trace-element analysis of the crystals at the ppm level, with absolute M(H) at 300 K for crystals grown from starting materials of different purity and after removal of the surface.
- **Summary:** The 300 K signal equals about 1 ppm by mass of iron, below anything the paper's characterisation can detect, and the fading of a normalised loop with doping does not discriminate intrinsic from impurity ferromagnetism.

### E-10: Novel ferromagnetism in the Rh17S15 superconductor

**Claim (verbatim).** "Here we report the emergence of novel ferromagnetism in the d-electron rhodium sulfide Rh17S15 superconductor" (Abstract)

**Internal evidence.** The observation behind the sentence is real and seen by two techniques: a hysteresis loop at 300 K in magnetometry (E-06) and hysteretic Kerr loops (E-07). What the abstract adds is that the ferromagnetism is a property of the compound. That rests on E-09, which is not established: the moment is 1.0 × 10^-4 μ_B per formula unit, equal to about 1 ppm by mass of iron, and no measurement in the paper separates an intrinsic origin from contamination at that level. The Curie-Weiss moments discussed alongside (0.1 μ_B scale) are a different and far larger signal, with an antiferromagnetic Weiss temperature in the source [C-001], and cannot be the same moments as those that order above 300 K (E-09, point 3). "Novel" is also qualified by the paper's own text: the observation "has previously been observed" [19].

The theoretical support offered, a Rh moment in DFT+U, requires U tuned to about 6 eV (B-07) and its figures were not available (B-06).

**Literature.** [C-001] reports the same hysteresis and argues against impurities; its quantitative argument addresses the Curie-Weiss term and miscounts the moment per impurity (E-09).

**Alternatives.** Trace ferromagnetic impurities for the hysteresis; dilute paramagnetic defects or impurities for the Curie-Weiss term.

**Standard practice.** P-11, P-12, P-24. Two techniques agree that a ferromagnetic signal exists; neither bears on its origin. For a room-temperature ferromagnet coexisting with superconductivity below 5 K, a bulk-sensitive local probe (μSR, NMR, neutron scattering) is what the claim needs.

**Strongest reading.** Nominally undoped Rh17S15 crystals show a weak hysteretic magnetic signal up to 300 K, about 10^-4 μ_B per formula unit, seen in magnetometry and in Kerr measurements; its origin is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e, 3f, 3g; Results p. 9; Discussion p. 12; C-009; C-001
- **Would settle it:** zero-field μSR or Rh NMR on the undoped crystals, which would show whether the bulk of the sample volume carries static moments.
- **Summary:** A weak hysteretic signal at 300 K is observed by two techniques, but at 10^-4 Bohr magneton per formula unit, equal to about 1 ppm of iron, it is not shown to be a property of Rh17S15.

## Group E summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-09, E-10 (G-02, G-03); E-03 (G-02)
- Registry changes made in this phase: none
