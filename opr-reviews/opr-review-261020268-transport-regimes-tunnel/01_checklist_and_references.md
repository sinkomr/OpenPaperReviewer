# Phase 1: Checklist and reference triage

Review date: 2026-12-13. Standard review: no user concerns.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): the paper reports current–voltage characteristics and bases claims on them.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): sputtered multilayers; claims rest on interlayer thickness and interface quality.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): self-consistent Usadel curves and reduced-tail fits with sample-dependent parameters underpin H7–H9.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): dilution-refrigerator measurements from 10 mK; claims rest on temperature dependences.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): each regime rests on one device; samples are compared.

Considered and not selected: `physics/condensed-matter/superconductivity.md` (the paper does not claim a new superconductor or Tc), `physics/condensed-matter/quantum-transport.md` (no interference, quantization or noise claims), `physics/quantum-information/superconducting-qubits.md` (no qubit measured; qubit suitability is only asserted).

Techniques without a card: Josephson-junction characterization (critical current, retrapping current, gap and switching voltage, Fraunhofer pattern, IcRN against the Ambegaokar–Baratoff value) and the Usadel proximity-effect theory of S/F hybrids. Ad hoc items P-25 to P-29 cover these.

### Items

| ID | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the IcRN(T), Vgap, Vswitch and Ir/Ic curves available? | C-AVAILABILITY 1 | Data statement p.8; all figures |
| P-2 | Is the self-consistent solver or fit code available, or described well enough to reimplement (fit procedure, objective, parameter search)? | C-AVAILABILITY 2 | Sec. IV, Suppl. I–IV |
| P-3 | Does each quantity have the same value everywhere (IcRN, jc ratios, ETh^eff, ds/ξs, number of Sample C data points)? | C-CONSISTENCY 1 | Abstract, Sec. III, Table I, Figs. 3, S7, Table S2 |
| P-4 | Can the derived numbers (30 % reduction, 20–50 factors, ds/ξs, IcRN = jc·RNA) be recomputed from the values given? | C-CONSISTENCY 2 | Table I, p.4, p.6 |
| P-5 | Do the figures show what the text says (indistinguishable A vs reference; tail above T*; early loss of hysteresis in C)? | C-CONSISTENCY 3 | Figs. 1, 2, 3, 4, S1 |
| P-6 | Is there a control in which the Py effect should be absent, and is it comparable (same geometry, same barrier)? | C-CONTROLS 1 | SIsS references; Table I |
| P-7 | Were analysis choices (fit range, excluded 10-mK point) fixed in advance or disclosed? | C-CONTROLS 2 / C-STATISTICS 3 | Fig. 3(b), Suppl. III–IV |
| P-8 | For each interpretation (suppressed-s state; dual role of Py; departure from tunnel dynamics), are ordinary alternatives tested by measurement? | C-CONTROLS 3 | Sec. III–IV |
| P-9 | Is the evidence matched to the claims, with more than one independent line for each headline claim? | C-EVIDENCE 1, 2 | H1–H11 |
| P-10 | Does each conclusion in the abstract and Sec. V correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract, Sec. V, design guidelines |
| P-11 | Does any value lie beyond an established limit (IcRN vs πΔ/2e) and is it discussed? | C-EVIDENCE 4 | Table I, Fig. 1(b) |
| P-12 | Is every step from raw I–V to Ic, Ir, RN, 2Δ/e, Vswitch described (criteria, averaging)? | C-PROCESSING 1 | Sec. II, figures |
| P-13 | Are unprocessed I–V curves shown for the headline results? | C-PROCESSING 2 | Figs. 1(a), 2(a), 3(a) |
| P-14 | Do the conclusions survive reasonable changes in fit range or processing (e.g. including the 10-mK point)? | C-PROCESSING 3 | Suppl. IV, Fig. S7 |
| P-15 | Is the number of independent devices per configuration stated? | C-STATISTICS 1 | Table I |
| P-16 | Are effect sizes (30 % reduction, factor 20–50) given with uncertainties or device-to-device spread? | C-STATISTICS 2 | p.4 |
| P-17 | Is the scatter in IcRN(T) consistent with the measurement (e.g. Fig. 1(b) SIsFS above SIS)? | C-STATISTICS 4 | Fig. 1(b) |
| P-18 | Does each reported quantity carry an uncertainty, and do fitted parameters carry uncertainties? | C-UNCERTAINTY 1, 2 | Tables I, S1, S2 |
| P-19 | How were film thicknesses (especially the 10 and 30 nm interlayers and 3 nm Py) determined and checked on these devices? | T-THIN-FILM-GROWTH 2 | Sec. II |
| P-20 | Is interface quality (Ar milling of s, possible AlOx at Al/Py) measured, given that interface transparency is central to the interpretation? | T-THIN-FILM-GROWTH 6 | Sec. III Sample A; Sec. IV γB |
| P-21 | Is the model's number of free parameters matched to what the data can resolve; are parameters correlated or poorly determined? | T-MODEL-FITTING 1, 2 | Table S1, Table S2 |
| P-22 | Are residuals shown and goodness of fit judged beyond one RMSE? | T-MODEL-FITTING 4 | Figs. S1, S7 |
| P-23 | Which parameters were fixed (Tc,s = 6 K, ξs, γ = 1) and on what basis; how do results change if they are varied? | T-MODEL-FITTING 6 | Suppl. I, V |
| P-24 | Are fitted-parameter uncertainties given? | T-MODEL-FITTING 7 | Tables S1, S2 |
| P-25 | Is the sample temperature known (thermometer, thermalization), particularly at 10 mK and during sweeps up to 8 K? | T-CRYOGENICS-THERMOMETRY 1, 2, 3 | Sec. II |
| P-26 | Are wiring filtering and thermalization described, given small Ic (nA) in Samples A and C? | T-CRYOGENICS-THERMOMETRY 5 | Sec. II, [55] |
| P-27 | How many devices of each type were made and measured; is each the typical one? | T-REPRODUCIBILITY 1, 2 | Table I |
| P-28 | Are the samples compared on equal footing (same wafer, same barrier RNA, same geometry)? | T-REPRODUCIBILITY 3 | Table I, Sec. II |
| P-29 | Is the sample history (magnetization state of Py, thermal cycling) stated? | T-REPRODUCIBILITY 5 | Not stated |
| P-30 | Is the current–voltage measurement four-terminal, and what current sweep rate and Ic criterion were used? | T-TRANSPORT 1, 6 | Sec. II |
| P-31 | Is uniform supercurrent flow shown, e.g. by a Fraunhofer Ic(H) pattern, and is the Py magnetic state controlled? | ad hoc (benchmark: Barone and Paterno [51], unverified judgement) | Not shown |
| P-32 | Is IcRN compared with the Ambegaokar–Baratoff value πΔ/2e, and is a reduced ratio explained? | ad hoc (benchmark: Ambegaokar and Baratoff [50]) | Table I, Fig. 1(b) |
| P-33 | Are Ir/Ic and Vswitch compared at equal Josephson energy, capacitance and damping (Stewart–McCumber parameter), since hysteresis depends on βc and EJ/kBT? | ad hoc (benchmark: Barone and Paterno [51], unverified judgement) | Fig. 4 |
| P-34 | Does the Usadel/KL framework used match the published SIsFS theory [45, 46], including the regimes and the ds vs dsc criterion? | ad hoc (benchmark: Bakurskiy et al. [46]) | Sec. III–IV |
| P-35 | Are the effective model parameters (heff, dF/ξD,F, γB) physically consistent with independent estimates and between nominally identical Py layers? | ad hoc (benchmark: Robinson et al. [67]) | Table S1, Suppl. V |

Dropped as not applicable: T-TRANSPORT 2–5 (no resistivity conversion, Hall or magnetoresistance data); T-THIN-FILM-GROWTH 3, 4, 5, 7, 8 (no RHEED, stoichiometry, strain, substrate or ALD claims); T-MODEL-FITTING 3, 5, 8 (no weighting statement to check beyond P-22; no model comparison test claimed; no instrument response issue); T-CRYOGENICS 4, 6, 7 (no field measurements; no statement to check); T-REPRODUCIBILITY 6, 7; C-EVIDENCE 1 (no tier-3 claim); C-CONSISTENCY 4 (handled within P-3); C-UNCERTAINTY 3 (no calibration claim beyond thermometry, covered by P-25).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on the 23 references with an identifier found through Crossref (all `matches`, no notices).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [45] Bakurskiy et al., APL 102, 192603 (2013) | Theoretical basis (SIsFS regimes, dsc criterion) | p.2, p.3 | matches (doi:10.1063/1.4805032) | none | high |
| [46] Bakurskiy et al., PRB 88, 144519 (2013) | Theoretical basis (series SIs + sFS picture, I1c ≪ I2c, max IcRN) | p.2, p.3 | matches (doi:10.1103/physrevb.88.144519) | none | high |
| [62] Caputo et al., PRB 96, 174519 (2017) | Source of a key number: T* ≃ 6 K for a 30-nm Nb film | p.4 | matches (doi:10.1103/physrevb.96.174519) | none | high |
| [59] Marchegiani, Amico, Catelani, PRX Quantum 3, 040338 (2022) | Source of a number: Δ(d) = Δbulk + a/d, Δbulk ≃ 180 µeV, explains Sample A | p.4 | matches (doi:10.1103/prxquantum.3.040338); author names garbled in the paper's list | none | medium |
| [57] Ivry et al., PRB 90, 214515 (2014) | One of several supports: gap of thin Al increases with decreasing thickness | p.4 | matches (doi:10.1103/physrevb.90.214515) | none | medium |
| [58] Townsend, Gregory, Taylor, PRB 5, 54 (1972) | One of several supports: thin-Al enhancement | p.4 | matches (doi:10.1103/physrevb.5.54) | none | medium |
| [39] Ahmad et al., APL 124, 232601 (2024) | Comparison: earlier Al SIsFS junctions indistinguishable from reference | p.3 | matches (doi:10.1063/5.0211006) | none | medium |
| [56] Vettoliere et al., APL 120, 262601 (2022) | Comparison: earlier Al SIsFS junctions | p.3 | matches (doi:10.1063/5.0101686) | none | medium |
| [54] Vettoliere et al., Nanomaterials 12, 4155 (2022) | Basis of method (fabrication) | p.3 | matches (doi:10.3390/nano12234155) | none | medium |
| [33] Parlato et al., JAP 127, 193901 (2020) | Basis of method (fabrication); Nb SIsFS with Py | p.3, p.7 | matches (doi:10.1063/5.0004554) | none | medium |
| [50] Ambegaokar and Baratoff, PRL 10, 486 (1963) | Theoretical basis: AB IcRN(T) | p.3, p.6 | matches (doi:10.1103/physrevlett.10.486) | none | medium |
| [63] Kupriyanov and Lukichev, Sov. Phys. JETP 67, 1163 (1988) | Basis of method (boundary conditions) | p.5 | not checked (no DOI found; Crossref rate-limited) | not checked | medium |
| [66] Mayadas, Janak, Gangulee, JAP 45, 2780 (1974) | Source of a number: ρl for Py | Suppl. V | matches (doi:10.1063/1.1663668) | none | low |
| [67] Robinson et al., PRL 97, 177003 (2006) | Source of a number: Py exchange energy ≈ 200 meV | Suppl. V | matches (doi:10.1103/physrevlett.97.177003) | none | low |
| [64] Bakurskiy et al., Mesoscience & Nanotechnology 1, 01 (2024) | Background for ETh^eff renormalization | p.7 | matches (doi:10.64214/jmsn.01.01003) | none | low |
| [65] Dubos et al., PRB 63, 064502 (2001) | Background (long SNS minigap) | p.7 | matches (doi:10.1103/PhysRevB.63.064502) | none | low |
| [60], [61] Hao et al. 1990; Miao et al. 2014 | Support for native AlOx at Al/Py interface | p.4 | both match | none | low |
| [28], [29], [31], [19], [34], [40] | Background / application context | pp.1–3, 7 | all match | none | low |

Other references, background, low priority: [1]–[18], [20]–[27], [30], [32], [35]–[38], [41]–[44], [47]–[49], [51]–[53], [55] not checked individually (no identifier in the reference list); none carries a notice that was seen. [52] and [53] are patent documents; [53] reads "European Patent No. EP EP4769240A1" (duplicated prefix).

### Incomplete or placeholder citations

- [59] author list is garbled: "L. Marchegiani, G.and Amico and G. Catelani" (record: G. Marchegiani, L. Amico, G. Catelani).
- [34] has no page/article number, only a DOI with a broken hyphenation.
- [55] has no article number ("Commun. Phys. 5 (2022)").
- [63] JETP volume and page given for the translation only.
- No "[ref]" placeholders.

### Relevant uncited work

None identified with enough confidence to name a specific source.

### Reading list for Phase 4

High: [46], [45], [62]. Medium (as needed): [59], [57], [39].
