# Phase 1: checklist and reference triage

## Part A: checklist

Techniques behind the headline claims: edge Andreev reflection with 2D-BTK fitting (items written), polarization-resolved electronic Raman (items written), magnetotransport (items written). STEM, DFT and RPA are supporting and got no ad hoc items. All core cards apply; none dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code for the main results available? | C-AVAILABILITY | p. 30 |
| P-2 | Do reported and derived quantities carry uncertainties and a stated way of obtaining them? | C-UNCERTAINTY | Figs. 1e, 6, ED4 |
| P-3 | Is each main effect shown absent in a control? | C-CONTROLS | Figs. 2–5 |
| P-4 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | ZBCP, Raman |
| P-5 | Is each processing step described and robust? | C-PROCESSING | normalization, fits, susceptibility |
| P-6 | Is the evidence strong enough for the tier-3 claims? | C-EVIDENCE | symmetry change |
| P-7 | Do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-8 | Do any values exceed established limits? | C-EVIDENCE | gaps, G/GN |
| P-9 | Do values, samples and figures agree throughout, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-10 | Are independent sample numbers stated and selection rules disclosed? | C-STATISTICS | ARS, Raman |
| P-11 | Does the standard 2D-BTK formula with the quoted parameters regenerate the fitted curves? (benchmark: Daghero et al. 2011, C-001) | ad hoc, Andreev | ED Fig. 4, Fig. 5 |
| P-12 | Are contacts shown to be ballistic, with heating and critical-current artefacts excluded? (benchmark: C-001) | ad hoc, Andreev | Fig. 3 |
| P-13 | Is a zero-bias peak tied to Andreev bound states by angle and field tests that exclude other origins? (benchmark: C-001) | ad hoc, Andreev | Figs. 4, 5 |
| P-14 | Is the nematic susceptibility's temperature dependence compared with what tetragonal, nematically fluctuating FeSe-family samples show? (benchmark: Chibani et al. 2021, C-004) | ad hoc, Raman | Fig. 2, ED Fig. 2 |
| P-15 | Are substrate and optical-interference contributions removed or bounded in thin-flake Raman? (unverified judgement) | ad hoc, Raman | ED Fig. 2 |
| P-16 | Are multiband Hall fits shown to be unique, with parameter ranges? (unverified judgement) | ad hoc, transport | Fig. 1d,e |

## Part B: reference triage

Record checks were run with `verify_citations.py` on DOIs for the references below; all matched, with no notice reported.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [31] Zhu 2021 | Prior thickness series of Tc, Ts, Hall | pp. 3–5, 16 | matches | high |
| [30] Farrar 2020 | Prior Tc of thin flakes | pp. 3–5, 15 | matches | medium |
| [34] Watson 2015 | Bulk data, Hall model | pp. 5, 36 | matches | medium |
| [37] Massat 2016 | Raman phenomenology | pp. 6–7 | matches | medium |
| [38] Zhang 2021 | Raman phenomenology | pp. 6–7 | matches | medium |
| [39] Chibani 2021 | Raman under S substitution | pp. 6–8 | matches | high |
| [47] Daghero 2011 | BTK model basis | pp. 9–17 | matches | high |
| [46] Kashiwaya and Tanaka 2000 | ZBCP theory | pp. 11–14 | matches | medium |
| [24] Liu 2018 | Bulk gap anisotropy | pp. 10, 14 | matches | medium |
| [25] Sprau 2017 | Bulk gap anisotropy, magnitude | pp. 10, 14 | matches | high |
| [52] Bourgeois-Hope 2016 | Bulk nodeless | p. 10 | matches | medium |
| [54] Naidyuk 2017 | Comparison with point contacts | pp. 10, 15 | matches | high |
| [29] Kong 2025 | FeTe0.55Se0.45 c-axis expansion | pp. 3, 17 | matches | low |

Also matched: [22], [26], [33], [40], [41], [60], [71]. All other references: background, low priority, not checked individually; ref. 80 is an arXiv preprint. Ref. 45 concerns α-RuCl3 and is cited for the Stokes/anti-Stokes thermometry method (not opened). Ref. 56 concerns Nb/InAs junctions and ref. 55 cuprate heterostructures, cited for the field response.

- Incomplete citations: the Methods cite the STEM drift-correction paper and software by bracketed DOI/URL outside the reference list; ref. 68 has no volume or article number.
- Relevant work not cited: Kasahara et al., PNAS 111, 16309 (2014) (C-012), which reports scanning-tunnelling and thermal-transport evidence for line nodes in clean bulk FeSe; a reader weighing "bulk s-wave" would expect it.
