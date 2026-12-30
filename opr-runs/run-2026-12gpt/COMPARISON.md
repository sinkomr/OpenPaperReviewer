# Terra, Sol and Claude reviews of the same five papers

Run `run-2026-12gpt`, written 2026-12-29. Every review used OpenPaperReviewer 0.2.6 (commit 3a4b78a9) at medium effort, with Phase 7 done in a separate context.

| Name here | Model | Tool | Reviews |
|---|---|---|---|
| Terra | gpt-6.1-terra | Codex CLI 0.180.0 | `reviews/<row>-terra` on this branch |
| Sol | gpt-6.2-sol | Codex CLI 0.180.0 | `reviews/<row>-sol` on this branch; the C0512 folder has not been added yet |
| Claude | claude-sonnet-5-6 | run-2026-12sc | commit 5e4dc0ae, folders listed in that run's manifest |

This file was written by a Claude model (Opus 5.6) that also managed the run. It compares against a Claude review, so treat the judged part with that in mind.

**This comparison names no winner on quality.** More claims or more findings do not make a better review. Nobody has checked which findings are right. There is one review per model and paper, and five papers cannot settle small differences.

## Part 1. Counted

A script took these numbers from each review's `claims.json` and `citations.json`, the run manifest and the Codex session logs.

**Terra failed on C0454.** It stopped early each time and used all 8 continuations. Its files call themselves incomplete, and no verifier ran. Its row is shown for the record and should not be compared with the others.

### Claims, verdicts and sources

PS = Partially Supported, CE = Cannot Evaluate. Sources are the entries in `citations.json`.


**C0503** · arXiv:2607.00683v1 · Facet-selective ballistic supercurrent in a weak topological insulator

| Model | Claims | Supported | PS | Unsupported | Contradicted | CE | Critical | Major | Sources confirmed | corrected | unverified |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Terra | 26 | 10 | 11 | 1 | 0 | 4 | 0 | 10 | 6 | 0 | 0 |
| Sol | 68 | 31 | 24 | 5 | 3 | 5 | 1 | 20 | 22 | 0 | 31 |
| Claude | 35 | 14 | 10 | 9 | 1 | 1 | 3 | 13 | 9 | 1 | 0 |

**C0512** · arXiv:2606.29749v1 · Electronic inhomogeneity in Cs- and Sb-terminated surfaces of CsV3Sb5

| Model | Claims | Supported | PS | Unsupported | Contradicted | CE | Critical | Major | Sources confirmed | corrected | unverified |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Terra | 24 | 6 | 14 | 4 | 0 | 0 | 3 | 7 | 5 | 0 | 7 |
| Sol | 68 | 20 | 35 | 9 | 2 | 2 | 4 | 16 | 9 | 0 | 60 |
| Claude | 38 | 9 | 13 | 13 | 2 | 1 | 4 | 8 | 14 | 0 | 0 |

**C0454** · arXiv:2607.14344v3 · Collapse and Inversion of the Josephson Potential in a Strongly Driven Superconducting Circuit

| Model | Claims | Supported | PS | Unsupported | Contradicted | CE | Critical | Major | Sources confirmed | corrected | unverified |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Terra (failed, partial) | 10 | 6 | 3 | 0 | 0 | 1 | 0 | 2 | – | – | – |
| Sol | 158 | 73 | 74 | 4 | 3 | 4 | 0 | 12 | 12 | 1 | 0 |
| Claude | 39 | 25 | 5 | 8 | 1 | 0 | 0 | 1 | 9 | 1 | 0 |

**C0149** · arXiv:2610.34382v1 · Nodeless d-wave pairing in monolayer FeSe

| Model | Claims | Supported | PS | Unsupported | Contradicted | CE | Critical | Major | Sources confirmed | corrected | unverified |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Terra | 23 | 11 | 8 | 1 | 0 | 3 | 0 | 5 | 4 | 0 | 1 |
| Sol | 48 | 28 | 13 | 2 | 0 | 5 | 0 | 10 | 51 | 2 | 0 |
| Claude | 23 | 14 | 5 | 0 | 1 | 3 | 0 | 4 | 11 | 0 | 0 |

**C0121** · arXiv:2611.10669v1 · Identifying Contributions to the Superconducting Diode Effect

| Model | Claims | Supported | PS | Unsupported | Contradicted | CE | Critical | Major | Sources confirmed | corrected | unverified |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Terra | 25 | 13 | 11 | 1 | 0 | 0 | 0 | 2 | 5 | 0 | 0 |
| Sol | 75 | 45 | 24 | 3 | 3 | 0 | 0 | 8 | 12 | 1 | 39 |
| Claude | 35 | 15 | 15 | 4 | 1 | 0 | 0 | 4 | 9 | 0 | 0 |

Source counts are not like for like. In C0503, C0512 and C0121, Sol also listed 31 to 60 references that it checked only as bibliographic records, and marked them "unverified". The other reviews list far fewer sources. "Confirmed" can also mean an abstract or summary was read: in C0149, Sol checked 16 sources in full text and 37 from abstracts or summaries.

### Time and allowance (Terra and Sol)

Running time leaves out waits for the five-hour reset. Tokens in include cached tokens. "Counted" continuations are those that count towards the limit of 8; "limit" ones only resumed a thread that the usage limit had cut off. Allowance is from the logs, which report whole percentages, on a ChatGPT Plus plan. A five-hour figure above 100% means more than one window.

| Paper | Model | Running time | Tokens in | of which cached | Tokens out | Continuations (counted + limit) | Five-hour allowance | Weekly allowance |
|---|---|---|---|---|---|---|---|---|
| C0503 | Terra | 9 min 7 s | 2,941,416 | 2,773,813 | 25,566 | 0 + 0 | 8% | 1% |
| C0503 | Sol | 55 min 32 s | 52,591,589 | 51,868,188 | 120,138 | 0 + 1 | 99% | 16% |
| C0512 | Terra | 7 min 19 s | 2,336,027 | 2,184,809 | 19,380 | 0 + 0 | 6% | under 1% |
| C0512 | Sol | 51 min 26 s | 31,071,887 | 30,656,220 | 82,349 | 0 + 0 | 62% | 10% |
| C0454 | Terra (failed) | 7 min 29 s | 2,730,190 | 2,645,417 | 18,129 | 8 + 0 | 5% | under 1% |
| C0454 | Sol | 85 min 12 s | 62,548,648 | 61,537,390 | 171,826 | 0 + 2 | 131% | 21% |
| C0149 | Terra | 9 min 27 s | 4,011,813 | 3,857,190 | 25,840 | 0 + 0 | 8% | 1% |
| C0149 | Sol | 48 min 51 s | 36,422,260 | 35,974,592 | 98,966 | 0 + 0 | 69% | 11% |
| C0121 | Terra | 8 min 59 s | 3,181,223 | 3,007,316 | 24,707 | 0 + 0 | 8% | 1% |
| C0121 | Sol | 39 min 54 s | 29,731,215 | 29,338,754 | 90,495 | 0 + 0 | 59% | 10% |
| **All five** | **Terra** | 0 h 42 min | 15,200,669 | 14,468,545 | 113,622 | | 35% | about 3% |
| **All five** | **Sol** | 4 h 40 min | 212,365,599 | 209,375,144 | 563,774 | | 420% | about 68% |

## Part 2. Judged

I grouped the Critical and Major findings by the underlying problem, working from each finding's claim text and one-line summary in `claims.json`, not from the full reviews. Another reader could split or merge some rows differently. The entries are claim ids in each review: **bold** means Critical, the rest are Major. An id appears in two rows if the finding covers both problems.

A dash means that model has no Critical or Major finding on the problem. It may still have raised it as Minor or in its text; I did not check that.


### C0503: Facet-selective ballistic supercurrent in a weak topological insulator

| Problem | Terra | Sol | Claude |
|---|---|---|---|
| The spectroscopic evidence does not fix the weak-TI phase of the measured devices | A-07 | B-13, B-16 | A-07 |
| An exponential-looking Ic(T) does not by itself show ballistic transport | B-02 | C-05, C-07, F-01, F-08 | D-02, **D-03**, D-04 |
| Sharp interference lobes (current–phase relation) do not by themselves show ballistic, high-transmission channels | D-02 | E-01, E-06, F-01, F-08, F-09 | **D-03**, **D-07** |
| Carriers are attributed to topological surface states rather than bulk or ordinary channels without isolating them | B-04 | C-08, F-02 | C-07 |
| Trivial edge paths or geometry could also give the field-orientation contrast | C-07, C-08 | D-13 | E-01, E-02 |
| Flux-quantum periodicity rests on an effective area that is not given | C-02 | D-03 | C-02 |
| The reconstructed current profile does not place the current on specific side facets | C-04 | A-07, D-08, D-09 | C-04, C-07 |
| "Bulk topology can be read out" from the current distribution is not demonstrated | D-05 | **F-04** | **E-04**, E-09 |
| The platform claim, including higher-order topological superconductivity, is prospective | D-04 | F-05, F-06 | E-08 |
| The mean-free-path estimate used to rule out bulk transport is not available to check | – | C-06 | D-05 |
| The "for the first time" claim goes further than the evidence | – | F-07 | E-07 |
| A qualitative match to one simulation is taken as showing two merged edge channels | – | – | D-09 |

### C0512: Electronic inhomogeneity in Cs- and Sb-terminated surfaces of CsV3Sb5

| Problem | Terra | Sol | Claude |
|---|---|---|---|
| The 0.105 to 0.107 rise in inhomogeneity has no uncertainty | B-02 | C-12 | **C-03** |
| Reduced Cs/Sb contrast at 60 K: limited to one window, or not controlled for normalization | B-01 | C-03 | C-05 |
| The change at K/H is in spectral weight; a changed dispersion is not shown | A-04 | C-15 | B-02 |
| A hybridization change is not separated from matrix-element or other effects | C-06 | E-02, E-05 | B-07 |
| The Γ/A, K/H, M/L ordering of the inhomogeneity is only qualitative | C-09 | D-07 | C-08 |
| Out-of-plane Sb disorder is proposed as the cause but never measured | C-04, **C-10** | E-06, **E-08**, E-16 | **D-01** |
| The link between Sb disorder and band folding along Γ–A is not shown | **C-10** | **E-09** | **D-02** |
| "Cs termination is more suitable for interfaces": no interface was made or measured | **C-05** | **E-11** | **E-01** |
| The predicted effect on hybridization at an interface is untested | **C-08** | **E-12** | – |
| Which region is Cs and which is Sb is inferred, without an independent check | – | A-07 | A-04 |
| "Less inhomogeneous Cs termination" is not established generally | – | D-08 | C-10 |
| An inhomogeneous reconstruction across the transition is inferred from two temperatures | – | C-13, E-10 | C-06 |
| A small effect of the charge density wave does not imply weak electronic correlation | C-03 | – | – |
| Assigning the spatial variation in the Cs region to the Sb 5p band | – | C-11 | – |
| "Close to the bulk" holds only for selected branches of the band structure | – | B-06 | – |
| The period and gap behind the M–L folding remain open | – | B-12 | – |
| The proposed defect pathway for suppression of the 2×2 and 1×4 orders is untested | – | E-13 | – |
| The paper gives the −1.5 eV peak two conflicting orbital assignments | – | – | C-12 |

### C0454: Collapse and Inversion of the Josephson Potential in a Strongly Driven Superconducting Circuit

| Problem | Terra (failed, partial, unverified) | Sol | Claude |
|---|---|---|---|
| "Free of any detrimental unwanted transitions" is stronger than the measured losses allow | A-01 | C-17 | A-01 |
| Collapse exactly to zero depends on the model; the line loses contrast near the collapse | A-02 | D-07, D-16, D-19 | – |
| Inversion is inferred through a model and calibration | A-02 | D-19, E-13 | – |
| The π shift in localization depends on the model | – | E-14 | – |
| Stable trapping at the unstable equilibrium point is not shown directly | – | E-15 | – |
| Landau–Zener transitions are a plausible but not established cause of the losses | – | C-08, F-07 | – |
| "Majority of extrinsic origin" for the drive-induced transitions | – | C-13 | – |
| "New limitation for strongly driven circuits" is broader than the evidence | – | F-12 | – |
| The route to an intrinsically protected qubit is prospective | – | F-16 | – |

### C0149: Nodeless d-wave pairing in monolayer FeSe

| Problem | Terra | Sol | Claude |
|---|---|---|---|
| Destructive interference is not isolated from tunnelling-matrix or tip effects | D-02 | E-01, E-02 | D-01 |
| The nodeless d-wave identification is consistent with the data but not unique | D-04 | E-03 | D-02 |
| "Establishes" the method as a phase-sensitive probe: conditional on the model, or not benchmarked | D-05 | E-04 | D-05 |
| Robustness of the nodal lines, or whether they reach zero, is not shown | B-01 | C-06 | – |
| Calculations for competing pairing states are not available to check | D-04 | D-13 | – |
| The comparison material does not show that the pattern is intrinsic to FeSe | – | C-12 | B-06 |
| Model and experiment are compared only qualitatively, and as different quantities | C-03 | – | – |
| The square law linking conductance to Josephson current holds only in a limit | – | D-04 | – |
| The full gap in this particular film cannot be checked | – | A-09 | – |
| Extension to p-wave and twisted systems is a research question | – | E-05 | – |

### C0121: Identifying Contributions to the Superconducting Diode Effect

| Problem | Terra | Sol | Claude |
|---|---|---|---|
| Separating the misalignment-vortex part from the in-plane response is not unique, or is shown only at low field | B-01 | C-11 | B-03 |
| ΔTc "closely follows" the nonreciprocal critical current: no matched or quantitative test | D-03 | E-03, E-04 | – |
| The "protocol" for vortex contributions is not applied to the main diode signal, or needs a matched test | – | C-12 | E-03 |
| "Probes of unconventional superconducting states": no such state is established | – | F-09 | E-04 |
| The 0.1° bound on systematic misalignment is not established | – | B-08 | – |
| Asymmetric vortex dynamics is consistent with the odd tilt response but not isolated | – | C-10 | – |
| Two field features are called physically distinct from the vortex part without showing it | – | D-13 | – |
| The similarity to a reported orbital-FFLO system is limited | – | – | E-02 |

### How the problems overlap

These counts come from my grouping above, so they are judged too. C0454 is left out because Terra did not finish it.

| Paper | Problems | All three | Terra + Sol | Terra + Claude | Sol + Claude | Terra only | Sol only | Claude only |
|---|---|---|---|---|---|---|---|---|
| C0503 | 12 | 9 | 0 | 0 | 2 | 0 | 0 | 1 |
| C0512 | 18 | 8 | 1 | 0 | 3 | 1 | 4 | 1 |
| C0149 | 10 | 3 | 2 | 0 | 1 | 1 | 3 | 0 |
| C0121 | 8 | 1 | 1 | 0 | 2 | 0 | 3 | 1 |
| **Four papers** | 48 | 21 | 4 | 0 | 8 | 2 | 10 | 3 |

Across those four papers, 21 of 48 problems were raised as Critical or Major by all three models. Terra raised 27 of the 48, Sol 43 and Claude 32. A review that extracts more claims has more chances to raise a problem, so these totals do not measure quality.

The models often rated the same problem differently. In C0503, for example, reading bulk topology from the current distribution is Critical for Sol, Critical and Major for Claude (two findings), and Major for Terra.

## Limits

- One run per model and paper, so differences between runs of the same model are unknown.
- The findings were not checked against the papers or by an expert. A problem raised by all three models can still be wrong, and one raised by a single model can still be right.
- The Claude reviews came from a different tool and an earlier batch, so tool differences are mixed in with model differences.
- One of Terra's continuations on C0454 was lost when Codex refused a command that combined writing files with a deletion the run manager had asked for. This may have contributed to that failure.
