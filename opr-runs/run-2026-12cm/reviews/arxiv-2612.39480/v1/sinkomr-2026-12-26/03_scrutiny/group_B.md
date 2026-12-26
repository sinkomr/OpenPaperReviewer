# Group B: Photoluminescence

### B-01: Annealed samples show NV

**Check.** Fig. 8b shows the 575 and 637 nm zero-phonon lines and sideband for AIF 1e16–1e17, and a weak 637 nm feature at 1e15. No Rabbit spectrum is shown, so the assignment is not demonstrated for the Rabbit counts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Zero-phonon lines are visible for the AIF samples.

### B-02: NV- dominates the emission

**Check.** In Fig. 8b the 575 nm line is small against the 637 nm line and sideband at 1e16–1e17. The statement is qualitative and covers AIF samples.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the AIF spectra.

### B-03: Count-rate corrections

**Check.** A dead-time correction below 0.17% means recorded rates below about 0.0017/22 ns ≈ 8e4 CPS. Fig. 8a reaches 4.4e8 CPS, so the filter factor must be at least about 6e3 at the top point. No optical densities, assignment of filters to samples, or uncertainty of the factors is given, so the correction cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.2; Fig. 8a
- **Would settle it:** List the filter, its measured attenuation and the raw rate for every sample, with one sample measured through two filters.
- **Summary:** The filter factors that carry the count rates over several decades are not reported.

### B-04: Rabbit regression

**Claim (verbatim).** "The fitted relationships follow IPL ∝ Φb , where the regression yielded exponents of 0.315 (R2 = 0.991)" (§3.2, p.11)

**Internal evidence.** A log-log fit to the five Rabbit points read from Fig. 8a gives 0.314 (R² ≈ 0.99). Local slopes rise from about 0.25 to 0.37 between decades, so a single exponent is an average over curvature. Whether the fit used background-subtracted rates, as §2.4 defines PL intensity, is not clear; subtracting 4.7e3 CPS from the plotted values would give about 0.33.

**Literature.** Not a literature value.

**Alternatives.** Covered in B-06: the question of what the counts respond to.

**Standard practice.** The quoted interval reflects fit scatter only (P-3).

**Strongest reading.** The plotted Rabbit count rates follow this regression.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8a
- **Summary:** The regression is reproduced from the plotted points; its meaning is judged in B-06.

### B-05: AIF power law

**Claim (verbatim).** "The PL response exhibited a power-law dependence on neutron fluence, with fitted exponents of 0.315 (R2 = 0.991) and 1.075 (R2 = 0.999) for two different irradiation sites" (Abstract (AIF part))

**Internal evidence.** Judged here for the AIF site. The four points give 1.07 on a refit; between neighbouring points the slope is 1.09, 1.10 and 0.84. The count rate rises about 130-fold for a 100-fold fluence increase, and Table 1 scaling of the dose agrees with near-linearity.

**Literature.** Kollarics et al. report NV yield rising with neutron and electron fluence by EPR, and warn that luminescence is affected by absorption [C-005].

**Alternatives.** Absorption by damage (Fig. 8c darkening), charge-state shifts and filter factors could change the exponent; the paper states the first two as caveats.

**Standard practice.** Error bars are undefined and one point is shown per fluence (P-19).

**Strongest reading.** For 1e15–1e17 at the AIF, the measured count rate rises close to proportionally with fluence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Summary:** Near-proportional rise over two decades at the AIF, reproduced from the plot.

### B-06: Rabbit response as fluence dependence

**Claim (verbatim).** "the fluorescence response exhibited a power-law dependence on neutron fluence" (§3.2, p.11 (Rabbit part))

**Internal evidence.** Judged here for the Rabbit series as a response to neutron damage. Table 1 gives 4.30e-8 ppm displacements at 1e9. Scaling the AIF 1e15 point (3.4e6 CPS at 0.0766 ppm, 4.4e7 CPS per ppm) predicts about 2 CPS at 1e9, 2e2 at 1e11, 2e4 at 1e13 and 1.9e6 at 1e15 (NRT; baseline subtracted below). The plot shows excesses over the 4.7e3 baseline of about 1.7e4, 6e4–7e4, 3e5 and 1.6e6. Only 1e15 agrees; the excess is about 9,000 times the expectation at 1e9, 340 at 1e11 and 16 at 1e13. A higher NV yield at low dose cannot close this: the paper's EPR already implies 0.14–0.39 ppm NV- from 0.55 ppm arc displacements at 1e16, leaving at most a factor of a few. In volume terms, 7.6e9 cm-3 is about 0.01 vacancy per µm³.

**Literature.** Kollarics et al. find NV concentration proportional to fluence at much higher doses [C-005].

**Alternatives.** Native NV (not measured, §2.1), annealing-batch effects, surface or contamination luminescence, or a filter or background error. None is excluded: no Rabbit spectrum or pre-irradiation measurement is shown. Prompt gamma dose scales with the same power and time, so it would not give a 0.315 exponent either; no gamma background is reported.

**Authors' best reply.** Controls were annealed with each batch (§2.3), their baseline spreads only ±260 CPS (§3.2), and the five points rise in order. This argues against random plate scatter, not against a systematic effect, and supplies no vacancies; the number of control plates is not stated. The caveats that PL does not quantify NV (p.11) and native NV is unmeasured (p.3) do not carry into the abstract's 0.315 result.

**Standard practice.** A dose-response claim needs a null below the expected detection floor and repeat samples (P-5, P-19).

**Strongest reading.** Five Rabbit plates have count rates that increase with nominal fluence; at 1e13 and below they are not shown to come from neutron-made NV centres.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. 8a; §2.1; Table 2
- **Would settle it:** PL spectra of the Rabbit samples and of several unirradiated plates annealed in the same batches, or the same plates measured before irradiation.
- **Summary:** At 1e9–1e13 the excess signal is about 16 to 9,000 times what damage scaled from the AIF point predicts.

### B-07: 106% higher at AIF

**Claim (verbatim).** "At a common fluence of 1015 n cm−2 , the AIF samples exhibited approximately 106% higher PL intensity, compared with an approximately 78% increase in calculated displacement production." (Abstract; §3.2, p.11)

**Internal evidence.** Fig. 8a reads 3.4e6 and 1.64e6 CPS, a ratio of 2.06. It is one plotted point per site, with no sample-to-sample uncertainty; the difference from 1.78 is 16%.

**Literature.** None needed.

**Alternatives.** Plate variation and dose rate (AIF 1.1e13 vs Rabbit 3.3e12 n cm-2 s-1) are not separated from spectrum.

**Standard practice.** Replicates per point (P-19).

**Strongest reading.** The measured pair differs by about 2.1 times.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a; Table 1
- **Summary:** The measured ratio is as stated for the pair plotted.

### B-08: Influence of neutron energy

**Claim (verbatim).** "The observed differences in PL intensity substantiate the influence of neutron energy on defect formation and the resulting optical response of the diamond." (§4, p.16)

**Internal evidence.** The only like-for-like comparison is the pair at 1e15. The two series otherwise cover different fluences, and in the paper's damage model their different exponents do not follow from spectrum (B-09).

**Literature.** Energy dependence of displacement damage is established and enters Table 1 [C-003].

**Alternatives.** Plate variation, dose rate, anneal batch.

**Standard practice.** Replicates at matched fluences at both sites.

**Strongest reading.** The one matched pair differs in the direction and roughly the size the displacement calculation predicts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a; Table 1; §2.2
- **Would settle it:** Several matched-fluence points, two or more plates each, at both sites between 1e15 and 1e16.
- **Summary:** Only one matched pair without replicates supports it; the other differences are confounded with fluence.

### B-09: Slopes imply energy calibration

**Claim (verbatim).** "The differences in slope suggest that neutron-energy dependent calibration may be necessary to accurately relate measured fluorescence intensity to neutron fluence." (§3.2, p.11)

**Internal evidence.** At a fixed spectrum DPA is Φ times a constant (Eq. 2). In that model a spectrum change therefore shifts a log-log line up or down and does not change its slope. The two slopes also come from disjoint fluence ranges joined only at 1e15, where the Rabbit point agrees with the dose scaled from the AIF.

**Literature.** None needed.

**Alternatives.** The low Rabbit slope reflects whatever produces the excess signal at low fluence (B-06).

**Standard practice.** Both sites over an overlapping fluence range.

**Strongest reading.** A spectrum-dependent scale factor is expected from the displacement calculation; the slopes are not evidence for it. The hedged recommendation stands on Table 1 and §3.1 (1.78 times more damage per neutron), so the correction changes no conclusion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2; Table 1; Fig. 8a
- **Would settle it:** Both sites measured over the same two decades above 1e15.
- **Summary:** A fixed spectrum cannot change the fluence exponent in the paper's own damage model.

### B-10: PL not scaling with damage

**Check.** The inference rests on 2.06 versus 1.78 from one point per site with no uncertainty; plate variation and nominal fluence errors of 10–20% would cover it. The hedge 'may' is in the text.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Would settle it:** Uncertainty on the ratio from replicate plates.
- **Summary:** A 16% mismatch without uncertainties cannot show non-scaling.

### B-11: Colour change

**Check.** Fig. 8c shows the control yellow and the 1e16 and 1e17 plates brown to dark red after annealing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in the photographs.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Severity changed in verification: B-09 Major to Minor
- Registry changes made in this phase: B-04, B-05 and B-06 split the power-law statement into the Rabbit regression, the AIF response and the Rabbit response read as a fluence dependence
