# Group C: Critical thickness and model

### C-01: No switching below 8 nm

**Claim (verbatim).** "the films can no longer undergo polarization switching when the film thickness is thinner than 8 nm." (Abstract)

**Internal evidence.** p. 2 says switching currents 'can no longer be detected' and 'a large leakage current is observed'. No thickness below 8 nm, no current trace and no leakage value appear. The measured list is 8, 12, 20, 50, 70 nm.

**Literature.** Seeing switching down to some thickness gives only an upper bound on the critical thickness; ref. 17 words its BaTiO3 result that way [C-003]. Where leakage hides the signal below it, the value is not located.

**Alternatives.** Leakage, pinholes or thickness non-uniformity after CMP would hide or prevent switching. Nothing shown separates these from loss of ferroelectricity.

**Standard practice.** P-9: leakage-separated measurement or a second probe below 8 nm.

**Strongest reading.** Switching was not measurable below 8 nm in this geometry; loss of ferroelectricity is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, no data below 8 nm in Fig. 2
- **Would settle it:** PUND transients and PFM spectroscopy on stated films between 3 and 8 nm, with leakage current against voltage.
- **Summary:** Only a report that no switching current was detected amid large leakage; no thicknesses or data are shown.

### C-02: Critical thickness of about 8 nm

**Claim (verbatim).** "Both films exhibit a critical thickness of about 8 nm, at which the remanent polarization drops sharply to ∼10 µC/cm2 and below which polarization switching vanishes" (p. 1; also p. 2)

**Internal evidence.** Measured at 8 nm: 8.8/7.9 (CLN) and 11.5/1.3 µC/cm2 (MgO:LN); no data below. The MgO:LN −Pr is not ∼10.

**Literature.** Seeing switching down to some thickness gives an upper bound on the critical thickness, not its value; ref. 17 words its BaTiO3 result that way [C-003].

**Alternatives.** Leakage or thickness non-uniformity after CMP could end the series at 8 nm.

**Standard practice.** An uncertainty on heff and on thickness (P-2).

**Strongest reading.** Switching was last observed on the nominally 8 nm films; the critical thickness is not above that, and is not located.

**Defence.** The text says "estimated" (p. 2), and the steep fall from 12 to 8 nm suggests the limit is near. The fall is real in the reported values, but leakage grows over the same range, so it does not fix where switching ends.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 2c,d
- **Would settle it:** Leakage-separated data on films between 3 and 8 nm with measured thickness.
- **Summary:** Films are reported to switch at 8 nm and nothing thinner is shown, so 8 nm is at most an upper bound.

### C-07: Critical thickness agrees with the model

**Claim (verbatim).** "this value agrees well with the LDC theory predictions of heff = 9.5 nm (CLN) and 9.0 nm (MgO:LN)." (p. 1; also p. 2)

**Internal evidence.** Table I: heff = 9.5 and 9.0 nm with Si, and Pr(8 nm) = 0. Measured at 8 nm: 8.8/7.9 and 11.5/1.3 µC/cm2. If films switch at 8 nm, the experiment puts heff below 8 nm, on the other side of the model value.

**Literature.** The continuum formula assumes a single domain; polydomain states change the behaviour near heff [C-005, C-006].

**Alternatives.** A thickness error of 1-2 nm (A-01) could remove the conflict; with no thickness uncertainty this cannot be counted as agreement either.

**Standard practice.** Agreement needs uncertainties on both numbers (P-2).

**Strongest reading.** The model critical thickness lies 1.0-1.5 nm above the thinnest film reported to switch.

**Defence.** p. 2 words it as "agrees reasonably well", and 1-1.5 nm is a small gap if thickness is uncertain. The p. 1 wording quoted here is stronger, and Table I still gives zero where polarization is reported.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 2c,d
- **Would settle it:** A model with stated parameters that reproduces the 8 nm data, with uncertainties on both.
- **Summary:** The model gives zero polarization at 8 nm for both films, where the paper reports switching.

### C-03: Model state equals measured Pr

**Claim (verbatim).** "the result calculated from Eq. (1) corresponds exactly to the experimentally measured remnant polarization Pr (−Pr)." (p. 2)

**Internal evidence.** Eq. 2 follows from setting dF/dP = 0 with Ed held fixed; if Ed(P) is substituted into Eq. 1 before differentiating, heff doubles, so Eq. 1 as written needs a factor 1/2 on the depolarization term. Table I fits Eq. 2 with Pmax ≈ 74.5 (CLN) and ≈77 µC/cm2 (MgO:LN), matching LN Landau values [C-009]; neither Pmax nor di, εi is stated. The model forces +Pr = −Pr, unlike the data.

**Literature.** Depolarization causes time-dependent relaxation in ultrathin capacitors [C-004]; a passive layer favours multidomain states [C-006].

**Alternatives.** Relaxation, imprint and interlayers all separate measured Pr from the model value.

**Standard practice.** P-13: parameters and limits of validity.

**Strongest reading.** Eq. 2 gives a single-domain equilibrium estimate that can be compared with data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 1-2; C-004; C-006
- **Would settle it:** State α, β, di, εi with sources; address relaxation and domain formation.
- **Summary:** A homogeneous single-domain equilibrium is not shown to equal a pulsed measurement, and no parameters are given.

### C-04: Model used successfully for BaTiO3 and BiFeO3

**Claim (verbatim).** "This theory has been successfully applied to calculate the thickness dependence of the remnant polarization Pr of ultrathin BaTiO3 and BiFeO3 films, and the theoretical results agree well with the experimental results" (p. 2)

**Internal evidence.** Not applicable.

**Literature.** [C-005] finds polarization decaying below a continuum-predicted 5-7 nm and explains it by stripe domains. [C-004] studies relaxation, [C-006] domain formation with passive layers. [C-003] was read only as an abstract.

**Alternatives.** None.

**Standard practice.** Citations should match the statement.

**Strongest reading.** Continuum depolarization models have been used to estimate critical thicknesses in other ferroelectrics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004; C-005; C-006
- **Would settle it:** Cite for each work what it actually compares.
- **Summary:** The cited works treat depolarization, but BiFeO3 needed stripe domains, ref. 32 is a domain theory, and ref. 17 was read only as an abstract.

### C-05: Experiment and theory consistent overall

**Claim (verbatim).** "Overall, the thickness dependences of the experimentally measured Pr (−Pr) for both CLN and MgO:LN are in general consistent with the theoretical calculations." (p. 3)

**Internal evidence.** CLN +Pr at 12 nm: 48.4 measured, 33.8 model (+43%). MgO:LN −Pr: 43.7 vs 57.1 at 20 nm (−23%), 55.6 vs 69.7 at 50 nm (−20%); the text calls this 'slightly smaller'. At 8 nm the model is zero.

**Literature.** Not needed.

**Alternatives.** Any monotonic size effect would match the trend, so agreement in trend does not test the Thomas-Fermi mechanism.

**Standard practice.** P-13.

**Strongest reading.** Model and data share a decreasing trend and similar large-thickness values.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d, Table I
- **Would settle it:** Residuals with uncertainties and a stated parameter set; say whether any parameter was adjusted.
- **Summary:** The trend agrees; values differ by up to 43% at 12 nm and 23% at 20 nm, and at 8 nm the model is zero.

### C-06: BaTiO3 comparison

**Claim (verbatim).** "A previous study on BaTiO3 thin films with thicknesses of 3–30 nm found that Pr decreases gradually with decreasing film thickness, and at h = 3.2 nm the measured current was dominated by the leakage current" (p. 3)

**Internal evidence.** Not applicable.

**Literature.** The abstract [C-003] reports loops above 5 nm and a 5 nm upper bound on the critical thickness.

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** Ref. 17 studied BaTiO3 of 3-30 nm and saw a thickness-dependent Pr.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Read the published full text of ref. 17.
- **Summary:** Only the abstract of ref. 17 was reachable; it gives 3-30 nm and loops above 5 nm, not the 3.2 nm detail.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
