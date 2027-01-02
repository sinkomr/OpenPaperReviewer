# Group D: Helical phase and crossover

### D-01: Three frequencies at 5 K

**Claim (verbatim).** "At base temperature (5 K), three high-frequency oscillations are observed" (Sec. IV B 2, p.5)

**Internal evidence.** Table S1: F = (43.6/3)/(40772.8/40927) = 14.6, as quoted. χ²/ndf is about 1.00. The third component is small, 0.0070(15). An F-test for a component whose frequency is undefined when its amplitude is zero has no exact F distribution, so the p-value is indicative; at 5 K the margin is large.

**Literature.** Not applicable.

**Alternatives.** A broad or anharmonic two-line shape could be fitted by a third line.

**Standard practice.** P-8, P-13.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. S1
- **Summary:** F-test at 5 K favours three frequencies (p about 2×10−9).

### D-02: Three predicted sites

**Claim (verbatim).** "The presence of three frequencies aligns with the three stopping sites predicted by DFT calculations by Bhattacharya et al. [32]." (Sec. V, p.8)

**Internal evidence.** The 5 K frequencies are 280, 219 and 169 MHz, that is 2.07, 1.62 and 1.25 T with γμ/2π = 135.5 MHz/T.

**Literature.** Read as arXiv:2409.10012v1 [C-001]: the abstract says two muon sites are found experimentally, supported by calculation. The appendix finds three site types A, B, C, calls C energetically high and less probable, keeps only A and B, and concludes there are two possible sites. Their dipolar fields are 2.07 T (A), 1.40 T (B) and 0.72 or 1.40 T (C). The closest to the 1.25 T line that carries the largest amplitude here is 1.40 T, a difference of the size [32] itself accepts between calculated and measured fields, so these values neither support nor exclude an assignment.

**Alternatives.** An IC structure gives several field components from fewer crystallographic sites, as Sec. IV B says. The published version may differ from the preprint.

**Standard practice.** P-18.

**Strongest reading.** DFT in [32] identifies up to three candidate site types, of which the authors of [32] retain two.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** A site and local-field calculation that reproduces 169, 219 and 280 MHz.
- **Severity note (Phase 7):** No abstract or conclusion statement rests on the three-site count; Sec. IV B (p.5) already says the frequencies need not correspond to distinct sites.
- **Summary:** Bhattacharya et al. report two muon sites experimentally and take two from DFT, excluding the third site type as improbable.

### D-03: Low asymmetry from broadening

**Claim (verbatim).** "We therefore treat the reduced fitted asymmetry in the IC phase as a consequence of broad early-time depolarization rather than as evidence for a distinct magnetic volume fraction." (Sec. IV B 2, p.5)

**Internal evidence.** At 5 K the sample signal is 0.130 of an expected 0.238 − 0.033 = 0.205, and at 175 K 0.118: 37-42% is missing. Exponential damping of a fitted line does not lower its amplitude at t = 0, so the loss must be a further, much faster part. The fitted lines are fairly narrow (λ/2πf = 58/1060 = 0.055 for AF2 at 5 K) and the paper reports Overhauser widths Δν/ν < 0.05. A static distribution, however broad, leaves about one third of each muon polarization in a powder [C-012], so lost early-time signal of this origin should keep its tail; the fitted tail is instead one third of the resolved signal only (C-01). The TF 5 K spectrum starts near 0.068 ± 0.005, which leaves about 0.035 for the sample tail after the 0.033 background, against 0.068 expected.

**Literature.** Blundell [C-012] for the one-third recovery.

**Alternatives.** Fluctuating fields, muonium-like or delayed-state losses, a wrong α or instrumental asymmetry, texture of the pellet, or an unfitted static distribution with a different tail.

**Standard practice.** P-5, P-16.

**Strongest reading.** A large part of the expected asymmetry is not resolved in the helical phase; the cause is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a-5c; C-012
- **Would settle it:** Free-tail fits, shorter first-bin analysis and a field-distribution simulation of the IC structure reproducing both the damping and the lost asymmetry.
- **Summary:** The explanation is not tested: fitted lines are narrow, and the fit also removes a third of the missing muons’ longitudinal signal.

### D-04: Best-fit lineshape

**Claim (verbatim).** "In the IC helical AFM phase, the zero-field (ZF) spectra are best described by damped oscillations with an empirical phase offset" (Abstract; Sec. IV B 2)

**Internal evidence.** Table S1 gives χ²/ndf ≈ 0.996 for the three-cosine fit at 5 K, so that model describes the data. "Best" and "significantly better" (Sec. V) are asserted: no χ², F value or figure is given for the pure J0 or shifted-Overhauser fits. The only reported feature of the latter, Δν/ν < 0.05, means they reduce to nearly damped cosines. The tail is constrained (C-01) and one common phase is imposed.

**Literature.** Bhattacharya et al. used cos×J0 and J0 forms for the IC state under pressure [C-001].

**Alternatives.** A common phase can absorb a time-zero offset: 20.3° corresponds to 0.33 ns at 169 MHz and 0.20 ns at 280 MHz.

**Standard practice.** P-8, P-18.

**Strongest reading.** Damped cosines with a common phase of 20° describe the IC-phase spectra adequately.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B 2; Table S1
- **Would settle it:** Tabulate χ² and fitted parameters for each lineshape on the same data and window, including a fit with φ free for each component.
- **Summary:** The damped cosines fit with reduced χ² near 1, but no fit statistics for the Bessel or Overhauser alternatives are shown.

### D-05: Consistency with scattering

**Claim (verbatim).** "consistent with anharmonic and amplitude-modulated order reported by scattering studies." (Abstract; Sec. V, VI)

**Internal evidence.** The evidence is the phase offset and the damping. J0(x) tends to √(2/πx) cos(x − π/4), a phase of −45° in the convention of Eq. 2, while the fit gives +20.3°. The J0-based models gave very narrow distributions (Δν/ν < 0.05). The paper states it treats φ as purely empirical, without local-field calculations, which undercuts reading it as support. The fit therefore neither supports nor excludes modulated order.

**Literature.** Cederholm et al. find a spin-density wave plus helical order in the IC phase [C-004]; Chen et al. report a homogeneous SDW and helical state [C-009]. These support the scattering half of the statement.

**Alternatives.** Time-zero or first-bin offset; frequency-dependent phase from overlapping lines.

**Standard practice.** P-18.

**Strongest reading.** Scattering reports amplitude-modulated order; the ZF data do not contradict it and do not discriminate it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B; C-004; C-009
- **Would settle it:** A local-field simulation from the neutron structure, compared with the measured spectra including phase and amplitudes.
- **Summary:** Amplitude-modulated order is established by scattering, but this fit does not test it; the phase has the opposite sign to the J0 asymptote.

### D-06: Parameters flat to 150 K

**Claim (verbatim).** "The three oscillatory frequencies and their respective asymmetries remain nearly temperature-independent up to 150 K" (Sec. IV B 2, p.6)

**Internal evidence.** Fig. 5a, 5 K to 150 K: AF1 280→266 MHz, AF2 169→155, AF3 219→195; amplitudes AF1 0.016→0.002, AF2 0.049→0.053, AF3 0.0064→0.0044. Only the AF2 and AF3 amplitudes are nearly constant.

**Literature.** Not applicable.

**Alternatives.** AF1 amplitude may be correlated with the fast term.

**Standard practice.** P-14.

**Strongest reading.** AF2 and AF3 amplitudes are nearly constant; frequencies fall moderately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** State the changes.
- **Summary:** Frequencies fall 5-11% by 150 K and the AF1 amplitude drops from 0.016 to 0.002.

### D-07: Kink at 225 K

**Claim (verbatim).** "At 225 K, the temperature evolution of the precession frequencies, fi , exhibits a kink that deviates from the low-temperature power-law behavior." (Sec. IV B 2, p.6)

**Internal evidence.** AF1: 239 (200 K), 229 (225 K), 229 (250 K), 212 MHz (275 K), so there is a flat step between 225 and 250 K in AF1 and AF3. No power law is fitted or plotted in the paper.

**Literature.** Not applicable.

**Alternatives.** Correlation with the changing phase φ(T), which is imposed in this range.

**Standard practice.** P-14, P-15.

**Strongest reading.** The frequencies show a plateau between 225 and 250 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** Show the order-parameter fit and residuals.
- **Summary:** No power-law fit is shown against which a kink could be judged.

### D-08: Spectral weight redistribution

**Claim (verbatim).** "Above 150 K, the three frequencies undergo a redistribution of spectral weight [Fig. 5(a)]. Specifically, AAF2 decreases rapidly from its low-temperature value, while AAF1 and AAF3 increase." (Sec. IV B 2, p.6)

**Internal evidence.** Fig. 5a values confirm the redistribution, far larger than the errors (about 0.004). The phase is scaled with AF2 above 150 K (Sec. IV B 2), and AF2 and AF3 lie only about 25 MHz apart at 225-250 K, so the split between those two is less secure than the fall of AF2 against the rise of AF1, which is also seen in the Fourier map (Fig. S1).

**Literature.** Not applicable.

**Alternatives.** Change of muon site occupation rather than phase fraction; that is a question of interpretation (D-09).

**Standard practice.** P-8: no fit with φ free is shown.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a, S1
- **Summary:** AF2 falls from 0.053 to 0.007 while AF1 rises from 0.002 to 0.057 between 150 and 250 K.

### D-09: Homogeneous crossover

**Claim (verbatim).** "a continuous redistribution of muon spectral weight reveals a broad, homogeneous magnetic crossover between the IC helical and IT-AFM phases." (Abstract; Sec. VI)

**Internal evidence.** Amplitudes change smoothly from 175 to 250 K (D-08). The abstract calls the crossover "homogeneous"; Sec. V reads the same data as "coexisting local magnetic environments associated with the IC helical and IT-AFM states" and says macroscopic phase separation is not completely ruled out. No measurement bears on homogeneity. The crossover model also builds in the phase scaling φ = 20.3° × AAF2(T)/AAF2(5 K).

**Literature.** Chen et al. describe a homogeneous ordered state below 285 K, referring to coexistence of two helices, not to this crossover [C-009].

**Alternatives.** First-order coexistence with a spread of transition temperatures in a ground powder (strain, composition), which gives the same gradual amplitude transfer.

**Standard practice.** P-9, P-10.

**Strongest reading.** μSR amplitudes change gradually between about 175 and 275 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. V; Fig. 5a
- **Would settle it:** Spatially resolved or diffraction data on the same batch, and fits with φ free, to separate a uniform evolution from two phases.
- **Summary:** A broad change is seen from about 175 to 275 K, but nothing tests that it is homogeneous, and Sec. V calls it coexisting local environments.

### D-10: Easy-axis history

**Claim (verbatim).** "Previous studies have suggested a rotation of the easy axis from the helical [112̄0] direction to the IT-AFM [0001] direction prior to the bulk transition at Tt [41, 42]." (Sec. V, p.8)

**Internal evidence.** Citation only. The paper says the axis rotates "from the helical [112̄0] direction to the IT-AFM [0001] direction".

**Literature.** Duan et al. (abstract) state that [112̄0] is the lowest-energy direction in the triangular configuration above 270 K, and that at low temperature there are two helix states, with [112̄0] in one and [0001] in the other [C-002]. Sung et al. show both as easy axes of two spiral states, with the change at T2 = 200 K [C-003]. Cederholm et al. find in-plane moments in the inverse triangular structure [C-004].

**Alternatives.** None: the abstract and full text agree.

**Standard practice.** P-12.

**Strongest reading.** Earlier work reports a change of easy direction between [112̄0] and [0001] within the helical regime.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; C-003; C-004
- **Would settle it:** Correct the statement of [41, 42].
- **Summary:** The cited torque study gives [112̄0] as the easy direction of the triangular state and places [0001] in a helical state.

### D-11: Easy-axis explanation

**Claim (verbatim).** "suggesting that previously reported easy-axis rotations are a direct consequence of this gradual magnetic transition." (Sec. VI, p.9; Sec. V)

**Internal evidence.** No measurement here is sensitive to moment direction: the sample is a powder and no field calculation is made. The argument rests on the premise in D-10.

**Literature.** Duan et al. put [0001] in a helix-phase state and [112̄0] in the triangular one [C-002]; Sung et al. agree that the 200 K change is between spiral states [C-003]; the inverse triangular moments lie in the kagome plane [C-004].

**Alternatives.** A change within the helical phase, as [41, 42] propose, is untouched by these data.

**Standard practice.** P-9.

**Strongest reading.** Amplitudes change over a temperature range that includes 200 K; no statement about easy axes follows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-004; paper: Fig. 5a
- **Would settle it:** Withdraw the link, or measure the moment direction (single-crystal μSR or neutrons) through 175-275 K.
- **Summary:** The reported rotation is between two helical states, and the triangular phase has in-plane moments, so a crossover into it cannot rotate the axis to [0001].

### D-12: Neutron window of 60 K

**Claim (verbatim).** "detailed neutron powder diffraction, which establishes a broad temperature window (spanning roughly 60 K) where the commensurate and incommensurate magnetic reflections gradually transition into one another [16]." (Sec. V, p.8)

**Internal evidence.** Citation only.

**Literature.** Song et al. abstract [C-010] mentions temperature-dependent neutron powder diffraction but no window. The publisher copy returned a browser check; no open copy was listed by OpenAlex or arXiv.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Not assessable here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010
- **Would settle it:** The full text of [16].
- **Summary:** Only the abstract of [16] was reached, and it does not state a 60 K window.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-09
- Registry changes made in this phase: none
