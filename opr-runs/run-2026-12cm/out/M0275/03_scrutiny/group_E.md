# Scrutiny: group E

### E-01: Recoil time explains FDA accuracy

**Claim (verbatim).** "this recoil time scale is larger than the thermal time scale τth ≈ 5τF around which the onset of thermal dephasing is expected. This explains why finite temperature FDA theory, including the effects of thermal dephasing, accurately reproduces the observed dynamics over the entire time range." (Sec. II)

**Internal evidence.** tau_rec = 9 x 22.1/16 tauF = 12.4 tauF exceeds TF/T = 5.3. The data extend to 21 tauF (Ramsey) and about 70 tauF (echo), beyond tau_rec, so the ordering of the two times does not by itself cover the whole range. Thermal dephasing reducing sensitivity to recoil is the argument actually available. The FDA is also not accurate over the entire range (B-04, E-05).

**Literature.** Cetina et al. argued that recoil is masked by thermal fluctuations for K-Li [C-001].

**Alternatives.** Accuracy, where found, may come from the signal being small or thermally dominated, not from a late recoil time.

**Standard practice.** A finite-mass calculation at T/TF = 0.19 (P-5).

**Strongest reading.** A heavy impurity and thermal dephasing make recoil effects plausibly small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), Figs. 3, 5, 6
- **Would settle it:** Finite-temperature finite-mass theory over the measured range.
- **Summary:** tau_rec is shorter than the measured range.

### E-02: Dephasing rates match FDA

**Claim (verbatim).** "The inset in Fig. 5 depicts the extracted thermal dephasing exponents, which match the prediction of FDA theory at T /TF = 0.2" (Sec. II)

**Internal evidence.** Inset of Fig. 5, data/FDA hbar Gamma/EF: 0.039/0.037, 0.071/0.062, 0.125/0.118, 0.165(40)/0.153, 0.103(37)/0.119, 0.064(6)/0.089. At +0.39 the data are 28% (about 4.5 error bars) below; at -0.62 14% (3.4 error bars) above. Weighted log fits to the digitised points reproduce the far-attractive values, but at -0.20 give 0.149, 0.117, 0.087, 0.056 for fits starting at 5, 7, 9, 12 tauF, and at +0.39 0.073, 0.055, 0.078, 0.111. At +0.20 the plotted points above 7 tauF span only 7.3-9.0 tauF. The FDA rates come from Ramsey long-time fits with an unstated window. The paper states that near resonance the data are few and the uncertainties on Gamma large (Sec. II).

**Literature.** At finite temperature the long-time rate is the same for Ramsey and spin echo [C-010, ref. 32], so using Ramsey theory rates is justified asymptotically. Cetina et al. measured rates by spin echo and compared with theory [C-006].

**Alternatives.** Window choice and quantum-beat oscillations near resonance change the fitted rate.

**Standard practice.** A stated window and the same fit for data and theory, with window variation in the uncertainty (P-12, P-16).

**Strongest reading.** Rates on the attractive side follow the calculated trend to within 6-14%; near resonance they are weakly constrained; at +0.39 they disagree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5 and inset
- **Would settle it:** State the FDA fit window and show the dependence of data and theory rates on it.
- **Summary:** One of six rates disagrees and near-resonance values are window dependent.

### E-03: Independent confirmation of temperature

**Claim (verbatim).** "Since the thermal decay is largely independent of model assumptions, these results independently confirm the temperature determination of the sample." (Sec. II)

**Internal evidence.** No calculation shows how Gamma varies with T/TF, so no temperature or uncertainty is inferred. The data-theory differences in E-02 are of a size comparable to what a temperature change would plausibly produce. The rates also depend on 1/(kF a) and on fit window. The comparison uses the FDA, so it is not model independent.

**Literature.** Rates for strong interaction depend weakly on T in the K-Li study [C-006].

**Alternatives.** Agreement could occur for a range of temperatures.

**Standard practice.** A fit of T from Gamma with its uncertainty (P-8).

**Strongest reading.** The rates are not inconsistent with T/TF near 0.2 on the attractive side.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-006
- **Would settle it:** Calculated Gamma(T) at the measured interactions and the fitted T.
- **Summary:** Sensitivity of the rate to temperature is never shown.

### E-04: Quasiparticle reading of the rates

**Claim (verbatim).** "the values of Γ ≪ τF−1 far away from resonance indicate long-lived quasi-particles, whereas on resonance, where Γ reaches values on the order of τF−1 , the Fermi liquid picture of scattering quasi-particles breaks down [8]." (Sec. II)

**Internal evidence.** hbar Gamma/EF ranges from 0.039 to 0.165 (+-0.04), so Gamma tauF is below 0.2 everywhere; "of order 1/tauF" on resonance is generous. kB T/EF = 0.19 is comparable to the largest rate.

**Literature.** [8] reports, for K-Li, decoherence beyond Fermi-liquid theory at strong interaction [C-006].

**Alternatives.** Near resonance the decay includes dephasing between two branches and a thermal contribution, not only quasiparticle scattering.

**Standard practice.** P-9.

**Strongest reading.** The rate rises towards resonance and is small on the far attractive side.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 inset; C-006
- **Would settle it:** Compare Gamma with a Fermi-liquid scattering estimate at each setting.
- **Summary:** Trend holds; the breakdown statement is not tested here.

### E-05: Spin echo very well reproduced by FDA

**Claim (verbatim).** "we find that the measured data are very well reproduced by finite-temperature FDA" (Sec. II; abstract 4; Summary)

**Internal evidence.** Fig. 6 shows three of the six echo settings. Points against the T/TF = 0.2 curves (legend markers excluded): median data/FDA 0.93, 0.89, 0.75 for 3-10, 10-30 and 30-100 tauF at -1.08; 0.88, 0.80, 0.72 at -0.62. The points below 3 tauF are 0.78-0.87 of theory. About three quarters of points at -1.08 and -0.62 lie more than two error bars below. At +0.01 the data lie above the curve beyond 3 tauF (median 1.31 at 3-10), with large errors. Chi-square per point is about 10, 16 and 7. The curves start near 0.93, so the Ramsey preparation fidelity appears to be included; no echo contrast normalisation is stated.

**Literature.** FDA treats the echo exactly for a static impurity [C-002].

**Alternatives.** An echo contrast below the 0.93 applied (from the extra pi pulse) is the strongest reply: with 0.83, medians up to 30 tauF become 0.97-1.05 at -1.08 and 0.90-0.99 at -0.62, while later times stay near 0.8. Extra dephasing, higher temperature, impurity motion or an EF offset are also possible. None is tested.

**Standard practice.** Residuals, and a stated contrast normalisation for the echo (P-15).

**Strongest reading.** The FDA reproduces the order of magnitude and interaction dependence of the echo decay, and the large difference from T = 0, but as plotted the data lie about 10-25% below it over much of the range, part of which may be an unstated echo normalisation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Residual plot for all six settings with the echo S0 stated.
- **Summary:** As plotted, data sit below the curves at two of three settings; no echo normalisation is stated.

### E-06: No extended Anderson window in FDA

**Check.** Figs. 6 and 7: finite-temperature curves leave the T = 0 curves before the latter settle on the power law. The dashed slopes reproduce 3 alpha for the stated interactions, and the echo exponent agrees with [15] [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7; C-002
- **Summary:** Visible in the calculated curves.

### E-07: Thermal effects mask the Anderson power law

**Claim (verbatim).** "These thermal effects mask the power-law decay of the interferometric contrast associated with the Anderson orthogonality catastrophe." (abstract)

**Internal evidence.** Figs. 6 and 7 show the T = 0.2 TF curves departing from T = 0 near TF/T tauF = 5, before an extended power-law range develops; the data follow the finite-temperature behaviour, falling faster than t^(-3 alpha) at long times.

**Literature.** Exponential thermal tails replacing the power law are established [C-002], [C-001].

**Alternatives.** Finite mass would also cut off the power law (E-10); extra technical dephasing would add to the masking. Neither reverses it.

**Standard practice.** P-8.

**Strongest reading.** At T/TF near 0.2 no power law is visible and theory says none should be.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7; C-002
- **Summary:** Shown by theory and consistent with the data.

### E-08: Additional inhomogeneous dephasing excluded

**Claim (verbatim).** "thus excluding additional inhomogeneous dephasing mechanisms." (Summary)

**Internal evidence.** The statement rests on agreement with the FDA. That agreement leaves Ramsey amplitudes about 35% low at late times (B-04) and, as plotted, echo amplitudes about 10-25% low (E-05, partly perhaps normalisation), which is the sign extra dephasing would give. A spin echo also cancels static detuning spreads by construction, so the agreement of the attractive-side echo rates (E-02) bounds only time-dependent noise. No calculation shows how much inhomogeneity the data would reveal.

**Literature.** No reference.

**Alternatives.** Spread of local EF over the Cs cloud, field gradients, impurity motion through the density gradient.

**Standard practice.** A bound on an extra decay rate from a fit (P-5).

**Strongest reading.** Any extra dephasing is not large enough to destroy the qualitative agreement with the FDA.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 6
- **Would settle it:** Fit an additional decay rate to Ramsey and echo data and quote its upper limit.
- **Summary:** Residual deficits are what extra dephasing would produce.

### E-09: Behaviour close to an infinitely heavy impurity

**Claim (verbatim).** "this implies that the Cesium-Lithium polaron already behaves very closely to an infinitely heavy impurity." (Summary)

**Internal evidence.** Inferred from agreement with static FDA. Late-time agreement is at about the 10-40% level (B-04, E-05) and no finite-mass calculation at the experimental temperature is compared with the data. Appendix C's finite-mass result is at T = 0 and departs from static FDA near tau_rec for strong coupling.

**Literature.** Mass-gap FDA predicts a finite residue at finite mass; its finite-temperature form is left open [C-009].

**Alternatives.** Thermal dephasing may hide finite-mass effects without the impurity being effectively static.

**Standard practice.** P-5.

**Strongest reading.** At T/TF = 0.19 and within 10-40% accuracy, static-impurity theory describes the signals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 6, 8; C-009
- **Would settle it:** Finite-mass finite-temperature predictions compared with the residuals.
- **Summary:** Precision of the agreement limits what it says about mass effects.

### E-10: Finite mass would cut off the power law

**Claim (verbatim).** "The comparison with recent theories extending the FDA to heavy but mobile impurities [43, 44] seems to exclude the observation of these scaling laws in an extended time window" (Summary; App. C)

**Internal evidence.** Fig. 8 shows mass-gap curves at T = 0 leaving static FDA around 5-12 tauF. It is a model prediction and is worded with "seems to". Only 1/(kF a) = -1.0, -0.5, -0.2 are shown.

**Literature.** The mass-gap approach gives a finite residue at finite mass [C-009].

**Alternatives.** Other finite-mass methods could differ quantitatively.

**Standard practice.** No measurement is needed for a model statement.

**Strongest reading.** Within the mass-gap model the window is limited by about tau_rec.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-009
- **Summary:** Follows from the cited model as shown.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
