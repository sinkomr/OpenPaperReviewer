# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Tamanna et al., Nat. Commun. 15, 9830 (2024) | full text (main article) | error | other | Patched: the review said uptake was verified on thin flakes only; the article also lists magnetization on 0.01–0.02 mm crystals. Corrected in C-03, I-1 and ref_18. No verdict changed. |

Valid: C-002, C-003, C-004, C-005, C-006, C-008, C-009 (7 sources).

Records: C-001 to C-004, C-006 and C-009 matched by the lookup script (titles of C-006 and C-009 compared by hand). C-005 was rate-limited in the script and matched by a direct Crossref query. C-008 showed a year mismatch only because the reference gave no year; 2023 was added and the arXiv page's title and first author agree. Quotations were matched in the downloaded source text for all eight; C-006's is split across a page break.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-04, I-8: Sb 3d second component | 0.5–0.7 of 3d5/2 | 0.57 | two-component pseudo-Voigt fit of the digitized as-grown Fig. 5c, offset 1.27 eV | yes |
| F-04, I-8: antisite bound | 19%; 48% | 19.3%; 48.3% | 0.4/2.07; 1/2.07 | yes |
| F-04, I-8, Topic 4: second component in Sb 4d | none; at most about 10% | about 15% | fit of the tails of digitized Fig. 5d, offset 1.27 eV and width 1.17 eV fixed from 3d; rms 7.1 to 2.9 with the component | no, corrected |
| B-05 | 46 and about 90 meV | 46, 92 meV | (ħ²/2m*)(3π²p)^(2/3) at 2e20 and 1e20 cm⁻³: 125−79; 249−157 | yes |
| D-06 | 67 meV | 67 meV | 0.554−0.487 | yes |
| D-07, D-10 | 70% | 70% | (0.97−0.57)/0.57 | yes |
| D-08, D-10 | 0.7±0.2 ps; 30% | 0.70±0.21; 29% | 3.10−2.4; √(0.05²+0.2²); 0.70/2.4 | yes |
| E-01 | ratio about 0.6; 2.5–3 | 0.60; 2.6 | 27/45; 145/55 | yes |

Figures looked at again: Fig. 3 (time constants, trace peaks), Fig. 4, Fig. 5a (Mn 2p shift about 0.5 eV), Fig. 5c,d.

## 3. Quotations

All 40 claim texts were matched mechanically against the raw text extraction: 30 exact, 6 as words only (B-01, B-03, C-02, C-05, D-01, D-04), 4 not found (A-02, C-04, E-02, F-05). The four were checked by hand and are verbatim; line-break hyphens or an intervening page or figure defeat the match. Quotations inside the Critical and Major blocks were spot-checked against the text.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` was left after the corrections; `claims.json` was rebuilt from the registry and blocks. Each Critical and Major claim appears in exactly one issue heading. The synthesis statements were traced to claim blocks, methods topics, reference files or the Phase 1 reference triage (reference [22]); one statement about unreachable reference pages had no source in any phase file and was removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Element-specific core levels show a changed Mn environment, so a local change is seen apart from the zero sum | no; the block said no site-resolved measurement was linked | verdict lowered (Unsupported to Partially Supported), severity lowered (Critical to Major) | Fig. 5a and §III p. 5: Mn 2p main lines shift while Te and Sb main lines do not. A narrower form (changed Mn environment after treatment) stands, as F-01 and F-02 already accept. |
| C-03 | Same protocol and FM composition as [18], with longer immersion; [18] infers binding at Mn sites from XPS and DFT | partly | answered in the block and I-1; Critical kept: uptake is plausible, but binding near sites is not shown by this paper's data | — |
| C-05 | [18] shows that H lowers the hole density in MST, and §III p. 2 explains the absent shift | yes (C-05, B-06) | none; no doping or defect measurement on these data | — |
| A-04 | It claims only a "spectroscopic basis" | yes | none | — |
| B-03 | Fig. 4a agrees in sign with Fig. 1g | yes | none | — |
| B-06 | Without a surface field there is no rigid shift of the alkali type | yes | none; bulk donors move E_F | — |
| B-08 | Changes near 0.5 eV coincide with Mn 3d weight and a broader Mn peak | yes | none | — |
| B-10 | Both samples gain low-energy weight | yes (B-09) | none | — |
| C-01 | The next sentence allows H to donate or accept charge (§III p. 4) | no | answered in the block; verdict kept, bond formation is still restricted to acceptor-like sites | — |
| C-06 | §III p. 5 says the antisite mechanism alone is insufficient; §III p. 4 assumes saturated dosing | partly | none; the attribution to stoichiometry is kept in §I, saturation is not shown | — |
| D-10 | "Picosecond" dynamics means the 2.4 ps recombination, and the AFM slowing is reported in the body | no | answered in the block and I-7 (the 70% change is sub-picosecond); Major kept, since a narrowed headline claim is Major by rule | — |
| E-02 | The sign contrast is large | yes | none | — |
| E-03 | Valence and conduction changes point the same way | yes | none | — |
| F-01 | Mn shifts without Te or Sb shifting | yes (F-02) | none | — |
| F-03 | A fit may exist but is not shown | yes | none | — |
| F-04 | Assignment is tentative; surface or spot may be antisite-rich; the component is visible in Sb 4d | no | answered with evidence (4d fit); verdict and severity kept, as F-05 and F-01 build on the assignment | — |
| F-05 | The intensity loss is real | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Sb 4d was said to lack the second Sb component; it shows a shoulder near 35 eV | "much weaker, about 15%" | group_F, 00_extraction, 05_methods, 06_synthesis | F-04, F-06 (title and summary) | no |
| 2 | B-04 judged without the core-level evidence, inconsistently with F-01 | Unsupported/Critical to Partially Supported/Major; I-2 moved to Major; summary and headline table updated | group_B, 06_synthesis | B-04 | yes |
| 3 | [18]'s uptake verification misdescribed | statement corrected, C-001 marked corrected | group_C, ref_18, 06_synthesis, citations.json | C-03 | no |
| 4 | Author replies not addressed | added to blocks | group_C, group_D, group_F | C-01, C-03, D-10, F-04 | no |
| 5 | I-7 did not say the 70% change is sub-picosecond | reworded | 06_synthesis | D-10 | no |
| 6 | Limits line named reference pages recorded nowhere | removed | 06_synthesis | none | no |
| 7 | C-008 reference lacked a year | added | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-001 is retained with its statement corrected.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources cited by the review. The supplement of [18] was not reached, and the paper's other references were checked at record level only and are not used to support a finding.
