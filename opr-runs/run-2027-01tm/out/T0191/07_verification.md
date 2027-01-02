# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All 15 records matched the registry lookup (`verify_citations.py`). All 15 recorded quotations were found verbatim in the fetched arXiv text. C-015's volume and pages (Nature 639, 342) were confirmed on Crossref. No version other than the arXiv preprint was opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Cho et al., bulk 2H-NbSe2 | full_text | error | unsupported (cited for the modulation size depending on the system) | statement rewritten in F-05; status corrected |

Valid: C-001 to C-013, C-015 (14 sources). C-001 and C-007 were given more specific quotations.

Reading of the sources behind Major findings:

- C-001, C-002 (refs. 66, 67): they do report a directional in-plane orbital moment, for C3-breaking states. The draft's "do not support" was too strong. Changed to support in part.
- C-010 to C-012 (refs. 68 to 70): none shows a threefold anisotropy of a C3 superconductor. C-011 reports a hexagonal in-plane anisotropy in a trigonal crystal, which favours the review's point.
- C-013: isotropic to sixfold across the tricritical point, as stated. It also gives the modulation as 0.8 % of the largest gap.
- C-009: the formula in `calc/ising.py` is Eq. (8) of the source with Δso = λI/2.
- C-003: B∥-driven reversal at ν = 1, elliptic boundary and the Hartree-Fock sign conflict are all there. C-004, C-005, C-006 report spin-triplet or spin-polarized superconductivity. C-007 gives λI ≥ 120 µeV.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-3, E-02, G-02 | critical B∥ 0.13, 0.36, 0.59, 1.02 T (λI = 0, 30, 60, 120 µeV) | same | `calc/ising.py` rerun; digamma routine checked at 0.5 and at large argument | yes |
| I-3 | 0.9 T needs λI near 100 to 120 µeV | 0.88, 0.96, 1.02 T at 100, 110, 120 µeV | Tc0 = 100 mK, T = 10 mK | yes |
| G-02 | λI/2μB = 0.52 T | 0.518 T | 60/(2×57.88) | yes |
| I-1, symmetry | quadratic response isotropic under C3; cos 3θ term cancels in ΔBC | same | C3 invariants are B², B³cos 3θ, B³sin 3θ, then sixth order. A valley-odd h(θ)τz adds to B⊥: edges become ±BC − h, width unchanged to first order in h. IC+ plus \|IC−\| and Tc are even in B for a time-reversal-symmetric parent state, so period 60° | yes, with the time-reversal condition added to F-04 |
| D-02 | fit at ν = 0.996 to 1.029; model C = −1 below 0.996; data to 0.956 | same | fig. S10A, E; Fig. 1I | yes |
| D-03 | λI ≈ 64 and 57 µeV | 64, 57 | 2Mz·a with Mz/μB = √(1 − (b/a)²) | yes |
| D-04 | factors of 4 to 5 | 0.15/0.03 = 5; 0.13/0.03 = 4.3 | fig. S11E, Fig. 2 caption | yes |
| E-04 | 203, 234, 128 nm | same | √(Φ0/2πBC2) | yes |
| I-2 | domes move about −0.2 in ν | −0.2 to −0.3 | Fig. 4A–C | yes |
| C-06 | plateaus 0.88, 0.80, 0.72 h/e² | consistent | Fig. 2H | yes |

## 3. Quotations

All 40 claim texts were matched mechanically against the paper's text: 39 exact, 1 (F-05) as words only. F-05 was checked by hand at p. 7 and differs only in a dash at a line break. The short quotations in the synthesis and in the Major blocks ("(if it exists)", "is yet to be explored", "substantially smaller than the critical B∥ of the three SC states", "generally anisotropic") were found in the paper.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table agrees after the C-05 change. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | "Orbital magnetism" means a spontaneous in-plane moment as in refs. 66 and 67, which needs broken C3 and would be directional, so isotropy does speak against it | partly | verdict lowered from Unsupported to Partially Supported; confidence High to Medium; severity stays Major, because SI 8.2 and 8.4 go on to neglect in-plane orbital coupling altogether | p. 5, the sentence with refs. 66 and 67: it establishes only that no directional moment of that kind dominates |
| D-01 | The evidence is isotropy together with the elliptic boundary and an SOC model also used by ref. 42, which expects B∥ to couple to spin under C3z | yes (consistent description allowed; isotropy does not discriminate) | none | — |
| D-02 | SI 8.2 states that the region below BT⊥ = 0.5 T is attributed to metastable states and that no λI is extracted there | yes | none. The main text says the relation "matches well" and calls the account consistent with experiment without this limit, and the headline loops lie in that region | — |
| F-04 | Only a C3-symmetric threefold pattern was meant to be excluded, and a valley-polarized parent state could give one, visible in the measured half circle | partly | answered: time-reversal condition added to the block; no size is predicted for such a term and the leading term is isotropic | — |
| F-05 | Only FFLO "as in NbSe2" is excluded, which has a sixfold signature | yes | answered with evidence: C-013 gives 0.8 % of the gap, far below what Fig. 4I resolves | — |
| G-01 | Field-induced superconductivity far above the Pauli estimate is widely read as spin-polarized, and the Discussion is suitably cautious | yes | none; the Abstract says "compelling" and no probe measures spin | — |
| G-03 | The assignment says "likely"; λI was extracted on the electron side and may be larger for the SC2 band | partly | answered in the block and in I-3; wording "conflicts" softened; blocked-by G-02 removed, since G-03 does not fail because of G-02; severity stays Major, as the pairing assignment would have to be withdrawn or given λI | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Refs. 66 and 67 described as not supporting the anisotropy; C-05 judged Unsupported | support in part; C-05 rewritten | group_C.md, ref_66.md, ref_67.md, 06_synthesis.md, citations.json | C-05 | yes: Unsupported to Partially Supported |
| 2 | Period argument for F-04 lacked its time-reversal condition | added | group_F.md | F-04 | no |
| 3 | C-014 cited for something it does not say | rewritten; C-013's 0.8 % added | group_F.md, citations.json | F-05 | no |
| 4 | G-03 listed as blocked by G-02; "120 µeV" worded as if 100 to 120 lay within the lower bound | removed; reworded | group_G.md, 06_synthesis.md | G-03 | no |
| 5 | "the data show C = +1" without "at low B⊥" | added | group_D.md, 06_synthesis.md | D-02 | no |
| 6 | Refs. 68 to 70 verdicts did not say what is unsupported; PdCoO2 sixfold-type pattern not used | clarified | ref_68.md, ref_69.md, ref_70.md, group_F.md | F-04 | no |
| 7 | "upper end of the SOC range" for a lower bound | reworded | ref_79.md | D-03, G-02 | no |
| 8 | Fig. 3 caption error (B⊥ = 0.5 T for B∥ in panel I) not listed | added to cosmetic points | 06_synthesis.md | none | no |

Final sweep: after corrections, no use remains of the C-014 statement that was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the 15 in the citations table. Published versions and the correction to ref. 75 were not opened, and ref. 73 was not looked up; no finding rests on them.
