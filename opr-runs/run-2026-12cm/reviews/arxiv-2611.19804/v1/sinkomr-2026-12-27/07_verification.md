# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source ended as error or could not open. One record lookup reported a mismatch, C-016 (A. Damascelli et al.): the identifier was the arXiv preprint, dated 2002, against the 2003 publication in the reference. The identifier is now doi:10.1103/RevModPhys.75.473, which matches in author, year and title. The text read is still arXiv:cond-mat/0208504v1.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-014, C-016 (14 sources). C-004 and C-005 are abstract only. The recorded quotations of the other twelve were matched mechanically against the copies held for this run; those of C-004 and C-005 are those of the abstracts (C-004 checked again through OpenAlex and the OSTI record, neither of which gives a full text).

Also checked in the sources behind Critical and Major findings: C-001 Eq. 1 (sin kx a sin ky b, same axis setting a, b, c as the paper) and Eq. 2 (the sublattice-exchanging operations all carry the half translation); C-001 on the stoichiometric ground state; C-002 (splitting along Γ-Z, about 20 meV band shift between 6 and 170 K); C-003 (similar velocities, persistence to 1.5 K); C-011 Table I (independent linear terms for a single mirror).

## 2. Numbers

The curves of Fig. 3c were traced again from the source figure by pixel colour (10 complete curves; axis -0.4 to 0 Å^-1) and refitted with a separately written least-squares routine.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 2, 80 K two-Lorentzian | d 0.065, FWHM 0.102, weights 1 : 0.59, r.m.s. 0.3 % | 0.064-0.065, 0.102, 1 : 0.60, 0.2 % | LM fit, linear background | yes (updated) |
| Topic 2, 80 K one Lorentzian | r.m.s. 3.1 % | 3.08 % | same | yes |
| Topic 2, 90-120 K single fits | FWHM 0.169, 0.173, 0.166, 0.170; r.m.s. 1.3, 0.6, 1.1, 0.2 % | 0.169, 0.174, 0.166, 0.170; 1.30, 0.66, 1.12, 0.29 % | same | yes |
| Topic 2, synthetic 0.045 / 0.055 / 0.065 | r.m.s. 0.6, 1.3, 2.9 % | 0.56, 1.19, 2.60 % | pairs 1 : 0.59 at -0.23, one Lorentzian plus linear background | yes, except 2.9 → 2.6 (corrected) |
| C-03, 80 K refit | 0.067 equal widths, 0.057 free | 0.064, 0.065 | traced 80 K curve | no (corrected; the model-dependence statement removed) |
| Plotted 110, 120 K curves have shoulders | present | present in the red curves | enlarged crop of Fig. 3c | yes |
| E-03 Hamiltonian | ΔE = 2 sqrt(A² kx² + (B² + C²) kz²) | same | mirror normal to c: kz, σx, σy change sign; allowed kx σz, kz σx, kz σy; all even under time reversal | yes |
| E-03, F-01 surface symmetry | only the mirror normal to c survives at (010) | same | Pnnm: E, 2z, inversion, mz without translation; 2x, 2y, mx, my with (1/2,1/2,1/2). Only E and mz neither reverse nor shift y | yes |
| B-08 | 3.9 %, 26 cells; 4.5 % = 0.089 Å^-1 | 3.91 %, 25.6, 0.0887 | 0.077 / (2π/3.19); 0.045 × 1.970 | yes |
| E-01 | ΔE about 40 meV | 41 meV | 0.53 × 0.077 | yes |
| I-1 | 10 % of Sb replaced | 10 % | 0.2 / 2 | yes |
| B-04 geometry | cut at 0.15 Å^-1, inner radius 0.16 | 0.151, 0.163 | 55 px × 0.00274; (0.15 + 0.175) / 2 | yes |
| 00, Fig. 2h black dots | -5 to -60 meV | about -5 to -35 meV | enlarged crop | no (corrected) |

## 3. Quotations

All 35 claim texts were compared with the paper's text: 34 match exactly. C-05 does not match only because a page break and the Fig. 3 caption interrupt the sentence; checked by hand on pp. 3-4, verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was brought into line for B-04, D-01 and F-04. No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | The wording is "suggesting"; temperature and doping were tested | yes, I-1 and E-04 | none | — |
| E-02 | p. 5 says splitting alone does not pin down the structure | yes, E-02 block | none | — |
| F-02 | It is only a postulate, "may be consistent" | yes, now stated in the block | none | — |
| F-01 | Surface states reach into the bulk and keep its symmetry | yes, I-2 | none | — |
| C-02 | Unequal intensities should keep the MDC asymmetric; p. 4 already calls the width jump likely not physical | yes; the paper's conclusion of suppression does not allow for the limitation | none | — |
| C-04 | "apparently"; Δk already falls up to 80 K | yes, C-03 | none | — |
| E-03 | p. 3 allows Rashba and goes on to test it | now in the block | severity kept | — |
| E-04 | Symmetry and spin-orbit coupling are unchanged at 10 % Te | yes | none | — |
| B-04 | β- disperses and β+ does not; a rigid shift would keep the shapes alike even on a grazing cut | no: the old argument (grazing alone makes them differ) was wrong | argument replaced by the Fermi-cutoff one; verdict kept; severity Major → Minor | p. 5 rests the ferromagnetism argument also on "the extremely anisotropic splitting", and p. 3 and Fig. 2a-f establish the anisotropy without Fig. 2g, h. Only E-07 (Minor) uses the statement |
| F-04 | It is offered only as "a possible corollary" | partly | severity Major → Minor | p. 5: a side corollary; the abstract and outlook draw nothing from it and no claim depends on it, so the other conclusions stand once it is withdrawn |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 reasoning: a grazing cut does not by itself change the shape of a rigidly shifted band | Rewritten around the Fermi cutoff; severity Minor; issue I-4 removed | group_B, 05, 06 | B-04, E-07 | severity only |
| 2 | D-01 "Contradicted": the cited source does report a ferromagnetic phase (x = 0.2) and the claim names no composition | Partially Supported; reference verdict "Supports in part" | group_D, ref_23, 06 | D-01 | yes: Contradicted → Partially Supported |
| 3 | F-04 rated Major | Minor; issue I-5 removed, moved to minor points | group_F, 06 | F-04 | severity only |
| 4 | [32], [33] described as not supporting, although both report p-wave-like splitting from non-collinear order | Wording narrowed to the collinear case | group_F, ref_32, ref_33, 06 | F-04 | no |
| 5 | C-03 refit values and model dependence | Replaced with recomputed values | group_C | C-03 | no |
| 6 | Synthetic residual 2.9 % | 2.6 % | 05, group_C | C-02 | no |
| 7 | Cut geometry: "splitting does not return beyond the minimal cut" overstated, as the overlay reaches little past kz = 0 | Reworded | group_B, 05 | B-01 | no |
| 8 | Surface-symmetry wording: not every exchanging operation is simply a shift along b | "reverses b or shifts by half a cell along b" | group_F, 06 | F-01 | no |
| 9 | A-02 omitted that the cited work finds an ordinary antiferromagnetic mean-field ground state for stoichiometric FeSb2 | Added | group_A, ref_16, 06 | A-02 | no |
| 10 | Remark on overlapping authorship of earlier work, not needed for the assessment | Removed; point restated about the text | 06, ref_8 | B-01 | no |
| 11 | C-016 identifier; C-004 search note | Updated | citations.json | — | no |
| 12 | Fig. 2h energy range in extraction | Corrected | 00 | B-04 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 and C-005 were read as abstracts only, and most other sources as preprints. Refs [27] and [38] of the paper were not opened and no finding rests on them. The refits use plotted fit curves, not raw data.
