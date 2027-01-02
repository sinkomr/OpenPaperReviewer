# Phase 3: Group C, Decay dynamics and channels

### C-01: Lifetime rises with coverage

**Check.** Fig. 3a on a logarithmic scale shows 3 ML decaying within a few ps and 10 ML above 6 ML at all delays past 1 ps. Number of films per coverage is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 3, 6 and 10 ML traces are clearly ordered and non-exponential.

### C-02: 50 fs charge transfer at 3 ML

**Claim (verbatim).** "a large fraction of the exciton population decays with a time constant of 50 fs, which we attribute to charge transfer from molecules residing in the third layer into the wetting layer." (p. 7)

**Internal evidence.** The 3 ML trace falls by two decades within 0.5 ps (Fig. 3a). The time constant 50 fs is shorter than the 80 fs cross-correlation (p. 6) and close to the 60 ± 5 fs of substrate electrons in the same window (Fig. S6). The SI argues that the exciton peak is at least 60 % of the 3 ML signal at that energy; that leaves up to 40 % background. No k_CT value and no fit of the 50 fs constant are given.

**Literature.** Varene et al. report a substrate-mediated channel from coverage dependence [C-002, abstract]; it does not identify charge transfer against energy transfer.

**Alternatives.** Residual substrate hot electrons after the approximate background subtraction; direct annihilation at early times; poorly formed crystallites with different electronic structure. None is excluded by a measurement. Energy transfer with the paper's Γ is far too slow (k_3 = 4/7.5^3 ps^-1, about 105 ps), so it is excluded only if Γ applies to α-6T.

**Standard practice.** A deconvolution with the measured instrument response and a stated amplitude for the substrate transient (P-21).

**Defence.** p. 7 says 'attribute', SI p. 4 calls charge transfer assumed, and the Conclusions draw nothing from it: quenching by the wetting layer stands whichever channel is fast. The finding calls for a caveat.

**Strongest reading.** At 3 ML the exciton-window signal decays much faster than at 6 and 10 ML, on a timescale of order 100 fs or less, consistent with a fast interfacial channel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; p. 7; Fig. S6
- **Would settle it:** Fit the 3 ML trace with the 1 ML substrate transient as a fixed component with free amplitude, deconvolved with the cross-correlation, and report the constant with its uncertainty.
- **Summary:** A fast component exists at 3 ML, but 50 fs is below the 80 fs cross-correlation and the 60 fs substrate transient, and charge transfer is not identified.

### C-03: Annihilation as the sub-ps channel

**Claim (verbatim).** "Exciton–exciton annihilation (EEA) accounts for the rapid sub-picosecond decay observed at excitation densities commonly used in nonlinear optical experiments." (Conclusions)

**Internal evidence.** Fig. S8 shows that without an annihilation term the model misses the data by about a factor of 4 at 5 ps and 10 at 50 ps. The size of the term is set by R_ee, which is adjusted to these traces. All data are taken at one excitation density.

**Literature.** Förster-type annihilation with a t^(-1/2) rate is established in other materials [C-010, abstract; C-005]; C-005 identifies it through the fluence dependence.

**Alternatives.** Energetic relaxation or polaron formation on a 400 fs scale, reported for this system [C-002], could move intensity out of the 0.8-1.4 eV window; a self-trapping contraction within 400 fs is reported for α-6T on another substrate [C-001]; disorder and trapping. None is tested. The text rejects a superposition of species without a measurement. The authors can answer that one R_ee gives both the 6 and 10 ML curves of Fig. 3a; both are at one density, so this does not test the density dependence.

**Standard practice.** A pump-fluence series is the usual test: the annihilation part scales with density and a single-exciton channel does not (P-19). The claim needs it.

**Strongest reading.** The fast, non-exponential part of the 6 and 10 ML traces is compatible with annihilation, and a t^(-1/2) annihilation term with an adjusted radius reproduces the 10 ML trace.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; Conclusions
- **Would settle it:** Decay traces at three or more pump fluences spanning about a factor of ten, fitted with one R_ee.
- **Summary:** A model with an adjusted annihilation radius reproduces the decay, but no excitation-density dependence shows that the decay is annihilation.

### C-04: Slow decay set only by diffusion

**Claim (verbatim).** "the decay on the timescale of 10th of ps is purely determined by diffusion toward the interface sink." (p. 7; Conclusions)

**Internal evidence.** Fig. S8 (D = 6·10^-4 cm^2/s): from 5 to 50 ps the data fall by about a factor of 4 (0.23 to 0.058); the model without annihilation falls by 1.7 (0.92 to 0.55) and lies ten times above the data at 50 ps. The reviewer's re-implementation of Eqs. 1-2 gives 0.50 at 50 ps without annihilation (matching Fig. S8) and, with the paper's R_ee and n_e, a split of losses between 10 and 50 ps of about 57 % annihilation and 43 % interface sink at 10 ML, 47 % and 53 % at 6 ML. The dotted curves of Fig. 3a, offered for this statement, use twice the diffusion constant and start near 0.14 instead of 1, a rescaling the paper does not state.

**Literature.** Not a literature question.

**Alternatives.** In defence, the dotted curves of Fig. 3a (D doubled, no annihilation) follow the long-delay slope, so diffusion alone can describe it if D is that large. D is assumed (p. 6), so the data do not choose between that and diffusion plus annihilation. The merging of the curves does not show that annihilation is negligible. The Conclusions say only 'well described', which is weaker than 'purely'.

**Standard practice.** Comparisons with a term removed should hold all other parameters and the normalization fixed, as Fig. S8 does (P-16).

**Strongest reading.** Diffusion to the wetting-layer sink contributes to the decay at tens of picoseconds, together with annihilation, which remains comparable up to 50 ps. The word 'purely' is at odds with Fig. S8; the narrower statement of a contribution stands, hence Partially Supported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S8; Fig. 3a; p. 6
- **Would settle it:** A low-fluence measurement, where annihilation is negligible, showing whether the 10-50 ps slope is unchanged.
- **Summary:** Diffusion to the sink contributes, but the paper's Fig. S8 and parameters give annihilation a comparable share out to 50 ps, so not 'purely'.

### C-05: Direct against diffusive annihilation

**Claim (verbatim).** "Therefore, direct EEA dominates in our study." (p. 7)

**Internal evidence.** With R_ee = 15 nm and D = 6·10^-4 cm^2/s the main-text formula gives A ≈ 24 nm^3/ps and B ≈ 474 nm^3/ps^(1/2), so (B/A)^2 ≈ 380 ps, agreeing with the SI's 390 ps. The SI's A ≈ 8·10^-3 nm^3/fs and B ≈ 5 nm^3/√fs are each one third of these; this matches the 1/3 layer weights of Eq. 1, which the SI does not say, and the ratio is unaffected.

**Literature.** Fennel and Lochbrunner treat both pathways [C-010].

**Alternatives.** None beyond the model's validity (see D-04).

**Standard practice.** Consistent.

**Strongest reading.** As written, as a statement about the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Summary:** Within the model the direct term exceeds the diffusive term until about 380-390 ps.

### C-06: Direct energy transfer is minor

**Claim (verbatim).** "direct energy transfer to the metal substrate does not appear to be a dominant decay channel in crystallites, since the wetting layer already provides the primary quenching region." (Conclusions)

**Internal evidence.** With Γ = 4 Å^3/ps and d = 3 Å, k_3 ≈ 0.0095 ps^-1 against a hopping rate D/d^2 ≈ 0.67 ps^-1.

**Literature.** Stallberg et al. study PTCDA on Au(111) and Ag(111) and find energy transfer for excimers [C-003, abstract]; the numerical prefactor was not visible.

**Alternatives.** A larger transfer rate in α-6T, whose transition dipole and orientation differ, would raise the direct channel; no measurement here fixes it.

**Standard practice.** Show the fit's sensitivity to Γ.

**Strongest reading.** If Γ for α-6T is of the order assumed, direct transfer is minor beside loss at the wetting layer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-003
- **Would settle it:** Model curves with Γ varied by a factor of ten each way.
- **Summary:** True within the model, but the energy-transfer rate is taken from PTCDA and could not be checked.

### C-07: Photoluminescence is negligible

**Check.** The integral of the normalized 10 ML trace over 0-50 ps is of order 10 ps, about 1.5 % of 700 ps. The 700 ps value itself was not verified (C-004, record only).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Decay within tens of ps against a radiative time near 700 ps leaves a yield of order a few per cent or less.

### C-08: Channels rather than species

**Claim (verbatim).** "We attribute the complex temporal behaviour to multiple decay mechanisms and nonuniform layer thickness, rather than to a superposition of exciton species." (p. 5)

**Internal evidence.** No spectra against delay are analysed for shifts or line-shape changes; the trace is a fixed-window integral. Fig. 2a suggests the spectral weight below the peak changes in the first picosecond.

**Literature.** Varene et al. report energetic stabilization on a 400 fs scale [C-002]; Theilen et al. report exciton contraction within 400 fs on another substrate [C-001].

**Alternatives.** Relaxation or self-trapping together with annihilation; both can be present.

**Standard practice.** Peak position and width against delay (P-22).

**Strongest reading.** Several decay channels acting on a distribution of thicknesses are sufficient to reproduce the traces.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 2a; C-002
- **Would settle it:** Fitted peak position, width and area against delay at each coverage.
- **Summary:** The model shows that several channels and a thickness spread can give such curves; it does not exclude relaxation or distinct species.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04
- Registry changes made in this phase: none
