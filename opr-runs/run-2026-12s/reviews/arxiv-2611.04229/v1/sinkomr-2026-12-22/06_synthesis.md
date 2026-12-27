# Review of "Thermally enhanced magnon-phonon resonance in van der Waals antiferromagnet FePS3"

| | |
|---|---|
| Paper | arXiv:2611.04229v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows the field-tuned avoided crossing between a magnon and a phonon near 108 cm-1 in FePS3 from 2 to 90 K. The measurement supports its core result: the minimum gap stays near 5.6 cm-1 up to 70 K while the magnon softens toward the phonon, so zero-field mixing grows. It does not show what happens near the Néel temperature, and it does not show that this explains the terahertz-driven metastable state; that link, stated in the abstract as the "crucial key", is the most serious problem. The supplement also repeats one raw-data panel under two temperatures.

**In plain language.** In this magnet, a spin wave and a lattice vibration mix with each other. Warming brings their energies closer, so they mix more, up to about three quarters of the way to the temperature where magnetic order disappears. The claim that this explains a separate laser-pulse experiment has not been tested.

## 2. What the paper establishes

- A resolved magnon-phonon avoided crossing at 2 K with g about 2.8 cm-1, consistent with earlier work (B-01, B-02, B-03).
- An avoided crossing visible from 2 to 70 K, with weaker evidence at 80-90 K (C-01).
- A roughly constant gap from 2 to 70 K (C-03).
- A falling zero-field splitting and resonance field, driven mainly by magnon softening (C-05, D-04), and a rising zero-field mixing fraction (D-05).
- Also supported: sample characterization (A-01, A-02) and the spin-wave algebra (D-01).

Dense sampling in field and temperature and publication of raw spectra are strengths of the measurement. A refit done for this review with both magnon branches gives nearly the same g at 2 and 70 K.

## 3. Main problems

### 3.1 Critical

#### I-1: The terahertz connection is asserted, not shown (E-03, E-04)

No calculation or measurement connects the equilibrium detuning to the metastable state. The cited experiment attributes that state to a nonlinearly driven 3.27 THz phonon that modulates exchange, with critical fluctuations giving the divergence at 118 K [C-001]; it notes that the driven modes are hybridized, but its mechanism does not use the mixing measured here. The paper's data end at 90 K, and it says the two experiments probe different regimes. Resolution: a model or experiment in which changing the detuning changes the lifetime, or removal of "crucial key".

### 3.2 Major

#### I-2: Statements reach beyond the temperatures measured (C-04, E-01)

The abstract says the coupling stays robust and that hybridization is enhanced near the transition. The paper's own g falls from 2.8 to 2.0 cm-1 between 70 and 90 K (on scattered data), and no magnon is resolved at 100 K or above. Established form: constant gap 2-70 K; mixing from about 4 % to 7 % (about 11 % at 90 K). Resolution: state the range, or measure between 90 and 120 K.

## 4. Minor and cosmetic points

- The 70 K raw spectra are not shown (C-02): Figs. S10 (60 K) and S11 (70 K) place one image, whose peak positions match the 60 K values in Fig. 3a. The 70 K points in Figs. 3a and 4a are distinct, so this is a wrong panel as far as the paper shows. Supply the 70 K series.
- "Counterintuitive" is not established (E-02): a magnon lying above a nearly fixed phonon and softening on warming [C-006, C-002] must approach it, and line broadening does not predict mode energies.
- The lifetime in the abstract should be about 2.5 ms, not 5 ms (F-01); the THz field is about 300 kV/cm, not "500 MV/cm" (F-02) [C-001].
- A preprint posted five days earlier studied the same question and found g decreasing; it should be cited and compared (F-03) [C-002].
- Delta0 has two definitions; eta uses the hybrid splitting, not the bare detuning (C-06).
- Fig. 4a dashed lines do not show the bare modes of Fig. 4b (D-03).
- Fits shown only at 70 K; M- coupling omitted (D-02). No uncertainties or linewidths (B-04, C-07).
- Table 1 cannot be recomputed (F-05); "widely used" is thinly referenced (F-04); the prediction of larger hybridization elsewhere is not supported (F-06); the platform statement goes beyond one material (E-05).
- Room-temperature agreement with Ref. 2 not checked numerically (A-03).
- Conclusion sentence "coupling strength detuning progressively decreases" is garbled (F-07). Ref. 28 has given and family names swapped. Fig. 2 caption "P+" should be "P"; Eq. S1 sum index "i=4" should be "i=1".

## 6. References

Ref. 13 and Ref. 15 support their use. Ref. 10 supports the existence of the state and its temperature trend but not the field or lifetime values quoted. The uncited preprint arXiv:2610.40968 disagrees on g(T).

## 7. Methods

Sound: dense field and temperature sampling, raw spectra, standard characterization, and a model whose main conclusion survives adding the second magnon branch. Gaps: no uncertainties, linewidths, resolution, heating check or replicate count; one duplicated panel; data only on request.

## 8. What would settle the open questions

1. (Resolves I-1) A test linking detuning to the THz state, such as lifetime against field or pressure, or a calculation.
2. The correct 70 K raw series.
3. Positions, widths and uncertainties at all temperatures and a global three-mode fit, to compare with arXiv:2610.40968.
4. Measurements or another probe between 90 and 120 K.
5. Inputs for Table 1.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: avoided crossing over a wide temperature range | established |
| C-04: coupling robust with temperature | established in part |
| C-05: detuning and resonance field fall | established |
| D-04: resonance approached through bare energies | established |
| E-01: hybridization enhanced near TN | established in part |
| E-03: key to the THz-driven states | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stoichiometry | 1 | Supported | - | Medium |
| A-02 | Neel temperature and easy axis | 1 | Supported | - | High |
| A-03 | Room-temperature Raman agreement | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Mode assignment at 2 K | 1 | Supported | - | High |
| B-02 | Avoided crossing at 2 K | 1 | Supported | - | High |
| B-03 | Coupling at base temperature | 2 | Supported | - | High |
| B-04 | Voigt fit quality | 1 | Partially Supported | Minor | Medium |
| C-01 | Avoided crossing over a wide range | 2 | Supported | - | High |
| C-02 | Raw spectra at 70 K | 1 | Contradicted | Minor | High |
| C-03 | Gap unchanged to 70 K | 2 | Supported | - | Medium |
| C-04 | Robust coupling (abstract) | 2 | Partially Supported | Major | High |
| C-05 | Detuning and resonance field fall | 2 | Supported | - | High |
| C-06 | Coupling-to-detuning ratio | 2 | Partially Supported | Minor | High |
| C-07 | Strong interaction survives | 2 | Partially Supported | Minor | Medium |
| D-01 | Spin-wave magnon energies | 1 | Supported | - | Medium |
| D-02 | Fit reproduces all temperatures | 2 | Partially Supported | Minor | Medium |
| D-03 | Uncoupled modes in Fig. 4a | 1 | Contradicted | Minor | High |
| D-04 | Resonance approached through bare energies | 2 | Supported | - | High |
| D-05 | Mixing fraction rises | 2 | Supported | - | High |
| E-01 | Enhanced hybridization near TN | 2 | Partially Supported | Major | High |
| E-02 | Counterintuitive evolution | 2 | Unsupported | Minor | Medium |
| E-03 | Key to THz states | 3 | Unsupported | Critical | High |
| E-04 | Favorable spectroscopic condition | 3 | Unsupported | Major | Medium |
| E-05 | Platform significance | 1 | Partially Supported | Minor | Medium |
| F-01 | THz lifetime value | 1 | Contradicted | Minor | High |
| F-02 | THz field value | 1 | Contradicted | Minor | High |
| F-03 | Temperature evolution unexplored | 2 | Contradicted | Minor | High |
| F-04 | Alpha as coupling measure | 1 | Partially Supported | Minor | Medium |
| F-05 | Table 1 values | 1 | Cannot Evaluate | Minor | Medium |
| F-06 | Gigantic hybridization elsewhere | 3 | Unsupported | Minor | High |
| F-07 | Conclusion wording | 1 | Contradicted | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ilyas et al. 2024 | full_text | corrected |
| C-002 | Krajewska et al. 2026 (preprint) | full_text | confirmed |
| C-003 | Vaclavkova et al. 2021 | full_text | confirmed |
| C-004 | Zhang et al. 2021 (preprint) | full_text | confirmed |
| C-005 | Liu et al. 2021 | abstract | confirmed |
| C-006 | McCreary et al. 2020 | abstract | corrected |
| C-007 | Lee et al. 2016 | full_text | unverified |
| C-008 | Oh et al. 2016 | full_text | confirmed |
| C-009 | Toyoshima et al. 2009 | abstract | confirmed |
| C-010 | Pasternak et al. 2001 | abstract | confirmed |
| C-011 | Sun et al. 2022 | metadata | unverified |
| C-012 | Kim et al. 2019 | metadata | unverified |
| C-013 | Haines et al. 2018 | metadata | unverified |
| C-014 | Coak et al. 2021 | metadata | unverified |
| C-015 | Kapeghian et al. 2024 | metadata | unverified |

## Appendix C: Limits of this review

- Numerical data were not available; values were read from figures, with the stated reading uncertainties, and the refit uses them.
- Ref. 15 was read as abstract only; Ref. 25 and most Table 1 sources were not opened; the room-temperature values of Ref. 2 were not compared.
- Background references without identifiers were not record-checked; C-011 to C-015 were checked as records only, and no verdict rests on them.
- Core checklist benchmarks were not re-opened in this run; they guide the questions and no verdict rests on them.
