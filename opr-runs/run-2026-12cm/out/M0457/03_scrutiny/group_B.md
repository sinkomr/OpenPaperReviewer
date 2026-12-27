# Phase 3: Group B, Validation with sequential data

### B-01: model matches sequential data

**Claim (verbatim).** "The analytical model expressed in eq. 21 and 23 reproduces the experimentally observed SNR." (Sec. 2.5, Fig. 2a; Abstract)

**Internal evidence.** Recomputing Eqs. 21 and 23 with β = 0.014, k = 0.139, CV = 0.164, Npix = 2986, 349 pairs, 6000 trains gives 106, as plotted. Table 1 ratios exp./calc. are 1.01–1.08 for 100 and 350 pulses. At the first point of Fig. 2a the data (≈1.8) are ≈2.5 times below the model (≈4.4), and the points stay below it up to several hundred trains. For the rolling pattern (k = 2–7.5, outside the sparse regime stated before Eq. 13) the ratio is 0.58–0.91. The small-Nrep reading takes the first data point to share the model curve's first abscissa (Nrep ≈ 10).

**Literature.** No outside comparison is needed.

**Alternatives.** Agreement could arise without the CV factor: it is 0.97 here, smaller than the 1–8% spread, and removing it moves ratios toward 1 (0.98–1.05). So the data test β k √N, not the fluctuation term.

**Standard practice.** A validation should span the variable being modelled (CV) and the range of use (k) (P-21, P-22). Neither was varied for the CV term.

**Authors' best reply.** The claim is about sequential data with sparse counts, where Fig. 2a and Table 1 agree, and Sec. 2.5 says the fluctuation factor is only 0.97. That supports the counting-noise part; it is also why the fluctuation part is untested, while the abstract calls the framework validated and Sec. 4 builds advice on that part.

**Strongest reading.** Eq. 21 with the 1/√2 factor predicts the shortest-lag SNR of sequential silica data with k ≈ 0.05–0.5 and thousands of trains to within about 8%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; paper: Table 1; paper: Fig. 2b
- **Would settle it:** Vary CV experimentally, and explain the rolling-mode shortfall.
- **Summary:** Matches to within about 8% for long sequential runs at k ≤ 0.5; poorer at small Nrep and, outside the stated regime, at k of 2–7.5; CV term untested.

### B-02: correction costs √2

**Check.** Subtracting an independent off-correlation of equal variance divides SNR by √2; Fig. 2a agrees at large Nrep. It adds only the off-term's shot noise, so it does not cover baseline drift (see D-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 23; paper: Fig. 2a
- **Summary:** Difference of two equally noisy independent terms; sequential data agree.

### B-03: fluctuations negligible here

**Claim (verbatim).** "intensity fluctuations of the investigated operation mode are found to cause only a negligible reduction in SNR." (Abstract; Sec. 2.5; Sec. 4)

**Internal evidence.** CV = 0.164 (Fig. 2b) and 0.16–0.18 (Table 1) give 1−CV² = 0.97–0.975.

**Literature.** Not needed.

**Alternatives.** CV of the pixel-mean scattering includes sample and shot-noise contributions, which would only make the source CV smaller. With count weighting the penalty is smaller still.

**Standard practice.** The value rests on one beamtime and one machine setting, which the wording ("investigated operation mode") already states.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: Table 1
- **Summary:** CV = 0.16–0.18 gives at most about a 3% reduction.

### B-04: SNR over 100 in ten minutes

**Check.** Fig. 2a reaches ≈100 near 5000 trains and ≈107 at 6000 (10 min at 10 Hz), for the shortest lag at this q.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** 6000 trains take 10 min and give about 107.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
