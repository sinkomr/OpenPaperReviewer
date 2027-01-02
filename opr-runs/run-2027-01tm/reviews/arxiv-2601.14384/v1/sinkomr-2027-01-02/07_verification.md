# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source ended as error or could not open.

Valid: C-001 to C-015 (15 sources). `verify_citations.py` matched all 15 records (for C-009 the title, which carries markup in the record, was compared by eye). C-001 and C-002, on which Major findings rest, were re-read in the copies held from Phase 4. Recorded quotations of the preprints held locally (C-002 to C-007, C-013) were located in their text; the abstracts of C-008, C-009 and C-012 were re-opened. The quotations of C-010, C-011, C-014 and C-015 were not re-opened. The correction notices on refs [19] and [45] and the journal record of ref. [28] were confirmed on Crossref.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, signs in Fig. 2e and Fig. 3c | data: even +, odd − (nv > 0); model: odd +, even − | same, read on both images | Fig. 2e at 0.25 K, nv = 1…8; Fig. 3c, nv = 1…9 | yes |
| D-04 | model \|η\| 0.001–0.035 | 0.001 to about 0.036 | read from Fig. 3c | yes |
| C-08, synthesis | as labelled η ≈ −0.25 at nv = +2 | −0.19 to −0.27 (0.25 K points) | axis ticks of Fig. 2h; panel g gives 0.012/(2 × 0.028) = +0.21 | no, restated as −0.2 to −0.3 |
| C-04 | chance pattern of order 1% | 0.8% | 2/2⁸ | yes |
| A-05 | Δ* = 0.78, 0.83 meV | 0.778, 0.831 | SI Eq. (1) at T = 0 | yes |
| A-06 | eIeRN/Δ* = 0.74, 0.94 | 0.739, 0.944 | 3.22 µA × 179 Ω / 0.78; 4.53 × 173 / 0.83 | yes |
| B-04 | areas 1.62, 1.56, 3.29 µm² | 1.62, 1.55–1.56, 3.28–3.29 | Φ0/ΔB and the area formulae | yes |
| E-01 | no gate column alternates over nv = 1–4 | none found | all pixel columns of the five ED Fig. 4d maps | yes |

## 3. Quotations

`build_claims.py --paper` compared all 44 claim texts: 41 exact, 2 as words only (A-06, C-02), 1 not found (F-01). F-01 was checked by hand: the extraction drops the hyphen of "non-Abelian". No claim in a Major finding was mislocated.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | Overall sign is a convention; SI V says matching model and data is challenging | partly (sign only) | answered with evidence: conclusions ignore the stated limitation | — |
| D-06 | The sentence is about "this model", and Fig. 3d shows it does not alternate | no: the block's own narrower reading conceded it | verdict lowered to Partially Supported; severity stays Major | p. 5, Fig. 3d: the one calculation shown has no parity alternation, so that narrower statement stands; generality and fine-tuning remain unshown |
| D-07 | Ref. [28] preprint says the switching is unique to Majorana junctions | no | answered with evidence (no trivial calculation in its main text; C-001 counterexamples) | — |
| E-02 | Graphene junction is high-transparency with a strong JDE, so it is a fair control | no | answered; "transparency" removed from the list of differences | — |
| E-04 | Made concurrently; vortex parity exists only in a closed loop | no | answered: supports expectation, not "demonstrates" | — |
| E-05 | Two 3DTI rings show it, two controls do not | yes | none | — |
| F-01 | The wording is "supporting the interpretation" | yes (DC transport only; trivial route) | none | — |
| F-02 | Parity dependence follows from vortex Majorana states (p. 2) | yes (block F-02, C-001) | none | — |
| F-03 | Graphene and trivial model show the probe discriminates | yes (D-06, E-02, C-001) | none | — |

Severities of all nine Major findings were re-rated on the rubric's tests: none changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2h value read as −0.25 | −0.2 to −0.3 | group_C, synthesis | C-08 | no |
| 2 | D-06 verdict did not match the narrower statement its block established | Unsupported → Partially Supported; confidence High → Medium | group_D, synthesis, claims.json | D-06 | yes |
| 3 | Gate-reversal test presented as discriminating; C-001 proposes it as a test of its own mechanism and the topological model's response is not computed | reworded | group_D, group_F, synthesis | D-07, F-01, I-3 | no |
| 4 | Graphene control said to differ in transparency (not shown) | removed; disorder noted as not compared | group_E, synthesis | E-02 | no |
| 5 | E-01 said temperature dependence of the sign is mild in the electron-doped region | limited to Vg = 15 V; sign boundaries move with T elsewhere | group_E | E-01 | no |
| 6 | SI V limitation on model–data matching not addressed | added | group_D | D-04 | no |
| 7 | Cited theory's uniqueness statement, the best support for D-07, omitted | added, with citation use updated | group_D, synthesis, citations.json | D-07 | no |
| 8 | E-04 did not answer the obvious reply | added | group_E | E-04 | no |
| 9 | Checklist P-15 note unclear ("abstract says two controls") | reworded | 05_methods | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits that remain: preprint versions stand in for several published papers; C-008 to C-012, C-014 and C-015 were read as abstracts only; the supplement of C-001 was not read; no model was re-run; values read from figures carry reading error.
