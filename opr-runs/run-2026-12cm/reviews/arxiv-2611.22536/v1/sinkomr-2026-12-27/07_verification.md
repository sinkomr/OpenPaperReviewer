# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Borisenko et al., arXiv:1011.5806 | full_text | error | misattributed | year corrected from 2011 to 2010; content unaffected |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources).

How checked: record lookup on all nine (seven matched; the two year mismatches were C-007, corrected above, and C-003, where the arXiv record is 2023 and the review cites the journal year from the paper's reference list). Quotations of C-001 to C-005, C-007 and C-008 were found in the text copies the review read. C-006 and C-009 are abstract-level; their recorded quotations were not re-fetched. No Critical finding rests on either. The published record of C-003 was not confirmed (noted in `citations.json`). The statements taken from C-001 were re-read in that file, and its Fig. 2a and 2d were rendered and inspected.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, rho_Q predicted at 80 K | 0.68 | 0.68 | 0.687 x (41.4/49.8)^(2/25) = 0.687 x 0.985 (Fig. SVIII, Fig. 3c digitized) | yes |
| D-02, rho_Q plotted at 80 K | 0.58-0.59 | 0.565 (SVIII); 0.59 (3d) | pixel reading at 500 dpi | range widened to 0.57-0.59 |
| D-02, near the jump | 0.61 vs 0.40-0.45 | 0.63-0.65 vs 0.45-0.50 at 82-83 K | 0.66 x 0.979; 0.65 x 0.971 | restated at 82-83 K |
| C-03 (D-02), rho_Q^4 at 70 K | 0.39 / 0.30 | 0.38 / 0.29 | 0.787^4; 0.735^4 | yes |
| C-02, BCS estimate, 12.2 meV | 49.85, 49.6, 49.0, 47.1 | 49.85, 49.58, 48.96, 47.10 | Eq. (S72), numerical BCS gap, Tc = 80 K | yes |
| C-02, same with the paper's 19 meV | not given | 49.94, 49.83, 49.57, 48.75 | same, Delta0 = 19 meV | added; finding weaker than stated |
| D-03, loop loses solution | about 57 K; D near 1 to match | 59 K (velocities at each T), 84 K (low-T velocities); D = 0.55, 1.05, 0.88 at 50, 70, 80 K | x = (4 kT / 2 pi D c_x c_y)(-ln(1 - exp(-m/kT))), m = m0 exp(-25x/4) | partly; sensitivity added |
| D-01, 2Delta0/(kB Tg) | 4.24 | 4.24 | 38 / (0.08617 x 104) | yes |
| D-01, Tg for a 100 meV gap | near 270 K | 274 K | 100 / (4.24 x 0.08617) | yes |
| D-06 | 0.3517 vs 0.3623, 3% | same | 2 pi / (5 x 3.468) = 0.3623 | yes |
| B-08 | 5%, about 3 error bars | 5.1%, 3.2 | (50.05 - 47.5) / 50.05; 2.55 / 0.8 | yes |
| D-05 | c_y/c_x about 2.4 | 2.4 | 0.63 / 0.26 | yes |

## 3. Quotations

Claim texts were matched against the paper's text by `build_claims.py`: 25 of 28 found exactly. Not matched: C-03, D-05, D-06 (mathematical symbols and line breaks; none is Critical or Major). Short quotations used in the Critical and Major blocks (SIII assumption, the 38 meV wording) were matched.

## 4. Consistency

Before the corrections below, `build_claims.py` reported no difference between the blocks, the synthesis table and `claims.json`. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 (Critical) | The excitonic origin is a stated premise, supported by stable 1x1 DFT phonons | yes, in the A-03 block | none | — |
| E-01 (Critical) | Three gap signatures (R, dI/dV, linewidths) set in above the Raman temperature, and the model reproduces the window | yes, B-03 and E-01: none probes excitons or their phase; no one-device comparison | none | — |
| E-02 (Critical) | It is offered as theory plus consistent data | yes, blocked by E-01 | none | — |
| B-03 (Major) | SII linewidths give an independent onset near 90-100 K; the value is quoted as approximate | yes, in the B-03 block | none; companion device spread restated | — |
| C-01 (Major) | Energy, softening, annealing shift and model fit together favour a pinned phason | yes, in the C-01 block | none | — |
| C-02 (Major) | SIII gives three arguments, about the excitonic condensate; Fig. SVI is a separate test of a lattice amplitudon | no: the block omitted the disorder argument and judged the claim by Fig. SVI | verdict lowered from Unsupported to Partially Supported; severity stays Major | SIII p.18, energy scale 38 meV against 50 cm^-1: holds within the excitonic premise. It does not cover a lattice-coupled mode, so C-01 still needs narrowing |
| D-01 (Major) | The 38 meV input is stated as estimated from data, and the 104 K closing follows | yes, in the D-01 block | none | — |
| D-02 (Major) | The loss of order at 84 K comes from the self-consistent loop, not from the plotted amplitude | no | verdict lowered from Contradicted to Partially Supported; severity stays Major | p.4 with Fig. 3c and SI Eq. (S13): the gap collapses and order is lost there. The plotted curve and the intensity comparison still fail the stated equations |
| D-03 (Major) | The abstract says "Theoretically, we attribute" | yes, stated as a model mechanism | none; estimate restated with its sensitivity | — |
| D-04 (Major) | Two inputs are disclosed and the outputs are close to the data | yes; stating the inputs does not answer the missing parameters or the plot | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 judged Contradicted although the claim (abrupt loss near 84 K) does not rest on the plotted values | Partially Supported; numbers restated | group_D, synthesis, claims | D-02 | yes |
| 2 | C-02 omitted one of the paper's three arguments; estimate used only a 12 meV gap | block rewritten; 19 meV result added; Partially Supported; unmarked recollection marked | group_C, synthesis, claims | C-02 | yes |
| 3 | D-03 stiffness estimate presented without its sensitivity | range 57-84 K stated | group_D, synthesis | D-03 | no |
| 4 | Companion Device 2 resistance minima given as 90-110 K | about 90 K to above 150 K, one direction none up to 200 K; the spread is larger than stated | group_B, synthesis | B-03, E-01 | no |
| 5 | C-007 year; C-003 published record unconfirmed | corrected; noted | citations, synthesis | D-03 | no |
| 6 | Figure for I-6 placed under I-1 | moved | synthesis | D-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-007 was marked corrected and remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-006, C-009 (and the published version of C-002) were read only as abstracts or preprints, as recorded.
