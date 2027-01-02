# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: low-field magnetotransport (ρxx, ρxy) in gated Hall bars; multi-band Boltzmann fitting; temperature power-law analysis. Ad hoc items were written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and enough analysis detail available to repeat the results? | C-AVAILABILITY | data statement, Sec. V |
| P-2 | Do fitted and derived quantities carry uncertainties, carried into exponents and A? | C-UNCERTAINTY | Figs. 3b, 5; A |
| P-3 | Is there a control or null where the interaction effect should be absent? | C-CONTROLS | Sec. IV |
| P-4 | Are ordinary alternatives (two carriers without interaction, phonons, thermal redistribution) tested? | C-CONTROLS | Secs. IV–VI |
| P-5 | Are processing steps (subtractions, reference temperature, symmetrization) stated and robust? | C-PROCESSING | Figs. 3, 5 |
| P-6 | Is the evidence in proportion to each headline claim, and do conclusions match results? | C-EVIDENCE | Abstract, Sec. VI |
| P-7 | Do text, captions, figures, equations and deposit give the same values and samples? | C-CONSISTENCY | whole paper |
| P-8 | Are the number of devices and repeatability stated and adequate? | C-STATISTICS | Figs. 2, 4 |
| P-9 | Is the Hall ratio computed from antisymmetrized data against 1/Pe with the gate-derived density? | ad hoc: magnetotransport (benchmark: Zaremba, Phys. Rev. B 45, 14143 (1992); unverified judgement) | Sec. IV |
| P-10 | Does the multi-band expression reduce to independent bands when interband terms vanish? | ad hoc: multi-band transport (unverified judgement: algebraic limit) | Eqs. 3–10 |
| P-11 | Is a model without the claimed mechanism fitted to the same data and shown to fail? | ad hoc: model fitting (unverified judgement) | Sec. V |
| P-12 | Is a power law tested over its range with the offset fitted or fixed independently? | ad hoc: power-law analysis (unverified judgement) | Figs. 3b, 5b |
| P-13 | Is the T² friction formula used inside its stated degeneracy regime? | ad hoc: interaction-limited transport (benchmark: Gusev et al., Phys. Rev. B 109, 035302 (2024)) | Eq. 15 |

No core card was dropped.

## Part B: Reference triage

Record checks were run with verify_citations.py (DOIs found by the reviewer for the printed references).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [1] Pal, Yudson, Maslov | support for T² in non-Galilean systems | Intro | matches | high |
| [2] Kovalev et al. PRL 2025 | same | Intro | matches | medium |
| [3] Ziman | no MR from any scattering; simplified two-band model | Intro, Sec. V | not checked (book) | medium |
| [4] Zaremba | theoretical basis of the fit | Secs. IV, V | matches | high |
| [18] Levchenko et al. | hydrodynamic MR | Intro | matches | low |
| [20] Kiliptari, Maslov | prior theory on e-e magnetoconductivity | Intro | matches (arXiv:2503.11063) | medium |
| [21] Gusev et al. PRB 2024 | densities, platform, Eq. (15) | Secs. I, IV, V | matches | high |
| [30] Gusev et al. 2D Mater. 2022 | T³/T², factor 5–6, PD regime | Secs. II, IV | matches | high |
| [31] Levin et al. PRR 2024 | Eq. (15) | Sec. V | matches | medium |

Background, low priority: [5]–[17], [19], [22]–[29], [32]–[36]. Those with DOIs that were looked up ([5], [6], [13], [16], [19], [22], [25], [32], [33], [35]) match; the rest were not checked. No notice was reported on any looked-up record.

- **Placeholder citation:** "[? ]" after the growth temperature (Sec. III).
- **Broken link:** data URL "https://10.5281/zenodo.17279292" (no doi.org host).
- **Uncited work:** none named.
