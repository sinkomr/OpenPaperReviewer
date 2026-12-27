# Group E: Cavity Q-factor and microwave response

### E-01: Q decreases with temperature in both annealed samples

**Check.** Fig. 5 (300 dpi, ± 150): N2 4400 (5 K), 3800 (30 K), 2700 (50 K), 4000 (80 K), 2200 (200 K), 1300 (295 K); air 3500 (5 K), 2700 (30 K), 2600 (50 K), 3100 (60 K), 2600 (100 K), 1700 (200 K). Both fall by a factor of about 2 (air to 200 K) to 3.4 (N2 to 295 K), with a local rise at 50-80 K in both. "Generally decreases" is accurate. The empty tube scatters between 9000 and 10400 with no trend, which sets the reproducibility of Q at about 5% (SD; ±8% full range), small against the changes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5 shows Q falling by 2-3.4 times from 5 K to 200-295 K in both annealed samples, with a local rise at 50-80 K; the empty-tube scatter is about 5% (SD).

### E-02: Q of the initial powder increases with temperature

**Check.** Fig. 5: initial powder 5300 (5 K), 5000-5400 (10-40 K), 6600 (50 K), 8200 (80 K), 8800 (150 K), 8000 (295 K); an overall increase of about 50%, with the steepest rise at 50-80 K, and a small decline above 150 K. The empty tube stays near 9000-10400.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5 shows the initial powder's Q rising from about 5300 to 8000-8800 on warming.

### E-03: atmosphere-dependent changes in the microwave losses

**Claim (verbatim).** "indicating atmosphere-dependent changes in the microwave losses" (Abstract)

**Internal evidence.** The abstract's sentence infers an atmosphere dependence from the fact that Q falls with T in "both annealed samples". The fall is common to N2 and air, so it is not an atmosphere dependence. The comparison that could show one is N2 against air: Q_air is lower than Q_N2 by 20% (5 K), 29% (30 K), 28% (100 K), 23% (150 and 200 K) of the N2 value (that is, Q_N2 is 26-41% higher), but the two differ by less than 10% at 40-60 K, against empty-tube scatter of about 5% (standard deviation of the 25 points read from Fig. 5; full range ±8%) and no replicate. Phase 7 defence check: the authors' best reply is that Fig. 5 plots N2, air and H2 as visibly separate curves (H2 2000 to 400, N2 4400 to 1300, air 3500 to 1700) in one cavity series, so atmosphere-dependent losses are shown; the review accepts this for the narrower statement that the annealed powders differ in Q and loss ranking (kept in the Strongest reading) but not for the causal word, since one packing per powder, the unstated air-anneal conditions and the H2 data from [5] remain open. The paper itself calls them "comparable" (p. 10) and gives both the label "Moderate" in Table 2. The strong contrast is with H2 (Q about 400 at 295 K against 1300 for N2), which comes from a different study, [5], possibly in a different tube (A-02, C-001). The conditions of the air anneal are not stated (A-03). Annealing in any of the atmospheres lowers Q at all temperatures against the initial powder (about 8000 at 295 K), which is an effect of annealing, not of the atmosphere.

**Literature.** [5] reports the same Q ordering at 295 K (H2 400, N2 1300, initial 8000), and uses the Q as a conductivity proxy (C-001). The N2 and initial values in the present Fig. 5 equal those in [5].

**Alternatives.** Differences in filling and packing (A-02), in the tube, in the powder history (A-03), and in the cavity state between measurement sessions.

**Standard practice.** A conclusion about the atmosphere needs at least two samples per atmosphere or a stated reproducibility, equal sample volumes and measurements in one session (P-20, P-29, P-30).

**Strongest reading.** Annealing in N2, air or H2 lowers the temperature-dependent Q relative to the as-received powder; the H2-annealed sample has a lower Q than the N2-annealed one in a separate measurement series; N2 and air differ by about 25% without a reproducibility estimate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** A-02, A-03, E-01
- **Basis:** paper: Fig. 5, p. 10; text, p. 10 ("comparable Q-factor values"); C-001
- **Would settle it:** Q(T) of N2-, air- and H2-annealed powders re-measured in one session, in one tube, at equal fill, with a repeat packing of each.
- **Summary:** The common fall of Q with T shows no atmosphere effect; N2 and air differ by about 25% with no reproducibility given, and the large H2 contrast comes from another study.

### E-04: microwave response not tied to a single center

**Claim (verbatim).** "This suggests that the microwave response cannot be associated with a single EPR-active defect center but likely reflects the combined influence of different donor-related defects and their temperature-dependent charge states." (Sec. 3, p. 10)

**Internal evidence.** The inference is from "comparable Q-factor values" in two samples with "different paramagnetic defect compositions". By the paper's own decomposition (Table 2) the two samples share Zn_i and V_O+ and differ in the third center, so similar Q values are what a response tied to the shared centers would give. Q also responds to conduction electrons and ionised donors that are EPR-silent, which are not measured. No data link Q to any center: Q and the intensities are not plotted together or correlated. The sentence is a suggestion the data cannot test either way.

**Alternatives.** Response from the shared centers; from EPR-silent carriers; from the packing (A-02).

**Standard practice.** A statement on which defect controls a loss needs a correlation over several samples or a measured dependence (P-8).

**Strongest reading.** Two samples of different EPR composition have similar Q; no inference about which centers matter follows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Q and intensities of each component compared over a set of samples with varied composition.
- **Summary:** The two samples share two of three centers and EPR-silent carriers are unmeasured, so "comparable Q" does not bear on whether one center is responsible.

### E-05: relative microwave conductivity inferred qualitatively from Q

**Claim (verbatim).** "The relative microwave conductivity is qualitatively inferred from the cavity Q-factor and does not represent a direct conductivity measurement" (Table 2 footnote, p. 11)

**Check.** The statement is hedged by the paper itself and describes what Table 2 is. Low Q at a given filling means higher microwave loss, and [5] used the same approach (C-001). The ordering initial (Q about 8000 at 295 K), N2 (1300), H2 (400) is shown (the last from [5]); the air entry ("Moderate") rests on Q = 1700 at 200 K, with no value at 295 K. The caveat on filling and packing is in A-02, and the quantitative step ([5] derived conductivity values) is not attempted. As a qualitative ranking it is adequate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A qualitative ranking from Q is what the paper states and Fig. 5 supports it, apart from the air entry, which uses 200 K data.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (E-03, E-04)
- Registry changes made in this phase: none
