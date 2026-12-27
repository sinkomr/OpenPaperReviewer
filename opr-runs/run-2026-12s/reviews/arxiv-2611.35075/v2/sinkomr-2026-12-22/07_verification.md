# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error and none was unreachable. Valid: C-001 to C-004 (4 sources). Records matched by identifier. C-001 full text re-opened (quotation, bond lengths, R = 3.29 %, activation energies, entropy, static/dynamic statement, imaginary phonons). C-002, C-003, C-004 abstract.

C-004 ([37]) was mentioned in D-11 without a table entry; it was opened and added. No finding rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08 entropy rise | about 1 J mol⁻¹ K⁻¹, under a tenth of R ln 4 | 0.77 (87–100 K); 1.40 at 117 K | 1.14 − 0.37; 0.77/11.53 = 7 %, 1.40/11.53 = 12 % | no; corrected |
| D-08 units | per formula unit Nb4Se4I4 | yes | C/T ≈ 0.9 at 300 K gives C ≈ 270, near 36R = 299 | yes |
| D-08 R ln 4 | 11.5 J mol⁻¹ K⁻¹ | 11.53 | 8.314 × 1.386 | yes |
| D-02 bar sum | about 10,900 of 13,500 | about 10,900 | 350+1360+2460+2790+2085+1185+490+150+30; 4×15³ = 13,500 | yes |
| D-02 neighbours | 18 within 11 Å | 12 + 6 | a/√2 = 7.62, a = 10.78 Å; applies if the cutoff is between centres | yes, condition added |
| D-05 counts | 240, 528, 1680, 6288, 1104 | same | independent exhaustive enumeration; 4×4×12 gives 24,720 | yes |
| E-03 | 600 cm⁻¹ = 74.4 meV; smallest gap about 0.35 eV | same | 600 × 0.12398; Fig. 9 re-read | yes |
| E-04 | occupation about 3×10⁻⁵ | 3.4×10⁻⁵ | exp(−143.9/14); Fig. 5: 505 band stands higher above background than 710 | yes |
| C-01 | ripple period 0.21 Å | 0.209 Å | 2π/29.9955 | yes |

## 3. Quotations

All 32 claim texts matched mechanically: 30 exact, E-08 as words only (symbols), E-01 not found because it breaks across a page; E-01 was read by hand and is verbatim. Paper quotations in the C-05, D-08, E-05 and E-07 blocks were checked by hand and agree.

## 4. Consistency

claims.json was built from the registry and blocks after all corrections; the synthesis table was updated to match. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 | split peak and 4.6 Å changes show a change | yes (C-01, D-01) | none | — |
| D-08 | only "proposed"; further probes called for | yes: Sec. V also says the data give evidence | none; entropy corrected | — |
| D-09 | [41] supplies the known transition | yes | none | — |
| B-02 | Fig. 10 excludes the competing solution; neutron data reach 10 K | no, for the neutron data | answered in block; severity kept | — |
| C-03 | trigonal matches, tetragonal splitting absent | yes | none | — |
| D-01 | Fig. 4 shows a difference | yes | none | — |
| D-02 | the paper says the result is not sensitive to long-range behaviour | no | severity Major → Minor | Sec. IV B, "is not sensitive to the long-range (inter-tetrahedra) behavior"; no conclusion in Sec. V rests on it |
| D-04 | only "posited"; PDF cannot decide | yes: Secs. IV D, V build on it | none | — |
| D-05 | degeneracy is macroscopic in number | yes: entropy per site vanishes | none | — |
| E-03 | a many-body excitation need not appear in bands | partly | added to alternatives; verdict kept | — |
| E-04 | 510 is some other vibronic feature | yes: the claim says sideband with a 100 cm⁻¹ phonon | none | — |
| E-05 | trigonal symmetry does come from experiment | no | verdict Contradicted → Unsupported, confidence High → Medium; severity kept | Sec. IV C, "Our measurements show a local trigonal symmetry breaking"; the quantitative claim still has no comparison |
| E-07 | some modes broaden and high-energy bands change strongly; "shape" remark is narrower | no | Contradicted → Partially Supported; Critical → Major | Sec. IV C, "Some phonon modes … remain narrow with temperature, while others broaden"; Fig. 5. Spectra vary, so the weaker statement holds; nothing is tied to 93 K |
| E-09 | insulation is reproduced | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | entropy rise overstated; "under a tenth" | 0.8 (1.4 total); about a tenth | group_D, synthesis | D-08 | no |
| 2 | flat contradiction overstated | see defence pass | group_E, synthesis (I-2, §1, §8, §9) | E-07 | yes |
| 3 | Contradicted not shown | see defence pass | group_E, synthesis | E-05 | yes |
| 4 | stated limitation ignored in rating | see defence pass | group_D, synthesis (I-5, §4) | D-02 | severity |
| 5 | neutron panel taken as 90 K; it may be 10 K | B-02 and I-3 reworded | group_B, synthesis, 05_methods | B-02 | no |
| 6 | "would not" stated beyond the abstract | softened | group_D | D-09 | no |
| 7 | [37] without entry; "disorder usually suppresses order" unsupported | C-004 added; sentence removed | group_D, citations, synthesis | D-11 | no |
| 8 | Fig. 8a used as evidence while D-02 doubts it | caveat added | group_D, synthesis | D-08, D-04 | no |
| 9 | finite cross-section behaviour not stated | note added | group_D | D-05 | no |
| 10 | verification line "partial" with no unverified source | "all"; core-card benchmarks are not cited by the review | synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified: none. C-002, C-003 and C-004 were read in abstract only. Checklist items P-17 to P-20 are unverified judgement with no source.
