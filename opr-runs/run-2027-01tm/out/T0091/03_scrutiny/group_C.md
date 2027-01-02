# Group C: Low temperature and spin glass

### C-01: ZF non-oscillatory terms

**Claim (verbatim).** "the polarization includes three purely exponential decay terms: a fast-relaxing contribution (AF , λF ) that may contain dynamic and/or unresolved static broadening, a very slowly decaying tail" (Sec. IV B, p.5)

**Internal evidence.** From the vector graphics of Fig. 5, tail/(AF1+AF2+AF3+F+tail) = 0.333 ± 0.001 at all temperatures from 5 to 400 K, and tail/(F+tail) = 0.333 at 420 K, while the individual terms vary by large factors. Independent fits would not do this. The amplitude is evidently tied to half of the sum of the other sample terms. The text states only that one third is expected for a powder, and lists the tail as a separate term.

**Literature.** One third is the powder average for static, randomly oriented local fields (Blundell [C-012]); Bhattacharya et al. also impose 2/3 and 1/3 in their fit function [C-001].

**Alternatives.** A coincidence at 14 temperatures is not plausible. A preferred orientation in the pellet would make the true fraction differ from one third.

**Standard practice.** P-2, P-16: the constraint should be stated and tested, because the missing-fraction discussion (E-02, E-03) depends on it.

**Strongest reading.** The fit has three exponential terms, with the tail amplitude tied to the oscillating and fast terms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b; C-012
- **Would settle it:** State the constraint, and show fits with the tail amplitude free.
- **Summary:** The tail amplitude equals exactly one third of the sample signal at every temperature, an undisclosed constraint.

### C-02: Relaxation peak at Tf

**Claim (verbatim).** "we observe a peak in the relaxation rate of the fastest oscillating component, λAF1 , coinciding with the transition, Tf" (Sec. IV B 1, p.5)

**Internal evidence.** Values and error bars read from the vector graphics of Fig. 5a: 45.5 ± 10.5 (5 K), 70.6 ± 35.8 (20 K), 24.2 ± 15 (50 K) μs−1. Differences: 20 K minus 5 K = 25 ± 37 (0.7 standard errors); 20 K minus 50 K = 46 ± 39 (1.2). The "peak" is one point, on a component with an amplitude of only 0.018 ± 0.008 there. No other parameter shows a feature at Tf: the tail rate λtail, which in a powder reflects fluctuations, falls smoothly from 0.50 (50 K) to 0.38 (20 K) and 0.28 μs−1 (5 K) (Fig. 5b). The paper itself says these small, fast components are hard to determine.

**Literature.** Blundell notes that the long-time one-third tail is the sensitive measure of slow dynamics [C-012].

**Alternatives.** Fit scatter and parameter correlation between AF1 and the fast term F.

**Standard practice.** P-15, P-17: difference not significant; no longitudinal field.

**Strongest reading.** λAF1 is poorly determined below 50 K; the data allow a peak at Tf and equally no peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** High-statistics ZF scan with several temperatures from 10 to 40 K; longitudinal-field runs through Tf.
- **Summary:** λAF1 at 20 K is 71 ± 36 μs−1 against 46 ± 11 at 5 K and 24 ± 15 at 50 K, not a resolved peak.

### C-03: Fall of the fast rate

**Claim (verbatim).** "Upon cooling from T = 50 K to T = 5 K, the depolarization rate λF decreases from ≈ 35 µs−1 to 10 µs−1 . At approximately constant AF" (Sec. IV B 1, p.5)

**Internal evidence.** Fig. 5b: λF = 31.8 ± 8.3 (50 K) and 8.8 ± 1.4 μs−1 (5 K), with 35.9 at 150 K; AF = 0.026 (50 K), 0.020 (20 K), 0.015 (5 K). The amplitude is not approximately constant, and the rate and amplitude may be correlated.

**Literature.** Not applicable.

**Alternatives.** Correlation between AF and λF in the fit.

**Standard practice.** P-15.

**Strongest reading.** The fast rate decreases on cooling below 50 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** Quote the fitted values and amplitudes with uncertainties.
- **Summary:** λF falls from 32 ± 8 to 9 ± 1 μs−1, but its amplitude also falls from 0.026 to 0.015.

### C-04: No static spin glass

**Claim (verbatim).** "we find no evidence of a static spin-glass state." (Abstract; Sec. V)

**Internal evidence.** The ZF spectra are dominated by precession at 170-280 MHz, that is internal fields of 1.2-2.1 T (B = f/135.5 MHz/T). Spins freezing inside this ordered lattice would add a small field component and change damping, which is what λ measures and which is poorly determined here (C-02). A separate Kubo-Toyabe or Lorentzian-KT form is expected when the whole local field at a muon is random, which is not the situation for muons in the ordered matrix. The fitted KT amplitude is zero below TN, but that says nothing about freezing within the order. The tail amplitude is tied to one third (C-01). No longitudinal-field run was made. The AC test only excludes large shifts (A-08).

**Literature.** Muons see a static component develop below a dilute-alloy spin-glass temperature in a material with no long-range order (Blundell [C-012]). Feng et al. report glassy behaviour together with ferromagnet-like signs in Mn3.1Sn0.9 [C-005].

**Alternatives.** A partial or re-entrant freezing of a fraction of the spin components, or of clusters, would give the same spectra. A true absence, consistent with near-ideal stoichiometry, is also possible.

**Standard practice.** P-4: no positive control. P-17: static and dynamic contributions not separated.

**Strongest reading.** The ZF spectra show no separate Kubo-Toyabe-like volume, and the AC peak shows no shift above about 1 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 5b, Fig. 2c; C-012; C-013
- **Would settle it:** Longitudinal-field μSR and finely stepped AC susceptibility through 10-40 K, ideally against a sample with excess Mn that shows the glass.
- **Summary:** No Kubo-Toyabe form is seen, but neither this nor the AC data could detect a glassy fraction inside a magnetically ordered sample.

### C-05: Excess-Mn glass would be seen

**Claim (verbatim).** "such a phase, even as a minority volume fraction, should result in a resolvable static component in our µ+ SR spectra." (Sec. V, p.8)

**Internal evidence.** The statement is asserted. Muons far from the clusters see the ordered fields; a minority of muons near them would see an extra, broad field on top of fields of order 1-2 T or very fast damping. The spectra already contain about 20-40% of asymmetry that is not resolved (Fig. 5c), a fast term F, and damping rates with large errors. A minority static component could sit in any of these. No sensitivity limit is given.

**Literature.** The cited works on excess-Mn glass ([24], [26]) are magnetization studies; Feng et al. [C-005] give no μSR sensitivity.

**Alternatives.** Component hidden in the unresolved fraction or the fast term.

**Standard practice.** P-5.

**Strongest reading.** No separate static component was identified by the fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Fig. 5; C-012
- **Would settle it:** A simulation of the expected signal for a given glassy fraction in the ordered matrix, or a positive-control sample.
- **Summary:** No calculation or measurement shows what a minority glassy volume would look like in these spectra.

### C-06: Slowing of spin fluctuations

**Claim (verbatim).** "rather than static spin-glass freezing, we observe a distinct slowing of spin fluctuations." (Sec. V, p.8; abstract)

**Internal evidence.** The claim rests on the λAF1 "peak" (C-02), which is not resolved. A transverse rate of an oscillating component also cannot tell static broadening from slowing fluctuations, as Sec. IV B 1 states ("or both"). The discussion then picks slowing "rather than static" freezing with no further measurement. The λtail rate, the parameter that responds to fluctuations in a powder, falls smoothly on cooling through Tf (0.50, 0.38, 0.28 μs−1 at 50, 20, 5 K), with no maximum. λF also falls.

**Literature.** Static and fluctuating fields are told apart in a longitudinal field, and slow dynamics shows in the one-third tail (Blundell [C-012]).

**Alternatives.** Static broadening from the growing FM or canted component; fit scatter.

**Standard practice.** P-9, P-17: a slowing-down claim normally shows a maximum in the longitudinal rate or a field dependence.

**Strongest reading.** Nothing established about fluctuation rates near Tf beyond a smooth fall of λtail on cooling.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Fig. 5a, 5b; C-012
- **Would settle it:** Longitudinal-field μSR and dense, high-statistics points through Tf.
- **Summary:** The only evidence is a λAF1 peak that is within about one standard error; λtail shows none, and no measurement separates dynamic from static broadening.

### C-07: FM and glassiness decoupled

**Claim (verbatim).** "the sample exhibits an increasing ferromagnetic (FM) component accompanied by a localized slowing of spin fluctuations, indicating that these phenomena may be decoupled." (Abstract; Sec. V, VI)

**Internal evidence.** The FM increase is shown (A-06). The other half, slowing without static freezing, is not (C-02, C-04, C-06). Seeing no change in μSR parameters at Tf does not show that two phenomena are independent; it shows that the μSR fit is insensitive to what changes in the magnetization. The AC peak at 21 K and the FM growth occur in the same temperature range. The claim is worded "may".

**Literature.** Feng et al. describe FM-like coercivity and FC increase together with frequency-dependent susceptibility below 31.8 K in Mn3.1Sn0.9 [C-005], the same combination apart from the unresolved frequency shift here.

**Alternatives.** A weak glass with K ~ 0.01 coexisting with the FM component, which reproduces every observation reported.

**Standard practice.** P-5, P-9.

**Strongest reading.** The sample shows growing FM response below 50 K and an AC peak at 21 K; their relation is not determined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04, C-06
- **Basis:** paper: Figs. 2c, 5; C-005
- **Would settle it:** Positive evidence on both: LF-μSR and AC data on samples with and without excess Mn.
- **Summary:** Decoupling needs both a demonstrated slowing and an excluded static glass; neither is established.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06, C-07
- Registry changes made in this phase: none
