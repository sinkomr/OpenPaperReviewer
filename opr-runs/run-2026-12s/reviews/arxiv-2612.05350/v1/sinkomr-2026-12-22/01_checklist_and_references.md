# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: XRD and R(T)/critical-field transport; harmonic (1ω/2ω) lock-in transport; RF irradiation with DC readout. Ad hoc items are written for the last two and for the critical-field analysis. No core card was dropped. No user concerns (standard review).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived quantities carry uncertainties, and are calibrations (RF power at the device, rotator zero) described? | C-UNCERTAINTY | Figs. 1–5 |
| P-3 | Is there a control in which the claimed effect should be absent (above T_C, zero field, field reversal, RF off, reference device) for each main result? | C-CONTROLS | Figs. 2–5 |
| P-4 | Are ordinary alternatives (thermoelectric, self-heating, contacts) tested by measurement? | C-CONTROLS | §2.1, §2.3, §2.4 |
| P-5 | Is every processing step (antisymmetrization, offsets, ×20 scaling, noise band) described, with unprocessed data shown? | C-PROCESSING | Figs. 2, 4, 5 |
| P-6 | Is the strength of evidence in proportion to each claim, with conclusions matched to results? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do values, signs and conditions agree between figures, text and captions, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-8 | Is the number of devices stated, and are results reproduced on more than one? | C-STATISTICS | whole paper |
| P-9 | For second-harmonic nonreciprocity: is R2ω shown to scale linearly with current, with the excitation current, frequency and lock-in phase stated? (benchmark: Itahashi et al. 2020, C-001) | ad hoc | Figs. 2, 3 |
| P-10 | Are the vortex and paraconductivity scaling forms fitted over stated ranges, with T_BKT obtained independently? (benchmark: C-001) | ad hoc | Fig. 2f, g |
| P-11 | Does the angular dependence follow I·(P×B), with the current direction defined by the device geometry? (benchmark: Nishida et al. 2026, C-002) | ad hoc | Fig. 3 |
| P-12 | Is a detection limit defined against measured noise and background, with power referred to the device? (unverified judgement; no benchmark source opened) | ad hoc | Fig. 5c, d; Note 7 |
| P-13 | Are vortices in a parallel field allowed for the film thickness relative to ξ? (benchmark: thin-film criterion d ≈ 4.4ξ quoted in arXiv:1510.03259, C-003) | ad hoc | Fig. 2a |
| P-14 | Is a 2D orbital-limit analysis of B_C2 compatible with the film thickness and with paramagnetic limiting? (benchmark: Wang et al. 2021, C-004) | ad hoc | Fig. 1e, f |

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` using DOIs found through Crossref (the paper prints none).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 8 Itahashi 2020 | not cited for the scaling forms, but the source of the standard forms the fits use (brought in by this review) | §1 | matches | none found | high |
| 16 Zhang 2020 | comparison benchmark; basis of the rectification equation | §2.3, §2.4, §3 | matches | none found | high |
| 43 Lou 2026 | comparison benchmark | §2.4, §3 | matches | none found | high |
| 18 Lustikova 2018 | comparison benchmark | §2.4 | matches | none found | medium |
| 35 Ji 2023 | support for four-fold anisotropy | §2.2 | matches | none found | medium |
| 40 Nishida 2026 | support for structural asymmetry and angular law | §2.1, §2.2 | matches | none found | high |
| 38 Harper & Tinkham 1968 | basis of the 2D G-L formula | §2.1 | matches | none found | medium (not opened) |
| 37 Tinkham, book | basis of Tinkham angular model | §2.1 | not checked (book, no DOI) | — | medium (not opened) |
| 17 Ingla-Aynés 2025 | background rectifier | §1, §3 | matches | none found | low |

Background, low priority, record matches: 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 36, 39, 41, 42, 44. Reference 19: lookup failed (HTTP 429), not checked. Reference 20: script reports a year mismatch (cited 2026, record issued 2025 for volume 8), which is an online-first date and not treated as an error. The Crossref search returned a wrong first hit for reference 26; with its own DOI (10.1103/PhysRevLett.125.147003) it matches.

No placeholder citations in the text.

**Relevant work not cited:**

- Wang et al., Nat. Phys. 17, 473 (2021), arXiv:2012.06560 [C-004]: found nearly isotropic, Pauli-limited H_c2 in an infinite-layer Nd nickelate and argued that a 2D-confined orbital analysis gives an unphysical thickness. A reader would expect it beside the 2D claims.
- Hovhannisyan et al., arXiv:2508.21696 (2025) [C-005]: reports wireless rectification at 75 GHz by a superconducting (Nb junction) diode. A reader would expect it beside the frequency comparison.
