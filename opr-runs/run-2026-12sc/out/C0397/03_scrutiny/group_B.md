# Group B: Telegraphic switching

### B-01: One TLS switching between two frequencies

**Claim (verbatim).** "Their anticorrelation suggests that a single resonant TLS switches between two discrete transition frequencies through interactions with another TLS" (Sec. III.A, pp. 3–4)

**Internal evidence.** Fig. 2(a) shows the two features alternating. Reconstructing the embedded raw image (column means in 4.82–4.87 and 4.71–4.76 GHz, Otsu threshold, ~0.76 s bins), this review finds correlation −0.69, upper band on 72%, lower 24%, both on 6%, neither 10%. That is stronger than the ρ = −0.36 to −0.52 the SM reports, because of the processing discussed under B-04.

**Literature.** Telegraphic TLS jumps from a coupled thermal fluctuator are reported and modelled by Klimov et al. [C-001].

**Alternatives.** Two independent defects would not be complementary. A qubit-frequency jump would move all features together; the narrow line near 4.93 GHz does not move.

**Standard practice.** The wording "suggests" matches the evidence (P-7). The partner fluctuator is not observed; the SM calls the weight transfer support, not proof.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** The two bands of the raw map are strongly complementary.

### B-02: Few-second switching

**Claim (verbatim).** "Our sub-second adaptive spectroscopy reveals telegraphic switching of TLSs with a characteristic timescale of a few seconds" (Abstract)

**Internal evidence.** Switching is visible by eye in Fig. 2(a). The paper gets 2.2 s (HMM), 3.59 s (hysteresis count) and about 2 s (Allan peak). This review, on the reconstructed map, gets 1.3–1.8 s (per-column thresholds, direct count), 3.9–4.4 s (band scores with hysteresis, with and without Eq. S.2) and 3.0–4.6 s (two-state Gaussian HMM).

**Literature.** Klimov et al. report jump rates of 50 µHz to 5 mHz at 15 min sampling [C-001]; Ref. [27] reports switching far faster than seconds on fixed-frequency qubits [C-005]. A few seconds is plausible.

**Alternatives.** Readout noise flips inflate counted rates; visible multi-second blocks rule out noise as the whole signal.

**Standard practice.** One feature on one qubit is analysed quantitatively (P-14).

**Strongest reading.** As written: the highlighted TLS switches on a timescale of order seconds.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), Figs. S6, S7
- **Summary:** Every analysis gives a switching time of order one to a few seconds.

### B-03: τsw = 2.20 s with 68% interval

**Claim (verbatim).** "we obtain the characteristic switching correlation time τsw = 2.20" (Sec. III.A, p. 4; Eq. (S.14))

**Internal evidence.** The HMM is fitted to band scores computed after the median over time is subtracted at each frequency (Eq. S.2), which largely removes the upper state (B-04). The paper's own figures show this: the upper-band score in Fig. S3 stays near the noise level (below about 25 kHz, against 70 kHz for the lower band), and in Fig. S4(b) the two HMM clusters separate along the lower-band score only. The quoted ±0.23 s is the posterior width of one pipeline; the same data give 3.59 s by hysteresis counting.

**Literature.** No external value exists for this defect.

**Alternatives.** The subtraction could bias τsw itself. In this review's reconstruction it does not materially: hysteresis gives 3.9 s with it and 4.4 s without, the HMM 3.0 and 3.3 s (unsmoothed scores) or 4.5 and 4.6 s (smoothed). The lower band alone carries the switching times. The reconstruction uses a colour-clipped image.

**Standard practice.** Include method spread in the uncertainty (P-4). The paper does part of this: SM II gives 3.59 s and argues it is biased long, and Sec. IV calls 2.2 s "nominal".

**Strongest reading.** τsw is of order a few seconds; 2.2 s is one model-dependent estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (S.2)–(S.14), Figs. S3, S4(b)
- **Would settle it:** Quote the spread over decoding methods and baselines with the interval.
- **Summary:** The interval omits the spread between methods; the few-second conclusion stands.

### B-04: State populations 0.52 and 0.48

**Claim (verbatim).** "Counting transitions directly on this decoded trajectory gives 106 switches, state populations (0.52, 0.48)" (SM Sec. II.A)

**Internal evidence.** State 0 is the lower-frequency band and state 1 the upper (Fig. S4), so the paper assigns 0.52 to the lower state and 0.48 to the upper. In Fig. 2(a) the upper feature (near 4.84 GHz) is present in most columns and the lower (near 4.73 GHz) in a minority. Thresholding the embedded image gives about 0.73 (upper) and 0.24 (lower). Applying Eqs. (S.2)–(S.6) to that image gives nearly equal populations (upper 0.52) and 100 switches; without the median subtraction the upper fraction is 0.82 and the band correlation moves from −0.33 to −0.79. A state occupied more than half the time has its on-level as the median, which is then subtracted (figures/median_subtraction.png; Fig. S3, upper-band score near noise).

**Literature.** Not applicable.

**Alternatives.** The upper feature might include a static loss unrelated to the TLS; it is mostly absent when the lower feature is on (both on in 7% of columns). The HMM's own occupancy (0.41 upper) is also far from the map.

**Standard practice.** Compare decoded occupancy with the raw data (P-17).

**Strongest reading.** The numbers are what the count returns on that trajectory; as occupancies of the two states they are wrong, roughly 3:1 in favour of the upper one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); Eq. (S.2); Figs. S3, S4
- **Would settle it:** Publish the Γ1 array; count the fraction of sweeps with each band above background.
- **Summary:** Fig. 2(a) shows the upper state far more occupied; no main-text conclusion uses these populations.

### B-05: A single timescale, not a distribution

**Claim (verbatim).** "indicating a single few-second timescale rather than a distribution of rates or a 1/f background" (SM Sec. II.C)

**Internal evidence.** The argument is the single hump of Fig. S7. The hysteresis trajectory gives 3.59 s by counting but its Allan peak implies about 2 s, which a single exponential process would not do. The column-thresholded autocorrelation from this review drops fast at the first lag and then slowly (upper band: 0.57, 0.34, 0.27, 0.22 at lags 1–4 of the unbinarized signal), suggesting a fast component besides a few-second one.

**Literature.** No source was relied on.

**Alternatives.** Within-state noise or the clipping of the image could make the fast component.

**Standard practice.** Show dwell-time distributions against the exponential expectation (P-7).

**Strongest reading.** A few-second timescale dominates; other components are not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S7
- **Would settle it:** Dwell-time histograms for both states with exponential fits.
- **Summary:** A humped Allan deviation does not exclude several timescales.

### B-06: Allan deviation confirms the HMM rates

**Claim (verbatim).** "confirming the hidden-Markov estimate τsw = 2.20 s" (SM Sec. II.C)

**Internal evidence.** The credible band is simulated from the HMM rates and compared with the Allan deviation of the hysteresis trajectory. Both rest on the same median-subtracted band scores, so this is a consistency check, not an independent one. 4 s / 1.9 ≈ 2.1 s agrees with 2.2 s, but the same trajectory counts to 3.59 s.

**Literature.** No source was relied on.

**Alternatives.** The Allan peak is broad, so it constrains τsw only loosely.

**Standard practice.** Use an independent observable (P-4).

**Strongest reading.** The Allan deviation is compatible with rates of order seconds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Sec. II.C, Fig. S7
- **Would settle it:** Allan deviation of an independently decoded trajectory, with a fitted peak uncertainty.
- **Summary:** The empirical curve comes from the hysteresis trajectory, whose own count gave 3.59 s.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
