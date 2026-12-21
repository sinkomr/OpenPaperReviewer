# Scrutiny, Group B: Seebeck coefficient

### B-01: p-type conduction

**Check.** All points in Fig. 3 are positive (266-406 uV/K), which indicates hole-dominated transport unless the substrate contributes. Ref. [31] concerns YbB6, not SnS [C-007], but the claim rests on the paper's own data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Positive Seebeck coefficient at every point supports p-type behaviour.

### B-02: Films above bulk S

**Check.** Fig. 3 read values (about +/-5 uV/K): 199, 616 and 813 nm lie 53-107 uV/K above the plotted He et al. data at all temperatures; 82 nm is above up to 500 K and below at 550 and 600 K (about 290 and 303 against about 310 and 320). 'Generally' covers this. The plotted comparator is taken at face value; its nature is judged in B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Summary:** True as worded; the 82 nm film is below the comparator at 550-600 K.

### B-03: Comparator is undoped bulk

**Claim (verbatim).** "Compared with undoped bulk SnS materials" (Sec. 3)

**Internal evidence.** The same comparator curve serves every bulk comparison. The paper gives no crystal form, direction or doping for it.

**Literature.** The cited work [32] reports hole-doped SnS crystals [C-001], not undoped bulk material. Its abstract gives a power factor of about 30 uW cm-1 K-2 at 300 K for SnS before Se alloying, matching the plotted 31. The paper describes no polycrystalline or undoped bulk data set behind the curve.

**Alternatives.** The authors could have meant 'not Se-alloyed'. That still is not undoped, and it is still a doped crystal compared with a polycrystalline film.

**Standard practice.** P-9, P-14: the comparator should match form, doping and measurement direction, or the difference should be stated.

**Strongest reading.** The comparator is SnS from hole-doped single crystals.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Sec. 3
- **Would settle it:** Restate the comparator (crystal, doping, axis) and add a like-for-like bulk or thick-film reference.
- **Summary:** The cited comparator is hole-doped SnS crystals, not undoped bulk material.

### B-04: S rises with thickness

**Check.** 82 nm (266-303) < 199 nm (309-373) < 616 and 813 nm (314-406), with the two thickest crossing within about 6 uV/K. 'Generally' covers the saturation. Four films, one of each, and no uncertainty on S.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Ordering in Fig. 3 matches, saturating above 616 nm; one film per thickness.

### B-05: Carrier concentration explains S(d)

**Claim (verbatim).** "This phenomenon can be explained by changes in carrier concentration. Typically, thinner films contain more lattice defects. These defects introduce additional electrons or holes, leading to higher carrier concentrations" (Sec. 3)

**Internal evidence.** No Hall measurement or other carrier concentration is reported. At 300 K sigma is nearly the same in all films (about 33, 31, 34, 35 x10^3 S/m), so a higher n in the 82 nm film would need a compensating lower mobility (sigma = n e mu).

**Literature.** Ref. [41] concerns two-dimensional WS2 by its title and was not read beyond the record [C-012].

**Alternatives.** Changes in phase, stoichiometry, texture, grain size or a substrate shunt with thickness would give the same S ordering.

**Standard practice.** P-15: Hall n and mobility for each film are the normal test.

**Strongest reading.** A thickness-dependent carrier concentration is a possible explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3; Figs. 3-4
- **Would settle it:** Hall measurement of n and mobility on all four films.
- **Summary:** No carrier concentration was measured; the explanation is a hypothesis.

### B-06: S falls with n

**Check.** The negative correlation holds for single-carrier extrinsic semiconductors. Note, outside the verdict: Eq. (4) is the degenerate-limit form; S of 266-406 uV/K exceeds 2 kB/e (172 uV/K, calculation), which places these films near or in the non-degenerate regime where Eq. (4) should not be used to estimate n or m*.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (4)
- **Summary:** Qualitative trend is standard; Eq. (4) itself is a degenerate-limit formula.

### B-07: S rises with T

**Check.** All five curves rise from 300 to 600 K, with one dip at 550 K for 199 nm (361 to 355 uV/K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** All curves rise overall from 300 to 600 K.

### B-08: 82 slows, 199 declines after 550 K

**Claim (verbatim).** "The rate of increase for the 82 nm sample slows down, while the 199 nm sample even shows a decline after 550 K." (Sec. 3, Fig. 3)

**Internal evidence.** Fig. 3, 82 nm: 266, 270, 275, 280, 284, 290, 303 uV/K. Increments are 4, 5, 5, 4, 6, 13: the largest increase is the last one. 199 nm: 361 (500 K), 355 (550 K), 373 (600 K): the decline is from 500 to 550 K and the value then rises after 550 K. Reading uncertainty about 3 uV/K.

**Literature.** Not applicable.

**Alternatives.** The figure could be mislabelled; the text and figure cannot both be right.

**Standard practice.** P-2: text must match figures.

**Strongest reading.** The 199 nm film has a single dip at 550 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, 82 nm and 199 nm series
- **Would settle it:** Corrected text or data, with repeat measurements at 500-600 K.
- **Summary:** Fig. 3 shows 82 nm steepening at 550-600 K and 199 nm rising, not falling, after 550 K.

### B-09: Bipolar effect

**Claim (verbatim).** "Additionally, the bipolar effect[44], which occurs readily in narrow-bandgap materials at high temperatures, contributes significantly to this decline." (Sec. 3)

**Internal evidence.** The decline it explains is not in Fig. 3 (B-08). No band gap, minority carrier or n(T) data are given, and sigma keeps falling to 600 K (Fig. 4), with no upturn from excited carriers.

**Literature.** Ref. [44] describes bipolar effects in narrow-gap compounds, studying CaMg2Bi2 [C-013]; it does not treat SnS. Ref. [8] gives an SnS gap of 1.2 eV [C-006], about 23 kB T at 600 K (calculation: 1.2/0.0517), which makes intrinsic excitation at 600 K unlikely.

**Alternatives.** Scatter of one point, or a contact or phase change at 550 K.

**Standard practice.** P-15: Hall data against T.

**Strongest reading.** No evidence for a bipolar contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-08
- **Basis:** paper: Figs. 3-4; C-006
- **Would settle it:** n(T) from Hall data to 600 K and repeat S(T) points.
- **Summary:** The decline to be explained is not in the data and the wide SnS gap argues against bipolar conduction.

### B-10: S rise due to energy filtering

**Claim (verbatim).** "As temperature increases, the Seebeck coefficient rises due to energy filtering" (Sec. 4, finding 2; Sec. 3)

**Internal evidence.** No barrier height, grain size, or mobility analysis is given. Sec. 3 also says carriers overcome barriers at high T and weaken filtering. The bulk crystal curve, with no film grain boundaries, rises with T too, and more steeply (about 109 uV/K against 37 for 82 nm).

**Literature.** A rising S(T) is the ordinary behaviour of an extrinsic semiconductor (S of roughly (kB/e)(5/2 + r - eta), with eta falling as T rises; textbook), so it needs no filtering. Ref. [9] is on SnTe films [C-008].

**Alternatives.** Ordinary temperature dependence of the chemical potential explains the rise; nothing in the paper rules it out.

**Standard practice.** P-16: filtering needs barrier evidence, such as activated mobility or a Pisarenko plot above the unfiltered line.

**Strongest reading.** S rises with T in the films, as it does in the bulk crystal.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3 bulk curve; Sec. 4
- **Would settle it:** Hall n(T), mobility(T) and a Pisarenko analysis against the unfiltered expectation.
- **Summary:** The bulk crystal shows a steeper rise without film barriers; no filtering evidence is given.

### B-11: 616 nm maximum

**Check.** Fig. 3 reads 406 uV/K at 600 K for 616 nm and about 402 for 813 nm. It is the highest plotted value, but the 4 uV/K lead is within any plausible uncertainty (none is stated).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** 406 uV/K is the highest plotted value, barely above 813 nm.

### B-12: Thick films like bulk

**Claim (verbatim).** "Their carrier transport mechanisms more closely resemble those of bulk materials." (Sec. 3)

**Internal evidence.** 616 and 813 nm agree with each other, but sit about 80-105 uV/K above the bulk comparator and have about half its sigma at 300 K (Figs. 3, 4).

**Literature.** No mechanism study.

**Alternatives.** The two thick films may simply share a microstructure.

**Standard practice.** P-15: n and mobility needed.

**Strongest reading.** The two thickest films behave alike.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3-4
- **Would settle it:** Hall data for thick films and a matched bulk sample.
- **Summary:** Thick films resemble each other, not the bulk comparator.

## Group B summary

- Verdicts: 6 Supported, 0 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
