# Phase 3: Group C, Distributions

### C-01: Stretched exponential for blade energy

**Claim (verbatim).** "the probability distribution of the kinetic energy of the blade, E_k, is well described by a stretched-exponential" (p. 5, Eq. (9))

**Internal evidence.** The text argues from non-Gaussian grain velocities to a non-Gaussian blade velocity. The blade integrates many collisions, so this does not follow. No p(E_k) or p(θ̇) is shown. The indirect test is Fig. 5a, where the curves reproduce the heat and work histograms (C-05). The reviewer's comparison of the Fig. 5a symbols with the same equations gives root-mean-square ln(data/model) of 0.26, 0.43, 0.30 (Q_H, Q_L, W) for μ = 1.5 and 0.28, 0.51, 0.27 for μ = 2, so the data shown barely separate the two.

**Literature.** In simulations of a piston on a vibrated granular gas the piston velocity stayed Gaussian although grain velocities had exponential tails [C-009]; a different geometry.

**Alternatives.** A Gaussian blade velocity (μ = 2) describes the histograms nearly as well.

**Standard practice.** Show the measured p(E_k) for each bath with the fit (P-12).

**Strongest reading.** The histograms are consistent with μ = 1.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-009
- **Would settle it:** Plot the measured blade energy distribution of each bath with μ fitted and its uncertainty.
- **Summary:** No measured blade energy distribution is shown, and grain non-Gaussianity does not by itself imply a non-Gaussian blade.

### C-02: Literature value of the exponent

**Claim (verbatim).** "In the granular-gas literature, µ is typically reported to be close to 1.5 [19–25]." (p. 5)

**Internal evidence.** No measurement of μ in this paper is shown.

**Literature.** [C-005] (experiment, grains) and [C-008] (model and experiments it analyses) support 1.5. [C-006] (abstract; free cooling simulation) reports an exponential tail with a Gaussian core; [C-007] reports that no single stretched exponential describes the distribution; [C-009] reports a Gaussian piston velocity. [19] (abstract only) and [25] (not found) were not checked for this.

**Alternatives.** μ depends on driving, geometry and what is measured.

**Standard practice.** A value used in a model should come from the system itself.

**Strongest reading.** 1.5 is common for the horizontal velocity of vibrated grains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-008; C-006; C-007; C-009
- **Would settle it:** Measure μ for the blade in these two vessels.
- **Summary:** Two opened sources report 1.5; three others report other behaviour, and all concern grain or piston velocities.

### C-03: Normalization and work distribution

**Check.** Rederived: Eqs. (9), (10), (12), (13) are normalized and give Eq. (5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (9)–(13)
- **Summary:** Rederived: Eqs. (9), (10), (12), (13) are normalized and give Eq. (5).

### C-04: Heat distributions derived

**Check.** Rederived with the Jacobians; they follow for independent energies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (14), (15)
- **Summary:** Rederived with the Jacobians; they follow for independent energies.

### C-05: Heat and work distributions agree

**Claim (verbatim).** "The resulting distributions are in good agreement with the experimental data (Fig. 5a)." (p. 5)

**Internal evidence.** The plotted curves equal Eqs. (12), (14), (15) with μ = 1.5 and κkT_H = 9.34e-9 J to about 0.1% (reviewer's numerical check), although neither value is given for this figure. Data scatter about the curves by a factor of about 1.3 to 1.5 (rms), more in the tails; no error bars. One temperature ratio.

**Literature.** None.

**Alternatives.** μ = 2 fits nearly as well (C-01), so agreement does not single out the non-Gaussian model.

**Standard practice.** A goodness-of-fit measure and more than one ratio would be good to have (P-2).

**Strongest reading.** At r = 0.87 the model describes the shapes of the heat and work histograms.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** At r = 0.87 the curves follow the histograms over about a decade and a half, with some excess in the far Q_L tail.

### C-06: Range of the efficiency

**Claim (verbatim).** "Consequently, the efficiency is itself a strongly fluctuating quantity that can take values between −∞ and +∞." (p. 5)

**Internal evidence.** Eq. (16) is λ/(1−λ) minus a non-negative term.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** η lies in (−∞, λ/(1−λ)].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (16); paper: p. 5, following paragraph
- **Would settle it:** Correct the sentence.
- **Summary:** U_H/U_L ≥ 0, so η ≤ λ/(1−λ), as the next paragraph says.

### C-07: Efficiency density formula

**Claim (verbatim).** "From Eq. (16), we obtain p(η) = (1−λ)/λ² ∫ y p_L(y) p_H[(1 − (1−λ)/λ η) y/λ²] dy." (p. 5, Eq. (17))

**Internal evidence.** With y = E_L and E_H = (y/λ²)(1 − (1−λ)η/λ), |dE_H/dη| = y(1−λ)/λ³. Integrating the printed expression over η < λ/(1−λ) gives λ.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** A normalization check (P-11).

**Strongest reading.** The argument of p_H is right; the prefactor needs a further 1/λ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (16), (17)
- **Would settle it:** Correct the prefactor.
- **Summary:** The Jacobian is (1−λ)/λ³; as printed the density integrates to λ = 0.5.

### C-08: Plotted efficiency curve

**Claim (verbatim).** "The resulting efficiency distribution is compared with the experimental data in Fig. 5b." (p. 5, Fig. 5b)

**Internal evidence.** Using the μ = 1.5 and r = 0.87 that reproduce the Fig. 5a curves, the correct density p(η) = 4 p_z(4(1−η)), with p_z the density of E_H/E_L, was computed. The plotted line divided by it is 1.44 at η = −1.9, 1.32 at −1, 1.09 at 0, 0.87 at 0.5 and 0.65 at 0.8. No μ between 1 and 2.6 removes the mismatch. The line is close in shape to p_z(c(1−η)) with c between about 0.6 and 1, equivalent to kT_L/kT_H of about 3.5 to 6 instead of 0.87, as if λ factors had been lost. Eq. (17) as printed has the shape of the correct result at half its height, so the line is not Eq. (17) either. The data agree with the correct density somewhat better than with the plotted line (rms of ln ratio 0.28 against 0.33; data/correct 0.8 to 1.6, data/line 0.6 to 1.7).

**Literature.** None.

**Alternatives.** Another binning or a different normalization would change the height, not the dependence on η.

**Standard practice.** Plot the stated formula (P-6). This claim is marked not headline: the headline statement about efficiency is C-09, which is judged separately.

**Strongest reading.** The data fall off towards negative η roughly as a model of this family predicts. A corrected line may well agree; the figure as published does not test the stated model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; paper: Eqs. (16), (17)
- **Would settle it:** Replot Fig. 5b from Eq. (17) with the corrected prefactor and stated μ and r.
- **Summary:** The solid line is not the distribution of Eq. (16) at λ = 0.5; its shape differs by up to about 40%.

### C-09: Efficiency reproduced without adjustable parameters

**Claim (verbatim).** "In particular, the experimentally measured distribution of single-cycle efficiencies is quantitatively reproduced without adjustable parameters." (p. 6, conclusion)

**Internal evidence.** Eight binned points at one ratio, no error bars. Points differ from the correct density by up to about 50%. If the roughly 2.7e3 cycles inferred for Fig. 5a apply, counting errors are about 3–18% per bin, so some departures are several errors. The efficiency density depends only on kT_L/kT_H, λ and μ, and p. 5 quotes μ ≈ 1.5 from the literature, so "no adjustable parameters" is plausible, but the paper does not say which μ was used.

**Literature.** μ from the literature is not uniform (C-02).

**Alternatives.** A Gaussian model does about as well (C-01).

**Standard practice.** Stated parameters and a goodness-of-fit (P-2, P-12).

**Strongest reading.** At r = 0.87 the efficiency histogram agrees with a two-bath ratio model to within tens of per cent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; paper: p. 5
- **Would settle it:** State μ and how it was obtained; report a goodness-of-fit with counting errors.
- **Summary:** Rough agreement only, at one ratio, against a line that is not the stated model, with μ for the figure unstated and no uncertainties.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-08, C-09
- Registry changes made in this phase: none
