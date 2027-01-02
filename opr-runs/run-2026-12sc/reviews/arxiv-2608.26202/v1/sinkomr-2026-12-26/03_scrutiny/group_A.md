# Scrutiny, group A: Motivation and premises

### A-01: High loop gain aliases noise in existing receivers

**Claim (verbatim).** "Recent measurements in existing BA receivers suggest that unexpectedly high loop gain in the titanium (Ti) transition edge sensors (TESs) produces excess high-frequency noise that is consequently aliased down into the science band through the time-division multiplexed readout." (Abstract; Sec. 1)

**Internal evidence.** No noise spectrum, loop-gain or NET data appear in this paper. Sec. 1 calls it "the leading theory" and cites [11].

**Literature.** Ref. [11] read as arXiv:2310.10849v2 [C-001]: it is about TDM readout electronics and row-switching rate. It reports about 9% NET improvement at BA 150 GHz from faster multiplexing and discusses SQUID aliased noise. A search of its text finds no mention of loop gain, Ti, α or excess TES noise. The published version (J. Low Temp. Phys. 216, 29) could not be opened, so this is not a finding that the citation is wrong.

**Alternatives.** Readout-side aliased noise (the subject of [11]), other excess TES noise (weak-link or internal thermal fluctuation noise), or parasitic resistance could raise NET. Nothing here separates them.

**Standard practice.** A diagnosis of this kind normally shows measured loop gain and noise spectra against model (P-5).

**Strongest reading.** The authors' working hypothesis is that high loop gain causes the excess noise; this paper does not test it.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 1; C-001
- **Would settle it:** Measured noise spectra and loop gain for fielded BA detectors, against a noise model with aliasing, or the location in [11] that reports them.
- **Summary:** No data here; the cited preprint has no loop-gain result and the published version could not be opened.

### A-02: Design target and factor-of-five excess

**Check.** The α1 control median, 541, is 5.4 times 100 under this paper's method.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Summary:** The α1 control median, 541, is 5.4 times 100 under this paper's method.

### A-03: Loop gain and the two levers

**Check.** Follows from Eq. 1 given the A-01 hypothesis; the same relation is used in [12].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 1; C-002
- **Summary:** Follows from Eq. 1 given the A-01 hypothesis; the same relation is used in [12].

### A-04: Steep transition drives aliased noise

**Check.** Higher α raises loop gain and speeds the electrical response, a known stability and bandwidth concern.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 1-2; C-002
- **Summary:** Higher α raises loop gain and speeds the electrical response, a known stability and bandwidth concern.

### A-05: σ(r) goal by 2034

**Claim (verbatim).** "BA4-90/150 is central to achieving the program’s goal of σ(r) on the order of 0.001 by 2034, in collaboration with the South Pole Telescope (SPT) for delensing." (Sec. 1)

**Internal evidence.** No forecast is shown.

**Literature.** Ref. [9], read as arXiv:2011.08163v2 [C-003], says the BICEP Array σ(r) would plateau at about 0.006 without delensing and could be reduced by about 2.5 with SPT-3G delensing, which is 0.006/2.5 = 0.0024. Ref. [5] (arXiv v1) projects σ(r) ∼ 0.003 within five years [C-004]. Neither preprint mentions 2034 or 0.001.

**Alternatives.** A newer forecast (for example with later SPT data) may give 0.001; it is not cited.

**Standard practice.** A projected goal should cite the forecast that contains it.

**Strongest reading.** BICEP Array with delensing is projected by the cited works to reach σ(r) of roughly 0.002-0.003.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** Cite the forecast that gives σ(r) of about 0.001 by 2034.
- **Summary:** The cited work projects about 0.006 falling by about 2.5 with delensing, and gives no 2034 goal.

### A-06: Best current constraint on r

**Check.** [5] reports r < 0.036 (95%); whether it is still the best was not searched beyond that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** [5] reports r < 0.036 (95%); whether it is still the best was not searched beyond that.

### A-07: Band choice

**Check.** Recall only: 90-150 GHz lies near the CMB-to-foreground optimum; no source opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Abstract
- **Summary:** Recall only: 90-150 GHz lies near the CMB-to-foreground optimum; no source opened.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
