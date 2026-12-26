# Group A: Structure and composition (XRD)

### A-01: Undoped sample single phase

**Check.** Fig. 1a indexes all visible reflections to the hexaferrite and the residual is flat (P-5). Single phase holds at XRD sensitivity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Summary:** Fit with flat residual and no extra peaks.

### A-02: Eu assigned to Fe sites

**Claim (verbatim).** "Rietveld refinement of the X-ray diffraction patterns suggested the occupancy of the Eu atoms at the sites of Fe atoms instead of the Ba atoms." (Abstract; also Sec. 3.1 and Conclusions)

**Internal evidence.** Table 1 lists compositions but no site occupancies, no constraints and no comparison with a Ba-site model. The paper quotes Eu3+ (6-fold) 0.945 A against Fe3+ 0.645 A, so Fe-site substitution should expand the cell; the volume instead falls in four of the five Eu samples (697.37 to 698.46 A3 against 698.69 A3 for BM) and rises by only 0.25 A3 in B10E02. The conclusion says the Eu substituted "at the Ba-sites" while also saying Eu3+ occupies Fe3+ sites. Refined compositions with 0.12 to 0.25 Eu per formula unit sit beside physically impossible oxygen contents (A-05), so the refinement model cannot be taken as validated. The Conclusions add that micro-Raman confirmed the site; Sec. 3.2 has no site-resolving test, and the band changes it uses come with Ba deficiency and hematite (B-02, B-03).

**Literature.** No cited source determines the site in these samples. The introduction cites Eu substitution at Ba sites for related materials.

**Alternatives.** Eu on Ba sites (smaller ion, so the cell would contract, as observed); Eu in a separate perovskite (the minor phase fitted as BaFeO3 in Pbnm, absent in Eu-free BM, could be EuFeO3, a Pbnm orthoferrite [C-005]; this is a hypothesis). Neither is excluded.

**Standard practice.** Cu K-alpha data on a multiphase powder with a heavy Ba sharing the structure needs occupancies, esds and a model comparison (P-8).

**Strongest reading.** Eu is detected in the samples (XPS); where it sits is not determined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Table 1; Sec. 1 ionic radii
- **Would settle it:** Refined occupancies with esds for Eu on Ba and on each Fe site, with fit statistics for both models (better: synchrotron or neutron data, Eu L-edge XAS, or STEM-EDS mapping).
- **Summary:** No occupancies or model comparison shown, and the cell volume moves against the radius argument.

### A-03: Eu site said to promote hematite

**Claim (verbatim).** "This promoted the formation of the secondary phase α-Fe2O3 (hematite)." (Abstract; Conclusions)

**Internal evidence.** Every recipe with hematite above 3.4 % has less than one Ba per 12 Fe. If only the Ba content sets the amount of hexaferrite (Ba x Fe12O19), the leftover Fe gives hematite mass fraction 6(1-x)M(Fe2O3)/[x M(BaFe12O19) + 6(1-x)M(Fe2O3)], with M = 159.69 and 1111.46 g/mol: 8.7, 17.7, 27.0, 36.5 % for x = 0.9, 0.8, 0.7, 0.6. Table 1 gives 8.86, 13.9, 20.07, 26.39 % for those samples: the same trend, with equal or smaller amounts (10 points smaller at x = 0.6). B10E02 (x = 1, y = 0.2) has 3.35 %, against about 1.4 % if 0.2 Eu per formula unit displaced Fe, so a small Eu contribution is not excluded. Sec. 3.1 itself attributes hematite to the non-stoichiometric Fe and Ba amounts.

**Alternatives.** Ba deficiency (nominal excess Fe). No Eu-free Ba-deficient control separates it from any Eu effect (P-3).

**Standard practice.** A control series varying Ba alone is needed for the causal claim.

**Strongest reading.** Ba-poor, Eu-containing samples contain hematite; the data do not show Eu or its site causing it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, Table 1
- **Would settle it:** Ba-deficient samples without Eu (x = 0.9 to 0.6, y = 0) refined the same way.
- **Summary:** The Ba shortfall in the recipes alone predicts as much hematite as found or more, so the rise needs no Eu site effect.

### A-04: Impurity fraction rises with Eu/Ba

**Check.** Total impurity is 10.1, 17.2, 21.7, 26.8 % at Eu/Ba 0.11, 0.25, 0.29, 0.33: it rises, with local slopes from about 50 to 125 per unit ratio. Eu/Ba varies mainly through Ba, so it is not an independent variable (A-03).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Monotonic but not linear; the ratio is tied to the Ba content.

### A-05: Excess oxygen from refinement

**Claim (verbatim).** "The chemical composition in the hexaferrite structure suggests excess amount of oxygen atoms (δ) in the range of 2 - 4 per formula unit." (Sec. 3.1, p.7; Table 1)

**Internal evidence.** Magnetoplumbite AB12O19 has 19 oxygen positions per formula unit. Table 1 reports O20.87 to O23.06, including O21.22 for undoped BM. Charge balance with Ba2+ and 12.11 Fe3+ gives about O19.2. The XPS section of the same paper reports oxygen deficiency.

**Alternatives.** An unconstrained light-atom occupancy correlating with background or thermal factors in laboratory XRD.

**Standard practice.** Physically bounded occupancies (P-8).

**Strongest reading.** The refinement does not determine the oxygen content, and its occupancy model needs checking.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; Sec. 1 (magnetoplumbite formula units)
- **Would settle it:** Re-refine with oxygen occupancies fixed at or constrained to at most 1.
- **Summary:** Refined O of 20.9 to 23.1 exceeds what the stated structure and charges allow.

### A-06: Cell volume falls with Eu/Ba

**Check.** Volumes are 698.690, 698.456, 698.937, 698.213, 697.974, 697.370 A3 in order of Eu/Ba 0, 0.11, 0.2, 0.25, 0.29, 0.33. The total change is 0.2 % and B10E02 breaks monotonicity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Holds as an overall tendency; B10E02 is larger than BM.

### A-07: Lattice parameter trends

**Check.** c is 23.21937, 23.22821, 23.22056 A for BM, B09E01, B08E02 (up then down); the other series 23.22229, 23.21867, 23.21419 A falls.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** The stoichiometric series is not monotonic in c.

### A-08: Monotonic Fe-O bond trends

**Check.** Fe1-O is 1.9666 A (Eu/Ba 0.11) and 1.9670 A (0.2), so it is not monotonic. BM has esds of 0.009 to 0.025 A, larger than the claimed changes from BM; the five Eu samples agree with one another to about 0.001 A despite their different Eu content.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** B10E02 breaks monotonicity and BM esds exceed the shifts.

### A-09: Compressive strain from size-strain plots

**Claim (verbatim).** "the analysis shows the compressive lattice strain for both hexaferrite and hematite phases." (Sec. 3.1, pp.8-9)

**Internal evidence.** The paper writes (d beta cos theta)^2 = (K lambda/D)(d^2 beta cos theta) + epsilon^2/4. Peak widths give epsilon^2; a negative intercept is an unphysical fit result, not compression. Table 1 also has a positive 1.59 % for B10E02 hematite, against "both phases".

**Strongest reading.** Strain magnitude and sign are not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1 equation, Table 1
- **Would settle it:** Show the size-strain plots with intercepts and errors.
- **Summary:** The stated plot gives strain squared from its intercept, so it cannot give a sign.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
