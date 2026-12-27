# Group E

### E-01: first 100 kHz THz-APT on a metal

**Check.** Figs. 5 and 6 show 100 kHz THz-APT of Al. Two web searches in this run found no earlier 100 kHz THz-APT report; the prior work opened used 1 kHz (C-002, C-003).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6; C-002
- **Summary:** Data shown; no earlier report found.

### E-02: efficient 100 kHz THz-APT

**Claim (verbatim).** "…efficient THz-assisted APT at 100 kHz … rapid large-volume acquisition" (abstract)

**Internal evidence.** Figs. 5, 6: mass spectra with sharp Al peaks, hit maps with poles, 100 kHz, 0.005 ion/pulse, i.e. 500 ions/s; about 2e6 ions recorded (67 min).

**Literature.** Prior THz-APT sources ran at 1 kHz (C-002, C-003), so throughput at equal ions per pulse is 100 times higher.

**Alternatives.** Emission could be laser heating from leaked pump; polarity dependence (Fig. 5) argues for THz action.

**Standard practice.** Control with THz blocked would be a useful extra.

**Strongest reading.** THz-assisted APT of Al at 100 kHz works and collects ions about 100 times faster than 1 kHz operation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6; C-002
- **Summary:** Spectra and maps show working 100 kHz operation.

### E-03: prior work at few kHz

**Check.** Refs. 13 and 15 (full text) use two-colour air plasma at 1 kHz; ref. 16 abstract does not state its rate and ref. 14 was not opened beyond its abstract record. 100 kHz/1 kHz is two orders of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Summary:** Opened sources used 1 kHz plasma sources.

### E-04: reduced thermal tailing

**Claim (verbatim).** "…no such thermally induced bias is observed in the positive THz data." (p. 14)

**Internal evidence.** Fig. 5a: IR shows a right tail to about 27.8 amu; THz+ falls faster (1% width about 0.42 versus 0.5 amu), with a weak feature at 27.3. Fig. 6a: THz tail far shorter than UV and shorter than VP.

**Literature.** Athermal THz evaporation reported before (ref. 11, abstract).

**Alternatives.** IR pulse energy was not optimised or stated; a lower IR energy would shorten its tail. V_DC and charge states differ.

**Standard practice.** P-5: IR energy should be stated.

**Strongest reading.** THz+ gives a shorter high-mass tail than the IR and UV settings used.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a, 6a
- **Summary:** Tails are visibly shorter for THz+.

### E-05: improved MRP

**Claim (verbatim).** "…while improving mass resolving power" (abstract)

**Internal evidence.** Against IR on the same tip (Fig. 5a) the Al+ curves coincide near the maximum and down to about 10% on the low side; they differ in the high-mass tail (1% width 0.42 vs 0.49–0.56 amu). The MRP values are in SI Table S2, not available. THz− is much broader than IR.

**Literature.** No external source needed.

**Alternatives.** Tail differences depend on the IR energy chosen.

**Standard practice.** MRP values with definition (FWHM, FW0.1M, FW0.01M) are normal (P-3).

**Strongest reading.** THz+ improves the width at about 1% of peak; no gain at half maximum is visible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** Table of FWHM, FW0.1M and FW0.01M for each mode.
- **Summary:** Gain visible only in the peak tail, not at half maximum, and for positive polarity only.

### E-06: better than commercial atom probes

**Claim (verbatim).** "…improves the mass resolution of the instrument compared to the commercial atom probes." (p. 18)

**Internal evidence.** Fig. 6a: full width at half maximum about 0.07 amu for both THz and VP (±0.02); at 1% of peak 0.26 (THz), 0.47 (VP), 1.5 amu (UV). Different tips, temperatures (30 vs 40 K), instruments and flight paths.

**Literature.** Not applicable.

**Alternatives.** Flight length and detector differences; UV energy choice; VP energy deficit.

**Standard practice.** P-5, P-15.

**Strongest reading.** Under these settings THz has a narrower Al+ tail than VP and UV; FWHM is similar to VP.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Would settle it:** MRP at several heights with flight lengths and matched conditions.
- **Summary:** Narrower tail, similar half-maximum width; instruments and tips differ.

### E-07: polarity splits peaks

**Check.** Fig. 5a: Al2+ peaks near 13.4 and 13.75 amu and an Al+ double maximum at 26.8 and 27.0 amu in THz−.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 5a.

### E-08: split due to two positive lobes

**Claim (verbatim).** "This is due to the two positive lobes of the THz pulse in the negative polarity, as illustrated in Figure 3(a)." (pp. 14–15)

**Internal evidence.** Fig. 3a (far field) shows two positive lobes for "negative polarity". The paper's own near field at a tip (Fig. 4a) shows for negative polarity one dominant positive lobe (+0.79 V/nm) with negative side lobes, while positive polarity has the two weak positive lobes (+0.23, +0.10). Electron emission increases with negative field (p. 12), so positive field opposes electron extraction and would assist ion evaporation. p. 12 also says the positive field "is responsible for the increase in electron emission flux", contradicting its earlier sentence. The sign convention is therefore unresolved.

**Literature.** Ref. 13 (C-002) reports double time-of-flight peaks from THz waveforms in LaB6; it does not settle the sign here.

**Alternatives.** Deceleration/acceleration in the oscillating field; a sign inversion in Fig. 4a.

**Standard practice.** P-6, P-9: a delay or field-dependence test would decide.

**Strongest reading.** Polarity reversal changes the Al peak shapes. The far-field trace of Fig. 3a does show two positive side lobes, and Fig. 4a may use the opposite sign convention.

**Effect on conclusions.** The abstract and conclusions (pp. 2, 19–20) rest on positive-polarity data and do not use this mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Fig. 4a; p. 12
- **Would settle it:** State one sign convention from apex to figures and simulate ion trajectories with the Fig. 4a waveform.
- **Summary:** The near-field trace of Fig. 4a does not show the two positive lobes for negative polarity.

### E-09: AlH+ and AlH2+ detected

**Claim (verbatim).** "…allows to detect molecular ions such as AlH+ or AlH+2…" (p. 18)

**Internal evidence.** Fig. 6a has no peak at 28 or 29 amu in the THz trace (background about 3 counts). The only nearby feature is a bump of about 20 counts near 27.75 amu. Fig. 5a THz+ shows none at 28 or 29 either. The next sentences say hydrides "might not be visible" for UV/VP and that more atomic and molecular hydrogen shows THz promotes hydrides, although hydrogen ions are said to be greatly reduced.

**Literature.** Not applicable.

**Alternatives.** The 27.75 bump may be a timing satellite or an AlH+ peak with a calibration offset; neither is argued.

**Standard practice.** P-11: label and quantify the peaks.

**Strongest reading.** Hydrogen ions are fewer with THz than with VP. 29 amu lies at the edge of the plotted range, so a labelled spectrum could change this reading.

**Effect on conclusions.** The hydride statement is not carried into the abstract or conclusions (pp. 2, 19–20), which stand without it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; Fig. 5a; p. 18
- **Would settle it:** Show a labelled spectrum at 27.5–29.5 amu with counts.
- **Summary:** No peak at 28 or 29 amu appears in the plotted THz spectra.

### E-10: power reduction shows no heating

**Claim (verbatim).** "…reducing the THz power does not alter the Al+ peak…" (p. 16)

**Internal evidence.** Evidence is only in the Supplementary Material. The text adds that low THz field gives continuous evaporation.

**Literature.** Not applicable.

**Alternatives.** At reduced THz power the DC field must rise, changing evaporation conditions.

**Standard practice.** P-5.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 16
- **Would settle it:** Supply the power series spectra.
- **Summary:** Data are in the unavailable supplement.

### E-11: poles prove no heating

**Claim (verbatim).** "This proves once again that the heating induced by THz pulses at a high repetition rate is negligible." (p. 19)

**Internal evidence.** Visible poles at 40 K in one tip against other tips at 30 K does not measure temperature.

**Literature.** Not applicable.

**Alternatives.** Poles also appear with VP and UV; UV has a strong thermal tail yet shows poles.

**Standard practice.** P-6.

**Strongest reading.** THz data keep sharp crystallographic structure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a,b
- **Would settle it:** Temperature from charge-state ratio or tail fit versus THz power.
- **Summary:** Pole visibility does not test heating; the thermally tailed UV data also show poles.

### E-12: high-quality reconstructions

**Claim (verbatim).** "…preserving high-quality three-dimensional reconstructions." (abstract)

**Internal evidence.** Figs. 5b, 6b: poles and zone lines; Figs. 5c, 6c: short <113> plane sections with guide lines.

**Literature.** Not applicable.

**Alternatives.** Guide lines can suggest planes.

**Standard practice.** P-15: spatial distribution maps would quantify; values in SI.

**Strongest reading.** Lattice planes and poles are recovered in the THz data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5b,c, 6b,c
- **Summary:** Poles and planes are visible; no quantitative metric shown.

### E-13: better spatial resolution

**Claim (verbatim).** "…improves the spatial resolution of the instrument compared to the commercial atom probe." (p. 19)

**Internal evidence.** No resolution value in the main text; planes in Fig. 6c look similar by eye. Values are in SI Table S3.

**Literature.** Resolution depends on location, material and conditions (ref. 45, abstract, C-009).

**Alternatives.** Different tips and instruments.

**Standard practice.** P-12, P-15.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c; C-009
- **Would settle it:** Spatial distribution maps at equivalent poles, with repeats on several tips.
- **Summary:** Numbers are in the unavailable supplement; tips and instruments differ.

### E-14: 10^7 ions per hour

**Claim (verbatim).** "…ion detection rate up to 107 ions per hour." (p. 20)

**Internal evidence.** All data were taken at about 0.005 ion/pulse at 100 kHz: 500 ions/s = 1.8e6 ions/h. 10^7 needs 0.028 ions/pulse, which no experiment here shows. Marked non-headline: the abstract claims rapid acquisition without this figure.

**Literature.** Not applicable.

**Alternatives.** "Up to" may mean capability: 0.028 ion/pulse is an ordinary APT setting. No such run is shown, and mass resolution at that rate is not tested.

**Standard practice.** P-10.

**Strongest reading.** About 1.8e6 ions/h was demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 20; captions of Figs. 5, 6
- **Would settle it:** Show a run at 0.028 ion/pulse with spectra, or state 2e6.
- **Summary:** Demonstrated rate is about 1.8e6 ions per hour; 1e7 is not shown.

### E-15: tip shape unchanged

**Check.** About 2e6 detected ions (perhaps 4e6 atoms at 50% efficiency, assumed) is about 7e4 nm³, a depth near 8 nm on a 50 nm radius, so radius change is small for a low shank angle. The IR heating effect on shape is noted by the authors (p. 16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Volume estimate shows a small change in tip.

## Group E summary

- Verdicts: 7 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
