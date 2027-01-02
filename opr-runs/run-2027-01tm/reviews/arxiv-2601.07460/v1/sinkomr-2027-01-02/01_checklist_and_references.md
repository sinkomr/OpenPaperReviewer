# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: ZF/LF-µSR, TF-µSR, specific heat, DFT topology, symmetry analysis and BdG modelling. Ad hoc items were written for each.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the main data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do derived quantities carry uncertainties, propagated, with calibration stated? | C-UNCERTAINTY | Tc, Bin, Hc |
| P-3 | Is there a control where the claimed effect should be absent? | C-CONTROLS | ZF-µSR |
| P-4 | Is each ordinary alternative tested by measurement? | C-CONTROLS | TRSB |
| P-5 | Are processing steps (fits, MaxEnt, PCA) described and robust? | C-PROCESSING | Fig. 2 |
| P-6 | Is the evidence proportionate to tier-3 claims, with independent lines? | C-EVIDENCE | TRSB, topology |
| P-7 | Are abstract and conclusions matched to results? | C-EVIDENCE | abstract, p.5 |
| P-8 | Do text, figures and captions agree, and can numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-9 | Are sample numbers, replication and scatter stated and plausible? | C-STATISTICS | Fig. 2 |
| P-10 | Does the ZF relaxation onset coincide with Tc (or a second thermodynamic transition) and follow an order-parameter-like curve? | ad hoc, benchmark Hillier et al. 2012 (C-002) | Fig. 2(b) |
| P-11 | Is the residual field compensated and stated, and is LF decoupling shown? | ad hoc, benchmark Hillier et al. 2012 (C-002) | ZF/LF |
| P-12 | Are muon diffusion and magnetic impurities excluded? | ad hoc, benchmark Jonas et al. 2022 (C-007), Zhao et al. 2012 (C-001) | ZF |
| P-13 | Is a gap-structure statement based on a probe sensitive to it? | ad hoc, benchmark Weng et al. 2016 (C-004) | TF, C(T) |
| P-14 | Are symmetry-allowed states and their nodes stated as in the cited classification, with the SOC regime kept consistent? | ad hoc, benchmark Hillier et al. 2012 (C-002), Ghosh et al. 2020 (C-003) | p.4 |
| P-15 | Is superconducting topology shown by an invariant allowed in its symmetry class? | ad hoc, benchmark Chiu et al. 2016 (C-005) | Fig. 3 |

No core card was dropped. P-2's expectation of blinding and randomization (C-CONTROLS §2) is not applied to this kind of measurement.

## Part B: Reference triage

Record checks used `verify_citations.py` on 40 references with identifiers. No correction or retraction notice was reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 48 Zhao 2012 | prior type-I result, Tc, second state | p.2, p.4 | matches | high |
| 15 Hillier 2012 | weak-SOC states, point nodes, INT | p.4, p.5 | matches | high |
| 65 Weng 2016 | same | p.4, p.5 | matches | high |
| 28 Ghosh 2020 review | field magnitude, symmetry analysis | p.4 | matches | medium |
| 26, 44 Oudah | TRSB in CaSb2, bears on priority | p.1 | matches | medium |
| 41 Shang 2018, 42 Jonas 2022 | TRSB in Re, muon diffusion | p.1 | matches | high |
| 12, 13 Meena | listed as type-I with TRS | p.1 | 13 not checked; 12: volume printed as 12, Crossref gives 112 | medium |
| 49 Gao 2025 | prior YbSb2 study | p.2 | matches | medium |
| 34–36, 61 | asymmetry loss in type-I | p.4 | 34–36 match; 61 no identifier found | medium |
| 60 Tula 2022 | PCA method | p.4 | matches | medium |
| 54 Sato 1999 | Yb 4f position | p.2 | matches | low |
| 50 SM | evidence for several claims | pp.2–5 | placeholder, not supplied | — |
| 68 Chiu 2016 | cited for the model Hamiltonian | p.5 | matches | high (classification) |

Background, low priority: refs 1–11, 14, 16–25, 27, 29–33, 37–40, 43, 45–47, 51–53, 55–59, 62–64, 66, 67, 69–76; those with identifiers that were checked match, the rest were not checked.

**Placeholders:** ref. [50] carries "[URL]" and unresolved "?" citations.

**Uncited relevant work:** none named.
