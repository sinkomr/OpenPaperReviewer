# Scrutiny, group B: Thresholds: experiment and simulation

### B-01: Fourteen devices over a wide range

**Check.** Fig. 4d lists 14 γ values from 13 to 208 and Fig. 4a shows 14 points. 4.5 GHz divided by 21 and 360 MHz gives 214 and 12.5, consistent with the range. Per-device parameters are in the unavailable Supplement IX.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 14 devices are visible in Fig. 4

### B-02: Experiment and simulation maps look alike

**Check.** Fig. 3 shows the same frequency dependence and the 1:3 resonance structure in both rows for three devices. The experiment measures ground-state population and the simulation a Floquet expectation value, which the text states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** visible in Fig. 3

### B-03: Heuristics agree at all frequencies

**Claim (verbatim).** "there is excellent agreement between the heuristics across the entire drive frequency range for the three devices which represent low-, mid-, and high-γ transmons" (Sec. IV, p. 5)

**Internal evidence.** In Fig. 3 BC falls to 0.2–0.5 near ωd/ωq ≈ 1/3 while MBC stays near the chaos boundary; for γ = 99 they also separate near 0.43–0.47. MBC lies above BC and PM over much of the range, and in Fig. 4a by about 10% at γ ≈ 130.

**Literature.** Not applicable.

**Alternatives.** The difference near resonances is the intended behaviour of BC, as the next sentences of the paper explain.

**Standard practice.** A quoted spread between heuristics would make 'excellent' testable (P-2).

**Strongest reading.** Away from strong resonances the three heuristics agree to roughly 10–20% for the three devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 4a
- **Would settle it:** A plot of the ratio between heuristics against drive frequency.
- **Summary:** MBC and BC differ strongly near resonances and by about 10–20% elsewhere

### B-04: Semiclassical threshold matches Floquet

**Claim (verbatim).** "the PM threshold obtained from semiclassical analysis is in accord with the Floquet heuristics, confirming the direct correspondence of transmon chaos with the appearance of chaotic dynamics in the classical driven transmon" (Sec. IV, p. 6)

**Internal evidence.** In Figs. 3 and 4a the PM markers follow BC closely away from resonances (both about 3.0 at γ ≈ 130).

**Literature.** Cohen et al. [C-002] and Dumas et al. [C-003] relate Floquet ionization thresholds to the classical chaotic layer; [C-001] does so for a driven coupler.

**Alternatives.** Agreement of two models of the same Hamiltonian does not itself test the experiment; the claim is about the model correspondence.

**Standard practice.** Meets P-12.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** PM tracks BC closely and agrees with earlier work

### B-05: Fitted exponents

**Check.** A refit of the 14 digitised experimental points gives m = 0.585 ± 0.027 (standard error) and c = −0.80, as printed. The paper gives no uncertainty for 0.59. The MBC fit was not reproduced point by point. What the fit means is B-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** experimental fit reproduced from digitised points (0.585 ± 0.027)

### B-06: Power-law scaling with γ

**Claim (verbatim).** "We establish that the ratio of the transmon frequency to the magnitude of anharmonicity, defined as γ = ωq /α, is the key parameter required to describe its chaos threshold, which scales as ηmax ∝ γ 0.61" (Sec. I, p. 2; abstract)

**Internal evidence.** Digitised experimental points of Fig. 4a: fitting γ ≤ 72 (9 points) gives 0.71 ± 0.02; fitting γ ≥ 55 (8 points, overlapping) gives 0.44 ± 0.06; all 14 give 0.585 ± 0.027. Residuals of the single fit are curved: about −9% at γ = 13, +16% at 72, −10% at 130. The semiclassical PM curve read at nine points has a local log slope falling from about 0.62 at low γ to about 0.54 at high γ. Dropping any one point moves the all-data slope only between 0.56 and 0.60, so no single point causes this.

**Literature.** Cohen et al. [C-002] state that the critical amplitude rises with EJ/EC through the number of regular states; that argument gives a monotonic dependence, not a particular power law.

**Alternatives.** The quoted 0.61 is the simulated (MBC) exponent, and the simulations do collapse well onto it (B-08); the curvature concerns the experimental points and, weakly, the semiclassical curve. Curvature in the data could come from device-dependent pulse duration (A-07), calibration (A-05) or the definition of γ (A-01). The last raises the all-data exponent to 0.63.

**Standard practice.** A scaling claim would report sub-range fits and an uncertainty that includes systematics (P-11).

**Strongest reading.** Over γ = 13–208 the measured threshold at Ωd = 0.35 rises monotonically with γ, and a single γ^0.59 law describes it to within about 16%; the simulated MBC thresholds follow γ^0.61 closely. The measured points do not establish one exponent to the quoted precision.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a-b
- **Would settle it:** Local exponent against γ for experiment, BC, MBC and PM with one γ definition and fixed pulse shape.
- **Summary:** 0.61 is an effective exponent; the experimental local exponent runs from about 0.71 to 0.44

### B-07: Closeness to zero-point charge number

**Claim (verbatim).** "the trend is closely approximated by nzpf = √γ/4" (Sec. IV, p. 6, Fig. 4a)

**Internal evidence.** Ratios of the digitised experimental points to sqrt(γ)/4 are 0.71, 0.75, 0.80, 0.88 at the four lowest γ values, 1.06 at γ = 72 and 0.86–0.97 above 99. The exponent 0.5 also differs from the fitted 0.59–0.61.

**Literature.** Not applicable.

**Alternatives.** The text offers nzpf as a simple guide, not as a derived law.

**Standard practice.** State the accuracy of the guide.

**Strongest reading.** nzpf estimates the measured threshold at Ωd = 0.35 to within about 30%, best above γ ≈ 30.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Quote the maximum deviation of the guide.
- **Summary:** experiment/nzpf ranges from 0.71 to 1.06 across the devices

### B-08: Simulated thresholds collapse to one curve

**Claim (verbatim).** "The chaos thresholds for all the transmons collapse to a single curve showing that that scaling of ηmax with γ is the same at all drive frequencies." (Sec. IV, p. 6, Fig. 4c)

**Internal evidence.** Fig. 4c shows MBC ηmax/γ^0.61 for 63 simulated γ concentrated in a band about ±0.01 wide up to Ωd ≈ 0.75, broadening toward 0.9, with sparse outliers. The paper attributes the wider spread near resonances to low-γ devices.

**Literature.** Not applicable.

**Alternatives.** A density plot can hide a slow residual drift with γ inside the band; a plot coloured by γ would show it.

**Standard practice.** Uncertainty from the empirical heuristic thresholds is not propagated (P-2).

**Strongest reading.** For the simulated range 11–132, one Ωd-dependent factor times γ^0.61 reproduces the MBC thresholds to roughly 10% away from resonances.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a narrow main band in Fig. 4c, with stated outliers near resonances

### B-09: Weak dependence on drive frequency

**Claim (verbatim).** "we can see that it varies by only a factor of two across the entire dataset with a reduced threshold in frequency regions near the subharmonic resonances" (Sec. IV, p. 6)

**Internal evidence.** The main band of Fig. 4c runs from about 0.18 to about 0.09. The Fig. 4d BC mean reaches about 0.03 at Ωd ≈ 0.33, and Fig. 4c has points from 0.03 to 0.24.

**Literature.** Not applicable.

**Alternatives.** The sentence mentions the reduced threshold near subharmonics, so the exception is partly stated.

**Standard practice.** Say which dataset and heuristic the factor refers to.

**Strongest reading.** Away from strong subharmonic resonances the MBC factor varies by about a factor of two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c-d
- **Would settle it:** Quote the range separately for MBC, BC and experiment.
- **Summary:** true of the main MBC band; BC and experiment dip far lower near 1/3

### B-10: Experiment agrees with simulation over the full range

**Claim (verbatim).** "We find excellent agreement, not only for Ωd = 0.35, but for the full range of dimensionless drive frequencies." (Sec. IV, pp. 6–7, Fig. 4d)

**Internal evidence.** At Ωd = 0.35 (Fig. 4a) the experimental points at γ = 99, 108 and 130 are 2.39, 2.34 and 2.45; BC there is about 2.65, 2.73 and 3.03 and MBC 2.85, 3.01 and 3.27 (vector coordinates), so experiment is roughly 10–20% below BC and 16–25% below MBC. BC has a narrow resonance dip to 2.37 near γ = 128, which could account for part of the gap at 130 but not at 99 or 108. At γ = 146 it is about 16% below PM. In Fig. 4d several γ values lie below the grey band at Ωd < 0.33, and some γ = 56 points are near 0.02–0.04. The band is the maximum deviation over all simulated devices, which is a lenient criterion. No experimental uncertainties are shown.

**Literature.** [C-001] reports agreement for one device; no independent multi-device data were found or sought beyond the paper's references.

**Alternatives.** Longer pulses (A-07), calibration compression (A-05), dissipation, TLS or readout-mode resonances could lower measured thresholds. The paper attributes outliers to transmon or transmon-cavity resonances without identifying them.

**Standard practice.** Agreement claims are normally quantified with residuals and errors (P-2).

**Strongest reading.** Experiment follows the simulated frequency dependence and size for most devices to within about 25%. At Ωd = 0.35 most devices up to γ ≈ 70 are within about 10% of BC (one at γ ≈ 27 is about 16% below); those at γ ≈ 100–150 are systematically lower. The paper's note of outliers from resonances does not cover this one-sided offset.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4d
- **Would settle it:** Residuals (experiment/BC) against γ and Ωd with experimental error bars.
- **Summary:** mostly within about 10% up to γ ≈ 70, but 10–25% below simulation for γ ≈ 100–150, with outliers

### B-11: Cause of variance near resonances

**Claim (verbatim).** "the increase in variance near the transmon resonant frequencies are primarily due to individual resonances for low-γ / high-ℏeff transmons" (Sec. IV, p. 7)

**Internal evidence.** Fig. 4c,d show wider spread at high Ωd but do not separate it by γ.

**Literature.** Not applicable.

**Alternatives.** Heuristic noise or truncation could also widen the spread.

**Standard practice.** A γ-resolved plot is needed.

**Strongest reading.** The spread increases; its cause is not shown in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Supplement Sec. VI.
- **Summary:** evidence is in the unavailable supplement

### B-12: Classical chaos appears in the experiment

**Claim (verbatim).** "demonstrate direct correspondence between the onset of classical chaos in Poincaré maps and the appearance of chaos in experiment" (Conclusion, p. 8)

**Internal evidence.** Fig. 3 shows broadband loss of ground-state population near the model boundary. The levels reached were not reported for these devices.

**Literature.** [C-001] shows population spreading over many levels for one transmon under such drives.

**Alternatives.** Individual resonances or TLS also remove ground-state population, but give narrow lines, not a broadband boundary.

**Standard practice.** Multi-state readout would strengthen the identification (P-3); optional.

**Strongest reading.** The claim as written, as a correspondence of thresholds; its accuracy is B-10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** threshold-like population loss tracks the model in Fig. 3

## Group B summary

- Verdicts: 6 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06, B-09
- Registry changes made in this phase: none
