# Verification log

Done in a fresh context: yes
Web access: yes (several repository and publisher hosts refused or blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Persson, Materials Project entry (2015) | none | could not open | none | kept as unverified; only F-06 (Cannot Evaluate) rests on it |
| C-006 | Poudeu and Kanatzidis, Chem. Commun. (2005) | none | could not open | none | was named in the A-01 block without an entry; sentence dropped, status removed |

Valid: C-001, C-002 (abstract), C-003, C-004 (4 sources). Records match on DOI lookup; the quotations for C-001, C-003 and C-004 were found in the preprint text, and the C-002 abstract was read again through OpenAlex. For C-002, further copies were tried (hdl.handle.net, iris.cnr.it, link.aps.org, infoscience.epfl.ch); none could be reached, so which compositions it studied stays unknown.

## 2. Numbers

Fig. 5 was re-extracted from the vector paths of page 7 with a separate script (derivative by local cubic fit, windows of 11, 21 and 41 points on a 10 mV grid), and the rendered page was checked for axis direction: voltage increases upward in panels d-f and the intensity axis to the right.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 derivative at -0.19, -0.11, -0.07 V | about -36, -51, -3 | -37 to -42, -47 to -50, -8 to 0 | own extraction; sign and absence of a matching maximum unchanged for all windows | yes |
| E-01 n = 2 derivative from -0.4 to 0 V | rises monotonically | rises overall, small ripples | same | no; reworded |
| E-01 / E-02 dotted maxima | -0.18 V (n = 2) | -0.17, -0.11, -0.08 V (n = 2, 3, 4) | highest dot near EF; Fig. 5g plots -0.193, -0.112, -0.072 | n = 2 differs by about 0.02 V; noted in E-01, E-02 |
| E-02 | 62 meV, 33 meV, 1.9 | 62, 32.6, 1.9 | 255 - 193; sqrt(31² + 10²) | yes |
| D-01 | 30 meV step, 44 meV combined error | 30, 43.8 | 95 - 65; sqrt(2) x 31 | yes |
| D-03 implied masses | 0.113, 0.029, 0.039 me | 0.113, 0.029, 0.039 | m = 3.81 k²/ΔE at the ends of the drawn curves | yes |
| D-03 fits over all K-side points | m = 0.062, 0.048; rms 43, 15 meV; slopes -3.9, -4.3, -4.3 | 0.062, 0.048; 43, 15; -3.9, -4.3, -4.5 | own circle centroids | yes, n = 4 slope within scale error |
| D-03 | 0.80 eV against 0.31 eV | 0.80, 0.31 | 3.81 x 0.078² / 0.029; 0.401 - 0.095 | yes |
| C-04, C-05 line extrapolated to M | 105, 19, 35 meV above | about 104, 19, 35-41 | linear fit of K-side points | yes |
| D-02 refit with E(M) fixed | 1.66, 1.52, 1.76 me | 1.68, 1.53, 1.59 | own circle centroids | n = 4 differs; the drawn-curve value (1.57) is consistent, verdict and severity unchanged |
| A-01 c from (00l) | 17.57, 64.1, 75.4 Å | 17.57, 64.09, 75.30 | c = l λ / (2 sin θ) | last one corrected |
| A-01 (0114) position | 29.1°; a = 4.44 Å for 28.47° | 29.07° (a = 4.31), 29.26° (a = 4.27); 4.443 | 1/d² = 4/(3a²) + 196/c² | yes; range added |

## 3. Quotations

All 29 claim texts were matched against the plain text: 17 exact, 9 as words only, 3 not found. The 12 that were not exact (A-03, B-01, C-02, C-05, C-07, D-01, E-01, E-02, E-03, F-02, F-06, F-07) were compared by hand and are verbatim; the differences come from hyphenation, superscripts, subscripts and page breaks.

## 4. Consistency

Verdict, severity and confidence were compared between blocks, synthesis appendix and `claims.json` after the repairs; no difference remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | The dotted curve is a separately measured lock-in second harmonic, arbitrarily scaled; ARPES saddle implies a singularity anyway | yes: scale and offset cannot create extrema; no processing is described; the ARPES saddle is judged separately (C-04) | none (re-extracted and confirmed) | — |
| F-01 (Critical) | Sec. V and Fig. 4 show Sb and Te pz weight and hybridization near M | yes: presence of weight for n = 2 does not show it drives a change with n | none | — |
| C-04 (Major) | Fig. 3f peaks at M, and symmetry requires a turnover there | partly | answered in the block; kept | — |
| C-05 (Major) | Dispersions and Fig. S7 look alike for all n | yes | none | — |
| C-06 (Major) | The paper says the feature is flatter; Fig. 3i is a dome along K-M-K that rises toward Γ | partly | severity lowered to Minor | Sec. V, "although the calculated feature is flatter than the point-like feature observed in ARPES", with Fig. 3i: the broad curvature signs match, and "largely reproduced" stands with that caveat |
| C-07 (Major) | The sentence is hedged ("likely") and the caption says the sum is along a path | yes: it is the only remaining support for a peak in the DOS | none | — |
| B-04 (Major) | SI: pz states of both layers dominate at Γ; wording is "suggest" | yes | none | — |
| B-06 (Major) | Total DOS is called approximate, and no conclusion of the Summary uses the comparison | no | severity lowered to Minor | Sec. V, "The total DOS provides an approximate description of the dI/dV signal"; Sec. VII rests the calculation on dispersions and Fermi surfaces, which stand without this sentence |
| D-01 (Major) | The trend is monotonic in the central values and STS agrees | yes: STS rests on E-01 | none | — |
| D-03 (Major) | Mass is the curvature at the vertex, so a short window is right | yes: the windows differ between compounds and the data are close to linear | none | — |
| E-02 (Major) | Values agree for n = 3 and 4 | yes | none | — |
| E-03 (Major) | Maxima do move with n | yes | none | — |
| F-03 (Major) | An ARPES band feature does approach EF | yes: that is the narrower form | none | — |
| F-04 (Major) | "may host" is outlook | no | severity lowered to Minor | Sec. VII, "may host emergent electronic instabilities": a hedged outlook on which no result depends; the premise itself is judged under F-03 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "monotonically", "no local maximum" overstated; dotted maximum position | reworded; n = 2 position noted; n = 4 coincidence with the dI/dV minimum added | group_E, synthesis | E-01, E-02 | no |
| 2 | Refit mass for n = 4 given as 1.76 me | 1.59 me | group_D | D-02 | no |
| 3 | c = 75.4 Å; uncited-in-table source [15] | 75.3 Å; sentence dropped, C-006 added as removed; a range added | group_A, citations | A-01 | no |
| 4 | M point said to be off the 25 meV grid; it is within about 5 meV | remark removed | group_C, 05_methods | C-04 | no |
| 5 | A six-fold map was called inconsistent with trigonal symmetry; it is invariant under three-fold rotation and expected at kz = 0 | Partially Supported, Medium | group_C, synthesis | C-02 | Contradicted to Partially Supported |
| 6 | Contradiction rested on an abstract that does not say which m were studied | Cannot Evaluate, Low | group_F, ref_13, synthesis | F-05 | Contradicted to Cannot Evaluate |
| 7 | Severity (defence pass); C-06 wording "flat shoulder" | Minor for C-06, B-06, F-04; moved to the minor list; I-5 and I-6 rewritten | groups B, C, F, synthesis | C-06, B-06, F-04 | severity only |
| 8 | "dI/dV has no feature" (for n = 4 its minimum is there) | "no peak or shoulder" | synthesis, 05_methods | E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (reference 10), on which F-06 stays Cannot Evaluate. C-002 was read as an abstract only; B-02 also rests on Fig. 2a, and F-05 is Cannot Evaluate for that reason.
