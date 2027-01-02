# Group B: Agreement and speed

### B-01: band-for-band agreement

**Claim (verbatim).** "all four reproduce the framework spectrum band for band from 200 to 900 cm−1 , empty and loaded" (pp. 2, 4; Fig. 2)

**Internal evidence.** Fig. 2b,d. Empty framework: most bands are placed within roughly 5–20 cm−1. In the loaded comparison the measured doublet near 558 and 576 cm−1 (read ±3 cm−1) is a single broad peak near 570 cm−1 in uMOF-MH and both r2SCAN models, and two peaks near 575 and 600 cm−1 in UMA-D4rev. At about 700 mbar the measured 270 component dominates the 250 band, whereas all four models keep a strong 250 and a weaker 270 component. No numerical measure of agreement is given.

**Literature.** uMOF [C-004] reports the training set; no outside test of these spectra exists.

**Alternatives.** The intensity mismatch may come from loading: models at 50 N2 (two of six rings turned) face a state the paper's own calibration puts at all linkers turned (S4.3). That explains the 270/250 ratio but then Fig. 2c,d is not a like-for-like test.

**Standard practice.** P-11: positions, intensities and splittings should be tabulated per band; absent. Intensities are scaled once per model and broadened to the measured widths (S2.5), disclosed and acceptable.

**Strongest reading.** Without frequency scaling, the four potentials place the main framework bands near the measured ones and all give extra intensity at 265–275 cm−1 when loaded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b,d; S4.3
- **Would settle it:** A per-band table of measured and calculated position and relative intensity, with the 700 mbar state compared against a model cell at a matching turned fraction.
- **Summary:** Band positions agree approximately; the 550/566 splitting and loaded intensities are not reproduced.

### B-02: empty framework, MLIPs against DFT

**Check.** By eye in Fig. 2b the MLIPs are no worse than PBE-D3(BJ), which places the 770 cm−1 band low. [C-003] used PBE-D3. No numerical comparison.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; C-003
- **Summary:** The figure shows MLIP agreement at least comparable to DFT for the empty framework.

### B-03: speed and keeping pace

**Claim (verbatim).** "We show that rapid frontier MLIPs remove this bottleneck on both counts, keeping pace with the experiment while bringing a new level of insight." (Abstract; p. 4; S2.2)

**Internal evidence.** The main text (p. 4) says what its "about an hour" covers: relaxation and the force-constant matrix with uMOF-MH, and S2.2 and Table S2 agree (median 1.3 h, range 0.8–2.4 h). The full pipeline with the 30 ps MD is 3.3–5.2 h per cell (3.7–6.4 h wall clock), also stated in S2.2. The main text adds that such calculations ran during the beamtime. Counting time per measured state is not given, so "no longer than it takes to measure a spectrum" cannot be checked.

**Literature.** Phonons for CO2-loaded ZIF-8 by DFPT appear in [26] (abstract, C-009), so DFT on loaded cells is costly but done.

**Alternatives.** Not applicable.

**Standard practice.** P-9: the two timings are different quantities, each labelled.

**Strongest reading.** Loaded-cell spectra come out within hours on one GPU, fast enough to run during a beamtime.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; S2.2, Table S2
- **Would settle it:** Counting time per state next to the full pipeline time (a note; it does not change the verdict).
- **Summary:** Loaded cells take hours, not days; the SI states 3.7–6.4 h including MD. Counting time is not given.

### B-04: weaker low-energy agreement

**Check.** Fig. 2c shows clear disagreement below 200 cm−1; Fig. 2a shows that the empty framework also disagrees there, which the sentence does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,c
- **Summary:** The stated limitation is visible in Fig. 2.

### B-05: stringent validation of the full force-constant matrix

**Claim (verbatim).** "The agreement is itself a stringent validation of frontier MLIPs: because every mode appears in INS, with an intensity set by the atomic motion alone, the spectrum tests the full force-constant matrix of host, guests and their coupling" (p. 2)

**Internal evidence.** The comparison is one relaxed structure per model per state, Γ point only, with a powder INS measurement that samples all wavevectors. The guest-motion region, where guest and coupling terms matter most, agrees poorly (B-04). The guest dynamic term is at most 0.3 cm−1 (S3.3), so the framework bands barely test guest motion.

**Literature.** Force and energy accuracy does not guarantee curvature; benchmarking of MLIPs for MOFs is the subject of [C-008].

**Alternatives.** Agreement in a few band positions can arise from a reasonable framework potential with errors in guest–host terms.

**Standard practice.** P-11, P-12: a stringent validation needs a quantitative measure and a property that separates good from bad models.

**Strongest reading.** The framework-band positions are a useful test of framework curvature, and the sign of the 283 cm−1 shift discriminates somewhat between potentials.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S2.3, S3.3; Fig. 2c; C-008
- **Would settle it:** Quantitative scores for several potentials, including ones expected to fail, with phonon dispersion sampled.
- **Summary:** The data test framework-band positions, not the full host–guest force-constant matrix.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
