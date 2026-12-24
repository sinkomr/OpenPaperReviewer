# Phase 3: Group D

### D-01: Poole-Frenkel rejected

**Check.** Fig. S3 fits give εr = 49 and 80 against an expected optical value near 4.5; a rough two-point estimate from Fig. 2a (5 nm, 300 K) gives about 40. This is the usual test. It rejects simple Poole-Frenkel emission, not every trap-mediated process.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Summary:** Unphysical dielectric constants are a sound reason to reject simple Poole-Frenkel emission.

### D-02: tunneling dominates at low temperature

**Claim (verbatim).** "Direct quantum tunneling was found to dominate at low temperatures, along with contributions from trap-assisted tunneling." (Abstract)

**Internal evidence.** Rebuilding the 2 K model from Eqs. 5-7, 10 and Table I (no image term, m1 = m0) reproduces Fig. 4c within about 20% up to 2 MV/cm, but up to 1.7 times high at 3 MV/cm (3.5 nm, Fig. 4d: within about 40%), and gives the split. 5 nm: the tunneling term is 0.1% of the current at 1 MV/cm, 3% at 1.5, 37% at 2, 93% at 3. 3.5 nm: 33% at 0.5, 46% at 1, 93% at 2. The rest is the linear plus cubic polynomial labelled TAT. So within the fitted model, direct tunneling dominates only at high field. Elsewhere: near 1 MV/cm the two thicknesses carry nearly equal J (Fig. 2g, h), where their fitted tunneling terms differ about 500-fold; the ohmic coefficients (6.9e-11, 4.9e-11) barely depend on thickness, although a mid-barrier two-step tunneling rate should fall steeply with d (about e^2.7 for 1.5 nm extra).

**Literature.** No source decides this for these devices.

**Alternatives.** The authors can reply that trap-assisted tunneling is also quantum tunneling and is named in the claim, and that direct tunneling does dominate the 3.5 nm fit above about 1 MV/cm; the dominance claimed for the direct channel still holds only in part of the range. Leakage through pinholes, edges or local paths, a measurement offset, or hopping would give a nearly thickness-independent ohmic current. Area scaling would test this; none is reported although electrodes of 50-150 µm were made.

**Standard practice.** Area and thickness scaling and a current-floor statement (P-4, P-5, P-15).

**Strongest reading.** Low-temperature current is weakly temperature dependent and, at high field, can be fitted by a tunneling form with a free prefactor. The low-field channel is unidentified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Eqs. 5-7, 10; Figs. 2g, h, 4c, d
- **Would settle it:** J against electrode area at 2 K, and against at least three thicknesses.
- **Summary:** At best shown for high fields; the authors' own fit makes most of the lower-field current a phenomenological ohmic term.

### D-03: thermal activation at high temperature

**Check.** Figs. 2c, d and S5 show current rising by more than two orders of magnitude from 100 to 400 K with an approximately Arrhenius region above 300 K. This establishes a thermally activated process; which one is judged under D-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c, d, S5
- **Summary:** The data show thermally activated conduction at high temperature.

### D-04: Richardson-Dushman for the activated channel

**Claim (verbatim).** "it is reasonable to adopt the Richardson-Dushman (R-D) equation22,23 for JTA (E, T ) to describe the TA contribution." (pp. 5-6)

**Internal evidence.** Over-barrier emission from the metal is assumed by analogy. The prefactor has to be reduced to 3.5e-5 and 3.9e-4 of the Richardson value (Table I), and Tables S2, S3 vary it from 4.9e-3 to 2.4e-5. Activation energies from the model (0.34-0.48 eV) and from the data (0.19-0.32 eV) differ; the text attributes this to direct tunneling at high field.

**Literature.** [22, 23] are the original thermionic emission papers; they do not address thermal conduction through an oxide with a high trap density.

**Alternatives.** Phonon-assisted trap tunneling, hopping in a defect band and interfacial-layer transport all give activated current. None is tested; only Poole-Frenkel is.

**Standard practice.** Distinguish mechanisms by thickness dependence and by the field dependence of the activation energy (P-6).

**Strongest reading.** The equation is a serviceable fitting form.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 8; Table I; Tables S2, S3
- **Would settle it:** Thickness series and fits of competing activated models to the same data.
- **Summary:** Over-barrier emission is assumed, with prefactors 1e-5 to 5e-3, and competing activated mechanisms are not excluded; the fitted barrier U0,TA relies on it.

### D-05: few parameters

**Claim (verbatim).** "It is remarkable that only five and four parameters are needed in the modeling of the 3.5 and 5 nm HZO devices, respectively, to obtain high-quality fitting" (p. 6)

**Internal evidence.** Those counts apply to one temperature at one limit (Table I). Tables S2, S3 use up to eight per temperature (J0,QT, U0,QT, m2, σ3, γ3, J0,TA, U0,TA, λD), refitted at each of seven temperatures, and they wander: U0,QT 0.40-0.70 eV, m2 0.15-0.25, J0,QT 5.4e-12 to 2.4e-8, γ3 7.6e-33 to 3.5e-21 (5 nm, where the main text drops γ3). γ3 = 1.0e-28 recurs, as a bound would. Visible misfit is present in Fig. 4b, f.

**Literature.** No outside source used.

**Alternatives.** Flexible fits with per-temperature parameters can match smooth curves whatever the mechanism.

**Standard practice.** A global fit with shared physical parameters, uncertainties and stated bounds (P-2, P-3, P-7).

**Strongest reading.** At each temperature, a handful to eight parameters reproduce one branch of one device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Tables S2, S3; Fig. 4
- **Would settle it:** One global fit with U0, m and prefactor held common, reported with covariances.
- **Summary:** The count holds only per temperature and limit; physical parameters are not common across temperatures.

### D-06: mass consistent with literature

**Claim (verbatim).** "We therefore performed extensive modeling searching for fitting parameters so that the value of m2 /m0 obtained from the multi-parameter fitting is consistent with those found in the literature31,46 , which further improves the reliability of the value of U0,QT" (p. 6)

**Internal evidence.** Table I has m2/m0 = 0.25 for both films; Tables S2, S3 range 0.15-0.25. No search range, cost function or the alternative solutions are shown.

**Literature.** [46], opened, assumes m = 0.38 m0 for HZO [C-011]; Mallick et al. use 0.4 m0 [C-001]. Ref. 31 was read only as an abstract, which says it proposes a method to extract the mass and gives no value [C-010]. So agreement with [46] is not there for 0.25 or 0.15.

**Alternatives.** Choosing solutions so that m matches an expectation selects U0 through their correlation; it does not test U0.

**Standard practice.** Show the U0-m-J0 degeneracy (P-7).

**Strongest reading.** A mass of 0.15-0.25 is one choice in a degenerate family.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; C-011; C-001
- **Would settle it:** Confidence region in (U0, m2) with J0 fixed by geometry.
- **Summary:** Selecting fits to a literature mass cannot validate the barrier, and one cited source uses 0.38, not 0.25 or less.

### D-07: low-temperature fits agree

**Check.** Fig. 4c, d curves follow the points closely, and the rebuilt model matches them within about 40% up to 2 MV/cm. The points in Fig. 4 are however 2-3 times below Figs. 2a, b and 3a, b at the same field and temperature (5 nm, 2 K, 3 MV/cm: 1.7e-3 against about 4e-3 to 5e-3 A/cm2); which device or branch was fitted is not said. A constant factor changes J0 more than shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 2a, b, 3a, b
- **Would settle it:** State the device and branch fitted and reconcile the scales.
- **Summary:** The fits follow the plotted points, whose values do not match the other figures.

### D-08: prefactors do not affect barrier and mass

**Claim (verbatim).** "The small prefactors resulted from the numerical modeling do not affect the determination of the values of the barrier height and the effective mass." (p. 6)

**Internal evidence.** Eq. 5 is an absolute current density; J is already per unit area, so J0 should be of order unity. It is 7.7e-9 and 1.3e-8. Because the tunneling current depends exponentially on U0, J0 and U0 are not independent of each other. Calculation (Eqs. 5-7, J0 = 1, the fitted σ3 and γ3, data from Fig. 4c, d, 1-3 MV/cm, no image term): 5 nm is matched within a factor 1.7 by U0 = 1.7 eV at m2 = 0.25; 3.5 nm within a factor 1.8 by U0 = 1.2 eV at m2 = 0.6 (at m2 = 0.25 the best, 2.6 eV, is off by up to 5). For 5 nm at 1.75 eV the match is within about 20%. At m2 = 0.38-0.4, the literature values, the best fits are 1.4 eV (5 nm) and 1.65-1.7 eV (3.5 nm), within a factor 2-3. So fixing the prefactor gives about 1.2-2.6 eV, well above 0.5-0.6 eV.

**Literature.** Simmons gives the absolute-current formula [C-008, abstract only]; with a free prefactor the height is set by the field dependence alone.

**Alternatives.** Table I says J0 covers units, sample size and sample factors; J is already per area, and no unit conversion is shown that gives 1e-8. A prefactor of 1e-8 could mean conduction through a tiny fraction of the area, in which case U0 describes those spots, or a wrong thickness or barrier. Neither is tested.

**Standard practice.** Fix J0 from the geometry, or justify its value, and report the degeneracy (P-15).

**Strongest reading.** The fitted U0 reproduces field dependence when J0 is free. It is not determined independently of J0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. 5-7; Table I; Fig. 4c, d
- **Would settle it:** Area-scaled data fitted with J0 = 1 and a joint U0-m2 confidence region.
- **Summary:** With J0 fixed at 1, the same data give barriers of 1.2-2.6 eV; the barrier depends directly on the prefactor.

### D-09: model accounts for all observations

**Claim (verbatim).** "We developed a minimal model that accounts for all experimental observations" (Abstract)

**Internal evidence.** Fig. 4 shows fits to single positive-bias branches at each temperature with temperature-specific parameters. The model has no hysteresis or loop reversal (C-06 is verbal). Its tunneling term gives 1-6% change from 2 to 80 K against 25-57% observed (B-06), leaving the rest to refitted trap parameters. It does not give the nearly equal low-field J of the two thicknesses from tunneling (D-02). Branches in Fig. 4 differ in scale from Figs. 2, 3 (D-07).

**Literature.** No outside source used.

**Alternatives.** A sum of a WKB term, a thermionic term and an odd polynomial can fit many smooth J-E curves.

**Standard practice.** Predict data not used in the fit: other thickness, area or temperature (P-9).

**Strongest reading.** A three-channel phenomenological sum fits individual J-E branches at each temperature when its parameters are refitted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Tables I, S2, S3; Figs. 2e, f, 3
- **Would settle it:** A global model tested against the loops and the temperature dependence.
- **Summary:** It fits single branches with refitted parameters; hysteresis, its reversal and the size of the T^2 rise are not accounted for.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-08
- Registry changes made in this phase: none
