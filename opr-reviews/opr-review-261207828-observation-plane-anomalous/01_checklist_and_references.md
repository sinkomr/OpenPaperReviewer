# Phase 1: Checklist and reference triage

No user concerns (standard review). This phase was run in the main agent; no sub-agent tool was available in this session.

## Part A: Checklist

### Cards selected

- Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.
- `references/checklists/physics/condensed-matter/thermal-transport.md` (T-THERMAL-TRANSPORT): Seebeck/Nernst coefficients measured.
- `references/checklists/physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): SQUID M-H loops underpin the attribution.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): orientation and phase of film and crystals from XRD.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): PLD trilayer.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): high-field linear fits and harmonic fits give the quoted values.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): claims rest on coercive fields and hysteresis loops.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one film and one crystal per orientation.

Techniques without a card: in-plane (symmetry-allowed) transverse transport responses as such, in particular the separation of a genuine in-plane anomalous Nernst response from conventional ANE produced by field misalignment, out-of-plane temperature gradients, magnetization canting or out-of-plane conduction. Ad hoc items AH-1 to AH-4 cover this.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (remanence difference, high-field intercept, harmonic fit) described well enough to repeat? | C-AVAILABILITY 2 | SM II, IV |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | 4.5 vs ~6 nV/K; 0.017 microvolt/K in text, Fig. 4f, S4, S5c, S6b |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Eq. S6; ratios to conventional ANE |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2-4, S2-S6 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3a/b, S4a/b |
| P-7 | Is there a comparison in which the effect should be absent, and is it absent? | C-CONTROLS 1 | Co S1; H along y in S2; M along x in LCMO |
| P-8 | Were steps taken against expectation bias? | C-CONTROLS 2 | whole paper |
| P-9 | Is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | LCMO and Co attribution |
| P-10 | For tier-3 claims, is the evidence strong enough? | C-EVIDENCE 1 | no tier-3 claims registered (see Phase 2) |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | thermoelectric + magnetometry |
| P-12 | Do the abstract and conclusions match results, no stronger? | C-EVIDENCE 3 | "broadly accessible", "new configuration" |
| P-13 | Any value beyond established limits? | C-EVIDENCE 4 | magnitudes vs known ANE |
| P-14 | Is each processing step described? | C-PROCESSING 1 | odd-symmetrization, fits, offset V0 |
| P-15 | Is unprocessed data shown alongside processed? | C-PROCESSING 2 | Fig. 4f raw vs S4/S5 odd parts |
| P-16 | Do the features survive reasonable processing changes (fit range)? | C-PROCESSING 3 | >3 T fit range |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | one film, two crystals |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | all quoted values |
| P-19 | Are analysis choices disclosed? | C-STATISTICS 3 | choice of representative curves, fit range |
| P-20 | Is the scatter consistent with stated errors? | C-STATISTICS 4 | Figs. 2d, 3d, S5c, S6b |
| P-21 | Does each quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | 4.5 nV/K, 0.017 microvolt/K |
| P-22 | Are uncertainties propagated (geometry factor, thermocouple calibration)? | C-UNCERTAINTY 2 | S_xy normalisation |
| P-23 | Is calibration described (thermocouples in field, field)? | C-UNCERTAINTY 3 | set-up |
| P-24 | How was heat flow and loss handled; is the gradient uniform? | T-THERMAL-TRANSPORT 1 | Fig. 2c, 30 K heating |
| P-25 | Probe geometry: temperature and voltage at the same places, slope of V vs Delta T, contact checks? | T-THERMAL-TRANSPORT 2 | Figs. 2a, 2c |
| P-26 | Was a transverse temperature difference (gradient not along x) considered and separated? | T-THERMAL-TRANSPORT 6 | Co bulk; LCMO |
| P-27 | When a transverse signal is attributed to a source, are other contributions estimated and excluded? | T-THERMAL-TRANSPORT 7 | IPANE vs conventional ANE, IPONE |
| P-28 | Sample dimensions, orientation, mounting given for magnetometry? | T-MAGNETOMETRY 1 | Figs. 2b, 3b, S3c |
| P-29 | Substrate background (paramagnetic NdGaO3) removed? | T-MAGNETOMETRY 2 | Figs. 3b, S3c |
| P-30 | Signal above detection limit, with repeat checks? | T-MAGNETOMETRY 4 | "no resolvable remanent moment" (S3c) |
| P-31 | Demagnetising field and shape considered? | T-MAGNETOMETRY 6 | Co bulk, M direction |
| P-32 | Is every peak assigned? | T-XRD 1 | Figs. S1, 4b, 4e |
| P-33 | Absence of phases: what could go undetected? | T-XRD 2 | S1 "no secondary phases" |
| P-34 | Is epitaxy/orientation supported by more than a symmetric scan? | T-XRD 8 | LCMO film; Co orientation and azimuth |
| P-35 | Growth conditions given in full? | T-THIN-FILM-GROWTH 1 | SM I |
| P-36 | Thickness determined on the measured film? | T-THIN-FILM-GROWTH 2 | SM I (none given) |
| P-37 | Strain state measured where claims rest on it? | T-THIN-FILM-GROWTH 5 | symmetry lowering of trilayer |
| P-38 | Is the signal from the film, not substrate or buffer (CRO)? | T-THIN-FILM-GROWTH 7 | LCMO signal vs CRO layers |
| P-39 | Is the model form justified and matched to the data? | T-MODEL-FITTING 1 | S_xy^odd = aH + bM(H) with fixed M direction |
| P-40 | Are residuals shown? | T-MODEL-FITTING 4 | Fig. 2d, S2, S5c |
| P-41 | Fixed parameters and constraints, and sensitivity to them (fit range)? | T-MODEL-FITTING 6 | >3 T range |
| P-42 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | intercepts |
| P-43 | Field at the sample and remanent field of the magnet? | T-SAMPLE-ENVIRONMENT 1 | H_c comparison Fig. 3c |
| P-44 | Sweep direction and rate stated? | T-SAMPLE-ENVIRONMENT 3 | loops |
| P-45 | Number of samples made, measured and showing the effect? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | LCMO, Co |
| P-46 | Independent preparations? | T-REPRODUCIBILITY-ACROSS-SAMPLES 2 | LCMO, Co |
| P-47 | Are one-fold (first-harmonic) contributions from field misalignment and from an out-of-plane temperature gradient measured and subtracted, for example with full field-angle maps? | ad hoc AH-1; benchmark [C-002] | Fig. 2d, S2, S4, S5 |
| P-48 | In a bulk three-dimensional crystal, is contamination by out-of-plane transport (off-diagonal conduction with tilted principal axes) addressed? | ad hoc AH-2; benchmark [C-004] | Co S2 |
| P-49 | Is the actual direction of M (canting out of the plane allowed by the same low symmetry) measured or modelled with known anisotropy constants? | ad hoc AH-3; benchmark [C-007] | Co S2, LCMO remanence |
| P-50 | Are twin domains that would cancel or reduce the signal characterised? | ad hoc AH-4; benchmark [C-004] | Co S2; trilayer |

Dropped card items (plainly not applicable): T-THERMAL-TRANSPORT 3 (3-omega), 4 (laser flash), 5 (Lorenz number), 8 (zT); T-MAGNETOMETRY 3 (contamination; the claims do not rest on a small moment), 5 (normalisation; moment in memu only), 7 (Curie-Weiss etc.); T-XRD 3-7 (intensities, lattice parameters, broadening, refinement, quantitative phase analysis); T-THIN-FILM-GROWTH 3 (RHEED claims not made), 4 (composition not claimed), 6 (interface abruptness not claimed), 8 (ALD); T-MODEL-FITTING 2, 3, 5, 8; T-SAMPLE-ENVIRONMENT 2, 4, 5; T-REPRODUCIBILITY-ACROSS-SAMPLES 3-7.

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on 47 references with identifiers found through Crossref and the arXiv API (47 matches, 2 mismatches that are only the year missing from the paper's own entries [35], [36]). Notices: [6] and [22] carry corrections (doi:10.1038/s41586-020-2584-2; doi:10.1038/s41586-022-05430-5); neither is relied on by any claim.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [S5] Weischenberg et al., PRB 87, 060406(R) (2013) | source of the Q[001], Q[110] values used for the Co magnitude estimate | SM V, Eq. S6; main p. 3 | matches (doi:10.1103/PhysRevB.87.060406) | none found | high |
| [40] = [S4] Dai et al., arXiv:2601.05462 (2026) | basis for the hard-axis statement and for the trilayer's symmetry; same heterostructure | p. 3; SM II | matches (arXiv:2601.05462) | none found | high |
| [49] Yoneda et al., arXiv:2608.14060 (2026) | comparison; bears on the novelty claim | Note added p. 5 | matches | none found | high |
| [18] Kurumaji, PRR 5 (2023) | theoretical basis (symmetry requirements for in-plane responses) | p. 1, p. 3 | matches (doi:10.1103/PhysRevResearch.5.023138); article number missing in paper | none found | medium |
| [17] Grimmer, Acta Cryst. A 49, 763 (1993) | theoretical basis (transport tensors in magnetic crystals) | p. 1 | matches (doi:10.1107/S0108767393003770) | none found | medium |
| [48] Liu et al., PRX 15, 031006 (2025) | framework for antisymmetric (toroidal) and octupolar channels | p. 3, p. 5 | matches | none found | medium |
| [23] Peng et al., arXiv:2402.15741 (2024) | octupolar IPAHE in Fe(103) and Ni(111) | p. 1, p. 5 | matches (arXiv:2402.15741) | none found | medium |
| [34] = [S3] Chen et al., APL 103 (2013) | LCMO/CRO preparation context, hard-axis saturation | p. 2; SM II | matches (doi:10.1063/1.4857715); article number missing | none found | medium |
| [37] = [S2], [38] = [S1] Avery et al. PRL 109, 196602; Pu et al. PRL 97, 036601 | basis of the PNE separation | p. 2; SM II | match | none found | medium |
| [44]-[46] Miyasato; Jonson and Mahan; Pu et al. | Mott-relation interpretation of the low-T decrease | p. 3 | match | none found | medium |
| [47] Szmaja, JMMM 219, 281 (2000) | multidomain suppression of remanence in bulk Co | p. 3 | matches | none found | medium |
| [25]-[28] Nagaosa et al. RMP 82, 1539; Guin et al.; Chen et al.; Wei et al. | AHE vs ANE energy windows | p. 1 | match | none found | low |
| [19]-[22], [24], [33] | list of IPAHE observations | p. 1 | match | [22] correction | low |

Background, low priority, checked: [1]-[7], [9]-[16], [29]-[32], [35], [36], [39], [41]-[43] (records match; [35], [36] have no year in the paper's list; [6] has a correction). [8] (Ettingshausen and Nernst 1886) not checked (no identifier).

### Incomplete citations

- [18], [19], [20], [24], [33], [34], [41], [42], [44] lack page or article numbers; [35], [36] lack years; [23], [40]/[S4] give "arXiv (2024/2026)" without identifiers (identified here as arXiv:2402.15741 and arXiv:2601.05462).
- No placeholder citations in the text.

### Relevant work not cited

- C.-L. Zhang et al., "Berry curvature generation detected by Nernst responses in ferroelectric Weyl semimetal", PNAS 118, e2111855118 (2021) [C-009]: reports an in-plane-field (ordinary, Berry-curvature) Nernst response; Yoneda et al. [C-002] cite it as a previously reported one-fold in-plane Nernst signal. A reader would expect it in a discussion of in-plane Nernst geometries.
- Methods literature on separating in-plane responses from out-of-plane transport and twinning in bulk crystals: Kurumaji [18] is cited, but only for the symmetry requirement and not for its warning that in three-dimensional crystals in-plane responses are contaminated by out-of-plane transport [C-004].
