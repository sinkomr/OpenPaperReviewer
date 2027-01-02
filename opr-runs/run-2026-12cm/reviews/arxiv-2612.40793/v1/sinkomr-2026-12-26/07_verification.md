# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-017 | Wu et al. 2026 (ref. [62]) | metadata | could not open | — | kept as unverified; D-05 rests on the unstated donor density, not on what [62] says |

Valid: C-001 to C-004, C-006 to C-016, C-018 (16 sources). C-005 is not used. C-018 (ref. [11]) was cited in the F-04 block without a table entry and was added.

Checked how: `verify_citations.py` matched all 17 records with an identifier check. Quotations from C-002, C-003, C-004, C-007, C-008 and C-012 were matched mechanically against the copies Phase 4 read. The abstracts of C-001, C-006, C-009, C-010, C-011, C-013 to C-016 were fetched again from OpenAlex. C-018 was read in the Europe PMC full text. The correction notices on refs. [3], [54] and [65] were confirmed at Crossref.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 | 88 %, factor 7.6 | 88.4 %, 7.63 | 61/(61+8); 61/8 | yes |
| D-05, methods Topic 3 | Debye length 6.9 to 0.69 nm, 10^18 to 10^20 cm^-3 | 6.90, 3.98, 2.18, 1.26, 0.69 nm | sqrt(100 ε0 k·100 K / (e² N)) | yes |
| Methods Topic 3 | depletion width 47 to 4.7 nm at 0.2 V | 47.0, 27.1, 14.9, 8.6, 4.7 nm | sqrt(2·100 ε0·0.2 V / (e N)) | yes |
| C-04, I-4 | P is 0.45 % of the stationary maximum | 0.46 % | Fig. S1 pixels: P about 255 px/100, maximum 553 px | yes |
| C-04, I-4 | about 2 meV rigid shift gives a lobe of P's size | lobe 0.3 to 0.44 % of the maximum between −0.5 and −0.2 eV | −(dI/dE)·2 meV/Imax on the red fit of Fig. S1, by local quadratic fits | yes, indicative |
| C-04 | lobe peaks near −0.4 eV; cut-off dip about four times larger; wrong sign −0.9 to −0.7 eV | peak near −0.4 eV; dip 1.6 to 2 % against 0.35 to 0.45 % seen; predicted positive where the data are negative | same trace | yes |
| E-03 | P at about half height near time zero; hot signal no earlier | P about 31 of 61 at 0 fs; hot about half of 8 just before 0 | Fig. S4 reading; the P window starts at about 7 | yes |
| C-05 | ratio about 0.8 at 25 fs, above 0.9 at 500 fs | about 0.83 and 0.95 | Fig. S4 readings, P/(P+hot) | yes |
| E-02 | hot fit 0.41 against data 0.50, data 0.05 to 0.1 at 300 to 600 fs | as stated | Fig. S6a reading | yes |
| Methods Topic 5 | 1.5 × 10^15 photons/cm2; 10^20 to 10^21 cm^-3 | 1.52 × 10^15; 1.5 × 10^20 to 1.5 × 10^21 | 1 mJ / (4.1 eV); divided by 100 and 10 nm | yes |
| D-02; A-04; E-04 | 1.07 eV; 65 fs; 52 meV | 1.07; 65.0; 51 to 52 | 4.1−3.03; sqrt(25²+60²); 0.295−0.243 | yes |
| A-03, I-1 | S_low curve rises about 13 meV; S_high dips about 4 meV; top tick wrong | rise at least 12 meV (curve leaves the frame); dip about 3.5 meV; tick spacing implies −0.685 | Fig. S2 crop | yes |

## 3. Quotations

All 40 claim texts were matched by `build_claims.py`: 35 exactly and 2 (E-09, E-10) as words only. C-02, F-03 and F-06 were not found because of line-break hyphens in the extraction and were checked by eye; they are verbatim. Other long quotations in the blocks, synthesis, methods and extraction files were matched against both text extractions. Those not matched are elided quotations (E-04, the Fig. S2 caption), symbol or number differences (E-09, E-10) and strings that are not quotations from the paper. No misquotation or mislocation was found in what was checked.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No verdict, severity or confidence differed between blocks, synthesis and `claims.json`. Counts: 15 Supported, 16 Partially Supported, 5 Unsupported, 3 Contradicted, 1 Cannot Evaluate; 10 Major, 15 Minor.

## 5. Defence pass

The six headline claims include C-05, D-04, E-01, E-03 and F-02; under the rubric's headline rule a headline claim that stands only in narrower form is Major.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | The sentence is about populating states; photovoltage shifts have no abrupt step at time zero; P follows the pump threshold and hardly changes with surface | partly | answered with evidence: SI passage and literal reading added to the block; Major kept, since other line-shape changes are untested and the P assignment needs that test | SI section 2, p. 30, answers only the photovoltage part |
| C-05 | The matrix-element assumption is stated openly | no | answered with evidence: the abstract and conclusions drop the caveat, so it does not cap severity; Major kept | p. 8 and SI section 4 state it; the abstract and Sec. 3 do not carry it |
| D-04 | Two surfaces with different work function give the same P; theory and earlier work put polarons below the surface | yes, in I-1 | none | — |
| D-05 | The width is a theory result from refs. [62-64], and downward bending is narrow | yes, in D-05 and I-1; [62] unread | none; no donor density is given, so no cited slab or interface model fixes the width for this crystal | — |
| E-01 | Four alternatives are excluded and four predictions agree; bound self-trapped excitons are acknowledged | yes, in E-01 and I-4 | none | — |
| E-03 | Hot electrons and polarons are two parallel types, so no cascade through the observed hot electrons is claimed | no | answered with evidence: block, I-3 and summary reworded to allow direct trapping. Major kept: the route is not shown, the time zero is model dependent (E-02) and 0.3 eV is reached only later (Fig. 6c) | Sec. 3, p. 16, answers the cascade point only |
| F-02 | Lower electron energy reduces driving force and makes transfer activated | yes, in F-02 | none | — |
| F-03 | The statement concerns vertical transfer into adjacent materials, not adsorption chemistry | partly | summary reworded to say the O2 result is argued by its source (abstract read); verdict, Major and Medium confidence kept: the sentence has no restriction to one kind of acceptor | — |
| F-04 | Ref. [11] shows a shallower supply depth in rutile than in anatase | partly | answered with evidence: [11] attributes it to excitons and does not isolate electrons or polarons | — |
| F-05 | The diagrams show quasi-free band-edge electrons, which is not what the majority become | yes, in F-05 "Strongest reading" | none; migration as polarons is not excluded | — |

No verdict or severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [11] described without a citations-table entry | Added C-018, read in full; block and synthesis updated | citations.json, group_F.md, 06_synthesis.md | F-04 | no |
| 2 | E-03 reasoning did not meet the paper's two-types account | Reworded; direct trapping allowed | group_E.md, 06_synthesis.md | E-03 | no |
| 3 | C-05 did not say why a stated assumption still allows Major | Reason added | group_C.md, 06_synthesis.md | C-05 | no |
| 4 | C-04 did not mention the SI answer on photovoltage | Added | group_C.md | C-04 | no |
| 5 | F-03 summary stated a proposal as fact | Reworded | group_F.md | F-03 | no |
| 6 | C-014 quotation did not contain the value it supports | Quotation replaced with the sentence giving 300-330 meV | citations.json | E-10 | no |
| 7 | ref_50.md said only the abstract record was read, against a full-text access level | Version line corrected | 04_references/ref_50.md | E-10 | no |
| 8 | "Raw data are not available" | "not public (offered on request)" | 06_synthesis.md | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (ref. [62]), in D-05, the statement that [62] could not be read.
