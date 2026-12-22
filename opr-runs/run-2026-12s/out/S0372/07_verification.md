# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 to C-015 | paper's refs [9], [19], [20], [21], [24], [28], [40], [48], [51], [53] | metadata | could not open or not opened | none | kept as unverified; no Major finding or Contradicted verdict rests on them |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records checked with verify_citations.py. Each of the five quotations was matched against the downloaded text. Three were replaced because they did not support the statement (C-001: named the exchange velocity only; C-003: the title; C-004: gave no rate).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 limits | 202, 751 ns | 202, 751 ns | independent solve of S50-S56 (implicit relaxation to steady state) | yes |
| D-01 transport-layer charge | 1.7, 3.3 µs | 1.73, 3.31 µs | (n+p+aE nETL+aH pHTL)/2G | yes |
| D-01 slowest pole | 0.63, 1.2 µs | 0.63, 1.20 µs | eigenvalues of the Jacobian | yes |
| D-01 intensity dependence | 383-166 ns; 1.55 µs-582 ns | same | G = 2.5e20, 5e21 | yes |
| D-01, C-05 kint halved/doubled | 323/126 ns; 1.15 µs/479 ns | same | re-solve | yes |
| D-01 dE and n_phi | 196-199 ns; 199-219 ns | same | re-solve | yes; but the spiro n_phi is unconstrained in S11 (added) |
| C-05 range of Fig. S11 | not stated | 423-89 ns | kint 2e-10 to 2e-9 | added |
| D-09 | 55, 48 mV | 55, 48 mV | 2kT ln 2.9; kT ln 6.5 | yes |
| C-11 | 3.2e-7, 4.3e-7 cm3/s | same | alpha kint exp(dE/kT) | yes |
| C-10 | 5.6 ns | 5.6 ns | 4d^2/(pi^2 D) | yes |
| D-08 | 2.9; 2.55 | same | 560/190; sqrt 6.5 | yes |
| A-04 fast-pole ratio | 1.5 to nearly 3 | treated 1.5-2, control up to about 2.8 | Fig. 4c and S16a re-read at 400-500 dpi | yes |
| A-04 slow pole, control | agrees except at lowest intensities | differs about 1.4-1.6 times above 0.7 suns | S16a | no; corrected |

## 3. Quotations

All 41 claim texts were compared with the paper. 32 matched build_claims.py; the other 9 are split by the two-column extraction. B-04 and the 8 others (B-07, C-01, C-02, C-04, C-07, C-08, C-09, C-13) were found verbatim in column-wise extraction or in the second text extraction. No claim text was changed.

## 4. Consistency

claims.json was built from the registry and blocks with build_claims.py. After the changes below, the blocks, the synthesis table and claims.json agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (Major) | The paper states the fast constant differs by up to 2 and blames cabling; the slow one agrees (Fig. 4c) | partly | answered with evidence: S16a control differs in both constants above 0.7 suns, unstated; abstract keeps "the same two" | — |
| D-01 (Major) | (n+p)/2G reduces to S5 for n = p and is what PL probes in the absorber; it is offered as an upper limit | yes | answered; range over the S11 kint profile added. Major kept | — |
| D-02 (was Major, Unsupported) | 200 ns is offered as an upper limit and 190 ns lies under it; nothing further is drawn from the closeness | no | verdict raised to Partially Supported, severity lowered to Minor | p.6 (device paragraph and conclusion): the device values come from their own IMPLS fit (eqs. 9-11), so they stand without the agreement; the weakness of the limit is carried by D-01 |
| D-03 (Major) | Both fits reproduce the spectra (Figs. 4, S15, S17) | yes | kept; control slow-pole mismatch added | — |
| D-04 (Major) | A 2.5 m cable is in the IMVS path only | yes (readout delay considered) | kept; the control slow constants are not covered by the explanation | — |
| D-05 (Major) | Three frequencies give three times with no extra measurement | yes | kept | — |
| C-05 (Major) | S11 still shows a minimum in kint and a 35-55 % cost rise is not nothing | partly | kept: the plotted range moves the control limit from about 420 to 90 ns | — |
| E-01 (was Major, Partially Supported) | tau_tr and kint each have a minimum in all three stacks with the other parameters re-optimised, so the two processes are separated; the claim says nothing about precision | no | verdict changed to Supported, severity removed | Figs. S10-S12: bounded minima for both parameters in every stack; precision of spiro kint is judged in C-05 |

Severity re-rated on the rubric tests: A-04, D-01, D-05 are headline claims that stand in narrower form (Major); D-03, D-04, C-05 narrow or leave unsupported a substantial conclusion (Major).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Slow pole said to agree; in the control cell it does not above about 0.7 suns | stated | group_A, group_D, 00, 05, 06 | A-04, D-03, D-04, D-07 | no |
| 2 | Spiro n_phi presented as a plot reading; its profile is flat. kint range not propagated | stated, range added | group_C, group_D, 05, 06 | D-01, C-05 | no |
| 3 | D-02 rated beyond its effect | Partially Supported, Minor | group_D, 05, 06 | D-02 | yes |
| 4 | E-01 finding duplicated C-05 and was answered by Figs. S10-S12 | Supported | group_E, 06 | E-01 | yes |
| 5 | A-06 confidence High though the general statement rests partly on unread sources | Medium | group_A, 06 | A-06 | no (confidence) |
| 6 | Three weak supporting quotations | replaced | citations.json, ref_8, ref_25, ref_50 | A-05, C-03, C-13 | no |
| 7 | Cited but unread sources missing from the citations table | added as unverified | citations.json, 06 | A-02, C-13, others | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [19]-[21] (A-02, Cannot Evaluate); [40], [51] (C-13, Cannot Evaluate); [9], [24] (cited by the paper for E-04; the verdict rests on C-001); [28] (eqs. (1)-(2), checked directly); [48] (C-10, the diffusion formula as the paper gives it); [53] (the paper's statement on QFLS and Voc; no verdict rests on it).
