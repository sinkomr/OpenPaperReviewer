# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was started twice, both times as a separate agent that had not seen the reasoning behind the review. The first agent had been started in the background by mistake and was stopped after a few minutes, before it wrote a log. The second agent, which wrote this log, found the first one's scratch scripts and edits in place. The tool ran the second agent in the background too, although a foreground run was requested; the run waited for it to finish.

Changes made by the first agent (recorded here by the main agent from that agent's edit script):

| What | Before | After |
|---|---|---|
| F-01 severity (with a sentence in its block on "more so in the pure MoTe2") | Major | Minor |
| F-02 block wording on the appendix's quoted ratios | rested on F-01 | states that neither text nor plot supports a reduction |
| A-02 confidence | High | Medium |
| B-02 block wording | "PBE-type DFT without on-site U" | "DFT without on-site U" |
| Synthesis: summary, issue I-1, E-03 bullet, data-archive sentence, Appendix A; methods topic 7 | — | reworded to match |

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Zenodo record 23390453 | metadata | could not open (record API HTTP 429 in this phase; DataCite refused by the session network) | — | stays unverified; only the existence and listed size of the archive rest on it |
| C-009 | McGlynn et al. 2019 | metadata | could not open (record lookup only, by design) | — | unverified; notice reported as from the record |
| C-010 | Guguchia et al. 2017 | metadata | could not open (record lookup only) | — | as above |
| C-011 | Tan et al. 2018 | metadata | could not open (record lookup only) | — | as above |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Record lookup (`verify_citations.py`): C-001 to C-007 and C-009 to C-011 match; C-008 has no record at the registry queried. Quotations of C-001, C-002 and C-004 to C-007 were matched mechanically against the downloaded arXiv texts; C-003 against the OpenAlex abstract fetched in this phase. C-001, the one outside source behind a Contradicted verdict (A-02), was reread: it reports no second-harmonic signal at x = 0.22 and a nonpolar monoclinic ground state from x = 0.12. Paper references that appear only in the Phase 1 triage table were checked by record there and support no statement of the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01, F-02: x = 0, 300 K | 2.5 | 2.51 | 5.15/2.05, Fig. 11(a) reread at 300 dpi | yes |
| F-01, F-02: x = 0, 100 K | 2.0 | 2.0 | 2.1/1.05 | yes |
| F-01, F-02: x = 0.18, 300 K / 100 K / 2 K | 2.6 / 3.2 / 3.6 | 2.64 / 3.2 / 3.6 | 0.0555/0.021; 0.035/0.011; 0.027/0.0075, Fig. 11(b) | yes |
| C-04, C-05: kz/(2π/c) at 350 eV | 21.48 (x = 0), 20.96 (x = 0.18) | 21.48, 20.96 | Eq. A2, φ = 4.5 eV, 70°, c = 13.86 / 13.496 Å, V0 = 11.3 / 12.9 eV | yes |
| C-04: markers of Fig. 7 at 600, 553, 333 eV | 28.07, 26.95, 20.96 | same | same formula | yes |
| C-04: φ ± 1 eV, c up to 13.89 Å | moves < 0.1 | ≤ 0.05 | same formula | yes |
| C-01: scaled 125 meV | 0.22 eV | 0.225 eV | 125 × 0.18/0.10 | yes |
| C-01, C-05: EDC shifts | 0.19–0.20, 0.15, 0.23 eV | 0.19, 0.15, 0.23 | 1.57 − 1.38; 1.52 − 1.37; 0.52 − 0.29 (values as recorded in Phase 0) | yes |
| E-02: Rb shifts | 0.10–0.16 eV | 0.10, 0.16 | 0.21 − 0.11; 0.45 − 0.29 (values as recorded in Phase 0) | yes |

## 3. Quotations

All 30 claim texts were matched against the paper text: 28 exactly, and A-03 and C-04 as words only because a page number falls inside them; both were read against the text and are verbatim, numbers included. Quoted strings in the scrutiny blocks, methods, synthesis and extraction were searched mechanically; none was missing. Page locations were checked against the PDF's pages: five were off by one and are corrected below. Fig. 7(i) was reread for D-02 and shows β in the first zone, γ in the second and δ in the third.

## 4. Consistency

Before the changes, `build_claims.py` reported no differences between the blocks, the registry and `claims.json`, and the synthesis appendix agreed with the blocks. `claims.json` was rebuilt after the changes.

## 5. Defence pass

No Critical finding. One finding was rated Major.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 | The sentence is a side remark listing transport results that "also" agree; no ARPES or DFT conclusion and no headline claim uses the anisotropy. The appendix's "more so in the pure MoTe2" concerns temperature variation. | The wording of the appendix yes; the weight no | severity lowered, Major to Minor; verdict stays Contradicted | Sec. V, pp. 21–22 (anisotropy is one of three items after "also confirm"; the following "Overall" conclusion on tuning rests on the ARPES results); Abstract, p. 2 (no transport claim); App. B, p. 26 (no inference drawn from the anisotropy). The reply does not make the statement right; it shows that correcting it leaves the other conclusions standing, which on the rubric's tests is not a substantial conclusion. This is a judgement an expert could weigh differently. |

The other Contradicted verdicts (A-02, D-02, E-04, F-01) are Minor or Cosmetic and were not raised. For the Minor findings C-04 and C-05, the paper's own caveat (p. 17) and its matched comparison (p. 19) are already reflected in the rating.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 severity did not follow the rubric's test on a blind re-rating | Major to Minor, with the reason stated; synthesis issue I-1 moved to section 4; summary, sections 3 and 8 and Appendix A updated | group_F, 06_synthesis, claims.json | F-02 (F-01 listed with it) | no (severity only) |
| 2 | A-01 and A-04 located on p. 4; C-02, C-07 and E-02 on p. 3 | p. 5 and p. 4 | 02_claims_registry, group_A, group_C, 05_methods, ref_12, 00_extraction, claims.json | A-01, A-04, C-02, C-07, E-02 | no |
| 3 | Notices on Refs. [11], [26], [36] reported with no entry in the citations table | Added C-009 to C-011 as unverified and said the notices were not opened | citations.json, 06_synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (a data archive record exists and lists one 404.7 MB file; methods topic 7); C-009 to C-011 (the notices on background references [11], [26] and [36]). No verdict or severity rests on any of them.
