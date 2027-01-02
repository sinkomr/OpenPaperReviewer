# Phase 3: Group D, Candidate search

### D-01: initial candidates

**Check.** Fig. 3 shows many narrow excursions. The count far above the 0.05 expected from noise at a 95% global threshold implies instrumental lines, which the later cuts address.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Stated count; spikes above threshold are visible in Fig. 3.

### D-02: width veto

**Claim (verbatim).** "we require no more than twelve consecutive ALP DM candidates, equivalent to less than ∼ 1% overlap between the lineshapes of the two edge frequencies, as this would be a feature broader than the ALP DM lineshape and not compatible with virialised ALP signatures." (Results, p.5)

**Internal evidence.** The statistic at trial frequency f is the lineshape-matched filter, so a line at f0 gives an excess proportional to the overlap R(f − f0) of two lineshapes, and the run of trial frequencies above a fixed threshold lengthens with signal strength. With Eqs. (A25)–(A27) at 1 MHz (θ = 0, lab speed 233 km/s) and a 0.217 Hz trial step, R = 0.95, 0.68, 0.28, 0.08, 0.02 at 1, 3, 6, 9, 12 steps. Noise-free, the run is 13 when the peak excess is 5 times the threshold excess, 17 at 10 times, 23 at 30 times; more than twelve needs about 4 times (3.7 to 4.8 for θ from 0 to 90°).

The step matters. p.5 and App. A 3 b give it as 10^-5 of the frequency (10 Hz at 1 MHz), with which a signal would give one candidate and the cut could not reject it. But Fig. 17 lists candidates 0.217 Hz apart (2.2×10^-7), and the threshold in Fig. 3's lower panel (1 − p about 1.2×10^-9) implies about 4×10^7 trials if it is a simple trials correction, against 1.3×10^6 for the stated step. The finer step is taken here.

**Literature.** No outside source needed.

**Alternatives.** A further shape check of strong clusters would rescue them; the text describes none.

**Standard practice.** Cut efficiency is measured with injected or simulated signals (P-24). "Broader than the lineshape" has to be judged on shape, not on how far the excess stays above threshold. (P-7, P-11, P-22, P-24)

**Strongest reading.** For signals weaker than about four times the threshold excess, a longer run is broader than a virialised signal would give. The limits are not affected (C-08).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5, Fig. 3, Fig. 17, Eqs. (A25)-(A27)
- **Would settle it:** Inject SHM signals of increasing strength through the cuts, or replace the width cut with a fit of the excess to the expected filtered response.
- **Summary:** A strong signal of the paper's own lineshape also yields more than twelve consecutive candidates and would be rejected.

### D-03: persistence cut

**Claim (verbatim).** "Secondly, we check that the candidates are present in the 11 independent datasets, and seven candidates remain." (Results, p.5)

**Internal evidence.** A signal just above the combined global threshold has, per run, roughly 1/sqrt(11) of the combined significance, so requiring all 11 runs can lose real signals depending on the per-run criterion, which is not stated. Kang et al. [C-003] state theirs (a power excess of at least 3 standard deviations in every run).

**Literature.** [C-003].

**Alternatives.** A loose per-run criterion would make the loss small.

**Standard practice.** P-22, P-24. (P-20, P-22, P-24)

**Strongest reading.** Seven candidates passed the persistence test as applied.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5
- **Would settle it:** State the per-run threshold and the injected-signal pass fraction near the detection threshold.
- **Summary:** The count is stated, but "present" is not defined and the chance a real stochastic signal passes is not given.

### D-04: final candidates are narrow

**Check.** In Fig. 17 each excess occupies a few 1/60 Hz bins near one frequency; the overlaid lineshapes are Hz wide. This is a sound rejection for the standard halo model, which the caption says it assumes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 17
- **Summary:** Fig. 17 shows the excess confined to a few bins against an expected width of about 2 Hz or more.

### D-05: null result (headline)

**Claim (verbatim).** "We find no evidence for dark matter" (Abstract; Results p.5; Fig. 3)

**Internal evidence.** The last seven candidates are convincingly narrow (D-04). The first cut removes 8,547 of 10,098 on the basis of width above threshold (D-02), without a comparison of their shape with the lineshape. The second cut's criterion is not given (D-03).

**Literature.** Kang et al. [C-003] report no signal at comparable couplings in 5–60 kHz, which makes a strong signal there unlikely but says nothing outside that band.

**Alternatives.** A real line rejected as too broad: not excluded by anything shown. Most rejected clusters are probably interference (they sit on known noisy bands in Fig. 3), but this is not shown. The limits at those frequencies are correspondingly weak, not excluding.

**Standard practice.** Injection through the full pipeline (P-24). (P-6, P-8, P-24)

**Strongest reading.** No candidate was found that passes the authors' cuts; a detection is not claimed. Signals just above threshold with narrow runs of candidates, if present in every run, would have been compared with the lineshape.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4-5
- **Would settle it:** Re-examine all rejected clusters with a shape fit, and report pipeline efficiency against injected gae and frequency.
- **Summary:** No surviving candidate is shown, but the width cut removes strong signals and cut efficiency is unmeasured.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
