# Group E: distributed coupling and interpretation

### E-01: log-normal fits to the simulation

**Claim (verbatim).** "The resulting deformation potentials are well described by log-normal distributions" (p. 13; Abstract)

**Internal evidence.** Fig. 5 shows both histograms with log-normal fits, adj-R2 0.97 and 0.98, mu and sigma given; I recompute means 1.56 and 0.88 eV from those parameters, matching 1.5 and 0.9. The transverse histogram has visibly more weight near zero than the fit (bins at 0-0.2 eV), the region relevant to weakly coupled TLSs. Uncertainties are from unweighted least squares on bins; no other functional form is compared.

**Literature.** Carruzzo et al. [C-008, abstract] also report that broad coupling distributions with random local strain agree better with experiment.

**Alternatives.** Other skewed forms may fit as well.

**Standard practice.** A comparison of candidate forms and of potentials or cell sizes would test it (P-7, P-17).

**Strongest reading.** In this Tersoff model the computed deformation potentials of the TLSs found are broadly distributed and reasonably described by a log-normal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, supplement C
- **Summary:** For this model the histograms are broadly log-normal; the low-gamma end fits less well.

### E-02: simulation represents amorphous materials

**Claim (verbatim).** "this broad, non-uniform distribution is likely a robust and realistic representation of the deformation potential distributions in amorphous materials." (p. 14)

**Internal evidence.** One 1,000-atom cell, one classical potential, one preparation. Its density, 4.98e22 cm^-3, is that of crystalline Si and above every film studied; at that density the measured n0 is about a thousandth of the low-density value. The 1,989 'TLSs' are pairs found with no limits on asymmetry or tunneling splitting and allowed to overlap, so they are not the thermally active population that the experiments probe.

**Literature.** Ref. [49] [C-001] states that excess low-energy excitations are absent in simulations of full-density a-Si networks, and that measured TLSs are tied to low-density regions.

**Alternatives.** The distribution of an unselected set of double wells may differ from that of the low-splitting subset, and between void and bulk environments.

**Standard practice.** Show dependence on density (void-containing cells), cell size, potential, and selection by asymmetry and barrier (P-17).

**Strongest reading.** The model shows that a broad distribution can arise in an amorphous Si network.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, p. 14; C-001; C-002
- **Would settle it:** Deformation-potential distributions for thermally active TLSs in cells spanning the measured densities, with a second potential.
- **Summary:** One full-density model with unselected double wells does not establish the distribution in real films or other materials.

### E-03: log-normal describes both measurements

**Claim (verbatim).** "a broad, non-uniform distribution of deformation potentials, well described by a log-normal form, provides a consistent statistical framework for interpreting both thermal and acoustic measurements." (Conclusions, p. 18)

**Internal evidence.** No calculation in the paper passes the simulated distribution through the expressions for n0 and Q0^-1. The paper itself says (p. 17-18) that inferred values correspond to sqrt<gamma^2>, and on p. 14 that the simulated log-normal 'consistently describes the effective TLS parameters inferred'. The inferred transverse gamma is 21-173 meV; the simulated transverse mean is 0.9 eV and, from the fit parameters, rms 1.08 eV. Within STM with gamma independent of asymmetry and tunneling parameters, n0 = (P/2)<ln(4t/tau_min(gamma_i))> and Q0^-1 = pi P <gamma_i^2>/(2 rho v^2), so Eq. 6 returns gamma close to the rms: a numerical average over this distribution gives 1.11 eV (ln factor about 17). The simulated distribution therefore predicts an inferred gamma about six to fifty times the measured values. Fig. 6 is schematic. The paper notes (p. 14) that the model 'may not quantitatively match experimental data', but the conclusion still states a consistent description of both measurements. That caveat leaves open a log-normal with other parameters, which the data neither require nor exclude.

**Literature.** Ref. [39] [C-003] obtains about 1 eV effective couplings from its broad distribution, as acoustic experiments do.

**Alternatives.** A different, film-dependent distribution with rms of tens of meV would fit, but that is not the simulated one.

**Standard practice.** A forward prediction of n0, Q0^-1 and their ratio from the distribution (P-15).

**Strongest reading.** A log-normal describes the simulation. A rescaled, film-dependent one could reproduce each film's two numbers, but no test is made, and the simulated scale disagrees.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4b, 5, Eqs. 2, 4, supplement C
- **Would settle it:** Compute n0 and Q0^-1 from a stated distribution for each film and compare with data.
- **Summary:** Nothing tests the log-normal against the data; the simulated one would give an inferred gamma near 1 eV, about 6-50 times the measured values.

### E-04: broad distribution shown by the results

**Claim (verbatim).** "our results show that TLS deformation potentials are broadly and non-uniformly distributed" (Abstract)

**Internal evidence.** The measurements yield one effective number per film pairing. Its change between films shows that the effective coupling differs between films; it says nothing about the width of the distribution within a film (a delta function whose position moves fits the same numbers). Breadth appears only in the simulation (E-01, E-02); Fig. 6 is a sketch.

**Literature.** Broad distributions of couplings were proposed earlier [C-003], [C-008]; ref. [25] [C-005] already raised a distributed gamma as a hypothesis for low values from the same analysis.

**Alternatives.** Sample-dependent single couplings; an additional weakly coupled population; film pairing error.

**Standard practice.** A width-sensitive observable is needed, such as echo decay or a relaxation-time spread at fixed splitting (P-8).

**Strongest reading.** A broad distribution arises in the simulation and is compatible with the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4-6; C-005
- **Would settle it:** A measurement sensitive to the spread of gamma within one film.
- **Summary:** Breadth comes from the simulation; the experiments give only one effective coupling per film pair.

### E-05: techniques probe different moments

**Claim (verbatim).** "different experimental techniques probe different moments and regions of the TLS population and infer different effective TLS–phonon coupling constants." (Abstract)

**Internal evidence.** The argument is that calorimetry weights TLSs logarithmically in gamma and reaches smaller gamma, while loss weights gamma^2. Both follow from Eqs. 2-4, but the consequence for the inferred value is small: calorimetry counts every TLS with tau_min(gamma) < 10 ms, loss every TLS with tau_min(gamma) < 30 microseconds, and with a logarithm of order 10-18 these cuts exclude only couplings orders of magnitude below the typical one. Numerically, the combined analysis of a log-normal population returns gamma within a few percent of its rms (E-03). No film here has two techniques giving two different couplings; the comparison with about 1 eV is to another group's film [C-004], estimated differently.

**Literature.** Ref. [16] [C-009, abstract] introduced anomalous TLSs to reconcile thermal and ultrasonic data, a different mechanism.

**Alternatives.** A difference between techniques could arise from excitations that add to the heat capacity but hardly couple to strain, or from different samples.

**Standard practice.** Quantify the effect of the distribution on each observable (P-15).

**Strongest reading.** Calorimetry weights a distribution logarithmically and loss quadratically (Eqs. 2, 4). That narrower statement holds; that this makes them infer materially different couplings is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 2-7, pp. 12-17; C-004
- **Would settle it:** A quantitative forward model showing how far the inferred gamma moves between techniques for one distribution, or two techniques on one film.
- **Summary:** The observables weight a distribution differently, but no two couplings are measured on one film and the weighting changes the inferred gamma only slightly.

### E-06: longer times lower the inferred gamma

**Claim (verbatim).** "The effective coupling constant γ inferred from combined specific-heat and mechanical-loss measurements is therefore lower than that obtained from acoustic measurements alone, because longer measurement times preferentially access TLSs with smaller γi ." (p. 13)

**Internal evidence.** The sentence says combined-analysis gamma is below the acoustic-only value because long windows reach smaller gamma_i. Within STM, n0 depends on gamma only through ln(4t/tau_min). Reaching weaker TLSs adds them to n0 with a smaller logarithm and they add little to <gamma^2>; a population-average calculation (E-03) returns about the rms, not a much lower value.

**Literature.** Ref. [58] [C-004] gives a rough 1 eV from another film.

**Alternatives.** Weakly coupled non-standard states, or a film-to-film difference.

**Standard practice.** Derive the bias explicitly (P-15).

**Strongest reading.** The windows differ; the claimed size of the effect is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 12-13, Eqs. 2-4
- **Would settle it:** The expected ratio of the two inferred couplings for a stated distribution.
- **Summary:** The window argument gives no large lowering of gamma; none is derived.

### E-07: second moment

**Check.** For rate and loss expressions that are quadratic in gamma_i, the average over a population is <gamma^2>; supplement B states this correctly. Fig. 5 nevertheless labels the arithmetic means as the 'effective coupling constant', which this sentence says is not the right quantity (rms 1.1 and 2.0 eV against means 0.9 and 1.5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard moment argument; Fig. 5 labels means as effective values.

### E-08: underestimate from tau_min

**Check.** Recomputing with ln(4t/tau_min) at T = 2 K (10.3-14.3 for the eight films) and gamma_max/gamma = 6 gives corrections of 12-16%, somewhat above 11%. The ratio 6 is from a simulation whose couplings are about six to fifty times the measured ones, so whether it applies is unshown (P-11).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 3, 6, 7, Table SM2
- **Would settle it:** Show the logarithm used and the range of correction.
- **Summary:** Correction is 12-16% on recomputation and borrows a simulated ratio.

### E-09: distribution must change

**Check.** Within one STM population, if the rms coupling falls while the number grows, the distribution of couplings must differ between films; this is logic, conditional on the paired gamma values being right and on there being a single population (D-01, E-15).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows within STM from a falling effective coupling.

### E-10: P^-1/3 and the glassy range

**Claim (verbatim).** "This scaling accounts for the saturation of Q−1 within the universal glassy range even as n0 continues to increase exponentially with decreasing atomic density." (p. 15; Abstract; Conclusions)

**Internal evidence.** Eq. 4 with gamma proportional to P^-1/3 gives Q0^-1 proportional to P^+1/3: a tenfold rise over three decades of P, not saturation. A refit of the tabulated gamma against P = 2 n0/ln gives -0.35 +- 0.04 when weighted by the tabulated errors (unweighted: -0.29 with all points, -0.39 without the 4.9e22 point), so the paper's -1/3 is a fair description; -1/2, which would give a constant Q0^-1, is not. The two axes share n0 (D-06). The data themselves span 4.2e-6 to 3.3e-4 in Q0^-1, level only in the low-density films.

**Literature.** Carruzzo and Yu [C-003] obtain universality as P gamma^2/(rho v^2) independent of the initial TLS density, which corresponds to gamma ~ P^-1/2 at fixed v.

**Alternatives.** Film pairing and density-dependent v could shift the exponent.

**Standard practice.** Show Q0^-1 implied by the fit and an exponent with uncertainty (P-7, P-11).

**Strongest reading.** The effective coupling falls with P, so Q0^-1 grows much more slowly than n0 among the low-density films.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 4, Fig. 6 inset; C-003
- **Would settle it:** Matched-film Q0^-1 against P over the low-density range.
- **Summary:** gamma ~ P^-1/3 implies Q0 ~ P^1/3, a slower rise rather than saturation.

### E-11: interaction interpretation

**Check.** In the Yu-Leggett and Carruzzo-Yu picture [C-003] interactions make P gamma^2/(rho v^2) universal, and act on the density of states (with phonon renormalization of tunneling amplitudes). That implies gamma ~ P^-1/2, not the observed-fit P^-1/3. The paper offers it as one possibility and says the data do not distinguish. Ref. [38] was not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** A model prediction of the exponent.
- **Summary:** The cited interaction theory predicts universal P gamma^2, not the fitted -1/3 scaling.

### E-12: modest variation and saturation of Q0

**Claim (verbatim).** "while Q0 −1 exhibits only modest variation and saturates within the universal glassy range." (Conclusions, p. 17; Abstract)

**Internal evidence.** Table SM1: Q0^-1 from 4.2e-6 to 3.3e-4 over the same density range as n0, a factor of 79 (1.9 decades). In films up to 4.5e22 (samples 9-15) it lies between 1.4e-4 and 3.3e-4, in the glassy range and within a factor of 2.4. Above that it falls steadily with density, out of the range (Figs. 3a, 4a). The results section says this; the abstract and conclusion drop the restriction.

**Literature.** Low and variable Q0^-1 in a-Si is reported [C-006], [C-010], [C-012].

**Alternatives.** Not applicable.

**Standard practice.** State the density range (P-9, P-12).

**Strongest reading.** For films up to 4.5e22, Q0^-1 stays in the glassy range and varies by about 2.4, while n0 of the calorimetry films up to 4.5e22 (Table SM1 densities) varies about 80-fold. 'Saturates' holds in that sense; 'modest variation' over the whole range does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table SM1, Figs. 3a, 4a; C-010
- **Would settle it:** Restrict the statement to the density range where it holds.
- **Summary:** Q0 varies 79-fold overall; it saturates only in the low-density films.

### E-13: single coupling constant cannot explain

**Claim (verbatim).** "This breakdown of proportionality between thermal and acoustic observables with increasing TLS density cannot be explained by a single coupling constant." (Abstract)

**Internal evidence.** Within STM, n0/Q0^-1 is proportional to ln(4t/tau_min) rho v^2/gamma^2. It changes strongly across the films, so one gamma (or a fixed gamma^2/rho v^2) cannot fit all the paired values. The pairing is of different films (D-01), and the effective gamma from Eq. 6 spans a factor of 8 for the well-constrained points. The data do not exclude, for a single gamma, a second population that adds to c1 but not to loss.

**Literature.** Ref. [49] [C-001], by an overlapping author group and containing five of these calorimetry films, reports n0 and P proportional with gamma fixed, within measurement error and the uncertainty in gamma, and no anomalous TLSs needed. This paper does not discuss it. It assumed gamma (from a-Ge) rather than measuring it, and its loss films reached only 4.32e22 (calorimetry 4.14e22); by Fig. 4 densities, which sit 0.2e22 higher, that is about 4.5e22 and above, short of most of the plateau films. Ref. [25] [C-005] found a similar mismatch in a-Si:H.

**Alternatives.** Anomalous or weakly coupled excitations [C-009]; mismatched films.

**Standard practice.** Matched films and a discussion of why the earlier result differs (P-14, P-18).

**Strongest reading.** With the new low-density films, n0 rises where Q0^-1 does not, so a universal gamma with a single-population STM does not fit, whatever the film pairing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Tables SM1, SM2; C-001
- **Would settle it:** Calorimetry and loss on co-deposited low-density films, fitted jointly with and without a second population.
- **Summary:** Holds as non-proportionality of paired films; single gamma plus extra states is not excluded, and earlier contrary analysis is not addressed.

### E-14: discrepancy resolved; STM intact

**Claim (verbatim).** "We show that this discrepancy does not arise from a breakdown of the STM itself, but from the assumption of a single coupling constant." (Conclusions, p. 18; Abstract)

**Internal evidence.** The resolution consists of solving Eq. 6 for one gamma per film pairing from the very two observables being reconciled, so any ratio n0/Q0^-1 can be absorbed. No independent measurement of gamma, and no prediction, tests it. The distribution invoked does not enter the fitted equations (which use a single gamma), and the simulated distribution gives the wrong scale (E-03). Whether STM with one population holds is therefore assumed, not shown.

**Literature.** Black [C-009] considered anomalous TLSs that contribute to specific heat only; ref. [25] [C-005] describes the same comparison as a decoupling and leaves distributed gamma as a speculation. Ref. [49] [C-001] read its own data as needing no resolution.

**Alternatives.** Extra weakly coupled states; film differences; time-dependence of specific heat beyond the logarithm.

**Standard practice.** An independent gamma (echo or relaxation-time measurement) or a time-resolved specific heat (P-5, P-8).

**Strongest reading.** Letting the effective coupling depend on the film makes STM expressions consistent with the measured n0 and Q0^-1; that is a parametrization of the discrepancy, not a demonstrated cause.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. 6, Figs. 4-6; C-005
- **Would settle it:** Measure gamma independently on a low-density and a high-density film and compare with the Eq. 6 values.
- **Summary:** gamma is fitted per film from the two quantities being reconciled; no independent test of the cause.

### E-15: no additional non-TLS excitations

**Claim (verbatim).** "the discrepancy arises primarily from distributed deformation potentials rather than from an additional population of non-TLS excitations." (p. 13)

**Internal evidence.** Field independence argues against electronic states. Common decrease with density and association with nanovoids show a shared structural correlate, which a second population of weakly coupled two-level or localized states near voids would also show. The excess T^3 term is itself correlated with n0 and density yet is not a TLS.

**Literature.** Ref. [16] [C-009] proposes exactly such a second class. [C-002] supports the void link qualitatively.

**Alternatives.** Weakly coupled anomalous TLSs or other localized excitations near voids.

**Standard practice.** A measurement of the time dependence of c1 or of relaxation times (P-5).

**Strongest reading.** Electronic states are unlikely to cause the linear term.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13; C-009; C-001
- **Would settle it:** Time-resolved specific heat or echo measurements on the low-density films.
- **Summary:** The three observations do not discriminate weakly coupled extra excitations from broadly coupled TLSs.

### E-16: title claim

**Claim (verbatim).** "Distributed coupling of two-level systems to phonons governs glassy low-temperature behavior" (Title)

**Internal evidence.** No observable is computed from a distribution of couplings, and the measurements determine only an effective coupling per film pairing (E-04, E-14). The paper's own speculation section lists TLS-TLS interaction or redistribution as alternatives it cannot distinguish.

**Literature.** Distributed couplings as an explanation of universality were proposed in ref. [39] [C-003] with a quantitative theory.

**Alternatives.** Sample-dependent average coupling; extra excitations.

**Standard practice.** A tier-3 claim needs a test that fails for a single-coupling model with extra states (P-8).

**Strongest reading.** The data show that n0 and Q0^-1 are not proportional across these a-Si films once low-density films are included.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: whole; Figs. 4-6
- **Would settle it:** A distributed-coupling model that predicts Q0^-1 from n0 for each film and is tested against an independent coupling measurement.
- **Summary:** That distributed coupling governs the behaviour is asserted, not demonstrated.

## Group E summary

- Verdicts: 3 Supported, 6 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04, E-10, E-13, E-14
- Registry changes made in this phase: none
