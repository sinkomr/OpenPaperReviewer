# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Each was fetched again in this phase (arXiv PDFs; the PMC page for C-004), its recorded quotation was found in the text, and the statements attached to it were checked against the relevant passages. Record lookup: 7 matches after one housekeeping change. For C-005 the identifier was the arXiv id (2025) while the reference gives the journal (2026); the identifier is now the journal DOI, doi:10.1103/mnt5-s859. The text read is the arXiv version.

## 2. Numbers

Exact diagonalization was recomputed with code written for this phase (16-state Fock space, S9 Hamiltonian, Table III values, B = 3 T).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1 | 40 µeV at nominal degeneracy, W = t_SO = 0 | 40.3 µeV | E1 + E3 - 2E2 at detuning ±225 µeV | yes, but the wrong place to evaluate it |
| C-03 | lines merge near ±170 µeV | -7 µeV at ±169 µeV, where singlet and polarized triplet cross; -2 µeV at t = 40 | same, at the minimum N = 2 gap | yes; this is where Fig. 3e places the cut |
| C-04, I-1 | t_SO = 60 gives about 114 µeV; W = 60 about 34 µeV | 114.4; 34.1 µeV | same, at the crossing | yes |
| C-09 | slope 2 in t_SO | N = 2 gap 40.6, 81.2, 121.7 µeV for t_SO = 20, 40, 60 (field-normal vector) | level gap | yes |
| C-02 | 143 and 110 µeV | 143.5; 109.7 µeV | -17.5 + sqrt(17.5² + 4t²), t = 80, 63 | yes |
| C-07 | W = +40 gives t ≈ 63 µeV | 63; predicts Δ02-20 = 174 µeV | t = (166 - W)/2 in the S6 expression | yes; context added |
| B-07 | 35 µeV; QD2 about 133-154 µeV | 34.7; 154.3, 154.0, 133.1 µeV | g × 57.88 µeV/T × B_P | yes |
| B-06 (figure read) | QD2 B_P 2.05, 1.9, 1.15 T; QD1 -0.9 to 1.3 T | same, from a 500 dpi render of Fig. S5 | QD1 -0.9 is in panel c | yes |
| B-03 | α12/α11 = 3.7; α22/α21 = 19 | 3.69; 18.75 | from S5 values | yes |
| D-03 | P11 = 0.446 | 0.4456 | two-electron ground state at δ = 0 | yes |
| D-04 | 0.44 ± 0.11 | 0.4375 ± 0.114 | 35/80 | yes |
| D-05 (figure read) | arrow spans about 0.32 meV | about -0.14 to 0.18 meV | Fig. 4a at 300 dpi | yes |
| E-01 | U/t = 23-50 | 22.7-50 | 500 / (22, 10) | yes |
| E-04 | 19.5 nm | 19.5 nm | ħ² / (1.3 m_e × 3 meV nm) | yes |
| Methods topic 6 | lever arms differ by 20-60% | 4%, 22%, 62%, 20% | S5 fit against bias spectroscopy | no: corrected |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 29 exact, 1 as words only (C-09), 3 not found (C-02, C-03, C-05). The four were checked by hand; they differ only through equation and sub/superscript extraction. Recorded source quotations were all found in the sources.

## 4. Consistency

After the corrections below, verdict, severity and confidence agree between blocks, synthesis Appendix A and claims.json (rebuilt with build_claims.py).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | "Within fitting uncertainties"; values are weighted averages and the QD2 points may be disturbed by neighbouring peaks | yes | none: the paper's own points lie far outside their errors and it offers no such exclusion | — |
| B-07 | 35 µeV agrees with earlier work on these membranes | yes | none | — |
| C-01 | The claim is "characteristic of" a serial DQD, and no parameter depends on the geometry | partly | none: a headline claim with a narrower form standing is Major by the rubric; confidence stays Medium | — |
| C-03 | The cut is taken at the observed (renormalized) degeneracy, where for W = 0 there is no t-dependent splitting; the paper's own simulation shows one merged peak there | no | verdict lowered (Contradicted to Partially Supported); severity lowered (Major to Minor) | Fig. 3e,f and Results, Characteristic Energy Scales: the cut ε_S passes through the degeneracy point near δ = ±170 µeV. The argument for no resolvable splitting at W = 0 survives; what remains is a correction for W ≠ 0, and the null result is judged in C-04 |
| C-04 | Results and S7 say that no upper bound can be set | yes | none: the Conclusion and Abstract drop the caveat | — |
| C-07 | The assumption "Setting W = tSO = 0" is stated | yes | none: it rests on C-04 and is carried into the Discussion; zero-field constraint added to the block | — |
| C-08 | S7 states the limits | yes | none: the Abstract still says extracted | — |
| D-01 | S9 says Γ was not fitted and the scale is arbitrary; the comparison is of diagrams | partly | none: the Abstract says spectra are reproduced; headline claim with a narrower form standing. S9 caveat added to the block | — |
| D-02 | A single descriptive clause; pairing rests on field splitting | no | severity lowered (Major to Minor) | Discussion, the clause after Fig. 4's introduction; Abstract and Conclusion claim a paired ground state, not pair transport, and B-05 carries the pairing result, so every conclusion survives |
| D-04 | Hybridization is substantial even with the QD2 values | yes | none: the quoted 0.4 ± 0.1 is narrowed to QD1 | — |
| E-03 | As for C-04 | yes | none | — |
| E-05 | "Oxide" meant complex oxide or LAO/STO | yes | none: the text says oxide host, and the Conclusion repeats it | — |
| B-03 (Contradicted) | "Approximately equally" is relative to QD2 | yes | none: 3.7 is not approximately equal | — |
| C-09 (Contradicted) | t_SO could be defined with another normalisation | yes | none: S9 defines it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The splitting was evaluated at the unrenormalized detuning (40 µeV) and C-03 judged Contradicted, Major | Evaluated where the paper cuts (-7 µeV); Partially Supported, Minor; issue I-1 rewritten and C-03 moved to Minor points | group_C, 05_methods, synthesis, claims.json | C-03, C-04 | yes |
| 2 | D-02 rated Major | Minor; moved to Minor points; I-3 now covers D-01 only | group_D, synthesis, claims.json | D-02 | no (severity only) |
| 3 | Lever-arm agreement given as 20-60% | 4% to about 60% | 05_methods, synthesis | C-05, C-07 | no |
| 4 | QD1 B_P range attributed to Fig. S5b alone | Fig. S5b,c | synthesis | B-06 | no |
| 5 | C-005 identifier year did not match the reference | Journal DOI | citations.json | E-05 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Priority searches behind E-06 were not repeated; that claim keeps confidence Low.
