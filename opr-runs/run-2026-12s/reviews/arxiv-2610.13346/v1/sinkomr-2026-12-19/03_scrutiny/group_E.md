# Group E: Longitudinal-field muSR and the dynamical model

### E-01: Relaxation persisting to 3.5 T is dynamic

**Check.** Static fields of a few mT would be decoupled by tens of mT. Fig. 2d still shows a decay at 3.5 T (about 0.23 to 0.20 over 9 us, lambda about 0.01 us^-1, Fig. 2e), so the relaxation at high field is produced by fluctuating moments.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d-e
- **Summary:** relaxation survives fields far above any static local field

### E-02: Two components are the only consistent description

**Claim (verbatim).** "We find that a two-component additive form is the only consistent way to describe data across the entire field range" (Sec. III, p. 6)

**Internal evidence.** The Supplement shows that single channels fail: a Redfield fit has chi2_red about 137, a single power law with cutoff has 57.1 over the full range (2.09 for B <= 0.3 T). Two two-component forms fit: power law plus Redfield (chi2_red about 1.2) and 2D diffusion plus a 0D term (about 0.92), with different physical content. The data set has about 14 field points (Fig. 2e, read) at one temperature, and the two-component fits have five and four free parameters respectively, so chi2_red values of 0.9-1.2 have about 9 and 10 degrees of freedom and do not separate the forms. Other two-component or distributed forms (two Redfield channels, a log-normal distribution of rates) are not tested. The paper's own next paragraphs say both approaches "provide comparable descriptions". Fig. S6b shows a change of slope of beta_LF near 0.3 T, which supports a crossover.

**Literature.** Ref. 32 [C-004] gives the power-law correlation form used; Ref. 18 [C-002] uses the 2D+0D form on its own data.

**Alternatives.** A continuous distribution of rates; two Redfield channels; instrumental or background contributions at high field (the paper notes the last two points deviate and a level-crossing resonance near 2.7 T is reported in Ref. 18).

**Strongest reading.** A single channel is excluded; at least two channels or a broad distribution of rates is needed; the data do not select a particular two-component form.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. S6a-c, Suppl. p. 16
- **Would settle it:** the same analysis on LF data at several temperatures, and a test of a distribution-of-rates model
- **Summary:** single channels fail, but different two-component forms fit equally and are not distinguished

### E-03: x1 = 0.54(11)

**Check.** A fit parameter reported with a 20 % uncertainty, from a fit with tau1 fixed at 1e-12 s. The Supplement states that varying tau1 changes only the prefactor, which is expected from the form of Eq. (9). The single-component low-field fit gives x = 0.79(3) (Suppl.), so x depends on the model and field range. Ref. 32 [C-004] gives the correlation function used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Suppl. p. 16; C-004
- **Summary:** value as fitted; model- and range-dependent (0.54 vs 0.79)

### E-04: Second component Delta2/2pi = 0.73(11) MHz

**Check.** Recomputed: 0.73 MHz / 135.5 MHz T^-1 = 5.4 mT. The Redfield plateau 2 Delta2^2/nu2 = 2 x (2 pi x 0.73 x 10^6)^2 / 4.24 x 10^8 = 9.9 x 10^4 s^-1 = 0.099 us^-1, equal to the green dashed plateau in Fig. 2e (about 0.10). The roll-off field nu2/gamma_mu = 4.24 x 10^8 / (2 pi x 135.5 x 10^6) = 0.50 T, equal to the position of the roll-off in the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e, Sec. III p. 7
- **Summary:** plateau, field and roll-off recomputed and matching the figure

### E-05: Pronounced slowing of the dynamics

**Claim (verbatim).** "Both fluctuation rates are significantly reduced compared to the high-temperature limit (∼ 9.3 × 1011 s−1 ), pointing to a pronounced slowing down of spin dynamics upon cooling." (Sec. III, p. 7)

**Internal evidence.** The measured quantity is lambda, which rises from 0.16 us^-1 above 6 K to 0.30 us^-1 below 0.3 K, a factor of 1.9 (Fig. 2b). In the fast-fluctuation regime lambda = 2 Delta^2/nu, so at the fixed Delta = 2.75 x 10^8 s^-1 of D-07 a factor 1.9 means nu falls from 9.3 x 10^11 to 5.0 x 10^11 s^-1, a factor 1.9. The value nu2 = 4.2 x 10^8 s^-1 (a factor 2200) follows because the fitted Delta2 = 2 pi x 0.73 MHz = 4.6 x 10^6 s^-1 is 60 times smaller than the high-temperature Delta, and a different relaxation channel is described. The paper does not say why the field width should be 60 times smaller. The 0 T value of lambda (0.275) is split into 0.17 and 0.10 us^-1 between channels, so the second channel carries only part of the signal. The 2D+0D alternative (Suppl.) keeps a large coupling in the diffusive channel (A_2D = 52 MHz). The qualitative statement (slowing on cooling) is supported by the increase of lambda and the fall of beta; the size of the slowing, 3 orders of magnitude, is model-dependent and not measured.

**Alternatives.** A drop in coupling (partial motional narrowing, or one channel carrying a smaller moment) instead of a pure slowing.

**Strongest reading.** The dynamics slow on cooling; the factor lies between about 2 (fixed Delta) and about 2000 (model-dependent), and the data do not choose.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 2e, D-07 recomputation
- **Would settle it:** the temperature series of LF-muSR with the same model, to follow nu and Delta separately
- **Summary:** lambda rises by 1.9; the 2000-fold slowing comes from a 60-fold smaller fitted Delta

### E-06: Collapse onto a universal curve

**Check.** Fig. 2f shows the A_LF(t) curves of 0.01 to 1.5 T collapsing when plotted against t/B^0.3, with visible departures at the highest fields, which the paper discusses (scaling breaks above 0.3-0.5 T). The collapse is visible by eye; no quantitative measure of its quality is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Summary:** collapse visible for 0.01-0.5 T, departures stated by the paper above that

### E-07: Scaling indicates a broad distribution of timescales

**Check.** Ref. 32 [C-004] states the scaling P(H, t) = P(t/H^(1-x)) for a correlation function t^-x times a cutoff, so scaling does indicate non-exponential correlations. In that relation gamma = 1 - x. The paper uses gamma = 0.3, which gives x = 0.70; its fit gives x1 = 0.54(11) (1.5 sigma away) and the single-power-law low-field fit gives x = 0.79(3) (3 sigma away). The paper does not compare them. The qualitative statement stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; C-004
- **Summary:** scaling does imply non-exponential correlations; gamma and x are not reconciled in the text

### E-08: 2D+0D model fits comparably

**Check.** Fig. S6c and Suppl. p. 16: chi2_red about 0.92 with four free parameters (m fixed at 2), against 1.2 for the main model. The parameters are compared with Ref. 18: A_2D 52(14) vs 63 MHz, D_2D 3.6(1.9) vs 2 ns^-1, and Delta_0D 1.89(12) vs 18.4 MHz, a factor ten. The fit statement itself is borne out.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S6c, Suppl. p. 16-17
- **Summary:** the alternative fit is shown and comparable; 0D width differs ten-fold from Ref. 18

### E-09: Two-channel dynamics

**Claim (verbatim).** "the spin dynamics cannot be described by a single characteristic timescale, but instead arises from the coexistence of spatially extended, slow correlated dynamics and a faster, non-diffusive (Redfield-like) contribution" (Sec. III, p. 7)

**Internal evidence.** The first half, that one timescale fails, is shown (E-02: chi2_red 57 and 137 for single channels, and the change of beta_LF near 0.3 T). The second half assigns the components a physical identity (spatially extended slow correlations plus a local fast channel). The power-law form and the 2D diffusion form assign them differently, and the 0D parameters differ by a factor ten from Ref. 18 [C-002] (Delta_0D, m = 2 vs 7). The paper says the 2D+0D model "attributes the slow component to diffusive spin transport, whereas the power-law description provides a more general representation of distributed dynamics". Both pictures fit the same 14 points.

**Alternatives.** A continuous distribution of rates in a single channel; a channel structure from several muon sites.

**Strongest reading.** One timescale does not suffice; a two-channel or distributed description is needed, and the physical identity of the channels is model-dependent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. S6; C-002
- **Summary:** single timescale excluded; identity of the two channels depends on the model chosen

### E-10: Distributed dynamics linked to Zn/Ga disorder

**Claim (verbatim).** "the observed distributed dynamics can be naturally linked to Zn/Ga site disorder, as shown by our 71 Ga-NMR measurements." (Sec. III, p. 7)

**Check.** The NMR shows that disorder is present (B-10); it does not show a link to the dynamics. The link rests on the argument that disorder gives a spread of local environments (citing Refs. 33-35, on kagome and pyrochlore systems). No comparison of crystals or any calculation connects the two. The paper's own conclusion says "it is difficult to determine the extent to which disorder influences the low-energy dynamics" and that whether the behaviour is disorder-induced "remains an open question", so the claim is a hypothesis, stated as such in Sec. IV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 7, Sec. IV p. 7-8
- **Would settle it:** the same LF-muSR on crystals with different Ga/Zn mixing
- **Summary:** disorder is shown, its effect on the dynamics is not; the paper's conclusion says so

### E-11: NMR-muSR difference due to strong field effects

**Claim (verbatim).** "The difference should primarily be attributed to strong field effects" (Sec. III, p. 7)

**Internal evidence.** Below about 10 K the NMR rate falls on cooling (Fig. 1f) while ZF lambda rises (Fig. 2b). The paper attributes this to field. But the NMR 1/T1 shows no clear field dependence between 1.85 and 5.24 T (C-07), whereas muSR sees the field dependence in 0-1 T that Ref. 18 also notes. The two probes measure the spin spectral density at different frequencies: about 117 MHz (7.3 x 10^8 rad/s) for NMR, and omega_mu = 0 in ZF. As the spectral weight moves to lower frequency on cooling, the rate at 117 MHz falls and the rate at zero frequency rises, which gives opposite trends with no field effect. The LF dependence of muSR at fixed T is likewise a dependence on probe frequency omega_mu = gamma_mu B, not necessarily a change of the spin state. No test is made.

**Alternatives.** The frequency dependence above; the different fields on the sample (0 vs 5-9 T, which polarise the spins by about 50 % at 5 T, C-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, Fig. 2b, Sec. III p. 7
- **Would settle it:** NMR 1/T1 at low field, or muSR at the NMR field scale
- **Summary:** a field explanation is asserted; a frequency-dependence explanation is not discussed

## Group E summary

- Verdicts: 6 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-09
- Registry changes made in this phase: none
