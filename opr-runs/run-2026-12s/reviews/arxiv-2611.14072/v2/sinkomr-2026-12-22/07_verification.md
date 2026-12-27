# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Treiber and Kemmler-Sack 1982 (ref. 8) | none | could not open | — | keep as unverified; A-01 stays Cannot Evaluate |
| C-015 | Erratum to ref. 18 | metadata | could not open beyond the record | — | kept as unverified; no finding rests on it |

Valid: C-001, C-002 (abstract), C-004, C-005, C-006, C-007, C-013, C-014 (8 sources). Records: `verify_citations.py` gives 9 matches, 0 mismatches and 1 without identifier after C-014 and C-015 (added in this phase) were given author names. Titles it could not compare (C-004, C-005, C-013, MathML in the record) agree by hand. Quotations were matched mechanically against the source texts; C-002 was matched against the OpenAlex abstract. C-013, C-014 and C-015 were cited in the review without an entry and were added. The full text of ref. 25 was tried again (repository.ias.ac.in, refused by the network settings).

Checked for Major findings: ref. 7 Figs. 12 and 13 viewed again (C-001); ref. 15 trigonal value −0.114 eV (C-006); ref. 9 polarization and geometry remark (C-005).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Group C table (C-07, C-08, C-09, E-05) | change at 778.5 eV, six rows | same | `dt.py` rerun; path colours, panel positions (top = −100 meV) and energy axes checked | yes |
| Group C method text | "scale plus linear background per temperature" | measured differences are raw differences rescaled once by the 20 K fit | read of `dt.py` | no: statement rewritten |
| Group C robustness | windows change entries by ≤0.5 | holds for the linear-background windows | quadratic background over 776.5–782.5 eV failed (negative scale) with an unlimited shift; with shift ±0.1 eV, measured −0.7 to −0.8 and −9.5 to −11.7 | incomplete: now stated |
| Group C, normalization | not stated | measured −0.9 to +0.3 (150 K), −8 to −11 (300 K) | L3-area normalization of data and calculation, constant or sloping baseline | added |
| Group C, whole line | not stated | rms 20→150 K: data 2.1, cubic 1.2, D3d −100 2.9 % of peak | rms of difference over 777.3–781.0 eV | added; qualifies C-07 to C-09 |
| Noise, 1–2 points | 1–2 | 0.9 % per point per spectrum | second differences of the measured curves | yes, as an estimate |
| C-04, C-06, D-02, E-02 | 42.8 meV; 17.5–34 meV; 2.29 µB; 0.53 | same | `d7.py` rerun (distortion sign opposite to the paper's) | yes |
| E-02 | ideal ⟨S_z⟩ = 5/6 | 0.833 | 0.5 × (0.75 + 3.75 − 2)/1.5 | yes |
| D-04, I-2 | 27 % deficit | 27.0 % | 1 − 1.65/2.26 | yes |
| D-03 | about 1.85 µB at 25 T; line slope 0.008 | 1.85 | 1.65 + 0.008 × 25; Fig. 12 | yes |
| D-01 | 0.8 µB at 6 T | about 1.0 µB | pixel position of the Fig. 12 curve at 6 T | no: corrected |
| A-05 | 5.4 uncertainties | 5.3 | (0.360 − 1/3)/0.005 | no: corrected |
| E-01 | 2.84–2.85 holes | 2.842; 2.849 normalized | 3×0.854 + 2×0.143 + 0.004; divided by 1.001 | yes |
| A-03 | +0.10 at 4.1 Å, −0.09 at 5.8 Å | same | ref. 7 Fig. 13 | yes |

## 3. Quotations

All 32 claim texts were matched by `build_claims.py`: 30 exact. A-05 and C-05 were checked by hand and are verbatim: A-05 is hyphenated across a line ("B-site"), and C-05 is split by figures at the page 4–5 break. Quotations in the scrutiny blocks behind Major findings (C-07, C-08, C-09, D-04, D-05, E-05) were compared by eye with the text; they are verbatim.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json`; the latter was rebuilt after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 (Major) | "Even weaker" follows a sentence about 20–150 K, so 300 K is irrelevant; "seems" hedges it | no: the block counted 300 K against it | argument removed; verdict rests on 20–150 K, where the data are resolvably weaker only than D3d −100 meV; verdict and severity kept | — (the hedge does not stop C-09 and the abstract building on it) |
| C-09 (Major, headline) | The paper says only "Perhaps one can conclude … likely not larger than 100 meV" | no | hedge now quoted; severity kept: the abstract states the cubic environment without it | — |
| C-09, C-07 | Only the highlighted 778.5 eV feature is the diagnostic; or, conversely, the whole line shows as much change as D3d −100 | no | whole-line comparison added; D3d −100 still has the worst difference misfit, so C-07 kept Supported (Medium) | — |
| D-04 (Major) | Worded "consistent with", and the paper says higher fields would clarify the approach to saturation | partly, in the block | severity kept: the clause is the paper's only account of a 27 % gap in the model it says captures the magnetic structure, and ref. 7 treats the 1.65 µB as saturated. A reader could reasonably rate it Minor, since no abstract or conclusion statement rests on it | — (Sec. 4, p. 7 concedes openness but gives no reason for the gap) |
| D-05 (Major, headline) | Line shape, not amplitude, is the evidence, and it agrees; L2 is weak in the calculation too | partly | "L2 unresolved" removed as a criticism; verdict kept, since no other model is compared | — |
| E-05 (Major, headline) | "Effectively" means a spatial average, which Sec. 3 says, and the published version says "on average" | partly | answer added to the block; severity kept: the reviewed abstract and Sec. 5 drop the limit, and +100 meV is not separated from cubic | — |

No Critical finding. No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Method of the figure analysis misdescribed (per-temperature refit of differences) | restated | group_C, synthesis | C-07–C-10, E-05 | no |
| 2 | Normalization dependence, failed fit and whole-line change omitted | added, with limits | group_C, synthesis, methods | C-07, C-08, C-09 | no |
| 3 | 300 K used against a sentence about 20–150 K | removed | group_C, synthesis | C-08 | no |
| 4 | 0.8 µB at 6 T | about 1.0 µB | group_D | D-01 | no |
| 5 | 5.4 uncertainties | 5.3 | group_A, synthesis | A-05 | no |
| 6 | L2 dichroism "unresolved" counted against the paper though the calculation is also flat | reworded | group_D, synthesis, extraction | D-05 | no |
| 7 | Ref. 25 full text not flagged as possibly quoting late-metal values | noted | group_B, ref_25, synthesis | B-03 | no (Contradicted, Medium, rests on the abstract) |
| 8 | Published definition of L_eff not tested | noted: read literally it gives 1.12 | group_E, synthesis | E-02 | no |
| 9 | Three cited sources missing from the table; C-006 quote did not cover the trigonal value | added C-013 to C-015; quote replaced | citations.json, synthesis | C-09, E-02, E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: ref. 8 (C-012): A-01, judged Cannot Evaluate. Erratum to ref. 18 (C-015): a note in the reference triage only.
