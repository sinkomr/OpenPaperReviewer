# Group E: SRIM simulations, oxidation model and composition

### E-01: Intermixing in the SRIM simulation

**Claim (verbatim).** "Stopping and Range of Ions in Matter (SRIM) simulations indicate irradiation-induced intermixing at the interfaces between the MoSi layer and both the capping and substrate layers." (Abstract, sentence 5; Fig. 6)

Fig. 6 shows Si from the cap and O and Si from the substrate recoiling into the MoSi layer and Mo leaving it. This is what a binary-collision simulation gives. Displacement energies, densities and ion number are not stated, and SRIM treats a static target, as the paper notes. No composition measurement tests the profiles.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. 8
- **Summary:** Recoils cross both interfaces in the simulated profiles.

### E-02: Sputtering does not reach the MoSi

**Claim (verbatim).** "the surface sputtering extracted from SRIM is negligible in this scenario since its rate is below 0.06 atoms per He-ion" (Sec. III C 4, p. 7)

0.06 atoms/ion x 2000 ions/nm2 = 120 atoms/nm2. At 50 to 66 atoms/nm3 (Si, SiO2) this is at most about 2.4 nm, inside the 4 nm cap. The paper's 0.65 nm implies a yield near 0.02, consistent with 'below 0.06'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III C 4
- **Summary:** Even at the bound, under 4 nm of cap is removed.

### E-03: Effective thickness from the oxidation model

**Claim (verbatim).** "This results in a thickness reduction of the thin film due to oxidation in an almost linear way with a total decrease of less than 5 % at 2000 ions/nm2." (Sec. III C 4, p. 7; Eqs. 2-3)

Fig. 10 gives 1/d = 0.2084 nm^-1 at 2000 ions/nm2, so d = 4.80 nm, 4 % below 5 nm. This is the output of the model with the chosen threshold cthr = 1; whether that threshold is right is E-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 2-3, Fig. 10
- **Summary:** Model output at cthr = 1; Fig. 10 shows about 4 %.

### E-04: Rs agreement supports the oxidation model

**Claim (verbatim).** "The resulting resistance increase shows good agreement of measurement and simulation, supporting the phenomenological oxidation model." (Sec. IV, p. 8; Fig. 7)

The predicted rise scales as about 1/cthr, and cthr is free: the paper sets 1 and says 0.95 would fit Film A better. A film fully oxidized to MoO3 and SiO2 would take 0.61 x 3 + 0.39 x 2 = 2.6 O atoms per host atom (2.0 for MoO2 and SiO2). With cthr of 2.0 to 2.6 the predicted rise at 2000 ions/nm2 would be about 1.6 to 2.1 % instead of the plotted 4.2 % (Fig. 7; thinning scales as 1/cthr because the O fraction stays below 1, Fig. 11). The measured changes (about 5 and 6 %, bars about 2 % per point) cannot separate a model with one adjustable scale from any other slowly rising curve. The model also omits the resistivity change from Si incorporation and defects, which the paper treats elsewhere as contributors.

**Authors' reply.** cthr = 1 (one O per host atom) was set before comparison and not fitted, and the paper calls it phenomenological (Sec. III C 4). This shows compatibility at one choice; the Conclusion goes on to call it support.

**Strongest reading.** With cthr near 1, the model gives an Rs rise of the measured order. That shows it can be made compatible, not that it is supported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Eqs. 2-4, Sec. III C 4
- **Would settle it:** A measured oxygen depth profile, or a value of cthr fixed independently of the Rs data.
- **Summary:** The free threshold sets the size; the data cannot discriminate.

### E-05: Tc fall is not a thickness effect

**Claim (verbatim).** "The measured change in Tc therefore cannot be explained by the predicted thickness reduction alone" (Sec. V B, p. 9; Fig. 10)

Fig. 10 is visibly curved. The stronger argument is size: under a 1/d law, Tc = Tbulk (1 - dc/d), a 4 % thinning with dc of order 1 nm changes Tc by about 1 %, against 29 to 38 % measured. The conclusion holds unless cthr were many times smaller than assumed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10, Fig. 4a
- **Summary:** A 4 % thinning cannot plausibly give a 30 to 40 % fall in Tc.

### E-06: Interface Si content in the simulation

**Claim (verbatim).** "For 500 ions/nm2 the Si content at the interface is almost doubled according to the simulation" (Sec. III C 5, p. 8; Fig. 8)

Fig. 8 reads 0.667 at x = 40 A for 500 ions/nm2 against 0.39 initially, a factor of 1.7. The paper notes that SRIM's static target makes this uncertain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** 0.39 to 0.67 at the upper interface.

### E-07: Si incorporation can contribute

**Claim (verbatim).** "The Si incorporation predicted here provides an additional mechanism that can contribute to the irradiation-induced degradation of superconductivity." (Sec. III C 5, p. 8)

Refs. 17 and 43 report lower Tc for Si-richer MoSi [C-004, C-008]. The claim is only that this can contribute. Its size is taken up under E-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-004; C-008
- **Summary:** Si-richer MoSi has lower Tc; the wording claims only a contribution.

### E-08: Attribution of the Tc and Rs changes

**Claim (verbatim).** "attributed to a decrease in the electrically active film thickness and stoichiometry changes in the superconductor" (Abstract, sentence 4)

The paper's own analysis excludes thickness as the main cause of the Tc fall (E-05) and says the separate contributions cannot be quantified. An estimate from Fig. 8 suggests that composition does not close the gap either. At 500 ions/nm2 the excess Si fraction is about 0.277 at the upper interface and 0.065 at the lower, decaying over about 3.4 A (B = 0.29 A^-1, Fig. 11, applied to both, an assumption): the average over 50 A is about (0.277 + 0.065) x 3.4/50 = 0.023. Between Mo fractions 0.53 and 0.61, ref. 17 gives Tc of 4.11 and 5.25 K, about 14 K per unit Si fraction [C-004]. That predicts about 0.3 K, against a measured fall of 1.1 K for Film A (5.26 to 4.17 K). Oxygen loss of thickness adds of order 0.01 K. The estimate uses an average composition, static-target SRIM and a slope from as-grown films, so it is good to perhaps a factor of two. The two films of ref. 17 also differ in thickness (5.4 and 4.9 nm), which this slope ignores.

**Authors' reply.** Sec. III C 5 says the contributions cannot be separated, and Sec. III B that other contributors play a bigger role for Tc. The Abstract states the attribution without either caveat.

**Strongest reading.** Intermixing from simulation is a plausible partial contributor; most of the Tc fall is unexplained.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, Fig. 8, Fig. 10; C-004
- **Would settle it:** Depth-resolved composition of irradiated films, and Tc of co-sputtered films of the same composition profile.
- **Summary:** These are possible contributors; they are not shown to account for Tc.

### E-09: Impact on material composition

**Claim (verbatim).** "examines the impact on detector sensitivity, transport properties and material composition of the thin films" (Abstract, sentence 2)

Sensitivity and transport were measured. No XPS, EDX, EELS or other composition measurement on any irradiated film is reported; everything said about composition comes from SRIM. The paper says so: the Abstract (sentence 5) gives the intermixing as a result of SRIM simulations, Sec. I (last paragraph) says "we use SRIM simulations to investigate the recoil and intermixing effects", and Sec. III C 5 adds "according to the simulation". The sentence states what was studied, and it was studied by simulation. 'Observed intermixing' (Abstract, sentence 6) refers to those simulations. That composition is unmeasured matters for the attribution, judged under E-08.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Figs. 6 and 8
- **Summary:** Composition is examined by SRIM simulation only, as the paper says; none was measured.

## Group E summary

- Verdicts: 7 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
