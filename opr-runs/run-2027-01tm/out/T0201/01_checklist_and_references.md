# Checklist and reference triage

## Part A: Checklist
Techniques: bulk magnetotransport; STM defect counting; dual-gated monolayer transport (SdH, superconductivity). Ad hoc items written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | SI3-SI7 |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | MR, mobility, mfp, xi, DOS |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-3, S4.1 |
| P-6 | Separate measurements, separate data? | C-CONSISTENCY | Fig. S7.1 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | disorder claims |
| P-8 | Are ordinary alternatives tested? | C-CONTROLS | interpretation claims |
| P-9 | Evidence in proportion to the claim? | C-EVIDENCE | record and first claims |
| P-10 | Independent lines of evidence? | C-EVIDENCE | headline claims |
| P-11 | Conclusions no stronger than results? | C-EVIDENCE | abstract, discussion |
| P-12 | Values beyond earlier best values acknowledged? | C-EVIDENCE | MR, mu, RRR, Tc |
| P-13 | Processing steps described and raw data shown? | C-PROCESSING | FFT filtering, LK |
| P-14 | Sample size and unit of replication stated? | C-STATISTICS | crystals, devices, STM |
| P-15 | Analysis and selection choices disclosed? | C-STATISTICS | best device, crystals |
| P-16 | Uncertainties stated and carried through? | C-UNCERTAINTY | mu, Tc, dEv, densities |
| P-17 | Calibration described? | C-UNCERTAINTY | ne and D axes, STM |
| P-18 | Are record MR values compared at matched field and temperature across materials? | ad hoc; benchmark Kumar et al. 2017 (C-001) and Niu & Zhu review (C-002) | p.2 |
| P-19 | Is the SdH degeneracy fixed by a density calibration independent of the assumed degeneracy? | ad hoc; benchmark Wang et al. 2021 (C-003), which computes density from hBN thickness | Fig. 2, SI2 |
| P-20 | Is D defined with the usual factor 1/2, so that fields compare across papers? | ad hoc; benchmark Xu et al. 2018 (C-010) and Wang et al. 2021 (C-003) | SI2, SI4 |
| P-21 | Is the Tc criterion stated and applied consistently, with normal-state value defined? | ad hoc; benchmark Sajadi et al. 2018 (C-007) | Fig. 3 |
| P-22 | Is an STM defect density compared with conventional crystals counted the same way? | ad hoc; unverified judgement | SI1, abstract |

Dropped core-card items: randomization and blinding (C-CONTROLS 2); significance thresholds (C-STATISTICS 2).

## Part B: Reference triage
Record checks by DOI lookup (verify_citations.py): all 39 references with a DOI match their records; no notices returned. Ref. 36 (a handbook) has no identifier and was not checked.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 1 | source: quantum mobility of flux crystals | p.2 | high |
| 2, 8 | benchmark: previous best RRR and mobility | p.2, Fig. 1e | high |
| 14, 15, 33 | comparison: earlier Tc and nc | Fig. 3c | high |
| 18 | source of number: DOS 3.7e11 | p.3, SI4, SI5 | high |
| 29, 30 | support for MR record | p.2 | high |
| 32 | theory basis: valley splitting, 72 meV | p.3, SI4 | high |
| 23 | basis of growth method | p.2 | medium |
| 31 | precedent for large mobility ratio | p.2 | medium |
| 34, 35 | excitonic pairing | p.4 | low |

Background, low priority, records match: refs 3-7, 9-13, 16, 17, 19-22, 24-28, 37-40.

Placeholder citations in text: none.

Uncited work a reader would expect:
- Wang et al., Nature 589, 225 (2021) (C-003): reports quantum oscillations in the doped metallic regime of a monolayer WTe2 device.
- Fatemi et al., Science 362, 926 (2018) (C-008): the other first report of gate-induced superconductivity in monolayer WTe2.
- Kumar et al., Nat. Commun. 8, 1642 (2017) (C-001): larger MR in WP2 at high field.
