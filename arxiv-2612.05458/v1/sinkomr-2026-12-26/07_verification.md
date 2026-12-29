# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Hirschberger, Hayami and Tokura 2021, [26] | full_text (preprint) | error | unsupported | B-09 said this modelling "gives the same sequence" as the experiments (TC at low temperature, SkL above). Its simulated field sequence has the SkL as a low-temperature state. Sentence removed; other uses (tilt angle, TC competition) stand. |
| C-005 | Nakamura et al. 2023, [24] | full_text (older preprint) | could not open (published text) | none | stays unverified; C-04 stays Cannot Evaluate |

Valid: C-001, C-002, C-004, C-006 to C-014 (12 sources). `verify_citations.py`: 14 of 14 records match, with no notice reported. Quotations from preprints C-001 to C-005, C-011 and C-012 matched the PDF text mechanically; C-006 differs only by a line-break hyphen; abstract quotations were checked against OpenAlex.

Paper references mentioned only as "fits by title (not opened)" or "not opened" ([2], [16], [17], [27], [28], [32], [38], S1, S4) have no table entry. No Critical or Major finding and no Contradicted verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-03, Fig. 6d saturated a, a* | +2.3, +3.1 (×10⁻⁵) | +2.29, +3.13 | 350 dpi render; 2×10⁻⁵ = 110 px; 126 and 172 px above zero | yes |
| F-03, Fig. 6b saturated a, a* | +4.0, +1.4 | +3.98, +1.39 | 2×10⁻⁵ = 101 px; 201 and 70 px | yes |
| F-03, c and in-plane sum | −5.5; about 5.4 | c −5.51 (d), −5.47 (b); sums 5.42, 5.37 | as above | yes |
| E-01, dipole scale | 0.05 meV | 0.052 meV | 10⁻⁷ × (6.49×10⁻²³)² / (3.7×10⁻¹⁰)³ = 8.3×10⁻²⁴ J | yes |
| E-08, S9 and S8 | no volume effect from scaled isotropic constants | confirmed | c11+c12+c13 = 307.6, c33+2c13 = 303.6 GPa; (1,1,1) nearly an eigenvector; Σσ = 0 gives trace ≈ 0 | yes |
| E-02, J1 | 0.165 meV | 0.165 | 130 × 9.29 / 9.25⁴ | yes |
| B-07, Δa/a at 4 K | 0.6 → 7 (×10⁻⁵) | 0.65 → 7.3 | Fig. 6c pixels | yes |
| D-01, ΔV/V | 2.3 (4 K), 1.3 (9 K) | 2.3, 1.3 | Fig. 5a peaks less offsets | yes |
| B-02 | 6.8×10⁻⁵ | 6.8×10⁻⁵ | Fig. 2b, −18.4 − (−25.2) | yes |
| E-06, size ratio | about 2–2.5 | about 2.5–2.7 | 14/5.5; 7.3/2.7 | corrected to "about 2.5" |

The TC-at-low-temperature reading was checked in [34] (C-001) and [25] (C-002): TC at the lowest temperature, TC–SkL divergence at 5–8 K, commensurate SkL at 7–8 K, TC at 1.5 K. [34] quotes internal fields (for example 1.5 T); the paper's 0.9–2.1 T is applied field. The difference is expected to be small for a cube and was not quantified.

## 3. Quotations

`build_claims.py --paper`: 58 of 59 claim texts found exactly. B-02 is not found because the text extraction interleaves Fig. 2 labels with the sentence; by hand it reads as quoted (§3.2, p. 4).

## 4. Consistency

`claims.json` was built from the registry and blocks after the changes. No remaining difference between blocks, synthesis table and `claims.json` was reported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 (was Critical) | The values the model gives are stated, with the model and its parameters; only the figure is missing. | no | verdict raised to Partially Supported; severity lowered to Major | §4, p. 8 (0.27 → 0.25) and S2, p. 16 ("correct propagations"): the narrower statement that the authors report these values stands, as E-03 and E-04 are treated for text-only model results |
| E-11 | McPhase selects states by free energy (§4). | yes | none | — |
| B-05 | §3.2 says "plateau-like". | partly | none; the Abstract says plateaus in all directions | — |
| B-07 | Volume and c are larger than on both sides; in plane there is a local excess near the transitions (Fig. 3a,b, 9–14 K). | no | verdict softened to Partially Supported; severity lowered to Minor | §3.4 and Fig. 5a: the volume effect, which is what the conclusions use, stands without the phrase |
| B-09 | §3.3 and §5 say SkL and TC cannot be distinguished; other hosts keep SkL to low temperature. | partly | answered with evidence; unsupported C-003 sentence removed | — |
| C-06, D-05, F-05 | The paper draws the TC–SkL line from earlier work and disclaims direct evidence (Fig. 4c, §5). | yes | none: §3.4 and §5 still attach the effects to the SkL | — |
| F-03 | Only general trends are claimed. | yes | none: the in-plane components break symmetry | — |
| E-01 | §4 cites practice for Gd³⁺ [38]; the Abstract says "within the present exchange model". | yes | none | — |
| E-03, E-04 | S2 describes the reduced-shell runs. | yes | none | — |
| E-08 (was Major) | §4 words the mechanism as possible, and S3 raises a non-zero S9 and off-diagonal constants. | no | severity lowered to Minor | S3, pp. 17–18, and §4, p. 8: alternatives and limits of the simulation are stated, so rewording changes no conclusion |
| E-09 (Minor, was Contradicted) | S3 means added off-diagonal constants, beyond S6. | no | verdict changed to Unsupported | S3, p. 18 |
| F-01, F-02 | The response to magnetic order is shown. | yes | none | — |
| F-08 (was Major) | It is an aim in §1; the conclusions claim less. | no | severity lowered to Minor | §5, p. 8, claims only "affects the formation", which is judged at F-01 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 rated Critical although the values are reported in text; S2 statement missed | Partially Supported, Major, Medium; no Critical issue remains; headline assessment "established in part" | group_E, 06_synthesis, claims.json | E-05 | yes |
| 2 | B-07 "Contradicted" ignored local in-plane excess | Partially Supported, Minor, Medium; block rewritten | group_B, 06_synthesis | B-07 | yes |
| 3 | E-08 severity did not allow for S3's stated alternatives; "strongly anisotropic" unquantified | Minor; wording narrowed | group_E, 06_synthesis | E-08 | severity |
| 4 | E-09 "Contradicted" overlooked that S3 proposes added off-diagonal constants | Unsupported, Medium | group_E, 06_synthesis | E-09 | yes |
| 5 | F-08 severity | Minor | group_F, 06_synthesis | F-08 | severity |
| 6 | C-003 cited for something it does not show | Sentence removed; counter-example from C-001 added | group_B, citations.json | B-09 | no |
| 7 | E-06 size ratio; "[2]–[5] unsuited" overstated for [2] | "about 2.5"; [2] worded as in G-03 | group_E, 06_synthesis | E-06, G-03 | no |
| 8 | Internal versus applied field not mentioned | Added to limits | 06_synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the removed statement.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-005 ([24], published text not opened): C-04 (Cannot Evaluate). The paper references listed in section 1 as not opened carry only "fits by title" remarks in G-01 to G-04.
