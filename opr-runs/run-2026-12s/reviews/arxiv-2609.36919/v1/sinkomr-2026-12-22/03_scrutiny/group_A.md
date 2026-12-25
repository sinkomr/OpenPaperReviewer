# Phase 3: Group A, Growth and composition

### A-01: ALD growth of ZnMgO films

**Claim (verbatim).** "Successful ALD growth of ZnMgO films with wide difference in composition and structure" (Highlights, p. 1)

**Internal evidence.** XPS Zn ratios run from 0 to 100 % (Fig. 1a); GIXRD shows wurtzite and rock-salt patterns (Fig. 3a); thickness-per-cycle and density vary smoothly to sharply with composition (Fig. 5).

**Literature.** ALD of ZnMgO is established, as the paper says by citing [16] (not opened).

**Alternatives.** A film that did not grow would not give composition-dependent XPS and XRD.

**Standard practice.** Three independent probes (P-11). Repeat depositions are not reported (P-18), which does not affect the existence claim.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a; paper: Fig. 3a; paper: Fig. 5
- **Summary:** XPS, diffraction and reflectivity together show films spanning 0-100 % Zn with two crystal structures.

### A-02: Zn ratio follows the cycle ratio

**Claim (verbatim).** "The intrinsic Zn ratio matches very well the intended ZnO ALD cycles carried out for the synthesis of the heterostructures and can be approximated by a linear function of the ratio of ZnO cycles performed" (p. 5; Fig. 1a)

**Internal evidence.** Fig. 1a: points lie on the diagonal from 50 to 100 %. Below 50 % they sit under it: about 3.5 % at 5.9 % cycles, 8.5 % at 11 %, 27.5 % at 33 % (reading ±1).

**Literature.** None needed.

**Alternatives.** Preferential sputtering during the Ar+ etch could shift XPS ratios; no standard or bulk-composition check (for example ICP or RBS) is given.

**Standard practice.** No uncertainty or sensitivity factors are stated (P-4, P-5).

**Strongest reading.** The XPS Zn fraction rises monotonically and nearly linearly with cycle fraction, with a deficit of up to about 6 points (40 % relative at 1:16) on the MgO-rich side.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Would settle it:** A sputter-independent composition measurement on several MgO-rich films.
- **Summary:** Linear to within about 6 points, but MgO-rich films fall well below the line in relative terms.

### A-03: Deviation of XPS ratio from Eq. 2 attributed to reduced ZnO growth

**Claim (verbatim).** "The theoretical Zn ratio is higher than the Zn ratio measured by XPS after etching for Zn ratio ≤ 80%, indicating that the when MgO is present in the film, the ZnO growth rate per cycle (GPC) is different" (p. 5)

**Internal evidence.** Eq. 2 divides ZnO thickness by total thickness. That is a volume fraction, not the cation fraction XPS reports. The cation areal density per cycle is GPC × density / molar mass: with the paper's numbers (1.65 and 1.25 Å; 5.55 and 3.33 g/cm³; 81.4 and 40.3 g/mol) it is 6.8e14 Zn and 6.2e14 Mg per cm² per cycle, a ratio of 1.09 rather than the thickness ratio 1.32.

**Literature.** No outside source needed; this is unit arithmetic.

**Alternatives.** For 1:1 the corrected prediction is 52 % Zn (measured 49-50 %), so no suppression need be invoked there. At 1:2 it is 35 % (measured 27.5 %) and at 1:16 6.4 % (about 3.2 %), where a real Zn deficit remains; etch-induced preferential Zn removal or ZnO nucleation delay on MgO could each cause it.

**Standard practice.** Compare areal cation densities (P-22).

**Strongest reading.** In MgO-rich films less Zn is incorporated than the pure-film growth rates predict; near and above 50 % Zn the data show little or no suppression.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** A-04
- **Basis:** paper: Eq. 2; paper: Fig. 1a
- **Would settle it:** Recompute Eq. 2 in moles per unit area, or measure mass gain per cycle in situ.
- **Summary:** A deficit of Zn exists in MgO-rich films, but most of the plotted gap comes from the theoretical curve.

### A-04: Size of the plotted theory-experiment gap

**Claim (verbatim).** "It shows that as the number of ZnO ALD cycles increases, the measured Zn ratio approaches the theoretical value. Conversely, when more MgO cycles are used, the deviation from the theoretical Zn ratio becomes significant." (p. 5; Fig. 1b)

**Internal evidence.** The blue curve in Fig. 1a reads 44.5 % at 33 % cycles, 61.5 % at 50 %, 76 % at 67 % (±1). Eq. 2 with the stated growth rates gives at 50 % cycles 57 % (range 55-59 % over 1.6-1.7 and 1.2-1.3 Å). The curve needs a growth-rate ratio of about 1.6, outside the stated 1.23-1.42. In mole terms (see A-03) the prediction is 52 %.

So at 50 % the plotted relative difference of about 25 % becomes about 4 %; at 67 %, 13 % becomes about 2 %; at 5.9 %, 185 % becomes about 100 % (reading of the measured point dominates).

**Literature.** None needed.

**Alternatives.** An unstated different GPC could have been used for the curve; the paper gives none.

**Standard practice.** Derived curves should be reproducible from stated inputs (P-15).

**Strongest reading.** The stated trend holds (the gap is small at high Zn and large in MgO-rich films), but its size is much smaller than Fig. 1b shows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2; paper: Fig. 1a
- **Would settle it:** The GPC and densities actually used for the curve, and a molar recalculation.
- **Summary:** The trend holds, but the plotted theory curve does not follow from Eq. 2 with the stated growth rates, and Eq. 2 is not a cation fraction, so Fig. 1b overstates the gap.

### A-05: Carbon removal by etching

**Check.** No survey spectra or table of carbon content appear, so the numbers cannot be checked. Nothing in the paper conflicts with them.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, no carbon data shown
- **Would settle it:** A table of C, O, Zn and Mg at.% for each surface state.
- **Summary:** No carbon spectra or concentrations are shown.

### A-06: Etch leaves the coating intact

**Claim (verbatim).** "erosion of the coatings themselves was negligible after comparison of the survey composition between a first erosion and a second erosion stage" (Methods, p. 3)

**Internal evidence.** No data for the first and second erosion are given. An unchanged survey composition does not exclude removal or mixing of part of a 2-3 nm top layer.

**Literature.** None checked.

**Alternatives.** Ar+ mixing of the top layers could bring 16/16* and 16*/16 surfaces closer together; the differing Zn ratios (58 % and 40 %, Fig. 2) show they are not fully mixed.

**Standard practice.** Show the two spectra or a removed-thickness estimate (P-9).

**Strongest reading.** Not evaluable from what is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, comparison not shown
- **Would settle it:** Thickness loss by XRR before and after erosion on a laminate.
- **Summary:** The comparison is not shown; it bears on the surface layers of the laminates.

### A-07: Series 2 composition near 50 % for thin periods

**Check.** Fig. 2: 1 to 4 cycle samples read 48.5-50 %; 8/8* about 52 % and 8*/8 about 52.8 % (±0.5). The statement holds as about 50 ± 3 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** A table of the Fig. 2 values.
- **Summary:** The 8/8 pair reads about 52-53 %, slightly outside the stated band.

### A-08: Thick-period deviation from XPS depth weighting

**Check.** The ZnO-terminated 16/16* reads 58 %, the MgO-terminated 16*/16 40 % and 32*/32 10 %: the deviation follows the top layer and grows with period. Depth weighting explains this without any change in average composition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The sign of the deviation follows the terminating layer, as depth weighting requires.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-04, A-06, A-07
- Registry changes made in this phase: none
