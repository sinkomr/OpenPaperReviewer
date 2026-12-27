# Review of "Quantifying thermal and driven magnon populations with femtosecond noise correlation spectroscopy"

| | |
|---|---|
| Paper | arXiv:2609.07421, v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses femtosecond noise correlation spectroscopy to record thermal and microwave-driven magnetization correlations in one 2.5 µm Bi:YIG film, models the thermal signal, and converts signals to magnon densities. The measurements themselves are convincing: thermal and driven parts separate cleanly, the spot-size dependence follows the model, and the driven signal is linear in power over several decades. The absolute quantification is weaker than stated. The most important reason is that the thickness-mode factor ψp = 1/2 follows from unnormalised mode profiles; normalised ones give 1, which makes the predicted thermal signal about twice the measured one. The magnon-number axis also disagrees with the paper's own Eq. 4, and the mechanism named for the high-power saturation is not tested: the argument that rules out three-magnon splitting is not shown at the drive field.

**In plain language.** The experiment can "hear" the random jiggling of magnetization in a thin film and the extra motion caused by microwaves. The shapes of the signals make sense. The exact counts of magnetic quanta are probably only good to about a factor of two, and one step in the theory looks wrong. These points can be fixed by re-analysis and a few extra checks.

## 2. What the paper establishes

- Thermal magnetization correlations are resolved in time, with the expected field dependence (A-01, B-01, B-02), and lie below the FMR frequency with a broader spread (B-03, B-04).
- The detection comb factor is measured (A-04).
- Changing the focus changes the k sensitivity and the signal as the spot-weighted model predicts in shape (C-10; C-06, C-07 in part).
- A free-running drive adds a separable coherent signal (D-01, D-02) that is linear in power up to about 10 mW (D-04) and sublinear above (D-05).
- The absorption ridge matches the k = 0 Kittel mode (E-01, E-02, E-03).
- Sound methods: the Gaussian-spot derivation and Eq. 3 are dimensionally consistent, and an independent equipartition estimate reproduces the paper's model value.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Thermal amplitude agreement depends on the thickness-mode factor (C-02, C-04, C-08)

Eq. 13 sums sine profiles that are not normalised to one magnon number per mode. With the profiles normalised (√2 sin), or with the uniform mode of Eq. 7, the factor is 1, not 1/2 (Parseval; unpinned boundary conditions are standard [C-007]). Calculation: C(0) = Msat γ kBT ψp ψf / (2π f · π R0² d) = 30 ψp A²/m² for Msat = 145 kA/m, γ = 1.76e11 rad s⁻¹T⁻¹, T = 300 K, f = 6.3 GHz, R0 = 1.2 µm, d = 2.5 µm, ψf = 0.127. The measured value is about 13 (Fig. 2c): ratio 0.87 for ψp = 0.5 (the paper's Ψ = 0.86) and 0.43 for ψp = 1, or 0.50 with Kittel-mode ellipticity 0.87. With the spot-size uncertainty included (31 % total) this is about 2.2-2.7 standard deviations from 1. The result is sensitive to R0 (C scales as R0⁻²: R0 of about 1.7-1.8 µm would restore agreement, against the quoted 1.2(1) µm), to d and Msat (linear or inverse), and to the calibration constants; it assumes equal occupation of all thickness modes and classical equipartition. It would be falsified by a justified pinned single-mode picture with other modes unoccupied or undetected, though one pinned mode alone gives 0.81, not 0.5. The authors could reply that p8 defines the magnon number by the mid-film amplitude (a sine mode so defined holds only half the angular momentum of n magnons, against Eq. 8), or that imperfect beam overlap and ellipticity lower the measured signal (p9; possible, but unquantified, and it would raise the densities inferred from C). The paper's curves also carry Ψ, so the plotted agreement is not a test, and only one field is compared. Resolve by recomputing with normalised modes and showing unscaled curves at several fields.

#### I-2: Magnon densities are not consistently converted (D-07, D-09, F-01)

The n axis of Fig. 1e gives n = 6.0e17 × C, while Eq. 4 with Table I gives 8.6e17 × C (C in A²/m², n in m⁻³). Eq. 4 omits ψf, so it is low by about eight for thermal data (C ≈ 14 at 154 mT: 1.2e19 by Eq. 4, 9.5e19 m⁻³ with ψf), and the plotted axis reads lower still (8.4e18). Eq. 4 without Ψ, which the paper calls optional, does not match the axis either. The angle axis is correct (D-10). For the uniform driven mode neither ψp nor Ψ applies but ellipticity does, giving about 4.5e17 × C. No density carries an uncertainty and no thermal density is quoted. Only spot-weighted long-wavelength modes are counted, not a total. Driven densities are therefore good to about a factor of two. Resolve with separate, stated conversions and uncertainties.

#### I-3: The cause of the high-power saturation is not shown (D-06, D-08, D-11)

The paper infers four-magnon scattering because three-magnon splitting is "prevented by absence of compatible modes". No dispersion is shown at the drive field (154 mT). Estimates from the paper's own data put the band bottom at about 2.3-2.7 GHz, against half the drive frequency of 2.65 GHz, and the thermal spectrum (Fig. 3c, read by eye) has weight there, so splitting is not excluded and may be allowed. The onset angle is about 1.2e-3 rad. A second-order (four-magnon) Suhl estimate, θc ≈ sqrt(2Δν/νM) with νM ≈ 5.1 GHz [C-003], gives 0.02-0.06 rad for an assumed Δν = 1.5-10 MHz, 20-50 times larger. This is a hypothesis-level objection, at medium confidence: Suhl's paper was not opened and the paper gives no linewidth. Heating and compression in the microwave or detection chain are also untested. The sublinear onset near 10 mW stands. Resolve with the dispersion at 154 mT, a search for signal at half the drive frequency, linewidth and resonance versus power, and a linearity check.

## 4. Minor and cosmetic points

- Calibration C_M for this film not shown; FemNoC access is through a comb filter (A-02).
- Probe heating changes C(0) by about 10 % and is not budgeted (A-05).
- R0 is missing from Table I; 0.86(25) is inconsistent with 25 % of 0.86 (C-05).
- "1.5 GHz above the dispersion minimum" against about 2.5 GHz in Fig. 2b (B-05).
- TetraX inputs unstated; k = 0 frequency 7.38 GHz against 7.69 GHz from the Kittel fit (C-01).
- Ellipticity argument uses the Kittel mode for finite-k thermal modes (C-03).
- Model curves in Fig. 2 include the empirical Ψ (C-06, C-07).
- Fig. 4b is a loose check; one point lies outside the dispersion band (C-09).
- Thermal background constrained tightly only below about 0.3 mW (D-03).
- No magneto-optical response is simulated (F-05); outlook goes beyond the data (F-03).
- Data identifier is "PLACEHOLDER" (F-04).
- Cosmetic: Eq. 12 swaps odd and even j; text cites "Fig. 1c" for the n axis (it is 1e); Fig. 3 caption cites Fig. 1b for the thermal noise (it is 1a); Eq. 8 drops a square after the arrow; repetition rate not stated.

## 6. References

[23] supports the setup calibration and method but not the value of C_M for this film [C-001]. [22] supports the technique description [C-002]. [27] could not be opened [C-006]. Related work not cited: inductive magnon noise spectroscopy on YIG [C-004]. [25] was checked at abstract level: it reports properties of sputtered Bi:YIG films, without a comparison with undoped YIG in the abstract [C-008].

## 7. Methods

Detection transfer function measured (sound, but applied inconsistently to n). Calibration and budget incomplete. Spin-wave model: sound spot weighting, faulty thickness normalisation. Driven analysis: sound decomposition, mechanism untested. Data not yet locatable.

## 8. What would settle the open questions

1. Recompute ψp, Ψ and all theory curves with normalised thickness modes, unscaled, at several fields (smallest set, with item 2, for I-1 and I-2).
2. State separate thermal and driven conversions to n, with uncertainties including R0.
3. Show the dispersion at 154 mT, look for signal at half the drive frequency, measure linewidth and resonance against power, and check chain linearity.
4. Show the C_M calibration for this film.
5. Deposit data, code and TetraX inputs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: fully quantitative measurement of thermal and driven modes | established in part |
| C-08: model reproduces waveform and amplitude | established in part |
| D-04: driven population linear in power | established |
| D-08: nonlinear onset at n ≈ 1e22 m⁻³ | established in part |
| D-09: absolute driven magnon density extracted | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | time-resolution and bandwidth | 1 | Supported | none | High |
| A-02 | calibrated direct access to the correlation function | 2 | Partially Supported | Minor | Medium |
| A-03 | probe spot radius | 1 | Supported | none | Medium |
| A-04 | frequency correction factor | 2 | Supported | none | Medium |
| A-05 | probe heating is unimportant | 2 | Partially Supported | Minor | Medium |
| B-01 | zero-delay peak and oscillatory decay | 1 | Supported | none | High |
| B-02 | field dependence of amplitude and frequency | 1 | Supported | none | High |
| B-03 | thermal spectrum about 1.5 GHz below FMR | 1 | Supported | none | High |
| B-04 | FMR line narrower than thermal background | 1 | Supported | none | Medium |
| B-05 | k ≈ 0 modes lie about 1.5 GHz above the dispersion minimum | 2 | Partially Supported | Minor | Medium |
| C-01 | TetraX dispersion for this sample | 1 | Partially Supported | Minor | Medium |
| C-02 | thickness-mode factor ψp = 1/2 | 2 | Contradicted | Major | High |
| C-03 | ellipticity explains Ψ | 2 | Unsupported | Minor | Medium |
| C-04 | model predicts thermal amplitude within uncertainty | 2 | Unsupported | Major | High |
| C-05 | 25 % amplitude uncertainty | 2 | Partially Supported | Minor | High |
| C-06 | z dependence of C(0) matches the model | 2 | Partially Supported | Minor | High |
| C-07 | z-resolved spectra match the model | 2 | Partially Supported | Minor | High |
| C-08 | waveform and amplitude reproduced under different conditions | 2 | Partially Supported | Major | High |
| C-09 | dispersion outline recovered from data | 2 | Partially Supported | Minor | Medium |
| C-10 | spot size tunes k sensitivity | 1 | Supported | none | High |
| D-01 | small driven signal at -20 dBm | 1 | Supported | none | High |
| D-02 | decomposition into thermal and driven parts | 1 | Supported | none | High |
| D-03 | thermal background unaffected in the linear regime | 2 | Partially Supported | Minor | High |
| D-04 | linear scaling with power | 1 | Supported | none | High |
| D-05 | sublinear scaling above threshold | 1 | Supported | none | High |
| D-06 | four-magnon scattering as saturation mechanism | 2 | Unsupported | Major | Medium |
| D-07 | n axis of Fig. 1e (magnon number) | 2 | Contradicted | Major | High |
| D-08 | nonlinear onset at n ≈ 1e22 | 2 | Partially Supported | Major | Medium |
| D-09 | absolute driven magnon density | 2 | Partially Supported | Major | Medium |
| D-10 | conversion of C(0) to cone angle | 1 | Supported | none | Medium |
| D-11 | three-magnon scattering excluded | 2 | Unsupported | Major | Medium |
| E-01 | absorption coincides with C(0) increase | 1 | Supported | none | High |
| E-02 | resonance is the uniform mode | 1 | Supported | none | High |
| E-03 | fitted γ and Meff | 1 | Supported | none | Medium |
| F-01 | fully quantitative measurement of thermal and driven modes | 3 | Partially Supported | Major | High |
| F-02 | novelty of time-domain population measurement | 2 | Supported | none | Low |
| F-03 | outlook to tomography and other systems | 2 | Partially Supported | Minor | Low |
| F-04 | data availability | 1 | Unsupported | Minor | High |
| F-05 | modelling includes band structure, magneto-optical response and spot | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Weiss et al., Phys. Rev. Applied (2025), preprint | full_text | confirmed |
| C-002 | Weiss et al., Rev. Sci. Instrum. (2024), preprint | full_text | confirmed |
| C-003 | de Loubens et al., cond-mat/0405301 | full_text | confirmed |
| C-004 | Siegl et al., arXiv:2404.17327 | full_text | confirmed |
| C-005 | Wittrock et al., arXiv:2504.20958 | full_text | corrected |
| C-006 | Suhl (1957) | metadata | unverified |
| C-007 | Harms and Duine, arXiv:2109.10597 | full_text | confirmed |
| C-008 | Yang et al., Rare Metals (2006) | abstract | confirmed |

## Appendix C: Limits of this review

Raw data, code and simulation inputs were not available. Values from plots carry reading errors of a few percent. Sources were read in the relevant passages only, mostly as preprints. Suhl (1957), Stancil and Prabhakar, the TetraX papers and most background references were not opened. The band bottom at 154 mT is the reviewer's estimate, not a simulation. The novelty check was a limited search. The Suhl-threshold comparison uses an assumed relaxation rate.
