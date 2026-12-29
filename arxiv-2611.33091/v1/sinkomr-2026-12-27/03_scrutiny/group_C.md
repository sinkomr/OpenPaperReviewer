# Group C: Mapping, simulation and structural comparison

### C-01: Eq. 7

**Claim (verbatim).** "we set the depths of their attractive wells to be equal: βε = 4πRg3 zpr/3" (Eq. 7)

**Internal evidence.** Eq. 4 at contact r = d gives βε = (4πR_g³ z/3)(1 + 3/(2q)). With q = 0.182 the omitted factor is 9.24 (P-8). The numbers in the paper were evidently computed with the full contact value: an AO well depth of 3.337 with q = 0.182 gives B2* = −1.500 in this review's integration.

**Strongest reading.** The mapping used the right depth; the printed equation is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 4 and 7
- **Would settle it:** print βε = (4πR_g³z/3)(1 + 3/(2q)).
- **Summary:** Eq. 7 omits the factor 1 + 3/(2q) ≈ 9.2

### C-02: state-point values

**Check.** Recomputed: AO depth 3.337 gives B2* = −1.500 at q = 0.182; the Morse potential with α = 39.048/d, r_c = 1.4d and depth 3.337 gives B2* from −1.46 to −1.55 depending on how the effective diameter is defined (−1.47 with a Barker–Henderson integral over the repulsive part, as in [C-005]). The listed ε scale linearly with c_p to rounding, except 0.16 g/L, where scaling gives 17.8 and the paper lists 17.6 (1%). The mapping rests on q fitted from the observed gel point, which the paper states, and Noro–Frenkel scaling [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** numbers reproduce from the stated assumptions

### C-03: simulated phase behaviour matches experiment

**Claim (verbatim).** "the phase behavior of the simulations matches that of the experiments through our mapping procedure" (Sec. III)

**Internal evidence.** No simulated phase diagram, gel/fluid point or percolation test is shown. The onset matches by construction, since q was fitted to the experimental gel concentration (P-14).

**Strongest reading.** State points are assigned so that the critical point coincides with the observed gelation concentration.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II E, III
- **Would settle it:** simulations either side of the boundary at several φ.
- **Summary:** asserted; agreement at onset is built in

### C-04: similar trend of contact number

**Claim (verbatim).** "we observe a trend similar to that found in the experiments (Fig. 6): decreasing the interaction strength … shifts the peak towards smaller contact numbers." (Sec. III C)

**Internal evidence.** In Fig. 7b the 5.3 curve (weakest) lies slightly to the right of 11.7: decreasing strength shifts to larger N_con, by about half a contact. In Fig. 6b the experimental 5.3 curve lies three contacts above 11.7. So under the plotted legends the simulation does not do what the sentence says; the two trends share a sign, opposite to the one stated, and differ several-fold in size. If the Fig. 6 legend is reversed (B-06), experiment and simulation trend in opposite directions (P-9).

**Alternatives.** Missing hydrodynamics (offered by the authors); unmatched sample age; contact-detection artefacts. None tested.

**Strongest reading.** Both give typical contact numbers of 5–8.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6b, 7b, Sec. III C
- **Would settle it:** experiment and simulation overlaid on one axis with verified labels.
- **Summary:** stated direction and similarity disagree with Figs. 6b and 7b

### C-05: excellent structural agreement

**Claim (verbatim).** "excellent agreement in both the structural properties and the measured repulsive forces …" (Sec. IV); structural part.

**Internal evidence.** No g(r) is compared. N_con: experiment peaks at 5 to 8 depending on sample, simulation at 7 for all (Figs. 6b, 7b). TCC (Fig. 11, near 5× and 12×): m=6 is 0.34 and 0.23 in experiment, 0.12 and 0.09 in simulation; m=8 0.48 and 0.35 against 0.38 and 0.36; m=10 0.12 and 0.03 against 0.07 and 0.06; m=3 0.94 against 0.82. The paper itself writes that "the structures differ slightly". The simulation age is 5×10⁴ τ_sim (≈1.2×10⁵ τ_B); the experimental age is not given (P-14).

**Literature.** The earlier paper called the same kind of comparison semi-quantitative [C-001].

**Alternatives.** Different age, hydrodynamics, tracking error.

**Standard practice.** Overlaid g(r), Z and cluster fractions with uncertainties.

**Strongest reading.** Both form percolating gels with similar small-cluster fractions and the same ranking of most cluster types; agreement is qualitative, with factors up to about 3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6b, 7b, 11
- **Would settle it:** overlaid structural measures at matched age.
- **Summary:** plotted structures differ by up to about threefold

### C-06: dominant local structures

**Check.** Fig. 11 shows m=4 and m=5 high (0.7–0.9) and m=10 rare (≤0.15). The statement that clusters with m ≳ 8 are rare does not hold for m=8, at 0.35–0.50 in the strong experimental gels, above m=6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Would settle it:** state the threshold as m=10.
- **Summary:** m=8 is not rare

### C-07: small down, large up from 0.10 to 0.15 g/L

**Claim (verbatim).** "from 0.10 gl−1 to 0.15 gl−1 … the population of small clusters decreases and that of large clusters increases." (Sec. III D)

**Internal evidence.** Fig. 11a from c_p/c_p(gel) ≈ 3.0 to 5.3: m=4 rises 0.76 → 0.90, m=5 0.58 → 0.82; only m=3 falls, 0.98 → 0.94. Large clusters rise (P-9). The methods list 0.16 g/L, not 0.15, and no sample at 3.33 appears where the points sit at 3.0.

**Strongest reading.** All clusters from m=4 up increase.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11a
- **Would settle it:** corrected text or figure.
- **Summary:** small clusters m=4, 5 rise, not fall

### C-08: all populations increase at 6.7

**Claim (verbatim).** "With cp increased to 0.20 gl−1 (cp /cp(gel) =6.7), we find an increase of basically all cluster populations." (Sec. III D)

**Internal evidence.** Fig. 11a from 5.3 to 6.7: m=3 0.94 → 0.90, m=4 0.90 → 0.89, m=5 0.82 → 0.81, m=6 0.34 → 0.28, m=10 0.12 → 0.11; only m=8 rises, 0.48 → 0.50.

**Strongest reading.** Populations are flat or fall.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11a
- **Would settle it:** corrected text or figure.
- **Summary:** five of six populations fall

### C-09: shift to medium clusters at 11.7

**Claim (verbatim).** "to 0.35 gl−1 … only a little descent can be seen in the population of small clusters and a slight increase for that of medium and clusters." (Sec. III D)

**Internal evidence.** Fig. 11a from 6.7 to 11.7: m=3 rises 0.90 → 0.95; m=6 falls 0.28 → 0.23, m=8 0.50 → 0.35, m=10 0.11 → 0.03; m=4 and 5 fall. The concluding "shift from small clusters to medium-sized structures" is opposite to the plot. The concentration is given as 11.3 and 11.7 in one paragraph. The paper calls the shift "minor" (Sec. III D), and neither the Abstract nor Sec. IV uses this trend, so a correction leaves the conclusions as they are.

**Strongest reading.** Medium and large clusters decrease at the deepest quench.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11a
- **Would settle it:** corrected text or figure; if labels are swapped, the same check as B-05.
- **Summary:** medium clusters fall, not rise

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
