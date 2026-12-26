# Verification log

Done in a fresh context: yes
Web access: yes (copies of the cited sources downloaded earlier in the run were reused; records looked up with verify_citations.py, 12 of 12 match)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Ideta et al. 2025 (preprint) | full_text | error | unsupported | redo E-01; its Fig. 1(b),(c) does give Bi-2212 and Bi-2201 gaps |
| C-007 | Usui et al. 2014 (preprint) | full_text in part | error | unsupported | statement in D-01 and I-1 corrected; not a second report of merging at p ≤ 0.22 |

Valid: C-001, C-002, C-004, C-005, C-006, C-008, C-010, C-011, C-012, C-013 (10 sources). Ref. [28] (C-001) was reread: it does report that T** and Tscf differ for p ≤ 0.19 and coincide for p > 0.19, and gives Tscf = 119, 113, 97, 86 K. Citation quotations: all found in the source text (C-001 by hand, because of column layout); the C-002 quotation was not verbatim ("we have" for "one have") and was corrected; the C-013 quotation was too short to support the statement and was replaced. All are within 40 words.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-4 | 2Δ0/kBT** 3.5–6.1, mean 4.9 | 6.14, 5.12, 4.51, 5.16, 4.97, 6.02, 4.40, 5.42, 3.87, 3.48; mean 4.91 | 23.21 × Δ0(meV)/T(K), Fig. 4 points | yes |
| D-01, I-1 | gaps 11 and 5 K, errors ±15 K | 108 − 97; 95 − 90; SM Fig. 4a about ±15 K | figure reread | yes; SM Fig. 7d band is narrower (about 91–102 K), now stated |
| C-06, I-2 | excess 13 %, 12 %, within one error bar | 0.044/0.039 = 1.13; 0.0083/0.0074 = 1.12; excess/error 1.2 and 0.75 | SM Fig. 7 reread | wording changed to "about one error bar or less" |
| C-07, I-2 | scatter ±3 % to ±8 % | about ±2–4 % in (a)–(c), ±8 % in (d) near 147 K | SM Fig. 9 reread | range changed to ±2–8 %; all exceed 1 % |
| A-01 | p = 0.126 gives 68.7 K; 72 K gives 0.135 | 68.7; 0.135 | Eq. (1), Tcmax = 76.0 K | yes |
| A-05 | about 200 K at p = 0.14 | 199 K | linear interpolation 206→180 K | yes |
| B-03 | T⁻¹ factor 1.5 | 1.5 | 300/200 | yes (figure value 1.3 not reread) |
| E-01 | p = 0.194: 30 meV | compiled points near 0.19: about 35–42 meV | read from Ref. [49] preprint Fig. 1(c) | new |

## 3. Quotations

All 36 claim texts were matched with plain.txt: 30 exact, 3 as words only (A-04, A-07, B-04), 3 not found by the script (A-03, B-03, E-03). All six were compared by hand with the text and are verbatim; line breaks and superscripts caused the failures.

## 4. Consistency

No disagreement between blocks and synthesis table before the corrections below. claims.json was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 | Eqs. (1), (2) contain ξAF(T), so departures from T and T⁻¹ are expected when the pseudogap limits ξAF | no; the review called them departures from the equations | severity lowered Major → Minor | main p.3, "limits the growth of the antiferromagnetic correlation length ξAF"; p.4, constant ξAF. Eqs. (3), (4), on which the headlines rest, are unaffected |
| C-01 | Eight crystals collapse; "all dopings" means those measured above Tscf | yes | none: nothing in the paper supplies p = 0.206 | — |
| C-06 | A stated 10 % rule is reproducible and the excess grows steeply below it | yes | none: the onsets feed D-01 and D-02 and need stated uncertainty | — |
| C-07 | Two observables give the same onsets; Bi-2212 noise is small | yes, Bi-2212 is conceded in the block | none: the Bi-2223 noise exceeds the criterion | — |
| D-01 | Central values still differ at p = 0.206 and 0.220, and SM Fig. 7d gives a narrow T** range | partly | answered with evidence: difference of 5–11 K against uncertainties of 5–15 K, and Ref. [28] | — |
| D-02 | Collapse across T** shows independence directly | yes | none: overdoped points and undetected pairs remain | — |
| E-02 | Δ0 is the pairing gap, which in the authors' picture is the pseudogap; the ratio is only "comparable" to 4.3 | yes | none: Ref. [49] distinguishes Δ0 from Δ* | — |
| E-03 | The wording is "strongly suggest" | yes | none | — |
| E-06 | "may originate", and the chemical-potential problem is stated (p.4–5) | partly | none: the conclusion (p.5) goes on to take pairing as given ("Given that the strong pseudogap represents a characteristic form of pairing") | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said Ref. [49] preprint has no Bi-2212 or Bi-2201 gaps, so eight points untraced | It compiles them in Fig. 1(b),(c); values agree except p = 0.194 | group_E, ref_49, 06, citations | E-01, E-02 | E-01: Cannot Evaluate, Major → Partially Supported, Minor |
| 2 | Said Ref. [34] found similar merging | Different temperature; T* above Tscf up to p = 0.22 | group_D, ref_34, 06, citations | D-01 | no |
| 3 | Treated departures of ρab, RH from simple power laws as violations of Eqs. (1), (2) | Reworded; finding moved to minor points | group_B, 06 | B-09 | severity Major → Minor, confidence High → Medium |
| 4 | SM Fig. 7d cited for ±15 K | Narrower band stated | group_D, 06 | D-01 | no |
| 5 | Noise and error-bar wording slightly overstated | Ranges corrected | group_C, 05, 06 | C-06, C-07 | no |
| 6 | "implausibly long coherence length" for Ref. [24] | "rather long" | group_C | C-05 | no |
| 7 | Relied on unopened Ref. [43] for agreement; thin quotation for C-013 | Sentence reworded; quotation replaced | group_D, ref_14, citations | D-02, C-08 | no |
| 8 | — | Added from C-003: Δ0 flat against doping in the compilation | group_E, 06 | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The two sources that had errors are kept with status corrected and are used only for the corrected statements.

## 7. Outcome

Citation verification: all. Every source in citations.json was opened and is confirmed or corrected; all were read as arXiv versions, several only as abstracts.
Sources still unverified and the statements that rest on them: none in the citations table. The paper's Refs. [43], [50]–[61] and most background references were not opened; no verdict rests on the review's own reading of them (the Bi-2201 T** values from Ref. [50] are taken as the paper plots them).
