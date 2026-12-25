# Group B: Raman characterization

### B-01: Handling of photodegradation

**Claim (verbatim).** "This effect was carefully accounted for in all measurements presented hereafter, keeping the laser power at the minimum possible level and reducing the exposure time" (p. 4)

**Internal evidence.** Fig. S.5 shows the decay (roughly half within about 40–200 s). S.3 is titled 'correction of polarization-dependent Raman measurements' but gives no procedure. PL used 30 and 60 s exposures.

**Literature.** None.

**Alternatives.** Uncorrected decay during a polarization sweep would distort Fig. 3d.

**Standard practice.** State the correction and show raw and corrected points (P-6).

**Strongest reading.** Power was kept low and degradation was measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S.3
- **Would settle it:** Describe the correction.
- **Summary:** Low power and short exposures are given, but the polarization correction named in the S.3 title is not described.

### B-02: Decay assigned to chains

**Check.** Substrate normalization excludes defocus; the attribution is a reasonable reading. See Fig. S.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Substrate normalization excludes defocus; the attribution is a reasonable reading.

### B-03: Single Lorentzian C mode

**Check.** Fig. 3b shows one dominant Lorentzian band at 1879 cm−1, FWHM 18.3 cm−1. See Fig. 3b,c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3b shows one dominant Lorentzian band at 1879 cm−1, FWHM 18.3 cm−1.

### B-04: Polarization dependence

**Check.** The data follow a strongly anisotropic pattern consistent with cos^4, with visible scatter. See Fig. 3d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The data follow a strongly anisotropic pattern consistent with cos^4, with visible scatter.

### B-05: Individual chains

**Claim (verbatim).** "these signals arise from individual, axially aligned carbyne chains." (p. 4)

**Internal evidence.** The spot is diffraction limited. The 18.3 cm−1 width in Fig. 3b exceeds the 10.3 cm−1 FWHM of all 245 positions.

**Literature.** Individual CNT-confined components have widths of 7–15 cm−1 [C-003].

**Alternatives.** Several aligned chains in a bundle give one spot and cos^4; unresolved components broaden the line. Instrument resolution is not stated (P-3).

**Standard practice.** Near-field imaging, or resolution-corrected linewidths.

**Strongest reading.** A spatially localized, axially anisotropic chain signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d; C-003
- **Would settle it:** State resolution; show near-field or linewidth analysis.
- **Summary:** Spot isolation and cos^4 cannot separate one chain from several parallel chains within the diffraction limit; the 18.3 cm−1 width exceeds the whole-distribution width.

### B-06: Distribution of 245 positions

**Claim (verbatim).** "Across 245 locations, the C mode of carbyne@BNNT follows a remarkably narrow Gaussian distribution centered at 1875.2 ± 0.1 cm−1 with a FWHM of 10.3 ± 0.2 cm−1 (Fig. 4a)." (p. 4, Fig. 4a)

**Internal evidence.** The Fig. 4a bars are vector graphics: the BNNT counts sum to exactly 245, and a Gaussian fitted to them gives centre 1875.0 and FWHM 10.3 cm−1. About 99% lie between 1857 and 1896 cm−1; three lie near 1903–1915. ±0.1 cm−1 is a fit error and excludes calibration. The 500 nm step is comparable to the spot, so entries need not be independent chains.

**Literature.** None needed for the description; the excitation question is judged under B-07.

**Alternatives.** Another excitation energy could sample a different set of chains (B-07); this does not change what was measured at 532 nm (p. 9).

**Standard practice.** Report number of films and maps, per-map histograms, and a second excitation (P-9, P-11).

**Strongest reading.** The claim as written: a description of 245 frequencies measured at 532 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a, p. 9
- **Would settle it:** Already shown; a calibration uncertainty would complete the ±0.1.
- **Summary:** The plotted counts (245) reproduce the centre and width; ±0.1 is a fit error only, and the excitation-energy question is carried by B-07.

### B-07: Convergence to an intrinsic value

**Claim (verbatim).** "This is a clear sign that the C mode has experimentally converged to ⟨ωC⟩BNNT = 1875 cm−1 that is intrinsic to carbyne@BNNT and any residual environmental perturbation … is reduced to a secondary perturbation." (pp. 4-5)

**Internal evidence.** Only 532 nm was used for the 245 positions, although a tunable laser was available for other measurements. The environmental shift is not measured: no free-chain or second-host reference exists.

**Literature.** The centre matches the resonance condition from the paper's gap relation. [C-003] also finds further, weaker resonances 0.15 eV and more above each chain's optical gap, so chains below about 1872 cm−1 are not excluded at 532 nm.

**Alternatives.** Excitation selection. Against it: CNT data at 532 nm (Fig. 4a) detect chains down to about 1772 cm−1, so selection is not a hard window. It can still weight the sampled set. The same figure's CNT counts have a mean near 1837 cm−1 at 532 nm and 1815 cm−1 at 638 nm, although the samples may also differ.

**Standard practice.** Two or more excitation energies (P-11).

**Strongest reading.** Detected chains have a reproducible frequency near 1875 cm−1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, p. 9; C-003
- **Would settle it:** Repeat the statistics at, for example, 2.1 and 2.5 eV.
- **Summary:** A narrow histogram at one excitation, centred where that laser is resonant, does not show that the frequency has converged or measure the size of the host shift.

### B-08: Order of magnitude narrower

**Claim (verbatim).** "Measured under the same excitation wavelength, the carbyne@CNT distribution spans 1760–1870 cm−1 with a host diameter window of 0.6–1.3 nm, an order of magnitude broader than carbyne@BNNT" (p. 5; Abstract)

**Internal evidence.** From the vector bars of Fig. 4a (532 nm CNT, 314 counts; BNNT, 245): standard deviation 21.6 against 6.7 cm−1 (ratio 3.2); central 95% 81 against 27 cm−1 (3.0); interquartile range 24 against 6 cm−1 (4.0); full range 102 against 60 cm−1 (1.7). Only range 110 / FWHM 10.3 gives ten. The plotted CNT bars start near 1770, not 1760. The CNT data have no source, sample list or selection rule.

**Literature.** None cited for the CNT data.

**Alternatives.** The multimodal CNT histogram reflects its own host-diameter mix; another CNT sample could be narrower or broader.

**Standard practice.** Same statistic, same selection, described CNT sample (P-10).

**Strongest reading.** The BNNT histogram is several times narrower than the CNT one shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, p. 5
- **Would settle it:** Quote one width statistic for both and document the CNT data.
- **Summary:** The factor of ten compares the CNT full range with the BNNT fitted FWHM; like-for-like widths differ by about 1.7 to 4.

### B-09: Narrower than any reported

**Claim (verbatim).** "an order of magnitude narrower than any carbyne distribution reported to date [25, 33, 50]" (p. 3, Introduction)

**Internal evidence.** Depends on the statistic (see B-08).

**Literature.** [25], [33], [50] were not read.

**Alternatives.** Selected CNT ensembles with one host chirality can be narrow.

**Standard practice.** Table of widths by study.

**Strongest reading.** The distribution is narrow compared with the CNT data plotted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3
- **Would settle it:** Tabulate FWHM from each cited study.
- **Summary:** The cited distributions were not opened, and the paper's own comparison mixes width measures.

### B-10: Independence from host subset

**Claim (verbatim).** "an order of magnitude broader than carbyne@BNNT and regardless of which subset of the BNNT ensemble hosts the chains (Fig. 4a)." (p. 5)

**Internal evidence.** No chain has a measured host.

**Literature.** None.

**Alternatives.** A narrow subset of diameters may host all detected chains.

**Standard practice.** Correlated diameter and Raman.

**Strongest reading.** The statement is a possible reading, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Correlate host diameter with C mode.
- **Summary:** No measurement links any chain to a host diameter or subset.

### B-11: Above the CNT range

**Claim (verbatim).** "shifted above the range accessible to CNT-based systems" (p. 3, Introduction)

**Internal evidence.** Digitized: about 28% of BNNT counts at or below about 1871 cm−1.

**Literature.** CNT edge as plotted.

**Alternatives.** Calibration offsets of a few cm−1 between datasets.

**Standard practice.** Common calibration.

**Strongest reading.** The BNNT peak sits slightly above the CNT distribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Cross-calibrated CNT and BNNT spectra.
- **Summary:** The centre (1875) is just above the CNT upper edge (about 1870), while roughly a quarter of the BNNT counts lie within the CNT range.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-06, B-07, B-08
- Registry changes made in this phase: none
