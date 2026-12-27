# Group D: Chemistry (XPS depth profiling)

Re-read: §2 (XPS), §3.3 (pp. 7–9), §4; Fig. 3 at 300 dpi. Values read from Fig. 3(e): O/Ti ≈ 0.31, 0.305, 0.283, 0.257, 0.252, 0.217, 0.15; C/Ti ≈ 0.13 at all temperatures; N/Ti ≈ 0.82–0.83 at all temperatures. The y-axis is labelled "Normalized to Ti2p at. conc. (%)" although the values are ratios.

### D-01: Carbon ≈6 at.%, unaffected by RTA

**Check.** From Fig. 3(e), Ti fraction ≈ 1/(1 + 0.82 + 0.31 + 0.13) ≈ 0.44, so C ≈ 0.13 × 0.44 ≈ 6 at.%, constant within the plotted precision. The C 1s peak sits near 282 eV (Fig. 3(d)), the carbide region rather than adventitious carbon (≈284.8 eV); the paper does not comment, and the quantification method is not stated (P-37). The value and its constancy are supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Measured O/Ti reduced by ≈50%

**Claim (verbatim).** "annealing has the largest effect on the measured oxygen-to-titanium ratio, reducing it by approximately 50%." (§3.3, p. 8)

**Internal evidence.** Fig. 3(e): 0.31 → 0.15, a ≈52% reduction; Fig. 3(c) shows the O 1s intensity falling, most visibly at 900 °C. One spectrum per sample after the tenth sputter cycle; no uncertainty; sensitivity factors, background and transmission correction not stated (P-37). The paper says the absolute value may be overestimated by re-adsorption, and calls the ratio "measured", which is the right scope. The time between RTA and XPS, and air exposure, are not stated (P-38, P-50).

**Literature.** Re-adsorption of O on freshly sputtered TiN in vacuum [32] (record only).

**Alternatives.** (i) Annealing lowers the grain-boundary area available for post-anneal air oxidation, which the paper itself offers as a mechanism; then the reduction is in oxygen picked up after annealing, not in oxygen present during the anneal. (ii) Different exposure times before measurement. (iii) Preferential sputtering effects differing with microstructure. None is excluded, but all of them still give a lower measured O/Ti; they affect interpretation (D-07, E-05), not the measurement.

**Standard practice.** Repeat profiles, stated quantification, and a complementary bulk method (ERDA, RBS, SIMS) for oxygen (P-37, P-43).

**Strongest reading.** As written: the XPS-measured O/Ti after ten sputter cycles fell by about half.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: Relative trend meaningful despite re-adsorption

**Claim (verbatim).** "Since all samples were measured under identical conditions, however, this contribution should affect them similarly, and the relative trend remains meaningful." (§3.3, p. 8)

**Internal evidence.** Identical sputter and acquisition conditions are stated (§2). Re-adsorption also depends on the surface's reactivity (grain size, defect density, N vacancies), which is exactly what annealing changes, so "affect them similarly" is an assumption. The trend's size (factor two) makes it unlikely to be wholly a re-adsorption artefact, but its magnitude is uncertain.

**Literature.** [32] (record only) concerns adsorption on Ti and TiNx in vacuum.

**Alternatives.** Microstructure-dependent re-adsorption; not tested.

**Standard practice.** Acquire spectra at varying delay after sputtering, or compare with an ex-situ bulk method (P-38).

**Strongest reading.** Under identical conditions, the measured O/Ti trend is unlikely to be produced entirely by re-adsorption; its size may be.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2, §3.3 p. 8
- **Would settle it:** O 1s intensity vs time after the final sputter cycle for the as-deposited and 900 °C samples.

### D-04: Shift toward a Ti–N-dominated chemical environment

**Claim (verbatim).** "X-ray photoelectron spectroscopy depth profiling shows reduced oxygen-related bonding and a shift toward a Ti–N-dominated chemical environment after annealing." / "accompanied by slightly increased Ti–N and N 1s contributions" (abstract; §4)

**Internal evidence.** Reduced oxygen is shown (D-02). For nitrogen, Fig. 3(e) shows N/Ti constant at ≈0.82–0.83 for all seven samples: no increase relative to Ti. The "slight increase" refers to raw intensities in Fig. 3(a,b), which are not normalised and differ by a few percent. The Ti 2p envelope "does not change substantially" (p. 8) and was not fitted, so no Ti–N vs Ti–O–N component fractions are shown (P-37). The O 1s peak at ≈531.3 eV is not assigned to a specific chemical state. With O/Ti halved and N/Ti constant, the O share of the anion sites falls from ≈27% to ≈15%, which is "more Ti–N dominated" only in that sense. N/Ti ≈ 0.82 also shows the film remains N-deficient by XPS, though Ar+ sputtering preferentially removes N, so the absolute N/Ti is uncertain (P-38).

**Literature.** Ti 2p overlap is noted from [30, 31] (records only).

**Alternatives.** Preferential N sputtering could mask a real N increase; equally, it could not be shown to exist.

**Standard practice.** Fitted Ti 2p components (TiN, TiOxNy, TiO2 with satellites) and quantified N/Ti with stated sensitivity factors (P-37).

**Strongest reading.** The oxygen fraction falls with N/Ti unchanged, so the anion share of oxygen falls; no increase in Ti–N bonding or N content is shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 3(e); §3.3 p. 8
- **Would settle it:** fitted Ti 2p and N 1s components with quantified TiN and TiOxNy fractions for each sample.

### D-05: O/Ti decreases gradually then drops sharply at 800–900 °C

**Check.** Fig. 3(e): steps of 0.005–0.03 per 100 °C to 800 °C, then 0.067 from 800 to 900 °C. As an observation from single measurements without uncertainty, supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-06: O decrease accompanied by RRR increase

**Check.** Both trends are shown (Figs. 1(c), 3(e)); "accompanied by" and "consistent with" are hedged. Note that RRR rises roughly linearly from 400 to 900 °C while O/Ti changes mostly at 900 °C, so the two do not track each other closely.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-07: Annealing may remove interstitial or weakly bound oxygen

**Claim (verbatim).** "First, annealing at higher temperatures may promote the removal of interstitial or weakly bound oxygen from the film, leading to a more stoichiometric TiN composition [33]." (§3.3, p. 8)

**Internal evidence.** Hedged ("may"). The paper itself says the measurements "cannot distinguish the removal of interstitial oxygen from changes in local oxide or oxynitride environments" (p. 8), and offers a second mechanism (less grain-boundary area for later oxidation). "More stoichiometric" is not shown: N/Ti stays at ≈0.82 (Fig. 3(e)).

**Literature.** [33] could not be accessed beyond its record [C-005]; its title concerns oxygen impurity in N2 during annealing, which could equally bear on oxidation by the annealing gas.

**Alternatives.** Reduced post-anneal oxidation (paper's own second mechanism); oxygen redistribution to the surface or the Si interface, outside the sampled depth.

**Standard practice.** A depth-resolved bulk oxygen measurement before air exposure, or in-situ XPS after anneal (P-38, P-50).

**Strongest reading.** Oxygen removal during annealing is one of two possible explanations for the lower measured O/Ti; neither is tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.3 p. 8; Fig. 3(e); C-005
- **Would settle it:** SIMS or ERDA oxygen depth profiles of as-deposited and 900 °C films measured after identical air exposure.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05 (E-01, E-05, E-09, F-03)
- Registry changes made in this phase: none
