# Group E: Recombination coefficients and comparison with the literature

Re-read: Sec. II D, III C (p. 6), III E (pp. 8-9); Table II; SM Sec. III B; SM Figs. S2-S7. Reference files written first: `04_references/ref_21.md`, `ref_32.md`, `ref_24.md`.

### E-01: B and C determined from a fluence series 12.5-50 µJ/cm²

**Claim (verbatim).** "we determine B and C using a set of transient optical measurements over which the fluence is varied from 12.5 to 50 µJ · cm−2." (Sec. III C, p. 6)

**Internal evidence.** The paper and SM show only two transient data sets: 233 nm at 50 µJ/cm² (Figs. 3, 5; SM Figs. S2-S4) and 355 nm at 21 µJ/cm² (SM Figs. S5-S7). No data at 12.5 µJ/cm², or at any second fluence on the same film, appear anywhere. On p. 6 the text describes the uncertainty as coming from "the range of values that still reproduce the measured kinetics of both films", i.e. two data sets. SM III B states that decoupling the recombination coefficients "would require a global fit for multiple data sets, which is beyond the scope of this initial study". The description of how B and C were determined is therefore not consistent with what the paper shows (P-14, P-19).

**Literature / Alternatives.** Not applicable.

**Standard practice.** Rate constants of different order are separated by the density dependence of the kinetics on one sample, over a range wide enough that the BN and CN² terms trade places (P-26, P-29). Here N* = B/C ≈ 9e17 cm⁻³ lies inside a factor-of-four fluence window.

**Strongest reading.** B and C were chosen so that the model reproduces two data sets at different thickness and fluence.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III C p. 6; SM Sec. III B; SM Figs. S2-S7
- **Would settle it:** the fluence-dependent kinetics (12.5-50 µJ/cm²) for each film, with the global fit that yields B and C.

### E-02: B = (1.3 ± 0.5) × 10⁻⁹ cm³/s, C = (1.5 ± 0.5) × 10⁻²⁷ cm⁶/s

**Claim (verbatim).** "we extract recombination coefficients of B = (1.3 ± 0.5) × 10−9 cm3 s−1 and C = (1.5 ± 0.5) × 10−27 cm6 s−1" (Conclusions, p. 9; Table II)

**Internal evidence.** With these values and everything else fixed, the model reproduces the two data sets to the extent described in D-09. The ± ranges are "estimated from the range of values that still reproduce the measured kinetics" (p. 6). There is no objective function, no covariance and no joint B-C region (P-32, P-37). Several fixed choices act on the same observable, the decay of ΔεDS: the density calibration (floated ±10% in SM Figs. S4/S7), the imposed CS(t) (D-03), and the imposed D(t), which moves carriers between high- and low-recombination regions (C-06). The 355 nm film's free-carrier peaks are overestimated by ~30-40% (D-09). That points to a calibration or model offset, which would bias B and C. I recomputed the average initial densities. For 50 µJ/cm² at 2.384 eV, the photon fluence is 1.31e14 cm⁻². An absorbed fraction of ~0.59 at 520 nm (Fig. 2a) over 233 nm gives 3.3e18 cm⁻³, matching the paper. The 355 nm value of 8.6e17 cm⁻³ at 21 µJ/cm² requires an absorbed fraction of ~0.56, which is plausible.

**Literature.** Esser et al. [C-001] and Scholz et al. [C-004] report different orders in other density regimes (E-05, E-06).

**Alternatives.** A pure third-order model with a different C, or a pure second-order model with a different B, has not been excluded (P-35). Nor has a different B-C pair compensated by the N-scaling.

**Standard practice.** Global fit across fluences with a stated objective, and uncertainties from the fit including calibration (P-4, P-37).

**Strongest reading.** Within the model's fixed assumptions, these B and C values are compatible with the kinetics of two films. Their uniqueness and the stated uncertainties are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Table II; Sec. III C p. 6; SM Sec. III B; SM Fig. S6
- **Would settle it:** a global fit over a fluence series per film, with the B-C correlation and fits of second-only and third-only models for comparison.

### E-03: Crossover density N* = B/C ≈ 9 × 10¹⁷ cm⁻³

**Claim (verbatim).** "second-order free carrier recombination with B = (1.3 ± 0.5) × 10−9 cm3 s−1 contributes comparably to third-order Auger recombination, and it dominates the decay kinetics once the carrier density falls below N∗ = B/C ≈ 9 × 1017 cm−3." (Sec. III E, p. 9)

**Internal evidence.** The arithmetic is right: 1.3e-9/1.5e-27 = 8.7e17 cm⁻³. At ⟨N0⟩ ≈ 8.6e17 the two terms are equal by construction. The stated uncertainties allow N* from 0.8e-9/2.0e-27 = 4e17 to 1.8e-9/1.0e-27 = 1.8e18 cm⁻³, and the paper does not give that range.

**Strongest reading.** Given Table II, the crossover is at ~0.4-1.8 × 10¹⁸ cm⁻³.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Table II; Sec. III E p. 9
- **Would settle it:** the joint B-C uncertainty region.

### E-04: Dominant order depends on injected density

**Claim (verbatim).** "Our model retains both the second- and third-order terms and shows that, in the density range studied here, the dominant recombination order depends on the injected carrier density." (Sec. III E, p. 9)

**Internal evidence.** Any model with both a BN and a CN² term has a density-dependent dominant order. The substantive content is that the data require both terms, with N* inside the studied range. That is not tested. No fit with B = 0 or C = 0 is shown (P-35), and B and C were not fixed by a density series (E-01).

**Literature.** Esser [C-001] found a quadratic process above 5e18 cm⁻³. Scholz [C-004] identified third order. Their density regimes differ from this paper's (E-05, E-06).

**Alternatives.** A single-order process plus density calibration offsets may reproduce two data sets equally well.

**Standard practice.** Nested-model comparison over a density range (P-6, P-35).

**Strongest reading.** In the model as parametrized, second- and third-order terms are comparable at the densities used.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. III E p. 9; SM Sec. III B; C-001; C-004
- **Would settle it:** fits of the fluence series with B only, C only and both, with a model-selection criterion.

### E-05: Comparison with Esser's B

**Claim (verbatim).** "Our value of B is lower than the reported value by Esser et al. of (6 ± 0.5) × 10−9 cm3 s−1 [21, 31, 32], whose fit was constrained to early delay times of less than ∼ 20 ps." (Sec. III E, p. 9)

**Internal evidence.** If Esser's value is 6 × 10⁻⁹, then 1.3 × 10⁻⁹ is lower.

**Literature.** Only abstracts could be read (publisher full texts refused access). Esser et al. 1990 [C-001] identify "a quadratic, nonradiative recombination process ... for excitation levels above 5×10^18 cm−3 in a-Si:H" but give no value in the abstract. Esser et al. 1993 JAP [C-002] studied densities "from 10^18 up to 10^20 cm−3, and on a timescale of up to 200 ps". Neither the value (6 ± 0.5) × 10⁻⁹ nor a fit window of < 20 ps can be confirmed. The abstract of Esser et al. 1993 PRB [C-003] concerns the first ~100 fs, "where recombination and trapping can be neglected", and gives no B. The 200 ps measurement range in [C-002] shows that this fit window needs checking.

**Strongest reading.** Cannot be judged from the abstracts.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001; C-002; C-003
- **Would settle it:** the full texts of [21], [31], [32], to read Esser's B value and the delay range of the fit.

### E-06: Scholz's third-order constant, 65 times lower

**Check.** Scholz et al.'s abstract [C-004] reports "Auger-type third-order recombination with the rate constant k3 = (2.3 ± 0.6) × 10–29 cm6 s–1", in contrast to the earlier bimolecular assignment. The ratio 1.5e-27/2.3e-29 = 65.2 agrees. The density range 10¹⁹-10²⁰ cm⁻³ is not in the abstract and was not checked.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: Evolving CS avoids overestimating decay rates

**Claim (verbatim).** "In our model, evolving the Smith parameter (CS ) to account for the effect of carrier localization captures the essential physics of cooling and avoids overestimation of decay rates." (Sec. III E, p. 8)

**Internal evidence.** No fit with constant CS (= 0) is shown. So the paper does not show that B or C would come out higher without the evolving CS, or by how much. The CS(t) actually used is not what the text describes (D-03).

**Alternatives.** The lower B relative to Esser may instead come from the different density regime, from the inclusion of C, or from sample differences.

**Standard practice.** One shows that the same data, analysed with constant CS, yield larger rate constants (P-6, P-35).

**Strongest reading.** Plausible in principle: a decreasing free-carrier response from localization would otherwise be read as recombination. Not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III E p. 8; SM Sec. III A
- **Would settle it:** B and C refitted with CS fixed at 0, compared with the evolving-CS fit.

### E-08: Addresses long-standing uncertainties on order and rate

**Claim (verbatim).** "This addresses long-standing uncertainties concerning the dominant order and rate of recombination in a-Si:H films." (Abstract)

**Internal evidence.** The basis is E-02 and E-04, which are established only in narrower form, and E-01, which is unsupported. The paper's densities (spatial averages 0.86-3.3 × 10¹⁸ cm⁻³, surface ~7 × 10¹⁸) lie below Scholz's (stated 10¹⁹-10²⁰) and at the bottom of Esser's (> 5 × 10¹⁸ for the quadratic regime [C-001]). The earlier results are therefore not re-tested in their own regimes. The paper's C is 65 times Scholz's. Applied at 10¹⁹-10²⁰ cm⁻³, it would give CN² = 1.5e11 to 1.5e13 s⁻¹ (lifetimes ~7 ps to ~70 fs). The paper does not reconcile this with Scholz's observation, so the disagreement on the rate is not resolved.

**Alternatives.** Differences between samples and density regimes could account for the literature spread. The paper does not test this.

**Standard practice.** Evidence in proportion to a claim of resolving a literature disagreement (P-11, P-42).

**Strongest reading.** In the weak sense of "addresses", the claim holds. The paper contributes a model-dependent estimate of B and C near 10¹⁸ cm⁻³, in which both orders contribute, and so engages the question of order and rate. In the strong sense of resolving the earlier disagreement, it does not.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02, E-04
- **Basis:** paper: Sec. III E p. 9; Table II; C-001; C-004
- **Would settle it:** measurements on the same films extended to 10¹⁹-10²⁰ cm⁻³, analysed with the same model, compared with Esser's and Scholz's kinetics.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02 (C-03, C-07, F-03, F-04)
- Registry changes made in this phase: none (E-08 verdict revised in Phase 7, see 07_verification.md)
