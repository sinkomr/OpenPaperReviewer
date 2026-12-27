# Group A: Samples, amorphization and lattice recovery

### A-01: Amorphous-layer depths of 47 nm and 177 ± 15 nm

**Claim (verbatim).** "The two routes produce markedly different amorphous-layer depths of approximately 47 nm for Bi-only implantation and 177 ± 15 nm for Si-preimplanted/Bi." (Abstract; p. 5, p. 7)

**Internal evidence.** The as-implanted aligned RBS spectra, Fig. 2c (glancing detector) and 2d (regular detector), show the aligned yield at the random level from the surface down to the interface and then a step down to the dechanneled level. Fig. 2d (regular detector, 1.06 keV per channel from its energy axis): the step midpoint lies about 87 ± 10 channels below the Si surface edge, that is 92 ± 11 keV; with a total stopping of about 0.52 keV/nm for 1 MeV He in Si at 165° (my estimate, ± 15 %), that is 177 ± 35 nm, consistent with 177 ± 15 nm. Fig. 2c (glancing detector, 1.82 keV per channel from the C and O peaks): the step midpoint lies about 43 ± 7 channels below the edge (78 ± 13 keV), its onset about 55 channels (100 keV). The figure's own Bi depth inset gives 2.55 keV/nm, so the midpoint corresponds to about 31 ± 5 nm and the onset to about 39 ± 7 nm, lower than 47 nm; which criterion gives 47 nm is not stated. This does not touch the conclusion that the depths differ by a factor of four to six. The derivation (stopping powers, interface criterion, origin of ± 15 nm) is not given and the 47 nm value has no uncertainty (P-3, P-30). SRIM profiles in Fig. 1a,b are drawn consistently with these depths.

**Literature.** The behaviour (Bi alone amorphizes at 10^14 cm^-2, Si preamorphization moves the interface deeper) is stated for [31], abstract-level only [C-005].

**Alternatives.** A thickness read from the aligned edge includes any dechanneling from the interface region; the ± 15 nm may cover it. Nothing else is needed for a difference this large.

**Standard practice.** Report how the interface is defined and the uncertainty for both values (P-3).

**Strongest reading.** The two routes differ in amorphous depth by a factor of about four, about 177 nm against roughly 30–47 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Summary:** The aligned spectra show a four- to six-fold difference in amorphous depth; the derivation is not given and the 47 nm value reads somewhat lower from Fig. 2c.

### A-02: Retained dose of 9.7 × 10^13 cm^-2, within 3 % of nominal

**Claim (verbatim).** "The retained dose is 9.7 × 1013 cm−2, within 3% of the nominal fluence." (p. 5)

**Internal evidence.** The SIMS profile (Fig. 1c) gives a near-Gaussian peak near 20 nm, FWHM about 14 nm. A Gaussian of that width and peak 8 × 10^19 cm^-3 (read, ± 30 % on the log axis) integrates to 8 × 10^19 × 1.064 × 14 × 10^-7 cm = 1.2 × 10^14 cm^-2, consistent with 10^14 within the reading uncertainty. The quantification route (standard, relative sensitivity factor, depth calibration) is not described (P-5), nor is the dose-measurement uncertainty of the implanter. The statement covers the Bi-only sample before annealing; no retained dose is given for the Si-preimplanted/Bi sample or for any annealed sample.

**Literature.** none needed.

**Alternatives.** An agreement within 3 % is smaller than the usual calibration uncertainty of SIMS dose quantification (my recollection, unverified), so "within 3 %" says the number equals the nominal one, not that the dose is known to 3 %.

**Standard practice.** A dose with its uncertainty and calibration route (P-3, P-5).

**Strongest reading.** The Bi-only as-implanted profile integrates to about 9.7 × 10^13 cm^-2, close to nominal at an unstated calibration uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; p. 13 (SIMS description)
- **Would settle it:** The SIMS calibration standard and the combined dose uncertainty, and a retained dose for the Si-preimplanted/Bi sample.
- **Summary:** The number is plausible from Fig. 1c but its uncertainty is not stated, so "within 3 %" cannot be read as an accuracy.

### A-03: Raman shows lattice recovery

**Check.** Fig. 2a,b show the 520 cm^-1 mode returning after the 650 °C anneal in both routes, with a weak residual shoulder. The paper itself says the spectra are qualitative because the signal includes the substrate. The pattern is the expected one: the crystalline mode survives in the Bi-only route (47 nm amorphous) and disappears in the Si-preimplanted route (177 nm) as the thicker amorphous layer attenuates the excitation. The claim is worded no more strongly than that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The restored 520 cm^-1 mode is visible in Fig. 2a,b and the claim is worded as qualitative.

### A-04: Aligned yield falls after annealing, indicating extensive recovery in both structures

**Claim (verbatim).** "The marked reduction of the aligned Si yield after annealing is consistent with extensive lattice recovery … by solid-phase epitaxial regrowth in both structures." (p. 7)

**Internal evidence.** In Fig. 2c (Bi-only, glancing detector) the 650 °C aligned yield is about 1 against about 36 for random, a ratio of about 0.03, and a surface peak. In Fig. 2d (Si-preimplanted/Bi, regular detector) the 650 °C aligned yield at 60–140 nm is about 1.8 against about 7.8 for random, a ratio of about 0.23 ± 0.05, and 2.3–3 (0.25–0.3 of random) deeper, at 850 °C 2.0–2.4 (0.26–0.30). The detectors differ, but a ratio of aligned to random yield is geometry-independent to first order. The yield falls by about three-quarters in the Si-preimplanted route against the as-implanted aligned level of random, a marked reduction, but it stays about eight times higher than in the Bi-only route. The text does not remark on this.

**Literature.** [31] is cited for the general behaviour [C-005].

**Alternatives.** Residual aligned yield can come from poorer alignment on that sample or detector, or from real residual defects (end-of-range loops, twins). The lower Hall mobility of the same sample (80 against 155 cm² V^-1 s^-1, Fig. S1b) is consistent with real residual defects but does not prove them.

**Strongest reading.** Regrowth is extensive in both routes; it is nearly complete in the Bi-only route and substantial but incomplete in the Si-preimplanted route (residual aligned fraction about 0.2–0.3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Would settle it:** Aligned yields from the same detector for both routes, with χmin quoted for a depth window, and the as-implanted aligned yield for the substrate beyond the interface.
- **Summary:** Recovery is clear in both, but the Si-preimplanted sample keeps an aligned yield near 0.25 of random against about 0.03 for Bi-only, which the text does not mention.

### A-05: Preamorphization moves the interface deeper

**Check.** A standard property of implantation damage (Fig. 1a,b, Fig. 2c,d show it for these samples); the cited work's abstract covers preamorphized and crystalline Si [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established behaviour, shown here by the 47 nm versus 177 nm interfaces.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
