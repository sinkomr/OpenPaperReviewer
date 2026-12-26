# Scrutiny: group D, Disorder model and mechanism

### D-01: Large junctions have more uniform oxide

**Claim (verbatim).** "junctions with both l, w > lth display improved oxide thickness uniformity" (p3)

**Internal evidence.** No thickness is measured. Region II, its uniformity and its 0.4 nm smaller mean thickness (dII 1.0 against dI 1.5 nm, Table 1) are model assumptions and fit results; sigma_II is fixed at 0.10 nm and only bounded from above (Fig. S9, one exposure).

**Alternatives.** Any mechanism that stops I2 growing gives the same tau_e fall.

**Standard practice.** Cross-sectional or plan-view microscopy of small and large junctions (P-13).

**Strongest reading.** Data for large junctions can be fitted by adding area that contributes conductance but no I2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p7-10, Table 1
- **Would settle it:** TEM thickness statistics against junction width.
- **Summary:** Stated as observed, but only inferred from a fit.

### D-02: Normal thickness distribution

**Claim (verbatim).** "We therefore conclude that the underlying" (p31)

**Internal evidence.** At the scanned grid the normal form matches up to 5 of 16 junctions within 10 %, the log-normal at most 1. Only two forms are tried, and even the better one misses most junctions at that tolerance.

**Literature.** Zeng et al. report roughly Gaussian thickness histograms [C-006].

**Strongest reading.** A normal distribution fits better than a log-normal of equal mean and variance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7; C-006
- **Would settle it:** Test a truncated distribution.
- **Summary:** Better than log-normal, not shown to be the distribution.

### D-03: Thinnest channels physical

**Claim (verbatim).** "the smallest order statistic lies well above one monolayer" (p25)

**Internal evidence.** Recomputed from Eq. S16 with the Table 1 values: the thinnest channel is 0.26 nm (Square A, 15 Torr·min, 0.054 um2), 0.196 nm at Ath and above, 0.21 to 0.29 nm for the other exposures at Ath, 0.26 nm for HAR A and B at 0.62 um2, and 0.19 nm for HAR C at its largest area, 0.45 um2. The smallest junctions reach 0.40 nm. The paper's own atomic step of Al is 0.20 to 0.23 nm (p11), the scale against which it calls 0.14 nm 'sub-monolayer'. So the thinnest channels are one to two such steps, and about one, some below, for the Square A 15 and 30 Torr·min series that reach the highest tau_e.

**Literature.** None needed.

**Alternatives.** 'Monolayer' is not defined on p25; an oxide monolayer of a different thickness would shift the ratio somewhat.

**Standard practice.** At such thickness the Simmons oxide barrier (Eq. 5) is not meaningful; the channel is near metallic contact (tau up to 0.26).

**Strongest reading.** The d >= 0.05 nm and tau <= 1 cutoffs are not reached, so no fitted parameter depends on them (p25). That part is correct, and it is why the finding is Minor: the fit is unchanged, and what is needed is a corrected sentence and a caveat that the barrier formula is being used near its limit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. S16, Table 1, p11, p25
- **Would settle it:** Refit with a physical minimum thickness.
- **Summary:** The thinnest fitted channels are one to two atomic steps thick, not well above one.

### D-04: sigma_II bound

**Claim (verbatim).** "bounded from above" (p10; Fig. S9)

**Internal evidence.** Fig. S9 shows the cost flat up to 0.14 nm and rising steeply after, for the 240 Torr·min series.

**Strongest reading.** Within the two-region model the data give only an upper bound, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown for one exposure within the model.

### D-05: Scaling reproduced by simulations

**Claim (verbatim).** "This non-ergodic scaling of the Andreev current is reproduced by simulations" (Abstract)

**Internal evidence.** My re-implementation of Eqs. 4, 5, S16, S18 with Table 1 reproduces the trends (for example Square A 30 Torr·min tau_e 1.7e-2, 3.4e-2, 2.6e-3 at 0.054, 0.153, 1.71 um2). This is a fit with d, sigma per series plus dII and lth, sigma_II and theta fixed. It uses the typical (order-statistics) junction, not sampled junctions (D-06). It cannot give the fall of I2 (B-08) or the flattening of HAR A/B; HAR C is over-predicted (3.2e-2 against about 2.1e-2 at 0.45 um2).

**Literature.** A Gaussian-thickness model of this kind was used before by Willsch et al. [C-003].

**Alternatives.** Other two-component forms may fit as well.

**Standard practice.** Residuals and parameter covariance.

**Strongest reading.** A deterministic two-region thickness model can be fitted to the main trends of tau_e and Ne.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, p33, Fig. S4a
- **Would settle it:** Residuals for I2 directly, and sampled rather than typical junctions.
- **Summary:** A fitted typical-value model follows the trends but not I2 itself.

### D-06: Attributed to non-self-averaging statistics

**Claim (verbatim).** "attributed to non-self-averaging statistics of the transparency distribution" (Abstract)

**Internal evidence.** Non-self-averaging means that identical junctions differ greatly. The paper states that Monte Carlo sampling of its distribution gives randomness '1-2 orders of magnitude larger than experimentally observed' (p33; Fig. S8), and therefore replaces sampling by order statistics. My sampling of independent channels with Table 1 values (600 junctions each) gives a 16th-to-84th percentile ratio in tau_e of 16 to 24 for Square A (30 and 120 Torr·min, 0.080 to 0.153 um2) and 6 to 9 for HAR A. Replicate junctions in Fig. 3b,e mostly agree to within about 30 % (the noise-limited 240 Torr·min point at 0.054 um2 aside); under the sampled model three replicates agree within 20 % in about 1 % of draws. The stated limitation is not carried into the abstract's conclusion. The sampled median is also about 1.3 to 2 times the order-statistics value used in the fit.

**Authors' best reply.** The Monte Carlo has no spatial correlation, which the paper says overestimates tail amplification (Fig. S5 caption) and widens the error bars (Fig. S8 caption), and the typical value tracks the data. It does not rescue the attribution as shown: with the same thickness distribution, grouping channels into blocks of 10 to 1000 identical ones left the spread unchanged or wider in my sampling, since fewer independent regions average less. A reproducible size-dependent structure would be a different mechanism from sampling.

**Literature.** The cited spin-chain work [C-007] concerns rare events in a different system and does not bear on this.

**Alternatives.** A reproducible, size-dependent barrier structure (grains, edges, terraces), or non-MAR current (A-03). Neither is excluded. Spatially correlated thickness would leave fewer independent regions and is not modelled.

**Standard practice.** Compare predicted and measured spread (P-14).

**Strongest reading.** A broad thickness distribution can produce a size-dependent typical tau_e. It is not what these reproducible data indicate, as modelled.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p33, Fig. S8, Fig. 3b,e
- **Would settle it:** The distribution of I2 over tens of identical junctions, compared with sampled predictions.
- **Summary:** The mechanism predicts order-of-magnitude junction-to-junction scatter that the paper's data do not show.

### D-07: Ten channels carry I2

**Claim (verbatim).** "contribute ≳ 90% of I2 at every area" (p10; Fig. 5b)

**Internal evidence.** My recomputation gives 90 to 94 % for all four Square A exposures from 0.054 to 1.71 um2, and Region II cannot supply top channels at its fitted thickness. This is a statement about the model, not the devices.

**Strongest reading.** As written, for the fitted model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced independently.

### D-08: Disorder inherited from the metal

**Claim (verbatim).** "this disorder is inherited from the metal rather than generated by the oxidation" (p11)

**Internal evidence.** sigma_I is 0.280 to 0.290 nm across exposures, but each is fitted on the two smallest areas, (d, sigma) are strongly correlated (ridge of constant sigma/d, Fig. S7), and p33 says the near-constant sigma/d limits the fit. No uncertainties are given.

**Literature.** Zeng et al. see barrier-thickness variation that follows the lower Al surface [C-006], which supports the idea independently.

**Alternatives.** Degeneracy of the fit.

**Strongest reading.** A plausible hypothesis that these data do not test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, p33
- **Would settle it:** Microscopy of electrode surface and barrier for each process.
- **Summary:** Rests on fit parameters without uncertainties.

### D-09: Not a pure perimeter effect

**Claim (verbatim).** "a purely perimeter or edge contribution would grow" (p11)

**Internal evidence.** A perimeter source would make I2 grow at least as A^0.5; in the squares it stops growing and falls above 0.35 um2 (Fig. S4a). The argument holds for the large squares.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Data exclude a growing edge-only term in large squares.

### D-10: Power-law exponent as consistency check

**Claim (verbatim).** "This result serves as confirmation of fabrication consistency" (p20)

**Internal evidence.** b comes from the dI that were fitted to the same tau_e data whose exposure slope it then predicts, so the agreement (2 kappa b = 0.50) is largely built in.

**Strongest reading.** The fitted dI and the measured tau_e slopes are mutually consistent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p19-20
- **Would settle it:** Use an independent thickness or Gn for b.
- **Summary:** The comparison is circular.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
