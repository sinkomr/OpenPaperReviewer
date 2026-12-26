# Phase 3: Group E, Calculations and photoemission

### E-01: DFT reproduces structure and moments

**Claim (verbatim).** "Density functional theory calculations, benchmarked against X-ray photoelectron spectroscopy, accurately reproduce the electronic structure and magnetic moments" (Abstract, sentence 5)

**Internal evidence.** Moments: 0.76 and 0.52 muB per f.u. against 0.33 muB measured at 5 T (factors 2.3 and 1.6); p. 9 says "These value are larger than the measured magnetization", yet the conclusions call them consistent. Spectra: Fig. 7(a) XPS is high from -9 to -5 eV where the calculation is small; p. 9 calls the SmRh2 agreement "worse". Fig. 8(a) is closer but misses peak positions and the deep-energy weight. The moments are compared with mu_eff (0.77, 0.56), which the paper itself says is only qualitative.

**Literature.** DFT+U for Sm compounds gives compensating spin and orbital moments [C-003], agreeing in kind.

**Alternatives.** Ordered moment is reduced by crystal fields or unsaturation (5 T may not saturate SmIr2); XPS is affected by surface oxide and substrate (E-02). p. 9 notes that the spectra are at room temperature and the calculation ferromagnetic, and that the SmRh2 data may be shifted in energy; the abstract carries none of these caveats.

**Standard practice.** Compare like with like, with cross-sections and a background (P-11, P-12).

**Strongest reading.** The calculation gives a strongly compensated Sm moment below 1 muB and a d-band DOS of roughly the measured width near EF.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 7(a), 8(a); p. 9; Tables S2, S3
- **Would settle it:** Cross-section-weighted spectra on a clean surface, and the ordered moment from high-field data.
- **Summary:** Calculated moments are 0.76 and 0.52 muB against 0.33 measured, and the convoluted DOS departs visibly from XPS, as the body text partly says.

### E-02: Choice of U and J

**Claim (verbatim).** "we arrived at a conclusion that the best parameters are U = 5.5 eV for SmRh2 , U = 6.5 eV for SmIr2 and J = 1.25 eV for both compounds" (Sec. III.c)

**Internal evidence.** At J = 1.25 eV the moments change little with U (Rh 0.84 to 0.67), and no fit measure or comparison of spectra at different U is shown. XPS (Mg K-alpha, room temperature) has no stated surface preparation or specimen form; reference [48] promises "XPS spectra of SmIr2 and carbon tape", which the supplement does not contain.

**Literature.** The U range is cited to Gotsis and Mazin, who studied SmAl2 and SmZn [C-003].

**Alternatives.** Oxide or carbon signal in the valence band.

**Standard practice.** Clean surface, background removal, stated criterion (P-11, P-12).

**Strongest reading.** U in the usual range with large J gives the smallest moments, closest to experiment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8-9; Tables S2, S3; reference [48]
- **Would settle it:** Show spectra for several U and the carbon-tape background.
- **Summary:** J near 1.25 eV follows from the moments; no stated measure picks U = 5.5 against 6.5, and the XPS specimen state is not described.

### E-03: J controls the moment

**Claim (verbatim).** "the on-site Hund’s exchange parameter J strongly controls the Sm magnetic moment" (Abstract, sentence 6)

**Internal evidence.** SmIr2 at U = 6.5 eV: 2.48, 2.22, 1.92, 1.31, 0.52 muB for J = 0.25 to 1.25 eV; changing U at fixed J changes much less. SmRh2 has metastable low-J solutions with quenched spin (p. 9).

**Literature.** None needed.

**Alternatives.** Different metastable solutions; the SmRh2 J = 0.5 rows show this and the paper says so.

**Standard practice.** Report solution searches (P-12).

**Strongest reading.** As written, within this DFT+U scheme.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Tables S2, S3
- **Summary:** At fixed U the moment falls steeply as J rises.

### E-04: Mechanism: enhanced spin polarization

**Claim (verbatim).** "controls the Sm magnetic moment through enhanced spin polarization" (Abstract, sentence 6)

**Internal evidence.** Not counted as headline: it is an explanatory rider on E-03, and the abstract's result (J controls the moment) stands without it. SmIr2, U = 6.5: spin 5.00, 4.98, 4.92, 4.42, 3.64 muB and orbital -2.52, -2.76, -3.00, -3.11, -3.12 as J goes 0.25 to 1.25. SmRh2, U = 5.5: spin 4.94, 4.61, 4.07 and orbital -2.94, -3.57, -3.31 for J = 0.75 to 1.25. The net moment falls because the spin moment drops; in SmIr2 the orbital magnitude also rises, while in SmRh2 it is not monotonic in J (at U = 6.5 eV it is 3.71 at J = 0.25 and 3.39 at J = 1.25).

**Literature.** None needed.

**Alternatives.** "Spin polarization" might mean something other than the spin moment; the paper does not define it. SmRh2 does gain spin moment from J = 0.5 to 0.75 eV, but the J = 0.5 solution is the quenched metastable one and the net moment rises there.

**Standard practice.** Not applicable.

**Strongest reading.** J controls the net moment by changing the balance of spin and orbital parts; the spin part decreases with J.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables S2, S3
- **Would settle it:** State the mechanism as the tables show it.
- **Summary:** Apart from the quenched SmRh2 solutions, the tables show the Sm spin moment falling, not rising, as J increases.

### E-05: Rh moment larger than Ir

**Check.** At J = 1.25 eV, Rh/Ir totals are 0.84/0.71 (U=5), 0.76/0.75 (5.5), 0.71/0.55 (6), 0.68/0.52 (6.5) muB. At a common U = 5.5 they are equal within rounding, so the difference quoted (0.76 against 0.52) comes partly from using different U. Static ordered moments are also being compared with paramagnetic mu_eff.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S2, S3
- **Would settle it:** correction of the statement or the figure it cites
- **Summary:** The ordering holds at J = 1.25 eV for most U but vanishes at U = 5.5 eV, one of the two chosen values.

### E-06: Fermi-level environment

**Check.** Fig. 9 agrees. For SmIr2 EF sits on a steep slope, so the number is sensitive to U and EF; no k-mesh is stated (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Summary:** 5.05 against 3.66 per cell.

### E-07: Flat bands from 4f

**Check.** Figs. 10-11 carry no orbital weights. 4f character near +0.2 eV is plausible from the DOS peaks in Fig. 9, but the band assignment is not shown; [67], cited for it, was not opened and is not orbital-resolved evidence from this study.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 10, 11
- **Would settle it:** correction of the statement or the figure it cites
- **Summary:** No orbital-resolved bands are shown and the magnetization direction is not stated.

### E-08: Small 4f weight at EF

**Check.** Sm partial DOS near EF is small compared with Rh/Ir in Fig. 9.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 7-9
- **Summary:** The partial DOS show it.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-06
- Registry changes made in this phase: none
