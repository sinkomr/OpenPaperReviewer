# Group C: Resonator loss

### C-01: Single-photon Qi above 1e6 at 5.8 GHz

**Claim (verbatim).** "we find the internal quality factor of the TiN resonators to be > 106 in the single-photon ⟨n⟩ ∼ 1 limit at 5.8 GHz and 10 mK" (Abstract; Fig. 4d)

**Internal evidence.** Fig. 4d: the 5.81 GHz trace reads about 1.9 at <n> = 0.5 and 1.4 at 1.5, with large error bars. At the lowest powers the other AZ300T resonators read 0.87, 1.22, 1.99 and 0.32, and all five on the 1165 chip read 0.31-0.55 (millions); the nearest in frequency there, 5.71 GHz, reads 0.38. At these powers the 5.08 GHz trace (2.0-2.2) reads higher than the 5.81 GHz one, so the latter is not selected as the best single-photon value.

**Literature.** Values near 1e6 at single photon are reported for TiN resonators on sapphire [C-001, C-012].

**Alternatives.** The sentence names 5.8 GHz, which picks out one resonator; it does not say that the chip matters or that the error bars there are large, and it speaks of "the TiN resonators". Resonator-to-resonator spread is large on the AZ300T chip.

**Standard practice.** A headline Q is normally given with the number of resonators behind it (P-10).

**Strongest reading.** One 3 µm-gap TiN resonator at 5.81 GHz has Qi of about 1.4-1.9 million near one photon.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d,e
- **Would settle it:** State the value for the one resonator with its uncertainty, and the spread over all resonators of both chips.
- **Summary:** True of one 5.81 GHz resonator on the AZ300T chip; seven of the ten plotted resonators read below 1e6 at lowest power.

### C-02: High-power Qi above 2e7

**Claim (verbatim).** "rising to > 20 × 106 at ⟨n⟩ ∼ 106" (Abstract; Fig. 4d)

**Internal evidence.** The 5.81 GHz resonator reads about 17 at <n> ≈ 7e5 and 25 at ≈ 2e6, with a lower bar near 15; the text gives 25.0(17.3). No other resonator on either chip exceeds about 4.3 million.

**Literature.** McRae et al. note that Qi accuracy degrades when Qc is far from Qi [C-013]; Qc is not reported.

**Alternatives.** Extraction bias at Qi much larger than Qc (the example trace already has Qi/Qc near 5 at low power) (P-13).

**Standard practice.** Uncertainty of 70 % on the maximum is not carried into the abstract's inequality (P-3).

**Strongest reading.** One resonator reaches Qi of order 2e7 near 1e6 photons, known to within a large factor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d; p. 4 (25.0(17.3))
- **Would settle it:** Repeated high-power measurements of this resonator with Qc reported and a fit uncertainty.
- **Summary:** One point of one resonator, at about 2e6 photons, is 25 with a large error bar; at 7e5 photons it is about 17.

### C-03: Average Qi above 1e6

**Claim (verbatim).** "CPW resonators fabricated from the TiN reveal averaged internal quality factor Qi > 106 at 10 mK in the single-photon limit" (Introduction; Conclusion)

**Internal evidence.** From Fig. 4d the mean at lowest power is 1.26 million, as printed; its sample standard deviation is 0.71 and standard error 0.32. The 1165 chip mean is 0.40, and the mean of all ten plotted resonators is 0.83.

**Literature.** Comparable medians, 1.1-1.3 million, are reported for TiN on sapphire [C-012].

**Alternatives.** Chip-to-chip and resonator-to-resonator scatter.

**Standard practice.** Two chips, one per process (P-10).

**Strongest reading.** On the AZ300T-stripped chip the five plotted resonators average about 1.3 million.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 4d,e
- **Would settle it:** More chips and resonators, with the standard error of the mean.
- **Summary:** Holds for the mean of five resonators on the AZ300T chip (1.26, standard error about 0.3); the 1165 chip averages 0.4.

### C-04: No overetch into the substrate

**Claim (verbatim).** "without any intentional surface oxide removal by acid-treatment nor any overetch into the substrate" (Introduction; Fig. 3c)

**Internal evidence.** Fig. 3 caption and p. 4 and 6 report an overetch of 3-4 nm, imaged on a witness chip.

**Literature.** Not applicable.

**Alternatives.** 'Intentional' may govern both clauses; then the sentence is right.

**Standard practice.** Not applicable.

**Strongest reading.** No acid oxide removal and no intentional trenching; an unintended 3-4 nm etch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c and p. 4
- **Would settle it:** Wording it as no intentional trenching.
- **Summary:** No deliberate trench was etched, but the paper reports 3-4 nm of sapphire removed.

### C-05: AZ300T low-power statistics

**Claim (verbatim).** "Resonators on the ‘AZ300T chip’ have an average Qi, LP ≃ 1.26(0.45) × 106 in the low-photon limit" (p. 4)

**Internal evidence.** Five plotted values 0.87, 1.22, 1.99, 0.32, 1.91: mean 1.26, sample standard deviation 0.71, standard error 0.32, median 1.22. The stated maximum 2.20(1.12) matches the 5.08 GHz trace.

**Literature.** Not applicable.

**Alternatives.** 0.45 might be a mean fit error; the paper does not say.

**Standard practice.** P-3 is not met. Eight resonators are on the chip and five are plotted, with no reason given.

**Strongest reading.** A mean of 1.26 million over five plotted resonators.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** Define the parenthetical number and give n.
- **Summary:** The mean is reproduced; the quoted 0.45 is undefined and is smaller than the 0.71 sample standard deviation.

### C-06: AZ300T high-power statistics

**Claim (verbatim).** "An average Qi, HP ≃ 5.11(1.13) × 106 is observed in the high-photon limit ⟨n⟩ ∼ 106" (p. 4)

**Internal evidence.** Values near 4e5-7e5 photons (3.1, 3.6, 1.7, 0.33, 16.7) give a mean of 5.09 (printed 5.11), sample standard deviation 6.6, median 3.1; without the 5.81 GHz resonator the mean is 2.2.

**Literature.** Not applicable.

**Alternatives.** A single outlier.

**Standard practice.** P-3 is not met.

**Strongest reading.** Four resonators lie between 0.3 and 3.6 million and one near 17.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** Median and full spread, with the photon number used per resonator.
- **Summary:** The mean is set by one resonator and the quoted 1.13 does not describe the spread.

### C-07: 1165 chip statistics

**Check.** Plotted values give 0.40 (standard deviation 0.09) and about 3.55 (standard deviation 0.73) million, matching the means. The meaning of the parenthetical numbers is not stated (see C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Summary:** Means read from Fig. 4e agree: 0.40 and about 3.55.

### C-08: Spread smaller on the 1165 chip

**Check.** Fig. 4d,e show this plainly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d,e
- **Summary:** The 1165 curves bunch; the AZ300T curves span a factor of several to fifty.

### C-09: Parameter extraction

**Claim (verbatim).** "These parameters are extracted from fitting the measured transmission coefficient S21 as a function of input signal frequency f. Internal quality factor Qi is then extracted from Eq. 2." (p. 4; Eqs. 1-2)

**Internal evidence.** Fig. 4a: circle centred near (0.58, 0.016), so φ is about 2 deg and the effect on that trace is below 1 %. For other resonators φ and Qc are not given.

**Literature.** Khalil et al. define 1/Qe as the real part of the inverse complex coupling factor [C-008].

**Alternatives.** The fitting code may apply cos φ although the equation does not show it.

**Standard practice.** P-2, P-4, P-13, P-14.

**Strongest reading.** A standard hanger fit, with details missing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2; C-008
- **Would settle it:** State that 1/Qc means Re(1/Qc) = cos φ/|Qc|, and give Qc, φ and the photon-number formula.
- **Summary:** As written, Eq. 2 omits the real-part (cos φ) factor of the diameter correction method; Qc and the photon-number calculation are not given.

### C-10: Overetch has negligible participation effect

**Claim (verbatim).** "3-4 nm of sapphire seems to be etched in the trenches, which has a negligible effect on the metal-air and substrate-air loss energy participation ratio" (Fig. 3 caption)

**Internal evidence.** No numbers in the main text.

**Literature.** The paper (p. 6) contrasts its shallow etch with trenched silicon devices; its sources were not opened.

**Alternatives.** Not applicable.

**Standard practice.** P-1.

**Strongest reading.** A 3-4 nm etch is small compared with a 3 µm gap; the computed values are not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption; p. 6
- **Would settle it:** The HFSS participation table with and without the overetch.
- **Summary:** The simulations are in a supplement that is not available.

## Group C summary

- Verdicts: 2 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-07
- Registry changes made in this phase: none
