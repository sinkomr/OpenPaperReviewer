# Verification log

Done in a fresh context: no (no sub-agent tool was available in this session; the whole method, including this phase, was run by one agent, as SKILL.md allows. Checks below were made by re-reading the files and by scripts, not from memory.)
Web access: yes
Resumed run: no (the output folder did not exist at start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Dykhne, Sov. Phys. JETP 32, 63 (1971) | none | could not open | - | kept as unverified; no verdict rests on it alone (Mendelson C-002 carries the duality relation) |
| C-006 | Clerc et al., Adv. Phys. 39, 191 (1990) | abstract | could not open (value not in abstract) | - | kept as unverified; E-01 rests on C-005 for s = t, u = 1/2 |
| C-007 | Sykes & Essam, PRL 10, 3 (1963) | metadata | could not open | - | kept as unverified; D-05 rests on the paper's own definitions, not on this source |
| C-014 | Zenodo data set (paper's ref. [98]) | metadata | could not open | - | kept as unverified; used only for availability |

Valid: C-001, C-002, C-004, C-005, C-008, C-009, C-010, C-011, C-012, C-013 (10 sources). `verify_citations.py` on `citations.json`: 12 records match, C-003 has no identifier, C-014 is a DataCite DOI not in Crossref (doi.org resolves it with a redirect, while a made-up Zenodo DOI returns 404). Each valid source's quotation was re-compared with the abstract or full text retrieved in this run.

Note on C-001: confirmed at abstract level for the narrow statement used (Keller 1964 is a 2D composite-conductivity theorem); its citation verdict is "Supports in part".

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, Fig. 2 "+" point | sqrt(h) ~ 0.0217 | 0.02168 | sqrt(4.7e-4) | yes |
| E-03, scaling window | |p - pc| <~ 0.05 | 0.0525 | (4.7e-4)^(1/2.6) = exp(-7.663/2.6) | yes |
| E-03, GEM collapse | y(-1) 0.53-0.55, y(+1) 1.82-1.90, within ~4% | 0.527-0.549; 1.823-1.897 | Eq. 1 solved by bisection, t = 2.25, pc 0.38-0.62; spread (1.897-1.823)/1.86 = 4.0% | yes |
| C-02, C-04 | GEM pair with pc2 = 1 - pc1 exactly dual | ratio 1.000 at p = 0.1, 0.3, 0.5, 0.7 | sigma~(p; 0.42) sigma~(1-p; 0.58)/h | yes |
| C-04 | GEM pc = 0.42 crosses sqrt(h) at p = 0.445 | 0.4447 | bisection on Eq. 1 | yes |
| C-03 | 2D Bruggeman self-dual | ratio 1.000 at p = 0.1-0.7 | SM Eq. S2, d = 2 | yes |
| D-02, D-05 | symmetric shift gives Eq. 2 and pc1 + pc2 = 1 | algebra | s(p-D) s(1-p+D) = s(q) s(1-q) = h with q = p - D; crossings at 1/2 ± D | yes |
| D-05 | pc1 = 1 - pc2 from Eq. 2 | algebra | sigma~cool(1-pc2) = h / sigma~heat(pc2) = h/sqrt(h) = sqrt(h) | yes |
| D-06, G-01 | thick film h ~ 7e-3, ~15x larger | 7e-3/4.7e-4 = 14.9 | h read from Fig. S9(c) at p = 0 (approximate) | yes |
| A-04 | end-point ratio ~2000 | 2e4/10 = 2000 -> h ~ 5e-4 | read from Fig. 1(a) (approximate) | yes |
| B-02 | pc ~0.49/0.52 at 1 K/min, ~0.41/0.58 at 15 K/min | read from Fig. 2(b) at 250 dpi | - | yes (approximate) |

## 3. Quotations

All 38 claim texts were compared by script with a reading-order text extraction of the PDF (4-word windows). Every window matched except in five claims (D-04, D-05, E-02, F-08, F-09), where inspection showed the differences are extraction artefacts (inline math broken across lines, "ob-served" hyphenation, "V2 O3", "SykesEssam"); the quoted wording matches the PDF. In E-01 and D-04 mathematical symbols were transcribed from the rendered page (e.g. √(σM σI), pc^cool + pc^heat). All locations were rechecked against the PDF pages.

## 4. Consistency

Verdict, severity and confidence were compared by script across the scrutiny blocks, the synthesis Appendix A and `claims.json`: no differences. Counts (after the corrections in Section 6): 21 Supported, 10 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate. Headline flags in `claims.json` match the registry (13 headline claims).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-03 (M4) | The cryostat controls to ±10 mK with linear ramps [96], and rate-dependent hysteresis widths are known in such oxides [6], [13]. | yes, in B-03: setpoint stability does not bound gradients between spot, contacts and thermometer during ramps, or lock-in filter lag; the R(T) width is not the issue, the relative timing of two channels is | none |
| D-02 (M1) | Eq. 2 holds at all seven rates as the gap changes, and the correlated-network simulations (EM2) show that correlated growth naturally gives duality. | yes, in D-02: a symmetric shift of any size also satisfies Eq. 2 at every rate; EM2 shows sufficiency, not necessity | none |
| D-05 (M2) | The paper says "as if" and "motivation", not proof. | yes, in D-05: the text calls Fig. 2(b) "an independent motivation", and it is not independent of Eq. 2 | none |
| E-03 (M3) | h is "slightly dependent on the thermal scan rate", so h does vary; the inset shows collapse over the full range. | yes, in E-03: no values of h are given and "slightly" cannot test h-scaling; the inset covers the same single-h data and the GEM check shows non-exponent curves collapse too | none |
| E-04 | Note [91] warns against reading the loops as first-order percolation. | yes: that note argues against one interpretation, it does not supply evidence for continuous percolation | none |
| A-03 (M5) | Refs [17], [18], [54]-[56] treat reflectivity as a weighted sum of the phases. | partly: only [18] was read (C-012), and it uses an EMA and reports an optical-electrical offset; the others were not opened, which is why confidence is Medium | none |
| F-02, F-03 (M6) | The paper itself calls the matching "trial and error" and the model "a first attempt". | yes: the verdicts are Partially Supported, crediting what is shown | none |
| G-01 (M7) | SM IV is exactly the thickness control. | yes, in G-01 and D-06: it is one film at one rate with ~15x different contrast | none |
| G-02 | The claim only "highlights" a connection. | yes: no nucleation measurement is presented; the claim depends on B-03 | none |

After correction 3, five claims are Critical (D-05, E-03, E-04, G-01, G-02). Each rests on locations in the paper (threshold definition and Eq. 2; Fig. 3 construction and Eq. 1; SM IV; Abstract and Conclusions), not on an unverified source. The defence replies above apply to them unchanged.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Registry note said 11 headline claims | Corrected to 13 with the list | 02_claims_registry.md | none | no |
| 2 | Initial DOI guess for paper's ref. [93] (Guzmán-Verri et al.) was wrong in the Phase 1 lookup list | Correct DOI 10.1038/s41586-019-1824-9 found by Crossref search; recorded in Phase 1 | 01_checklist_and_references.md | none | no |
| 3 | Seven headline claims were judged Unsupported but graded Major, on the reasoning that a related observation stood. The validator flagged this against the rubric (an Unsupported headline does not stand, so Critical; Major only if a narrower form of the same claim stands). Re-judged on the merits, claim by claim: B-03 and D-02 contain, in their own wording, an observation that stands (rate-dependent sigma~(p) hysteresis; curves that obey the duality relation), so they are Partially Supported with the narrower statement written out, severity Major. D-05, E-03, E-04, G-01 and G-02 have no narrower form of their own that stands (the thresholds are not independent; the collapse does not test criticality; the 2D, mesoscale and spinodal conclusions have no direct evidence), so they stay Unsupported and are Critical, each with a basis in the paper | B-03, D-02 verdicts and strongest readings; D-05, E-03, E-04, G-01, G-02 severities | 03_scrutiny/group_B.md, group_D.md, group_E.md, group_G.md, 06_synthesis.md, claims.json | B-03, D-02, D-05, E-03, E-04, G-01, G-02 | yes (B-03, D-02 Unsupported -> Partially Supported; five severities Major -> Critical) |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. (No source was found in error; the misattribution found concerns the paper's own reference [59], recorded as a Cosmetic point.)

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-003 Dykhne [48]: listed as a source of the duality relation; the relation is carried by C-002.
- C-006 Clerc et al. [77]: the value t = s ~ 1.3 used in the scaling variables (E-01, E-02); not needed for u = 1/2.
- C-007 Sykes & Essam [84]: the matching-lattice relation (D-05), also stated in C-008.
- C-014 Zenodo data set [98]: data availability (Topic 7).
