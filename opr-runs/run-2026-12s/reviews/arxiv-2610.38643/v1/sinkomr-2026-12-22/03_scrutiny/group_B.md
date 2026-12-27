# Phase 3: Group B, Chemical state

### B-01: Films are oxide-dominated at the surface

**Claim (verbatim).** "Across all films, oxidised Te components dominate the Te 3d envelope" (Results p.7, Figs. S5-S6)

**Internal evidence.** Te4+ doublets are far larger than the Te0 doublets in all nine Te 3d spectra. This describes the probed surface only; see B-04.

**Literature.** Liu et al. found, by bulk-sensitive XANES, a Te/TeO2 ratio near 4/6 in films made similarly [C-001], so oxide dominance at the surface need not hold through the film.

**Alternatives.** Air oxidation of the surface gives the same spectra.

**Standard practice.** Depth profiling would extend this to the bulk.

**Strongest reading.** The analysed surface is mainly Te4+.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S5, S6
- **Summary:** Te4+ peaks dominate every spectrum.

### B-02: Te0 in the TeOx reference

**Claim (verbatim).** "The TeOx reference shows residual Te0 even in the nominal oxide, with Te0 fractions of 0.8%, 0.7%, and 0.6% at take‑off angles 90°, 120°, and 150°" (Results p.7, Table S1)

**Internal evidence.** The percentages sum with O and Te4+ to 100. From the raw areas, Te0/(Te0+Te4+) is 4169/(4169+170166) = 2.4%, 2.1% and 1.9%.

**Alternatives.** Small components are sensitive to line shape and background choice.

**Standard practice.** State the quantification basis and uncertainty (P-13) [C-011].

**Strongest reading.** Te0 is about 2% of the Te signal at the surface.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1
- **Would settle it:** Quote Te0/(Te0+Te4+) with a fit uncertainty.
- **Summary:** These are atomic percent of all elements, not a fraction of Te.

### B-03: Short anneal leaves more Te0

**Claim (verbatim).** "Te0 increases substantially to 1.7%, 1.6%, and 1.4% at 90°, 120°, and 150° (Table S2), indicating kinetically limited oxidation" (Results p.7)

**Internal evidence.** Te-fraction values are 5.2%, 4.9%, 4.1% (from raw areas). The reference has 2% after a different anneal time (9 h per the Table S1 caption), so Se and time both differ.

**Alternatives.** Se may itself reduce some Te4+, which would also raise Te0; no as-deposited or 1.5 h Se-free film was measured.

**Standard practice.** Matched controls (P-3) and replicates (P-5).

**Strongest reading.** The 1.5 h Se film shows more surface Te0 than the other two films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables S1, S2
- **Would settle it:** A Te0 time series including the as-deposited film, with and without Se.
- **Summary:** The increase is in the table; its cause is not isolated.

### B-04: Te0 suppressed to 0.4%

**Claim (verbatim).** "suppresses residual Te0 to approximately 0.4%" (Abstract; conclusion)

**Internal evidence.** Te0 falls from 1.4-1.7 to 0.4 at.% of all atoms; as a fraction of Te this is 1.3, 1.1 and 1.2% (areas in Table S3). O/Te4+ is about 2.0, that is TeO2, yet the same films have gaps near 1 eV (Table S4) and are brown. A stoichiometric TeO2 layer would be wide-gap, so the probed surface is unlikely to represent the absorber (inference).

**Literature.** Al K-alpha photoemission of Te 3d probes only the top few nanometres. Liu et al. report roughly 40% metallic Te by XANES in films from TeO2 evaporation and a 225 °C anneal [C-001]; their recipe differs in Se loading and thickness.

**Alternatives.** Surface oxidation in air over 9 h would lower surface Te0 without changing the interior.

**Standard practice.** Depth information, fit constraints and uncertainty (P-13) [C-011]; no replicate films.

**Strongest reading.** Surface Te0 is lower after 9 h than after 1.5 h in the films measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables S2, S3, S4; C-001; C-011
- **Would settle it:** Depth-profiled or hard X-ray photoemission, or XANES, on the 1.5 h and 9 h films.
- **Summary:** Surface-only, one film, and the number is at.% of all atoms.

### B-05: Te0 suppression is not a surface effect

**Claim (verbatim).** "The suppression is consistent across angles, indicating that the reduction of Te0 is not a surface effect" (Results p.7)

**Internal evidence.** The text narrows it to the near-surface region in the same sentence. Changing the emission angle only shortens the sampled depth; it cannot reach the bulk of an 80 nm film. The methods give angles 0/30/60, the tables 90/120/150, without stating the convention.

**Alternatives.** Uniform surface oxidation gives the same angular consistency.

**Standard practice.** State the angle convention and depth.

**Strongest reading.** Within the XPS sampling depth the value does not vary with angle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S1-S3; SI-3
- **Would settle it:** Sputter depth profile or higher photon energy.
- **Summary:** All angles sample only the near-surface.

### B-06: Se alloying controls the defect chemistry

**Claim (verbatim).** "we demonstrate a selenium alloying strategy to control the defect chemistry of vacuum-sublimed TeOx films" (Abstract; conclusion)

**Internal evidence.** The only Se-free XPS film shows 0.6-0.8 at.% Te0, against 0.4 (Se, 9 h) and 1.4-1.7 (Se, 1.5 h). The 9 h difference of 0.2-0.4 at.% comes from one film each with no stated uncertainty. Se-free devices are marked 'x' and 3 wt% gives a poor cell, so Se addition does matter for working devices.

**Literature.** Liu et al. report that Se suppresses hole concentration in TeOx [C-001]; Wan et al. report trap suppression [C-003]. Neither is a measurement on these films.

**Alternatives.** The device dependence on Se could come from optical absorption, carrier density or film morphology rather than defect chemistry.

**Standard practice.** A Se-free series at the same anneals is the control this claim needs (P-3).

**Strongest reading.** Adding Se changes the devices from non-working to working in this recipe; a defect-chemistry role is suggested, not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables S1-S3, S7
- **Would settle it:** Te0 and device data for 0 and 10 wt% Se at matched anneal times, several films each.
- **Summary:** No matched control isolates Se; at 1.5 h the Se film has the most Te0.

### B-07: Annealing redistributes Se

**Claim (verbatim).** "Thermal annealing promotes Se redistribution within the Te-O network" (Conclusion; abstract)

**Internal evidence.** Surface Se falls from 5.2/4.9/5.7 to 4.4/4.4/5.1 at.%. The angular pattern is essentially the same. The 9 h Se 3d fits in Fig. S6b visibly miss the data near 55.5-56 eV.

**Alternatives.** Loss of Se to air at 225 °C lowers the surface fraction without any redistribution.

**Standard practice.** A depth profile and total Se content.

**Strongest reading.** The near-surface Se fraction is lower after 9 h.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables S2, S3, Fig. S6
- **Would settle it:** SIMS or sputter XPS depth profiles of Se before and after 9 h.
- **Summary:** Surface Se content drops; redistribution is not shown.

### B-08: Se varies more with angle at 1.5 h

**Claim (verbatim).** "In the 1.5 h film, the Se atomic fraction varies more strongly with angle (5.2%, 4.9%, and 5.7% at 90°, 120°, and 150°)" (Results p.8)

**Internal evidence.** Range at 1.5 h: 5.7-4.9 = 0.8 at.% (15% of the mean 5.27). Range at 9 h: 5.1-4.4 = 0.7 at.% (15% of the mean 4.63). Both rise at 150°.

**Alternatives.** In absolute terms the 1.5 h range is larger (0.8 against 0.7 at.%), but by one rounding step of the table, well within likely fitting noise for this weak peak.

**Standard practice.** Uncertainty on each Se value.

**Strongest reading.** Both films show a similar modest angular variation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables S2, S3
- **Would settle it:** Depth profiles with uncertainties.
- **Summary:** Ranges of 0.8 and 0.7 at.% (both about 15% of the mean) do not show a difference.

### B-09: DFT places Se in O-poor regions

**Claim (verbatim).** "Se atoms preferentially occupy oxygen-deficient regions and form Se-Te bonding configurations" (Results p.10; SI-4)

**Internal evidence.** The SI states the setup and repeats the conclusion in words; no figure, table or number is given.

**Alternatives.** Not testable without the numbers.

**Standard practice.** Report the computed quantities.

**Strongest reading.** A calculation was set up; its result is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI-4, SI-5
- **Would settle it:** Tabulate formation energies, structures and computed gaps.
- **Summary:** No structures, energies or gaps are reported.

## Group B summary

- Verdicts: 1 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06
- Registry changes made in this phase: none
