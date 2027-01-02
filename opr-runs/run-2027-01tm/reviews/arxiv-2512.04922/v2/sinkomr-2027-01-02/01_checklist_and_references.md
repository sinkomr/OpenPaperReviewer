# Phase 1: checklist and reference triage

## A. Checklist
Core cards (all seven apply):
- P-1 C-AVAILABILITY: data behind Table 1 and Figs. 2-4 available?
- P-2 C-AVAILABILITY: fitting and DFT analysis reproducible?
- P-3 C-UNCERTAINTY: uncertainties stated and meaningful (Table 1)?
- P-4 C-UNCERTAINTY: propagated into D, tau_so; calibration of Raman frequency described?
- P-5 C-CONTROLS: comparison where the effect should be absent (capping control, single-layer overlayers)?
- P-6 C-CONTROLS: ordinary alternatives to headline interpretations tested?
- P-7 C-PROCESSING: fit ranges, background subtraction, normalisation stated?
- P-8 C-EVIDENCE: tier-3 claims carried by evidence that excludes ordinary explanations?
- P-9 C-EVIDENCE: more than one independent line per headline claim; conclusions no stronger than results?
- P-10 C-CONSISTENCY: same values in abstract, text, table, captions?
- P-11 C-CONSISTENCY: recomputable numbers reproduce; figures show what text says?
- P-12 C-STATISTICS: number of independent samples stated; scatter fits quoted errors?

Ad hoc items (techniques: Hall/van der Pauw, WAL with HLN, polarised Raman, XAS/XMCD, DFT slab; items written for WAL and Raman):
- P-13 (WAL) Are fits restricted to B well below the transport field? Benchmark: L. E. Golub, arXiv:cond-mat/0412047 [C-001].
- P-14 (WAL) Is the number of coherent channels (HLN prefactor) tested? Benchmark: Steinberg et al., arXiv:1104.1404 [C-002].
- P-15 (WAL) Is the spin-orbit conclusion robust to how D is obtained? Benchmark: none needed (algebra, B_so = ħ/(4 e D tau_so)).
- P-16 (Raman) Do mode assignments follow backscattering selection rules? Benchmark: Kung et al., arXiv:1611.05926 [C-003].
- P-17 (Raman) Are laser power and heating controlled for sub-cm^-1 shifts? No benchmark opened: unverified judgement.

## B. Reference triage
Records of all 55 references were looked up on Crossref and checked with verify_citations.py. All resolve; [41] resolves by DOI 10.1002/pssb.2220840226 (a free-text search first returned another work). The one flag, [3], is a first-author name-format difference. No retraction or correction notice was reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| "[ref]" (LHC) | theoretical basis for D | p. 6 | placeholder, no entry | high |
| 10 | support for MnPc on Bi2Se3 | p. 2 | matches | medium |
| 12 | support for C60 bands | p. 2 | matches | medium |
| 13 | support for organic overlayers | p. 2 | matches | high (alternative explanation) |
| 17, 14-16 | organic-induced SOC | p. 2 | matches | low (17 read) |
| 18 | Berry curvature at localised charges | p. 3 | matches | high |
| 21-23 | interface dipole and orientation | p. 4 | matches | medium |
| 24 | pre-edge assignment | p. 5 | matches | medium |
| 25 | Mn-doped dichroism | p. 5 | matches | low |
| 26 | HLN | p. 6 | matches | high |
| 27 | HLN valid for Dirac fermions | p. 6 | matches | high |
| 28-31 | tau_so benchmarks | p. 7 | matches | high |
| 38 | HOMO/LUMO alignment | p. 8 | matches | medium |
| 43 | SOI softens phonons | p. 8 | matches | high |
| 44-46 | polarisation rules | p. 9 | matches | medium |

Background, low priority, records match: 1-9, 11, 14-16, 19, 20, 32-37, 39-42, 47-55.

Placeholder citations: "[ref]" (p. 6). Relevant uncited work a reader would expect: analysis of WAL beyond the diffusion approximation [C-001]; multi-channel HLN analysis of Bi2Se3 films [C-002].
