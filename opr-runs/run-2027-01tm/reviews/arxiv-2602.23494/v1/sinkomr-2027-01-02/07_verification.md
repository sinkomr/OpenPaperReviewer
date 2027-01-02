# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Shen et al. 2024 (ref 30) | abstract | could not open (full text) | none | stays unverified; no verdict rests on it |
| C-012 | Tang et al. 2025 (ref 29) | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-013, C-014, C-015, C-016, C-017 (15 sources). Record lookup: 17 of 17 entries match (verify_citations.py). For C-001 to C-007 and C-013 to C-016 the recorded quotation was found mechanically in the copy read. The abstract-level quotations of C-008 to C-010 and C-017 were not re-fetched; no Critical finding or Contradicted verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1 moment | 2x10^-7 emu | 1.9x10^-7 emu | 4x4 mm x 20 nm x 1.58x10^28 m^-3 x 0.004 mu_B | yes (assumed area) |
| D-02, I-1 iron | 1 ng | 0.9 ng | 1.9x10^-7 emu / 218 emu/g | yes |
| D-03 | 8 times | 8.1 | 0.044 / 0.0054 | yes |
| D-04 Curie, 0.1 T | 0.0094 mu_B | 0.0094 | 7.94^2 x 0.6717 x 0.1 / 450 | yes |
| D-04 ratio, theta | 11 times, +140 K | 10.6, +136 K | 0.10/0.0094; 150 - 150/10.6 | yes (rounded) |
| D-10 | 0.19; 8 times | 0.188; 7.9 | Curie at 2 T; 1.48/0.188 | yes |
| D-07 | 0.4 %, 50 and 11 mu_B, 1.3 mu_B, 140 nm | same | 40/10000; 0.2/0.004; 0.044/0.004; 0.2/0.15; 10 um x (0.2/7)/2 = 143 nm | yes |
| E-07 | 1.02x10^6 A/m | 1.02x10^6 | 2 Gd / 127 A^3 x 7 mu_B | yes |
| C-08 | 2.7x10^4 m^-1; 37 times | same | 0.02/750 nm; 10^6/2.7x10^4 | yes |
| B-03 | 0.31 and 0.08 % per 10^15 | 0.31, 0.079 | 1.55/5; 2.75/35 | yes |
| A-02 | 2.5 and 3.6x10^5 m^-1 | same | 25 % and 36 % per um | yes |
| F-05 | 0.04 % per cell | 0.044 % | 10^6 m^-1 x 0.44 nm | yes |

Checked on the rendered figures: Fig. 3f (eps_xx about +/-0.45 %, line at z = 10 nm per Methods G), Fig. 4a-c (values behind D-03, D-04, D-10), Fig. 4 caption (D-05, D-09).

## 3. Quotations

All 50 claim texts were matched against the paper's text: 40 exact, 4 as words only, 6 not found. The ten unexact ones (A-02, B-03, C-02, C-08, D-01, D-02, D-11, D-12, F-01, F-05) were compared by hand. The differences come from superscripts, symbols, hyphenation and page breaks; none was mislocated.

## 4. Consistency

No difference found between scrutiny blocks, synthesis table and `claims.json` after the changes below; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02, F-06 | Same He dose uniformly gives no moment, and MFM contrast follows the stripe edges, unlike contamination | partly | answered with evidence (I-1: MFM is at 20 K in field) | — |
| E-09, F-07 | Alternation between the two edge types is what an odd-in-gradient response gives | yes, I-2 | none | — |
| D-03 | The loop shape is ferromagnetic whatever the scale | yes (Partially Supported) | none | — |
| D-04 | Panels a and b have different field histories | yes: a field-cooled moment would not be 8 times below the remanence, and the uniform film exceeds the Curie value | none | — |
| D-08 | Dose and defects in the stripes equal those of the uniform control | yes (lithography, mask edges) | none | — |
| D-10, D-11 | H\|\|x saturates most clearly | yes | none | — |
| E-01, E-08 | Topography and MFM are taken in one instrument and the mask fixes where the strain changes (p. 5, Fig. 5a) | yes (E-08 block) | none: headline claims that stand only in narrower form are Major | — |
| E-07 | The simulation only shows that such a stray field gives such a profile | yes: the text offers it as validating the origin | none | — |
| E-10 | p. 7 says linear theory cannot explain it | yes: the introduction still claims linear coupling | none | — |
| C-07 | Shear is small in the phase-field model | yes, I-5 | none | — |
| C-08 | p. 4 states upper and lower bounds | yes | none: the introduction states 10^6 as generated | — |
| C-05 | The paper calls it effective and bimodal | no | severity lowered | pp. 3-4: weighted average, modelled step too sharp to measure; boundaries still lie within the width |
| D-07 | Worded as an expectation; 750 nm width gives 1.3 mu_B | partly | severity lowered | p. 5 "expected", pp. 3-4 750 nm; no conclusion rests on the local value |
| F-05 | Mechanism is outside the paper's scope | no | severity lowered | p. 7 disclaimer; the Summary does not rely on the mechanism |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 rated Major although the paper states the limitation | Minor | group_C.md, 06, claims.json | C-05 | no |
| 2 | D-07 rated Major though no conclusion rests on it | Minor | group_D.md, 06, claims.json | D-07 | no |
| 3 | F-05 rated Major although the paper disclaims a mechanism | Minor | group_F.md, 06, claims.json | F-05 | no |
| 4 | Iron-equivalent illustration omitted the one sample dimension v1 gives (Methods D) | added | group_D.md, 06 | D-02 | no |
| 5 | I-1 did not state the authors' best reply; I-4 and I-5 headings after changes 1 to 3 | added and retitled | 06 | D-02, C-08, C-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 and C-012 (refs 30 and 29), cited in C-09 and in section 6 of the synthesis as not read well enough. C-09 rests on the paper's own numbers.
