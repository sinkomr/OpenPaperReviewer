# Group C: K-valley dynamics and fluence

### C-01: 300 K independence

**Check.** The four traces overlap within their scatter, and Fig. 2(d) gives τ1 between about 36 and 42 fs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a),(d)
- **Summary:** Traces overlap.

### C-02: short decay times

**Claim (verbatim).** "The fast component is characterized by a decay time of τ1 ≈ 40 fs, while the slower component has an average decay time of τ2 = 860 ± 110 fs" (p. 3; Fig. 2(d), 6(d))

**Internal evidence.** τ1 is about 0.6 of the 70 fs response, which was fitted from the same K rise and then fixed (p. 9). Its errors (±5-9 fs) are statistical; no variation of the response width within 70 ± 8 fs is reported.

**Literature.** Deconvolving times somewhat below the response is possible with good signal to noise.

**Alternatives.** Response width and time zero trade against τ1.

**Standard practice.** Refit with the width varied over its uncertainty (P-12).

**Strongest reading.** A fast component clearly shorter than at 90 K and low fluence; its value carries an unstated systematic. τ2 is as stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 2(d)
- **Would settle it:** τ1 refitted with Gaussian widths of 62 to 78 fs.
- **Summary:** τ1 is shorter than the response and lacks a sensitivity test.

### C-03: 90 K fluence dependence

**Claim (verbatim).** "In contrast, at 90 K in Fig. 2(b), the initial K-valley decay becomes systematically faster with increasing pump fluence" (p. 3; Fig. 2(b),(d))

**Internal evidence.** τ1 read from Fig. 2(d): 160 ± 23 fs (95), 124 ± 18 (180), 52 ± 7 (225 µJ/cm²). The trend is monotonic; the 225 point is about 4.5 standard errors from the 95 point, but the 95 to 180 step (36 ± 29 fs) is within errors, so the trend rests largely on the 225 data set. τ2 also falls with fluence (Fig. 6(d)).

**Literature.** Not applicable.

**Alternatives.** Drift between acquisitions or spot-to-spot change cannot be excluded without repeats; no order of measurement is given.

**Standard practice.** Three fluences, none below 95 µJ/cm², and no repeat (P-9).

**Strongest reading.** The claim as written, for one data set.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Summary:** Decrease beyond the error bars, resting largely on the highest fluence.

### C-04: 150 K intermediate

**Claim (verbatim).** "at 150 K, the dynamics exhibit an intermediate behaviour" (p. 3; Fig. 2(d), 6(c))

**Internal evidence.** τ1 at 150 K, read from Fig. 2(d): 97 ± 15, 104 ± 12, 85 ± 11, 77 ± 12 fs. The weighted mean is 90 fs with χ² = 3.0 for 3 degrees of freedom, so a constant fits (slope −0.20 ± 0.13 fs per µJ/cm²). The values lie between those at 90 and 300 K at 95 µJ/cm², but not at 225, where 150 K (77 fs) is slower than 90 K (52 fs). The traces in Fig. 6(c) overlap.

**Literature.** Not applicable.

**Alternatives.** Scatter.

**Standard practice.** A slope with its uncertainty (P-2).

**Strongest reading.** At 95 µJ/cm² τ1 lies between the 90 and 300 K values, as the next sentence of the paper states (p. 3); an intermediate fluence dependence is not resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), 6(c)
- **Would settle it:** More fluences or longer acquisition at 150 K.
- **Summary:** τ1 values are mostly intermediate, but the 150 K data are consistent with no fluence dependence.

### C-05: τ1 against temperature

**Check.** Fig. 2(d) at 95 µJ/cm² shows about 160, 97 and 41 fs, consistent with the text within errors. The ordering is specific to this fluence: at 225 µJ/cm² it is 42 fs (300 K), 77 fs (150 K), 52 fs (90 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)
- **Summary:** Values match the plot at the stated fluence.

### C-06: fluence dependence grows on cooling

**Claim (verbatim).** "At low temperatures, the K-valley relaxation becomes increasingly dependent on excitation fluence" (abstract; p. 5)

**Internal evidence.** No dependence at 300 K (C-01), a clear one at 90 K (C-03). The 150 K step is not resolved (C-04), so 'increasingly' rests on the two end temperatures.

**Literature.** Not applicable.

**Alternatives.** Cause is judged in C-08.

**Standard practice.** Single data set per condition.

**Strongest reading.** The claim as written, comparing 90 K with 300 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Summary:** Contrast between 90 and 300 K is clear.

### C-07: annihilation channel

**Claim (verbatim).** "consistent with a nonlinear relaxation channel, such as density-dependent exciton-exciton annihilation [39–41]" (p. 3)

**Internal evidence.** For annihilation on top of a density-independent rate, 1/τ = 1/τ0 + γn, so τ(225)/τ(180) is at least 180/225 = 0.80. The measured ratio is 52/124 = 0.42 ± 0.08, about 4.6 standard errors lower (a biexponential τ1 only approximates this single rate). A 25 % step in fluence more than doubles the rate, unlike a simple annihilation law. τ2 at 90 K also falls with fluence (Fig. 6(d)) and is not discussed in the main text.

**Literature.** Kumar et al. [C-010] measure γ = 0.33 ± 0.06 cm²/s in monolayer MoSe2 at room temperature; extrapolated from densities below about 10¹² cm⁻² to 2.6×10¹³ cm⁻², that is a 1/(γn) of about 0.12 ps, so fluence dependence might be expected at 300 K, where none is seen. Liu et al. [C-012] report that initial relaxation in monolayer MoSe2 couples defect trapping and annihilation with a saturation behaviour.

**Alternatives.** Trap filling; onset of ionization at densities above the stated ones (A-05); off-resonant coherent excitation at 90 K (A-04); variation between acquisitions. None is tested.

**Standard practice.** A rate-equation fit of density against time at all fluences (P-11).

**Strongest reading.** Some density-dependent process acts at 90 K; annihilation is offered only as an example. The paper says decay times are not assigned uniquely to processes (p. 3) and that a microscopic description needs more (p. 4), and no conclusion names annihilation, so this is a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); C-010; C-012
- **Would settle it:** τ1 at five or more fluences at 90 K, down to where it saturates, fitted with a rate equation.
- **Summary:** The fluence dependence is too steep for plain annihilation and alternatives are untested.

### C-08: nonlinear recombination from lack of scattering

**Claim (verbatim).** "consistent with nonlinear exciton recombination increasing with the lack of intervalley scattering" (abstract; p. 4; p. 5)

**Internal evidence.** The link is an inference from two trends with temperature. No measurement varies intervalley scattering at fixed temperature. The Q signal at 300 K is at most a fraction of K (B-02), and Q traces are themselves fluence-independent.

**Literature.** Kumar et al. [C-010] see annihilation at room temperature, where scattering would be active.

**Alternatives.** Temperature also changes the pump detuning (A-04), and with it the absorbed density, which at 90 K would if anything be lower; it changes phonon scattering, exciton diffusion, linewidth, trapping and annihilation coefficients. None is separated.

**Standard practice.** Absorbed density matched across temperatures, or population bookkeeping showing K density retained when Q is suppressed (P-4).

**Strongest reading.** The wording is hedged ("consistent with"; "suggests", p. 4), but the conclusion says the data "further reveals" this competition (p. 5). Fluence dependence appears at 90 K, where Q signal is weak. That the second causes the first is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f), 2(d); C-001; C-010
- **Would settle it:** Matched absorbed density at 90 and 300 K, with integrated K and Q populations on an absolute scale. A K fast decay that stays fluence-dependent when the Q population is restored by detuning would falsify the link.
- **Summary:** Coincidence of two temperature trends does not establish the causal link.

### C-09: redistribution at 300 K

**Claim (verbatim).** "At elevated temperatures, efficient intervalley scattering may redistribute the exciton population among multiple valleys, reducing the exciton density retained at K" (p. 4)

**Internal evidence.** Worded as a possibility. The Q intensity at 300 K is not converted to a population.

**Literature.** [47] not opened in this run; this verdict does not rest on it.

**Alternatives.** Shorter τ1 at 300 K from intravalley processes; annihilation coefficient changing with temperature.

**Standard practice.** A population estimate with matrix elements.

**Strongest reading.** A hypothesis the data neither test nor exclude.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2(a)
- **Would settle it:** A density-balance estimate of the fraction of excitons leaving K at 300 K.
- **Summary:** No estimate shows that enough population leaves K.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-08
- Registry changes made in this phase: none
