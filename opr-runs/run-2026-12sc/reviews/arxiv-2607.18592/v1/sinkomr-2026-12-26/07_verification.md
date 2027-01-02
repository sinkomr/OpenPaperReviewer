# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Dimitrov et al., PRL 99, 047001 | abstract | error | unsupported | patched: E-02 now says only that the range of order was probed with neutron scattering |
| C-013 | Zeldov et al., Nature 375, 373 (ref. [16]) | metadata | could not open | | kept unverified; B-06 rests on [25], [6], [26] |
| C-016 | Bohlein et al., Nat. Mater. 11, 126 | metadata | could not open | | kept unverified; named in E-05 only as what C-004 compares with |
| C-019 | Nagayoshi et al. (ref. [42]) | metadata | could not open | | kept unverified; A-01 rests on a stated estimate |
| C-020 | Correction notice on ref. [7] | metadata | could not open | | entry added (it was named in triage but had none); no claim leans on it |

The searches for open copies logged in Phase 4 were not repeated.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012, C-014, C-017, C-018 (14 sources). All 19 earlier records, and C-020, match their DOI records; C-020's record lists no authors. Source quotations were matched against the saved preprint text (C-001, C-007, C-008, C-010, C-011, C-014), checked by hand where line breaks defeat the match (C-002 to C-005), or matched against the OpenAlex abstract (C-006, C-012, C-017, C-018, and C-015). The preprint of [29] was searched again: it gives neither 100 µA nor 20 µA.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | 8.5 mT is f = 1.0 at a = 750 nm | 1.00 (B1 = 8.49 mT) | (√3/4)(750 nm)² = 2.436×10⁻¹³ m²; 2.068×10⁻¹⁵ Wb / area = 8.49 mT | yes |
| A-04 | per two-triangle cell f = 2.0; f = 0.525 needs a ≈ 543 nm | 2.00; 543 nm | 8.5 mT × 4.87×10⁻¹³ / Φ0; area = 0.525 Φ0 / 8.5 mT = 1.28×10⁻¹³ m² | yes |
| A-04 | 115 G for a = 650 nm matches per-plaquette convention | 113 G | Φ0 / 1.83×10⁻¹³ m² | yes (2%) |
| C-01, C-04, I-1 | f = 0.20 readout: 9.8, min 0.3, 2.4–2.7, 1.5–2 | 9.7, 0.3, 2.4–2.7, 1.5–1.9 | colour-bar inversion of the embedded Fig. 2 image, redone independently | yes |
| C-04 | 0.3–1.3 Ω/µA at f = 0.195–0.205, 1.8–2.7 µA | 0.3–1.6; along the spike-to-marker line 1.5–2.5 | same method; the minimum lies below that line | no: corrected |
| C-01 | one dominant feature over 0.36–0.47 | second maxima of about 3–4.5 present | same method | no: corrected |
| B-07, minor points | S8(c) down to about −0.3 on values of order 0.3–0.5 | −0.34 extreme; f = 0.25 curves about 0.2–0.5 at 15–18 µA | read from Fig. S8(a–c); about 10% of the full-flow value near 2.8, onset moves by a few µA | yes |
| D-05 | current ratio 2.5 (simulation) vs about 6 (data) | 2.5 vs 6.4 | 0.83/0.33; 3.85/0.6 | yes (now written 6.4) |
| D-08 | about 190 vortices | 186 red markers, overlaps counted once or twice | connected components of the Fig. 4b image | yes |
| D-08 | f = 0.2 needs about 950 wells, against "240 wells" | 950–970 | 190/0.2; 20a × 21a / (0.433 a²) = 970 | yes. No reading of "wells" as sites gives 240 (two-triangle cells would be about 485); 240 ≈ 0.25 × 970, the vortex number at f = 1/4, noted as a possible slip |
| Minor points | second peak about a quarter of the first | 0.27 | 2.6/9.7 | yes |

## 3. Quotations

All 34 claim texts were matched against `plain.txt`: 29 exact, 3 as words only (A-05, B-03, D-05: symbols), 2 not found (C-05, a column and figure break; E-05, the hyphenation "interfacedominated"). Both were found by hand and are verbatim. The p.5 wording added to C-01 was checked against the text.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes. `claims.json` was rebuilt with `build_claims.py` afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | p.5 says dilute fillings have one transition and incommensurate ones "often" have two; Fig. 2 shows two maxima at several higher fillings | no | verdict raised to Supported; severity removed | p.5 ("While dilute fillings and commensurate fillings only have a single transition…"), Figs. 1d, 2: the stated scope is what the data show, so no conclusion needs narrowing |
| C-04 | a minimum between two branches is what a splitting looks like; a faint upper maximum reaches down to f ≈ 0.19 | partly | evidence restated; verdict and Major kept, since no upper branch stands out from the background toward 1/6 | — |
| B-07 | S5 and the S8 caption state the shift; one-step and two-step behaviour persists | no | severity lowered Major → Minor | Supplement S5 and Fig. S8 caption (pp.12, 17): headline conclusions do not depend on the sentence, which needs rewording only |
| D-04 | S2 calls two steps a signature of distinct defects and shows one step when defects crowd | partly | Major kept; confidence High → Medium, as "higher disorder" can be read more than one way | — |
| D-05 | only "basic features" are claimed; misses and the f ≤ 1/4 limit are stated | no | severity lowered Major → Minor | p.6 ("There are some features missed by the simulation…", and the f > 1/4 sentence): the agreement relied on is qualitative and survives; the current ratio is a further caveat |
| D-08 | longer displacements gather where the row orientation changes; caption says most motion is on the interface | yes | Major kept; visual impression recorded | — |
| E-01 | the abstract says only "consistent with" | yes: title and p.7 go further, and the snapshot is not shown to be polycrystalline | Major kept | — |
| E-02 | a glass would not be expected to give two distinct steps, and the commensurate curve is single | yes: no glass prediction is stated or cited | Major kept | — |
| E-04 | "can favor" is modest | yes: the sentence says "demonstrate", over an alternative that is not tested | Major kept | — |
| E-05 | the sentence is about earlier work and does not call this paper's evidence direct; the sources cited against it are colloids or not about interfaces | no | verdict raised to Supported (Low confidence); severity removed | Abstract sentence itself and p.2: indirectness of the present evidence is judged under E-01 and E-04; no contrary prior result was found |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 said the two-step is not shown beyond f ≈ 0.2 and 0.31 and that 0.36–0.47 shows one feature; the paper's own dilute exception was not credited | block rewritten | group_C, synthesis, claims.json | C-01 | Partially Supported (Major) → Supported |
| 2 | C-04 described the gap as dark between the two features without giving the signal along the path | readouts restated, figure caption revised | group_C, synthesis, claims.json | C-04 | no |
| 3 | B-07 rated above what the finding does to conclusions | severity and reason | group_B, synthesis | B-07 | severity Major → Minor |
| 4 | D-05 rated above what stated limitations allow | severity; ratio 6 → 6.4 | group_D, synthesis | D-05 | severity Major → Minor |
| 5 | D-04 confidence | High → Medium | group_D, synthesis | D-04 | no |
| 6 | E-05 counted the indirectness already judged in E-01 and E-04 | block rewritten | group_E, ref_30, synthesis, claims.json | E-05 | Partially Supported (Major) → Supported |
| 7 | C-015 described as separating glass from polycrystal | sentence narrowed; status corrected | group_E, citations.json, synthesis | E-02 | no |
| 8 | D-08 omitted a possible reading of "240 wells" | added | group_D, synthesis | D-08 | no |
| 9 | [31] missing from the preprint list; correction notice on [7] had no entry | added | synthesis, citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-015 remains in use only for the narrowed statement. 05_methods.md and the checklist close-out name claim ids, not verdicts, and were left as written.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (whether ref. [16] reports peak reversals; B-06 note), C-016 (the experiment McDermott et al. compare with; E-05), C-019 (Ti/Au suppression; A-01), C-020 (existence of a correction to ref. [7]; no claim).
