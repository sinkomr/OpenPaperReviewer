# Group C

### C-01: signal vanishes without self-energy

**Check.** In Eq. (1) the bracket is 1/(x+iΓ) − 1/(x−Σ+iΓ), which is zero for Σ = 0; this is a property of the model (bosonic excitons, interaction as the only nonlinearity). Other nonlinearities such as phase-space filling are not in it. Eq. (1) has the form of the rephasing response derived in [41] [C-003]. The exponent e^{iT(Em−En)} lacks 1/ħ (cosmetic, P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1); C-003
- **Summary:** Follows algebraically from Eq. (1).

### C-02: low-density two-body self-energy

**Claim (verbatim).** "At the exciton densities in our experiment [38], the interaction self energy is to a good approximation given by Σmn (ω) = V1 Tmn (ω)" (p. 3)

**Internal evidence.** Asserted; the densities and derivation are referred to [38], which was not supplied. With the paper's Eqs. (2) and fitted a0 = 1 nm, the intra-state scattering lengths are a ≈ 38, 70, 116, 177 nm for n = 4 to 7. The model puts the whole 1/V = 10¹⁵ cm⁻³ into every pair, which gives n a³ = 0.055, 0.35, 1.6 and 5.6. The paper's own oscillator-strength law μn² ∼ (n²−1)/n⁵ (p. 3) puts far fewer excitons into high n: shared over n = 3–7 in those proportions (an estimate of this review that ignores the laser spectrum), n a³ is about 0.01, 0.04, 0.11 and 0.26.

**Literature.** Extrapolating the blockade volume of Kazimierczuk et al., about 3×10⁻⁷ n⁷ µm³ (their theory line in Fig. S4, measured for n = 12–24 with narrowband cw light) [C-001], gives n·V_b ≈ 5, 23, 84 and 250 at 10³ µm⁻³ total density; per-state shares and the broader lines here reduce these. [41] derives the form for a single exciton species [C-003].

**Alternatives.** With per-state densities the gas parameter is below about 0.3 and the approximation may well be adequate; with the density as the model uses it, n = 6–7 are outside the dilute limit. The main text does not say which applies. In a re-evaluation of Eq. (1), lowering 1/V tenfold changes the simulated peak ratios only slightly (below/above 0.73, 0.84, 0.94 against 0.74, 0.85, 0.95), so the comparison with Fig. 2 does not depend on it.

**Standard practice.** A power series showing χ(3) scaling, and an estimate of na³ per state (P-9, P-12).

**Strongest reading.** The T-matrix form is a reasonable leading-order model; its stated justification cannot be judged without the supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (2)–(4), p. 3; C-001
- **Would settle it:** The Supplemental Material, per-state densities with na³, and the signal against power.
- **Summary:** The justification is in unsupplied material; per-state densities decide whether the gas is dilute.

### C-03: C6 scaling from [22]

**Check.** Heckötter et al. give C6 from second-order perturbation theory as ∝ n⁷n′⁴ or n⁴n′⁷, which is the limit of m⁴n⁴/(m⁻³+n⁻³), and report measurements following the n⁷ branch [C-004]. The attribution holds; the full symmetric form is a theory estimate that the measurements test in one branch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The cited work supports the scaling.

### C-04: 1/n scaling of widths

**Check.** The plotted homogeneous widths (0.35, 0.27, 0.21, 0.14 meV) fit n^(−1.6); 1/n would give Γ7/Γ4 = 0.57 against 0.40 (about ±0.1) measured (P-7). It is a usable model input, not a measured law. The fitted Γ0 = 1 meV gives Γ4 = 0.25 meV, matching the measured 4P cross-diagonal width only under the model's own line shape (see D-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), p. 3
- **Would settle it:** A stated fit of the exponent with uncertainty.
- **Summary:** 1/n is a rough approximation; the data fall faster.

### C-05: model reproduces the main features

**Claim (verbatim).** "Our theoretical model accounting solely for coherent exciton-exciton interactions reproduces the main spectral features" (abstract; p. 4)

**Internal evidence.** This review evaluated Eq. (1) with the stated parameters and reproduced Fig. 3 (4P-absorption row 1.0, 0.85, 0.71, 0.62). Peak positions are inputs (E_n from experiment). Compared with Fig. 2 (absorption/emission): above the diagonal the model gives 4/6 = 0.71, 4/7 = 0.62, 5/7 = 0.53 where the data are below 0.05; 4/5 = 0.85 against 0.45; the 7P diagonal is 0.42 against 0.15. The model's below/above ratios are 0.74, 0.85, 0.95 for 4/5, 5/6, 6/7, against about 1.7, 2.6 and at least 1.8: the asymmetry has the opposite sense.

**Literature.** Not needed beyond [41] [C-003].

**Alternatives.** Cross-peaks at all n–m intersections follow from any model in which all states interact, so their presence is weak discrimination.

**Standard practice.** A quantitative comparison (difference map or peak table) would be expected, and the effect of the laser spectrum, only mimicked by truncating n, could be included (P-6).

**Strongest reading.** A coherent-interaction model produces cross-peaks on both sides and vertical tails; it does not reproduce which peaks are absent, their relative strengths or the asymmetry. The paper states the missing peaks and asymmetry, but still calls the reproduction close.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3; Eq. (1)
- **Would settle it:** A peak-by-peak amplitude table for experiment and model, with the measured pulse spectrum in the model.
- **Summary:** Only presence of cross-peaks and tails is reproduced; amplitudes differ widely.

### C-06: cross-peaks predominantly coherent

**Claim (verbatim).** "This strongly supports our claim that the observed off-diagonal signals appearing on both sides of the diagonal predominantly originate from coherent processes." (p. 4)

**Internal evidence.** The argument is that a coherent-only model yields cross-peaks resembling the data. As shown in C-05, it predicts strong above-diagonal peaks that are absent and less signal below than above.

**Literature.** Not needed.

**Alternatives.** A model that predicts peaks which are not seen cannot by that agreement fix what fraction of the observed peaks it explains. Below the diagonal about half of the signal is not accounted for if the above-diagonal level is the coherent part (B-08).

**Standard practice.** A waiting-time series is the usual way to apportion coherent and incoherent parts (P-10).

**Strongest reading.** A coherent contribution on both sides is plausible, and the 5 K uphill argument (B-06) supports it above the diagonal; 'predominantly', on both sides, is not quantified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** Cross-peak amplitudes against T, decomposed into beating, constant and rising parts.
- **Summary:** The mismatched simulation cannot establish predominance.

### C-07: deviations point to inelastic scattering

**Claim (verbatim).** "deviations point toward additional inelastic scattering processes." (abstract; p. 4; Summary)

**Internal evidence.** No inelastic process is calculated or measured. The abstract says 'point toward', p. 4 'strongly suggests a contribution' with phonon relaxation as another candidate, and the Summary says the discrepancies 'are attributed to nonradiative processes'.

**Literature.** Phonon-assisted transfer gives asymmetry in MoSe2 [C-006], over picoseconds.

**Alternatives.** The model's own inputs do not readily remove the mismatch: in a re-evaluation of Eq. (1), changing a0 or Λ0⁻¹ tenfold either way, or lowering 1/V tenfold, keeps the 4/5 and 5/6 below/above ratios below 1 (6/7 reaches 1.13 in one case). Only a hundredfold higher 1/V gives 2.2 for 4/5, and that exceeds the all-absorbed bound of A-03. This supports the view that something is missing from the model. Untested candidates besides inelastic scattering are the omitted pulse spectrum, phase-space filling, pulse overlap, reabsorption and terms beyond the dilute limit.

**Standard practice.** Testing needs a model with the process included, or a density series (P-4).

**Strongest reading.** The elastic model as specified is incomplete; inelastic scattering is one candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Eq. (1)
- **Would settle it:** A power series of the below/above ratio, which should rise with density for exciton–exciton inelastic collisions.
- **Summary:** The mismatch shows the model is incomplete, not which process is missing.

### C-08: stripes from coherent interactions

**Check.** Re-evaluating Eq. (1) gives the tails of Fig. 3. With Σ approaching a constant at large detuning, the emission bracket falls as Σ/ω3² and the absorption factor as 1/ω1, as stated. The claim is only that coherent interactions can produce stripes, not that they produce the measured ones; [44] could not be read [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1); Fig. 3
- **Summary:** The model does produce such tails.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
