# Verification log

Done in a fresh context: yes
Web access: yes (restricted network; some hosts blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-017 | Volckaert et al., Adv. Mater. 35, 2301907 (2023), the paper's ref. 25 | metadata | could not open | none | added as unverified; no verdict rests on its content; A-02 confidence lowered to Medium |

Valid: C-001 to C-016 (16 sources). The record lookup matched 12, timed out for C-001, C-010 and C-011 (title and authors matched by hand on the opened files), and differed only in year for C-012 (2020 preprint, 2021 journal). C-009 carries a publisher correction that was not read. C-008 was upgraded from abstract to the arXiv version (2302.01719). The recorded quotations were matched by program against the saved files; those for C-001, C-008 and C-010 were not matched that way (symbol, newly replaced quote, column break), and C-001 and C-010 were found by search in the files.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 gap-like drift | 15-20 meV | 15 meV | Figs. 2b, 3b: 0.259 - 0.244 eV | yes |
| D-02, C-05 300 K shift | 65-83 meV | 65; 83 | Fig. 3c: 0.245 - 0.180; Fig. 8c: 0.263 - 0.180 | yes |
| D-02 like-for-like drift, 3.0 to 26.5 ps (added) | 16 vs 9-12 meV | same | 300 K: 0.196 - 0.180; 110 K: 0.253 - 0.244 (Fig. 2b fit), 0.256 - 0.244 (Fig. 3b) | new |
| D-03 | Tc about 160 K for Δ = 20 meV | 160 K | 1.764 kB 160 K = 24.3 meV; tanh(1.74 sqrt(160/110 - 1)) = 0.826; product 20.1 meV. At 150 K: 17.8 meV | yes |
| D-01 upper-peak shift | about 120 meV | 118 meV | 0.362 - 0.244 eV | yes |
| B-05 SPV sensitivity | about 10 meV | 10 meV | 2 eV·Å × 0.005 Å⁻¹ (slope checked on Fig. 7b) | yes, order of magnitude |
| E-03 density at 60 µJ/cm2 | 6x10^19 cm^-3 | 6.0x10^19 | 60e-6 J / 2.48e-19 J = 2.4e14 cm^-2; x 0.5 / 2e-6 cm | yes (assumed inputs) |

## 3. Quotations

All 34 claim texts were matched against the raw text: 28 exact, 5 as words only (A-03, B-04, C-04, D-03, D-06; formulas and symbols, compared by hand and correct), 1 not found (B-07; a line-break hyphen in "exciton-driven", verbatim on p. 6). D-02 uses an ellipsis that drops the clause naming the two delays; the meaning is unchanged. The paper's hedge "may be interpreted" is now noted in the D-02 block.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | The 300 K single peak is the cooling conduction-band edge, not the exciton level; and the gap is only offered as "may be interpreted" | no | answered with evidence: like-for-like late-time drift; hedge noted | — |
| D-03 (Critical) | It is an estimate and a lower bound | yes (input is unestablished) | none | — |
| F-02 (Critical) | Hallmarks are suggestive, and the abstract says only "consistent with" | yes, in F-01 and F-02 | none; the conclusion's wording has no surviving narrower form that keeps a hallmark of condensation | — |
| F-03 (Critical) | Non-resonant pumping is shown | yes | none | — |
| A-02 (Major) | E_F position rests on earlier ARPES, ref. 25 | no | answered; confidence High to Medium | — |
| B-05 (Major) | Fig. 7b shows no rigid valence-band shift | yes | none | — |
| B-07 (Major) | Coherent excitons would have dephased long before 26.5 ps, so the exclusion stands; if not, coherence is what is claimed | no | severity lowered to Minor | p. 6 and p. 3, Fig. 1c (lifetime): excitons coherent over that time would be the claimed state, so no conclusion changes |
| C-01 (Major) | Flattening is clear and the hat is visible at 3 ps | yes | none | — |
| C-02 (Major) | The sentence says only "suggestive" | yes | none | — |
| C-04 (Major) | A two-peak fit was tried at 300 K and overfits (Fig. 8b) | yes | none | — |
| C-05 (Major) | 25 meV is the shift after the fast cooling; the value supports no conclusion | partly | severity lowered to Minor, confidence to Medium | Fig. 2b (110 K upper peak cools about 120 meV too) and p. 7, Fig. 3c (no-pairing argument rests on dispersion shape): every conclusion stands once the number is corrected |
| D-01 (Major) | The paper calls 100 meV an upper bound | partly | answered: p. 6 still uses EB as a bound-state energy | — |
| D-04 (Major) | The comparison values are right | yes | none | — |
| E-02 (Major) | The description is only phenomenological | yes | none | — |
| E-03 (Major) | Dispersions do overlap | yes | none | — |
| F-01 (Major) | "Consistent with" is a weak claim | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The whole 300 K shift (65-83 meV) was compared with the 110 K lower-peak drift, although it includes hot-carrier cooling | Replaced by the 3.0 to 26.5 ps comparison | group_D, 05_methods, 06_synthesis | D-02 | no (still Unsupported, Critical) |
| 2 | B-07 rated Major | Minor, with reason; synthesis moves it to minor points | group_B, 06_synthesis | B-07 | no; Major to Minor |
| 3 | C-05 rated Major, High; summary tied it to the gap reading | Minor, Medium | group_C, 06_synthesis | C-05 | no; Major to Minor |
| 4 | A-02 did not mention ref. 25 | Reply and C-017 added | group_A, 06_synthesis, citations.json | A-02 | no; confidence High to Medium |
| 5 | B-05 described unopened refs. 44 and 52 | Description removed | group_B | B-05 | no |
| 6 | D-01 did not answer the paper's upper-bound caveat | Answer added | group_D | D-01 | no |
| 7 | C-008 read as abstract only | Full-text arXiv version, new quotation | ref_29, citations.json, 06_synthesis | B-07 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (ref. 25), only the statement that the paper relies on it for the position of E_F. The weak-coupling BCS relation used to check the Tc arithmetic is textbook theory and was not checked against ref. 34.
