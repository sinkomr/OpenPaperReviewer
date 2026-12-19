# Group C: Energy-transfer efficiencies

### C-01: Donor quenching efficiency 79% (peak), 75% (area)

**Check.** From Fig. 4a the donor-only peak is about 17.5 and the residual donor peak about 3.7 (same axis), giving 1 - 3.7/17.5 = 79%; Fig. 3e at 600 dpi gives 1 - 37.9/175.5 = 78.4% (± 1 point), in agreement. The area value rests on a fit of the residual donor (Fig. 4a, "Donor Fit"), not on the raw spectrum. One sample, one spectrum, no replicate or uncertainty (P-3, P-20); the donor line is narrower in the construct (8 against 9 nm), which is why peak and area differ by 4 points. Recomputation agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The quenching values follow from the printed spectra; single sample and no uncertainty.

### C-02: Sensitized-emission efficiency about 76%

**Check.** E_sens = A_sens/(A_sens + A_donor) uses areas over 550-650 nm (donor) and 580-720 nm (acceptor) after subtracting an acceptor-only direct-excitation component (Fig. 4b, S9). The direct component is about 0.18 against a total acceptor peak of about 2.8 (about 6%), so even a 50% error in its scaling shifts the result by a few points; but how it was scaled (concentration, absorbance at 450 nm) is not stated (Q-17). The ratio of emission areas is not an efficiency unless the quantum yields are equal, which is why C-03 exists. The text gives 76% (p. 9) and the SI "approximately 75%" (p. 38): a Cosmetic inconsistency; my recomputation of the QY-corrected value is 80.1% for 75% and 81.0% for 76%, so 76% is the number that reproduces 81%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproduces from the decomposition; the 76% against 75% mismatch and the unstated scaling of the direct component are small.

### C-03: QY-corrected sensitization efficiency 81%

**Check.** The formula (SI 6.2) is E = (A_sens/ΦA)/(A_sens/ΦA + A_donor/ΦD), which is correct if both quantum yields apply to the species in the construct, since the donor emission scales as ΦD(1 - E)N and the acceptor sensitized emission as ΦA E N. Recomputed with ΦA = 0.70, ΦD = 0.94: 80.1% from 75% and 81.0% from 76%. The weakness is that ΦA was measured for ATTO 590-APTES in 50:50 DMSO/water (SI 5), not for the dye on silica in water, and ΦD for the donor-only sample; the construct values may differ. A 20% change in ΦA moves the result by about 3 points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct formula, reproduced at 80-81%; ΦA is taken from solution, not from the construct.

### C-04: Steady-state efficiencies of 75-81% in solution

**Claim (verbatim).** "Steady-state donor quenching and acceptor sensitization yield energy-transfer efficiencies of 75-81% in solution" (Abstract, p. 1)

**Internal evidence.** The three numbers (75, 79 and 81%) are what C-01 to C-03 give. All come from the same 19:1 sample, the same 450 nm spectrum and the same decomposition, so they check each other's arithmetic and the 450 nm direct-excitation handling, not sample-to-sample or day-to-day reproducibility. The abstract does not say that this is one construct with the highest loading; efficiencies at 90:1, 63:1 and 44:1 are about 43, 57 and 67% by my reading of Fig. 3e and are not reported. The lifetime-derived 55% is not in the abstract's range (C-06, C-07).

**Literature.** Standard method [C-006].

**Alternatives.** A fraction of the donor quenching could come from non-FRET pathways (A-04 on adsorbed dye); the sensitization measurement (acceptor gain) is the check against that and agrees (75-81%), which bounds a non-FRET share.

**Standard practice.** Replicate preparations and an uncertainty on E (P-3, P-20, P-22). Not given.

**Strongest reading.** The claim as written, for the 19:1 construct; it carries no uncertainty and is not shown to be reproducible across batches. The missing uncertainty and the single sample are limits recorded in Topic 4 of the methods review; the claim itself stands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 4, SI 6.1-6.2
- **Summary:** The 75-81% range is what the steady-state analyses of the 19:1 construct give; the abstract does not say it is one construct, one batch and without uncertainty.

### C-05: Donor lifetime 207 ps shortened to 93 ps

**Check.** Fig. S10c, d: the donor-only decay is single-exponential over about 2.5 decades with a lifetime of 206.9 ± 1.2 ps; the construct decay (93.3 ± 2.2 ps) is visibly faster, falls to a flat baseline near 2 × 10^-2 of the peak by about 700 ps, and its width is not far from the instrument response shown, so reconvolution matters; the ±2.2 ps is the fit curvature only (p. 17), not sample-to-sample scatter. The donor emission in the construct was isolated by global spectral fitting of the streak images (p. 17), a step that is not shown beyond the maps. One sample for each. The shortening itself is not in doubt.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Clear shortening in the raw traces; formal errors only and a decay close to the instrument response.

### C-06: Lifetime-derived efficiency 55%

**Check.** E = 1 - 93.3/206.9 = 54.9%; propagating ± 1.2 and ± 2.2 ps gives ± 1.1 points (formal). Matches the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed as 54.9 ± 1.1% (fit errors only).

### C-07: Heterogeneity explains the lifetime and steady-state discrepancy

**Claim (verbatim).** "The difference likely reflects heterogeneity within the donor-acceptor ensemble. Strongly coupled donors can contribute substantially to steady-state donor quenching and sensitized acceptor emission while contributing relatively little to the measured donor decay because their fluorescence is rapidly depleted." (p. 10)

**Internal evidence.** Asserted without a test. The proposal predicts a fast, possibly unresolved, decay component and a multi-exponential or stretched donor decay. The paper fits a single exponential to the construct (p. 17, Fig. S10d) and reports no residuals or bi-exponential fit, and the instrument response is of similar size to the lifetime, so a fast component below it would go unseen. Rates implied by the three efficiencies are not equal: using k_ET = E/(1-E)/τD with τD = 207 ps, the lifetime gives 5.9 × 10^9 s^-1, donor quenching 1.45-1.82 × 10^10 s^-1, sensitization 2.06 × 10^10 s^-1 (a factor of 2.5-3.5 across methods). The wording "likely" and "treated as an effective ensemble-averaged transfer efficiency" is hedged by the authors.

**Literature.** None needed.

**Alternatives.** Contribution of unquenched donor sheets (aggregates without acceptors) to steady state but not to the decay is the opposite of the claim; a fast component below the instrument response; photon recycling in the donor-only sample lengthening τD (J-band absorbance about 0.46 in 0.1 mm, near-zero Stokes shift) and so inflating the apparent donor-only lifetime; fit-model bias from a single exponential. Nothing in the paper tests any of them.

**Standard practice.** Multi-exponential fit with amplitude-weighted lifetime and the fraction of unresolved fast decay; comparison of integrated emission (steady state) with the lifetime-implied decay (P-24).

**Strongest reading.** The efficiency estimates from steady state (75-81%) and from the decay (55%) differ by 20-26 points, and heterogeneity is one possible reason.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, p. 17, Fig. S10d
- **Would settle it:** a bi-exponential or stretched-exponential fit of the construct decay with a measured instrument response, and the integrated steady-state to time-resolved intensity ratio.
- **Summary:** A plausible hypothesis offered without a test; the paper hedges it and the conclusions do not rest on it.

### C-08: Three independent observables

**Check.** Quenching and sensitization are measured on the same sample, in one spectrum at one excitation wavelength, with one decomposition; they are complementary (donor loss and acceptor gain) but share the sample, the excitation, the donor-only reference and the fit, so they are not independent in the sense of separate experiments. The lifetime is a different instrument and a different measurement. The three do not agree (55% against 75-81%).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9, SI 6.1-6.3
- **Summary:** Three different observables, two of which share one spectrum; they differ by 20-26 points.

### C-09: Time-resolved data confirm an additional donor decay pathway

**Claim (verbatim).** "time resolved measurements independently confirm the opening of an additional donor decay pathway following acceptor incorporation" (p. 12)

**Internal evidence.** The donor lifetime drops from 206.9 to 93.3 ps (Fig. S10c, d), with the raw donor decay clearly steeper in the construct. The rate difference 1/93.3 ps - 1/206.9 ps = 5.9 × 10^9 s^-1 is the added decay rate. The measurement is independent of the steady-state spectra (separate instrument).

**Literature.** Standard [C-006].

**Alternatives.** The added decay path could be any non-radiative path, not only ET; the lifetime alone does not identify ET, but together with B-03 it does. The claim says "an additional donor decay pathway", which is what is shown.

**Standard practice.** Replicate decays on independent preparations (P-20); a quantified response function (Q-11). Neither given.

**Strongest reading.** The claim as written, for the single 19:1 construct.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S10, SI 6.3
- **Summary:** The donor decay is visibly and quantitatively faster with ATTO 590, on an independent instrument.

## Group C summary

- Verdicts: 7 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
