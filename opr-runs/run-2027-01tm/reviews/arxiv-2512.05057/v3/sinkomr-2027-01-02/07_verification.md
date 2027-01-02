# Verification log

Done in a fresh context: yes (a separate agent with the phase files, outputs, paper and downloaded sources)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Aishwarya et al. 2022 | full_text | error (statement incomplete) | other | The source raises the Sm-cluster alternative and also argues against it. Statements patched (A-02, C-05, D-05, synthesis, ref. 19, Topic 4); verdicts re-judged, unchanged |
| C-008 | Jiang et al. 2013 | full_text | error (source statement wrong) | other | The review said no extrapolated buried points are shown; the Fig. 2 caption gives two. E-08, ref. 33, synthesis and quotation patched; verdict unchanged |

Valid: C-002 to C-007, C-009 to C-017 (15 sources).

Record lookup: all 17 records match by identifier; years added or corrected in the reference strings of C-002 and C-016. Quotations: 15 found in the downloaded text or saved page (C-002, C-004 and C-007 checked by eye because of the two-column layout); C-015 matched against the abstract from OpenAlex; C-008 replaced. Phase 4 records for abstract-level sources (C-009, C-015, C-016, C-017) state that level.

A mention of Fawcett (1988) in the limits of the synthesis had no citations entry and no recorded reading; it was removed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, Fig. 2b | odd 290 / even 98 at 1.5 mV; cross 14–15 mV; 20 / 95 at 29 mV | same | 300 dpi page render | yes |
| B-01, Fig. 2c | SmB6 ratio about 1.5 (+40 mV), 6.5 (−40 mV) | 1.3–1.7, 6.0–6.8 | factor about 4 | yes |
| B-01, A-01, Fig. S1 | −40 and +155 at q_AFM; Te 10 and 4; ratio 0.1 | same | (40/10)/(155/4) = 0.10 | yes |
| C-04, Fig. 3b | m0 ≈ 4.7; slope 3.5/mV; zero at −1.35 mV | same | (22.3+13)/10 = 3.5; 4.7/3.5 = 1.34; 4.7/7 = 0.67 at 2 mV | yes |
| C-02, I-1 | M(ω) = dI/dV reproduces I(V,Q) | holds | Eq. 6 at T→0 is ∫0^eV m_t dω; fundamental theorem with I(0)=0 | yes |
| B-02, B-03 | 0.47; 0.05–0.08 µB | same | 0.13×3.6; 0.13×0.41; 0.13×0.58 | yes |
| B-05 | 0.014–0.14 µB | same | (4.1/0.529)³ E/(2π×5.14e11) | yes |
| B-07, I-2 | 2.7e9 V/m, 0.15 Å; (3.5–5.5)e8, 0.7–1.1 Å | same | E = (m/0.15)×1e9; d = 40 mV/E | yes |
| C-09 | −f′ width about 3.5 kT | 0.52 meV at 1.7 K | 3.53×0.147 meV | yes |
| E-03 | 5e-5 e²/h | 5.2e-5 | 2e-9/3.87e-5 | yes |
| E-04 | Bloch wall solves the equations | holds | substitution gives k² = 1/λ, a² = 1−1/λ | yes |

## 3. Quotations

Claim texts: 44 of 47 exact in the paper text; D-04 and E-03 differ only in symbol layout and B-01 in a fraction, checked by hand. A-03 was quoted without the opening of its sentence, which limits the comparison to 0–5 mV; C-04 was quoted without "At ω = 1 meV". Both now quoted in full. Many page locations from about p. 5 onward were one low (some pp. 5, 7–8, 10–13, 16, 19); corrected to the PDF's page numbers in the registry, blocks, synthesis, checklist, reference files and extraction notes.

## 4. Consistency

claims.json rebuilt from the registry and blocks. Synthesis table updated for A-03, B-07, C-02 and D-07.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | A static spectrum would need a sign change within 1–2 meV of E_F; a Cr tip shows no reversal | no | answered in the block and synthesis: possible, not excluded | — |
| B-07 | With the correct Cr moment the value lies inside the p. 9 range; p. 9 calls it order-of-magnitude | partly | confidence High → Medium; reply stated; verdict and severity kept (gap, screening, calibration and θ-to-spin step unshown) | — |
| C-02 | Given Eq. 7 the split is unique, and Eq. 7 is presented as phenomenological | partly | verdict Contradicted → Unsupported; severity stays Critical | p. 11, Eq. 7: the separation is conditional on the stated form, so the data leave it untested rather than inconsistent with it |
| C-03 | p. 11 states the linear form and reads consistency from it | yes | none | — |
| C-05 | A conventional magnetic tip (Cr) does not reverse | yes (energy dependence) | none | — |
| C-06 | A response linear and odd in V is what θ gives; p. 12 offers f–d interference for the sign change | partly | wording on Fig. 2b made narrower; p. 12 mentioned | — |
| F-01 | p. 14 says definitive tests are needed | yes: abstract and conclusions state evidence and "reveal" | none | — |
| B-01 to B-04, B-06 | Offered as order-of-magnitude estimates (p. 8, p. 9) | yes: the Cr constant and spread exceed that | none | — |
| C-01 | The Cr control limits substrate effects | yes | none | — |
| C-04 | "Dominated" holds at larger bias | yes: claim says |V| ≤ 2 mV | none | — |
| D-05 | A time-reversal-odd tip state is required by Eqs. 29–44 | yes: a cluster is also one | source rebuttal added | — |
| D-07 | A bias pulse restores the reversal | no | reply stated; confidence High → Medium | — |
| E-06, E-07 | The paper says relative weights are material dependent; surface states permit penetration | yes | none | — |
| F-02 | Worded as a route, not a result | yes | none | — |
| A-03 (was Major) | The sentence restricts itself to [0, 5] mV | no | verdict Contradicted → Supported; severity Major → none | p. 6, opening of the same sentence: within 0–5 mV Fig. 2b has the odd part larger everywhere |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 claim truncated and judged on a wider range than written | Full sentence; re-judged; I-5 reduced to C-04; Minor point added | registry, group A, synthesis, Methods | A-03 | Contradicted/Major → Supported |
| 2 | C-02 marked Contradicted for a conditional, untested separation | Unsupported; authors' reply stated | group C, synthesis | C-02 | yes |
| 3 | Source's rebuttal of the Sm cluster omitted | Added | groups A, C, D, ref. 19, Methods, synthesis | A-02, C-05, D-05 | no |
| 4 | Source statement on ARPES Dirac points wrong | Rewritten | group E, ref. 33, synthesis, citations | E-08 | no |
| 5 | B-07 did not say the corrected moment falls inside the paper's range | Stated | group B, synthesis | B-07 | confidence only |
| 6 | D-07 omitted that a bias pulse restores reversal | Stated | group D, synthesis table | D-07 | confidence only |
| 7 | C-06 said the odd signal is reproduced through the X peak, which was not shown | Reworded | group C | C-06 | no |
| 8 | C-04 claim truncated | Full sentence | registry, group C | C-04 | no |
| 9 | Page locations off by one | Corrected | several | many | no |
| 10 | Uncited source in limits | Removed | synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the corrected statements.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-009, C-015, C-016 and C-017 were read as abstracts only; sources read on arXiv were read in the passages bearing on the cited statement. The statements on STM gap sizes and metallic screening remain the reviewer's judgement, not checked against a source.
