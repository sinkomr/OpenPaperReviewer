# Phase 1: Checklist and reference triage

Review date: 2026-12-13. Standard review: no user concerns. This phase was done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper bases a claim on a resistance drop to zero and on critical currents; items 1, 4, 5, 6 apply (which element superconducts matters here).
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): four-terminal R(T), I–V, Hall resistance.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): lattice-parameter change from a peak shift; thin-film XRD.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): MBE films; strain-state claims.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one device per condition; pristine vs strained comparison.

Considered and not selected: `condensed-matter/quantum-transport.md` (the interference pattern is a Josephson Ic(B) pattern, covered by ad hoc items), `condensed-matter/electron-microscopy.md` (Fig. 2(a) is used only for a qualitative "high quality" statement), `condensed-matter/exotic-ground-states.md` (the altermagnetic order of CrSb is taken from the literature, not claimed anew), `methods/cryogenics-thermometry.md` and `methods/low-noise-electronics.md` (relevant, but the paper gives no detail to check; covered by T-TRANSPORT 6 and core items).

Techniques without a card: Josephson-junction characterization in S/magnet/S lateral junctions (length dependence of Ic, IcRn and Thouless energy, interpretation of Ic(B) patterns and effective flux area, controls for triplet vs singlet transport). Ad hoc items P-27 to P-31 cover these.

Card items dropped as not applicable: CL-SUPERCONDUCTIVITY 2 and 3 (shielding and heat capacity are not expected for a proximity weak link), T-XRD 1–3, 5–7 (no phase identification, intensities, size or refinement claims), T-TRANSPORT 4 (no carrier density extracted), T-THIN-FILM-GROWTH 8 (no ALD), T-REPRODUCIBILITY 6–7 (no interlaboratory comparison).

### Items

| ID | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2–4 available? | C-AVAILABILITY 1 | No statement |
| P-2 | Is the processing (Ic extraction, dV/dI map construction) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 3(c), 4 |
| P-3 | Does each quantity (R_N, Ic at 250 mK, node position, period) have the same value across text and figures? | C-CONSISTENCY 1 | Figs. 3(b), 3(c), 4; p.4 text |
| P-4 | Can derived numbers be recomputed (ξ_singlet, ξ_triplet, d-spacings, 2.4%, ΔB ≈ 8 mT)? | C-CONSISTENCY 2 | Eq. (1), Eq. (2), p.2 |
| P-5 | Does each figure show what the text says (Fraunhofer shape, "central maximum", zero resistance in Fig. 4)? | C-CONSISTENCY 3 | Fig. 4, p.4 |
| P-6 | Are Fig. 3 and Fig. 4 data from the same device and state, as the text implies? | C-CONSISTENCY 4 | Figs. 3, 4 |
| P-7 | Is there a control in which the claimed effect should be absent, comparable in everything but strain? | C-CONTROLS 1 | Fig. 3(b) pristine device |
| P-8 | Were representative devices/data chosen before analysis, and is selection disclosed? | C-CONTROLS 2 / C-STATISTICS 3 | Whole paper |
| P-9 | Are ordinary alternatives to triplet transport (singlet proximity in a non-depairing spacer, surface states, parallel conduction, another superconducting element) tested by measurement? | C-CONTROLS 3 | p.3–5 |
| P-10 | Is the tier-3 triplet claim backed by evidence that excludes ordinary explanations? | C-EVIDENCE 1 | H5 |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H1–H9 |
| P-12 | Does each conclusion correspond to a result, stated no more strongly? | C-EVIDENCE 3 | Abstract; conclusion |
| P-13 | Does any value lie beyond an established limit (e.g. film resistivity vs bulk single crystals; lattice expansion)? | C-EVIDENCE 4 | Fig. 2(c), Fig. 3(b) |
| P-14 | Is each step from raw data to plotted result described? | C-PROCESSING 1 | Figs. 3, 4 |
| P-15 | Are unprocessed data shown for headline results (e.g. raw SEM, raw Hall before background removal)? | C-PROCESSING 2 | Figs. 2(d), 3(a), 4 |
| P-16 | Do features survive reasonable processing changes (Ic criterion, map interpolation)? | C-PROCESSING 3 | Fig. 4 |
| P-17 | Is the number of independent devices stated? | C-STATISTICS 1 | Not stated |
| P-18 | Are effect sizes (Ic, Tc, R_N) given with uncertainty or spread? | C-STATISTICS 2 / C-UNCERTAINTY 1 | Throughout |
| P-19 | Are uncertainties propagated into ξ and ΔB estimates (D, T_N, area)? | C-UNCERTAINTY 2 | Eq. (1), Eq. (2) |
| P-20 | Is calibration described (XRD angle standard, thermometry, field calibration/remanence)? | C-UNCERTAINTY 3 | Figs. 2(c), 3, 4 |
| P-21 | Does resistance fall to zero within a stated resolution, with residual given? | CL-SUPERCONDUCTIVITY 1 | Fig. 3(b) |
| P-22 | Which criterion defines Tc ≈ 0.55 K, and do R(T) and I–V agree? | CL-SUPERCONDUCTIVITY 4 | Fig. 3(b,c) |
| P-23 | Is it shown which element carries the superconductivity (Nb proximity through CrSb, vs another superconducting material in the path with Tc ≈ 0.55 K)? | CL-SUPERCONDUCTIVITY 6 / CL-SUPERCONDUCTIVITY 5 | Fig. 3(b) |
| P-24 | Are terminal configuration, excitation level and frequency stated, and the result shown not to depend on them? | T-TRANSPORT 1, 6 | Fig. 3(a), p.3 |
| P-25 | Are geometry and resistivity conversion given (channel width, film resistivity), and is current flow confined to the stated channel? | T-TRANSPORT 2, 5 | Fig. 3(a,b) |
| P-26 | How was the Hall signal separated from offsets and the ordinary Hall background? | T-TRANSPORT 3 | Fig. 2(d) |
| P-27 | Is the strain state measured with both in-plane and out-of-plane lattice parameters (RSM, in-plane XRD), on the device films? | T-THIN-FILM-GROWTH 5 / T-XRD 8 | Fig. 2(c), p.2–3 |
| P-28 | Are growth conditions that distinguish pristine and strained films given? | T-THIN-FILM-GROWTH 1 / T-REPRODUCIBILITY 4 | p.2 |
| P-29 | Was the XRD angle scale calibrated (e.g. against the substrate peak) for the 0.78° shift? | T-XRD 4 | Fig. 2(c) |
| P-30 | How many devices were made/measured; is the shown device typical; are the characterisation films the device films? | T-REPRODUCIBILITY 1, 2, 3 | Not stated |
| P-31 | Is there a length dependence of Ic (or IcRn) to extract a decay length, rather than a single spacer length? | ad hoc (benchmark: Jeon et al. [10], C-001) | One length only |
| P-32 | Is IcRn compared with the Thouless energy ħD/L² for a long diffusive junction, with D measured on the films? | ad hoc (benchmark: Golubov et al. [8], unverified judgement) | Not done |
| P-33 | Is the Ic(B) pattern compared with Eq. (2) using a stated effective area including the London penetration depth (and flux focusing), and does the node position match the period? | ad hoc (benchmark: Jeon et al. [10], C-001, effective area (2λ_L + d_s)w) | Fig. 4, Eq. (2) |
| P-34 | Is there a comparison spacer in which long-range triplets are not expected (non-magnetic metal or collinear AFM) with comparable resistance? | ad hoc (benchmark: Jeon et al. [10], C-001, IrMn control) | Pristine device only |
| P-35 | Is the singlet decay length in the spacer estimated with a theory appropriate to a diffusive (or ballistic) altermagnet? | ad hoc (benchmark: Kokkeler, Tokatly and Bergeret, C-002) | Eq. (1), p.3 |

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on 36 references with identifiers (35 matched; [11] was first given a wrong DOI in this run and was then found by search as doi:10.1038/s41565-023-01336-z, title matching). [5], [17], [18], [19], [22], [26] were not checked (no identifier in the paper; background).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [10] Jeon et al., Nat. Mater. 20, 1358 (2021) | Basis of method: Eq. (1) and the singlet/triplet length argument; T_s concept | p.3 Eq. (1) | matches | none found | high |
| [13] Bergeret, Volkov, Efetov, PRL 86, 4096 (2001) | Theoretical basis of long-range triplet mechanism and Eq. (1) | p.2, p.3, p.5 | matches | none found | medium (well-established theory; its applicability to an altermagnet is the question, tested with C-002) |
| [21] Zhou et al., Nature 638, 645 (2025) | Source of T_N ≈ 700 K; strain/symmetry → anomalous Hall; "c-axis strain solely prohibits AHE" | p.2–3 | matches | none found | high |
| [36] Long et al., arXiv:2601.14526 (2026) | Sole source of D ≈ 0.01 m²/s, a key number for ξ estimates | p.3 | matches (arXiv title differs slightly: "3D bulk-resolved g-wave altermagnetic order parameter in CrSb") | none | high |
| [31] Esin et al., JETP Lett. 123, 556 (2026) | Prior observation of supercurrent through CrSb; novelty comparison | p.1, p.5 | matches | none found | high (novelty and alternative surface-state channel) |
| [34] Reimers et al., Nat. Commun. 15, 2116 (2024) | g-wave altermagnet identification | p.2 | matches | none found | medium |
| [33] Ding et al., PRL 133, 206401 (2024) | Crystal structure of CrSb | p.2 | matches | none found | low |
| [38] Dynes and Fulton, PRB 3, 3015 (1971) | Fraunhofer relation and current-distribution interpretation | p.4 | matches | none found | medium |
| [39]–[42] | Edge supercurrent interpretation of side-lobe enhancement | p.4 | match | [42] has an erratum on record (doi:10.1038/nmat3541); the paper uses [42] only as an example of edge-current analysis | low |
| [35] Nagaosa et al., RMP 82, 1539 (2010) | AHE requires SOC | p.3 | matches | none found | low |
| [2], [7], [37] | Spin mixing/rotation mechanism | p.3, p.5 | match | none found | low |

Background, low priority, records match: [1], [3], [4], [6], [8], [9], [11], [12], [14], [15], [16], [20], [23], [24], [25], [27], [28], [29], [30], [32]. Not checked (no identifier): [5], [17], [18], [19], [22], [26].

### Incomplete citations

- None of the form "[ref]". Ref [5] lacks a page/article number ("Philos. Trans. R. Soc. A 376 (2018)"). The reference list is in lower case for some proper nouns ("josephson", "crsb", "rashba"), a formatting matter.

### Relevant work not cited

- Theory of the proximity effect in diffusive altermagnets: Kokkeler, Tokatly and Bergeret, "Quantum transport theory for unconventional magnets", SciPost Phys. 18, 178 (2025), arXiv:2412.10236 (C-002). A reader would expect it because it states that in altermagnets there is "no net exchange field that suppresses superconductivity", which bears directly on the paper's ξ_singlet ≈ 3 nm estimate.
- Giil and Linder, "Superconductor-altermagnet memory functionality without stray fields", PRB 109, 134511 (2024), arXiv:2308.10939 (C-007): altermagnetic suppression of singlet superconductivity and its robustness to non-magnetic disorder, relevant to how strongly CrSb depairs singlets.
