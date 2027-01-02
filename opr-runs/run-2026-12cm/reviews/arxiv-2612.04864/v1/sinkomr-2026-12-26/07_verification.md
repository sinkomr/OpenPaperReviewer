# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-011, C-012, C-013 (12 sources). No source has result error or could not open.

Records: the 12 DOIs were looked up with verify_citations.py and all match. The Crossref title of [15] begins "Nonvolatile"; citations.json uses the full title. Quotations: those from the nine open copies held in this run were matched mechanically; the abstracts behind C-010, C-012 and C-013 were fetched again from OpenAlex. No Critical finding, and no Major finding or Contradicted verdict, rests on an outside source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | 43 nF bound; 0.4 uF needed | 43 nF; 0.4 uF | tan 0.25° / (2π × 1 Hz × 16 kΩ); 0.2 s / 500 kΩ | yes |
| D-03 | about 1 MΩ needed with 40 nF | 1.2 MΩ | tan 17.1° / (2π × 40 nF) | yes |
| D-04 | loop area ∝ ωτ/(1+(ωτ)²), peak 0.5-1.6 Hz | 0.53-1.6 Hz | area = π I0 V0 sin φ; f = 1/(2πτ), τ = 0.3 and 0.1 s | yes |
| E-02 | 0.1 V for a 0.01 s lag | 0.12 V | 500 kΩ × (4 × 6 µA × 1 Hz) × 0.01 s; loops read on Fig S7 about 2.5 V | yes |
| E-03 | p = 2 matches the Debye tail, giving τ/2 | p = 1 | Debye tail 2A_peak/(ωτ) falls as 1/f, so only p = 1 matches; then f_c = 1/(πτ) and Eq 2 gives τ/2 | no, corrected |
| E-01, I-4 | factors 2-8 between the two τ curves | 4-7.5 at 28-45 K | Fig 5d: 0.078/0.012, 0.07/0.01, 0.14/0.035 | yes |
| E-04 | 1 Hz reproduces 0.31 s | 0.31 s | tan 63° / 2π | yes |
| E-07 | at least two orders | 300 | 0.3 s / 1 ms | yes |
| E-08 | τ 3.1 ms, weight 0.07 | 3.1 ms, 0.071 | two-frequency Debye solution | yes |
| A-07 | plotted JS² 60-100 times too small | 65 and 96 | at 5.9 GPa: 0.4 × 4.2 = 1.7 against 110 µeV/atom; 0.8 × 13 = 10.4 against 1000 | yes |
| D-05 | 11%, 51 µW | 11%, 52 µW | (227-202)/227; (16 µA)² × 202 kΩ | yes |
| B-07, D-07 | 2.5 mV; 675 K | same | 0.5 µA × 5 kΩ; 2.7 V / 4 mV K⁻¹ | yes |

Figure values behind Major findings (Figs 2c, 5d, S2c,d, S5, S7) were looked at again and agree.

## 3. Quotations

All 43 claim texts were compared with the paper's text: 38 exact, 4 as words only (B-06, C-01, C-06, D-02) and 1 not found (A-07). The five were checked by eye and are the paper's wording; the differences come from line breaks, symbols and page numbers. The D-04 quotation and the Table S1 caption passage added in this phase were matched by eye.

## 4. Consistency

claims.json was built from the registry and the blocks. The synthesis table was edited to match the changes in section 6; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | A DC valley recurs at every field, and amplitude cannot explain AC above DC | partly | answered with evidence | — |
| B-06 | The valley recurs in Fig 4c,f; Fig S5 may have another history | partly | verdict lowered (Contradicted to Unsupported) | Fig 4c,f and the paper's history-dependent branches: the S5 value casts doubt on recurrence but does not disprove it; severity stays Major |
| C-05 | The paper says the response relaxes and gives its timescale | partly | answered with evidence; confidence High to Medium | — |
| D-03 | Four-terminal sensing, the capacitance bound and the equal-resistance phase test | yes | none, wording of one concession corrected | — |
| D-04 | The circuit exclusion rests on the required capacitance, not on the frequency argument | no | severity lowered (Major to Minor) | SI Note 1 (p3-5) and Results p4: about 0.4 µF needed against a bound of tens of nF; the conclusion survives without the frequency sentence |
| E-02 | The AC phase gives an independent value | yes, E-04 | none | — |
| E-03 | The model is called phenomenological and the phase analysis is independent | yes | none, example corrected | — |
| E-04 | The paper says values depend on the procedure | yes | none | — |
| E-06 | Fig S2d does reach 0.3 s; small loops may exist below 20 K | no | verdict lowered (Contradicted to Unsupported) and severity lowered (Major to Minor) | Results p5-6 and Fig 5d: the timescale and slowing factor are stated for 5.7 GPa and do not use the 4.5 GPa value |
| E-07 | The paper states that crystals and set-ups differ (p5; SI Note 3) | partly | answered: Abstract and Discussion state the factor without the caveat | — |
| F-04 | Loops at three pressures, gain independence, smooth cycles, circuit bounds | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 example used p = 2, which cannot match a 1/f tail | p = 1 | group_E | E-03 | no |
| 2 | B-06 Contradicted on one value of unknown history | Unsupported; Fig 4c,f noted | group_B, synthesis | B-06 | yes |
| 3 | B-05 missed the Table S1 statement on DC bias down to 10 nA and the valley at all fields | added | group_B, synthesis | B-05 | no |
| 4 | D-04 rated Major although no conclusion depends on the sentence | Minor; moved to Section 4 | group_D, synthesis | D-04 | severity only |
| 5 | E-06 Contradicted and Major although Fig S2d does reach 0.3 s and no main conclusion uses it | Unsupported, Minor, Medium; moved to Section 4 | group_E, synthesis, methods | E-06 | yes |
| 6 | C-05 confidence High on a judgement that could be weighed differently | Medium | group_C, synthesis | C-05 | confidence only |
| 7 | D-03 and I-1 said a small capacitance cannot give the 24 K phase, without the contact-resistance condition | condition added | group_D, synthesis | D-03 | no |
| 8 | Group summaries, E-07 reasoning, E-02 note and citation-verification line | updated | group_B, group_C, group_E, synthesis | E-02, E-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Eleven of the twelve sources were read at abstract level (several with passages) and one in full; preprints or indexed abstracts stand in for published versions, as citations.json records. The paper's other references were checked for their records only, and the review does not rely on them.
