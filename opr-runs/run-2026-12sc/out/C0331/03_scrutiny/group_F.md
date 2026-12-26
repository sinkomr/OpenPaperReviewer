# Group F: Prior work and novelty

### F-01: Prior prototype lengths

**Check.** Second generation: 4 taps [C-004]; Smith et al.: 8 taps [C-001]; SMuRF 4096-tap per 512 channels [C-005]. I did not search for other multi-GHz banks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the sources read; limited to the reviewed set.

### F-02: Longest prototype

**Check.** No longer implemented MKID bank among the sources opened; the claim is scoped to the authors' reviewed set, and no wider search was made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds within the stated, reviewed set.

### F-03: Only shared-FFT design

**Check.** The two ROACH readouts use two FIR+FFT paths [C-003] [C-004]; MKIDGen3 uses time-multiplexed FIR cores [C-002] [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds against the MKID banks read, which use two FFTs or time multiplexing.

### F-04: Test method of [12]

**Claim (verbatim).** "those of the sample-level bank from synthetic data fed to an isolated block [12]" (Sec. 8)

**Internal evidence.** Used to distinguish the two sets of rejection figures.

**Literature.** Abstract only: 'tested using a PYNQ overlay and Jupyter Notebook'; 'suppresses spectral image components below -60 dB' [C-001].

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** Full text of [12] could not be reached; its abstract does not say how it was tested with data.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001
- **Would settle it:** Read the published full text of [12].
- **Summary:** Full text of [12] could not be reached; its abstract does not say how it was tested with data.

### F-05: Phase-noise range

**Check.** McHugh et al. Fig. 8a: loop-back floor close to the expected -147 dBc/Hz [C-003]; MKIDGen3: floor about -80 dBc/Hz [C-002]. Tone counts and offsets differ, so the two are not like for like.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both values are in the cited preprints.

### F-06: Operation with array

**Claim (verbatim).** "The readout system, configured with a critically sampled filter bank, has been operated with an MKID array in a cryostat, where it identified the resonances of individual pixels in the dark [19, 20]" (Sec. 7.7)

**Internal evidence.** Text only; it concerns a different (critically sampled) configuration and supports none of the measurements reviewed.

**Literature.** Records confirmed, texts not opened [C-011].

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** No data here and the cited proceedings were not opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-011
- **Would settle it:** The cited proceedings text or the array data.
- **Summary:** No data here and the cited proceedings were not opened.

## Group F summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
