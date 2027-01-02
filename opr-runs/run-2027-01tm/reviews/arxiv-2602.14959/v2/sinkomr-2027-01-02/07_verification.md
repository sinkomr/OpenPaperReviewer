# Verification log

Done in a fresh context: yes
Web access: yes (OpenAlex abstracts re-read; full texts checked against the copies downloaded in this run)

## 1. Sources

Record check (`verify_citations.py`): 16 of 16 match. Quotations were matched against the downloaded text or a re-read OpenAlex abstract; C-002 and C-012 by hand (line breaks and ligatures). The Seebeck and resistivity values of C-001 were read again from its Fig. 1, the C-002 formula from its Eq. (3), and the C-008 power dependence in TaIrTe4 from its Extended Data Fig. 4e.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | J. Ma et al., Nature Materials 18, 476 (2019), read as arXiv v3 | full_text | error | unsupported | patched in place: only the giant low-power 4 µm response is assigned to shift current; PTE is named at higher power; 10.6 µm is linear in power. A-01, D-06, D-10 re-judged, verdicts unchanged |

Valid: C-001 to C-005, C-007 to C-016 (15 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | 28 ns | 28.3 ns | 9450×170×130e-9 / 7.37e6 | yes |
| C-04 | about 70 ns | 71 ns | 0.2088 × (1/7.37e6 + 285e-9/1.4) | yes (κ of SiO2 recalled) |
| C-04 | G ≈ 7e3 W/(m² K) | 6.5e3 | 0.2088 / 32e-6 | yes |
| C-05 | 2πfτ 0.8; fall about 20 % | 0.80; 20 % | 2π×4000×32e-6; ratio of the fit at 4 and 1 kHz = 0.80 | yes |
| B-08 | 1.6e-3 | 1.6e-3 | (16.5e-6)²×300 / (5.56e-6×9.1) | yes |
| B-08 | about 5e-4 | 5.1e-4 | same with ρxx = 17.5e-6 Ω m | yes |
| B-08 | 3.7 and 3.0 times | 3.7, 3.0 | 7.5e-6×4.91e5; 27.5e-6×1.1e5 | yes |
| B-09 | 2.6e-3, 8e-4 | 2.56e-3, 7.7e-4 | (33e-6)²×300 / (√(ρaκa)+√(ρbκb))² | yes |
| B-07 | null near 48° | 47.9° | tan²α = 0.982/0.80 | yes |
| B-06 | 64.8° | 64.8° | tan²α = 27/6 | yes |
| D-06 | −4 % to +50 % | +31, +50, +4, +19, −4 % | Fig. 3J points re-read | yes |
| D-02, D-10 | 0.71; 60 nm 1.4; crossover near 90 nm | 0.71; 1.44; between 80 and 100 nm | reviewer transfer-matrix script rerun | yes |
| F-02 | −0.77, −1.03, −1.29 | same | read from Fig. S7C | yes |
| A-04 | order 1e-6 and 1e-4 A/W | 6e-6 and 7e-7; 1.6e-4 and 1.1e-4 | 100 pA/17 µW, 200 pA/285 µW; 3 nA/19 µW, 8 nA/71 µW | yes, order only |

## 3. Quotations

All 40 claim texts were matched with `build_claims.py --paper raw.txt`: 31 exact, 5 as words only (B-02, B-05, B-08, B-09, D-05), 4 not found (B-06, C-04, C-06, D-06). The four Major-or-verdict-relevant ones among these (B-06, B-08, C-04, D-06) and C-06 were checked by hand against the extracted text: the differences are equation layout, hyphenation, symbols and a figure caption interrupting the sentence. B-02, B-05, B-09 and D-05 were not checked further. Two short quotations in blocks and synthesis were not verbatim (D-04 word order, E-07 "minimal on the flat step") and were fixed.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` after corrections (`claims.json` rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Edge selectivity, polarization independence and the model identify PTE; the IR trend follows absorption | yes; the narrowed form is stated | none | — |
| A-02 | Electrodes were placed by lithography on identified flakes, and the substrate step was engineered | yes: one orientation is not compared with another | none | — |
| A-04 | "can enable" is a forward-looking statement resting on the spatial and spectral maps | yes: no responsivity, noise or demonstration of the named schemes | none | — |
| B-08 | The three inputs and their sources are listed in Table S2; the order 1e-3 holds | yes: the text credits Ref. [8], whose own data give about 5e-4 | none | — |
| C-04 | The mechanism is concluded before the roll-off is offered, which is only further evidence | partly | severity lowered, Major to Minor | Sec. C, p. 6: "These observations confirm..." rests on edge selectivity, polarization independence and the model, ahead of "Furthermore"; C-06 stands as written without τ, and no other finding depends on τ alone |
| D-06 | The measured ratios follow the predicted trend and mostly stay below 1 | yes | J. Ma statement corrected; none to verdict | — |
| D-10 | The RCWA result (Fig. S9) is presented as modelling; J. Ma's nonlinear attribution is a low-power 4 µm effect | partly | literature text corrected. Severity kept: "reconciles the apparently contradictory results across the literature" (Sec. D) goes beyond the model and must be narrowed | — |
| E-02 | Worded "we expect"; SI S5 calls the value an estimate; Raman burning (Fig. S10) points the same way | yes; [42] now noted | block text completed. Kept: the enhancement mechanism (Sec. E) builds on the assumed contrast | — |
| E-05 | Reflection is uniform, the model reproduces localization, burning shows heating | yes | added the thicker oxide under the step as an alternative to a lower boundary conductance | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | J. Ma's 4 µm result described as wholly shift current with a power threshold | Restated from the source; C-006 marked corrected | group_A, group_D, ref_50, citations.json, synthesis | A-01, D-06, D-10 | no |
| 2 | C-04 rated Major | Minor; moved from Major problems to minor points; remaining items renumbered | group_C, synthesis, claims.json | C-04 | no (severity only) |
| 3 | B-01 third-order attribution not qualified as the bulk response | Qualified, citing C-008 | group_B, citations.json | B-01 | no |
| 4 | E-02 omitted that SI S5 cites [42] for its estimate | Added | group_E | E-02 | no |
| 5 | E-05 alternatives omitted the thicker oxide under the step | Added | group_E | E-05 | no |
| 6 | Two inexact quotations | Fixed | group_D, group_E, synthesis | D-04, E-07 | no |
| 7 | Ref. [33] preprint described as published version | Fixed | ref_33 | none | no |
| 8 | Verification line said partial | all | synthesis, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007, C-009 and C-013 to C-016 were read as abstracts only; E-02 rests partly on C-013 and C-014 at that level. The SiO2 thermal conductivity (C-04) and infrared indices (D-02, D-10) are recalled values, stated as such.
