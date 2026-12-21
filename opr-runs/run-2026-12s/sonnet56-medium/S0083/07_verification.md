# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Block et al., Sci. Adv. 2019 | full_text (arXiv) | error: quotation not verbatim | other | quotation replaced with the source's wording; statement unchanged |
| C-014 | ref. 14 as cited | none | could not open | - | stays unverified; cited pages hold another article (C-019) |
| C-015 | ref. 21 as cited | none | could not open | - | stays unverified; cited pages hold another article (C-020) |
| C-016 | ref. 28 as cited | none | could not open | - | stays unverified; cited pages overlap another article (C-021) |
| C-017, C-022 to C-026 | paper references checked as records | metadata | record valid, text not opened | - | unverified |

Valid: C-001 to C-009, C-011 to C-013, C-018 to C-021 (16 sources); C-010 after correction. The record lookup on the citations table gave 23 matches and 3 entries without an identifier. It reports a correction notice on C-019, which is cited only for its location.

The "not found" statements on refs 14, 21 and 28 were repeated: a Crossref title query, a listing of the cited journal, volume and month range, and a web search. None found the titles. This does not show that no such work exists under other details, and the review says so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, D-06 | Fig. 4a at 100 ps: 0.36, 0.20, 0.045 | 0.364, 0.199, 0.046 | new digitization of the three curves | yes |
| D-05, I-1 | bi-exponential slow times about 165, 100, 62 ps | 172, 91, 58 ps | own fit from 3 ps, no offset | order yes; values to within about 10% |
| D-05 | offset fits 91, 62, 42 ps | 89, 62, 43.5 ps | own fit after 40 ps | yes |
| D-05 | fast components about 20, 40, 16 ps | 23, 9.5, 12.5 ps | own fit | no for 13 nm; text corrected |
| D-05 | area under normalized curves | 70, 44, 20 ps | trapezoid, 3 to 148 ps | added |
| B-02 | guide level 0.5 | 0.51 | pixel position on the log axis of Fig. 1c | yes |
| B-02 | f3dB 3.3, 11.2 GHz; half-amplitude 5.7, 19.4 GHz | same | 1/(2πτ); times √3 | yes |
| B-02 | FFT 3.2-4.2 and 4.1-6.2 GHz | same | rerun of the reviewer's script | yes |
| C-12 | tail times 38 and 23 ps; 90 and 38 pA at 50 ps | 38.5, 22.5 ps; 90, 38 pA | rerun of digitization, checked against the panel | yes |
| C-08 | drawn peaks 161 and 126 pA | 161, 125.5 pA | same | yes; Fig. 3e shows about 160 pA at -0.3 V |
| C-04 | Fig. 2c +4 µm trace about 82 pA, Fig. 2d 12 pA | confirmed | traces separated by legend colour | yes; "+2 or +4" made definite |
| C-10 | D 1.3 cm2/s; 80 nm; 0.8 µm; D about 4000 cm2/s | 1.29; 76 nm; 0.76 µm; 3600 | kT/q·μ; √(Dt); L²/t | yes |
| D-02 | two acoustic phonons up to 58 meV, optical 48.6-50.9 meV | 58.4 | 2 × 29.2, Table II of ref. 6 | yes |

## 3. Quotations

All 36 claim texts were matched by the claim check: 34 exact. B-04 and D-03 failed only on words hyphenated across lines ("cold-carrier", "super-diffusion") and are verbatim on p. 4 and p. 9. Source quotations were compared with the opened texts or abstracts; one (C-010) was not verbatim.

## 4. Consistency

Before the changes below, scrutiny blocks and the synthesis table agreed. `claims.json` was built from the registry and the blocks, and the changed values were edited in both the blocks and the synthesis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (I-1) | The Fig. 4a legend is swapped; or τph-ph is a particular fit component | partly | answered: no reviewer fit component rises with thickness as plotted; a swap would restore order and is now stated as a condition | - |
| D-05 | The claim says only that the lifetime varies, and Fig. 4a shows variation | no | verdict lowered: Contradicted to Partially Supported (severity stays Major) | Fig. 4a: the decay does depend on thickness; assignment and Fig. 4c values remain unsupported |
| C-10 (I-2) | Barrier suppression, position invariance and bias immunity together select super-diffusion | yes | none | - |
| D-04, E-05 (I-3) | Fig. 4c shows the correlation | yes | none | - |
| D-02 | "Impedes" is a rate statement; energy conservation alone cannot refute it | no | verdict lowered: Contradicted to Unsupported (severity stays Major) | p. 9 argues only from the gap; Table II of ref. 6 gives no rates |
| A-01 | On-chip sampling removes external electronics | yes | wording on Massicotte corrected | - |
| A-02 | Contacts were evaporated slowly (p. 12) | no | answered with ref. 12's thermal deposition result; confidence High to Medium, since the source studies Au on other devices | - |
| A-03 | Fig. 3f is linear through zero; Methods state low resistance | no | answered in the block | - |
| A-04 | A gate under 2 ps is far shorter than the lifetimes | no | severity lowered: Major to Minor | p. 4: lifetime <2 ps against 14.2 and 48.5 ps; the decay times stand, and the missing impulse response is carried by A-01 |
| B-01 | Data are background-subtracted; Fig. 2c gives similar values at many positions | partly | none: headline claim with a narrower form standing is Major by rule | - |
| B-02 | 0.5 is a valid bandwidth level | yes: axis is current, and the lifetimes disagree too | none | - |
| B-05 | Speed excludes drift | yes | none | - |
| C-03 | The WSe2 control shows the effect of a barrier | yes: material changes too | none | - |
| C-04 | Panel difference is one point | yes: shape also not exponential | made definite | - |
| C-05 | Inset shows no trend | yes: narrower form keeps that | none (headline rule) | - |
| C-08, C-12 | Fig. 3e shows constancy | yes | strengthened: Fig. 3e disagrees with the Fig. 3c curve | - |
| C-09 | No applied field at zero bias | yes: granted in the block | none | - |
| C-11 | Fast hot-carrier diffusion is well known | yes: no measurement here, cited sources not reached | none | - |
| D-03, D-07, D-08, D-09 | Accepted phonon physics supplies the missing step | yes | ref. 14 wording in D-03 corrected | - |
| E-04 | The introduction is background | no | severity lowered: Major to Minor | p. 2 is framing; the paper's conclusions rest on its own data and on the p. 6 diffusivity statement, judged at C-11 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 called Contradicted on energies that give no rate | Unsupported | group_D, synthesis | D-02 | yes |
| 2 | D-05 called Contradicted although "varies" is true | Partially Supported; fast components and swap discussion corrected | group_D, synthesis | D-05 | yes |
| 3 | "A swapped legend would not restore the values" was too strong | restated with the fit-dependence | group_D, synthesis | D-05, D-06 | no |
| 4 | Ref. 7 rated "Contradicts" a statement about typical detectors | "Does not support" | ref_7, synthesis | E-02 | no |
| 5 | Massicotte described as electrical read-out with stated resolution | photocurrent autocorrelation | group_A, C, E, synthesis | A-01, C-09, E-03 | no |
| 6 | Ref. 14 said not to supply a TMDC measurement although it was not opened | "could not be assessed" | group_D, group_E | D-03, E-04 | no |
| 7 | Severity of A-04 and E-04 too high | Minor | group_A, group_E, synthesis | A-04, E-04 | no |
| 8 | Fig. 2c/2d mismatch left the trace ambiguous | +4 µm trace | extraction, group_C, synthesis | C-04 | no |
| 9 | C-010 quotation not verbatim | replaced | citations.json | C-10, C-11 | no |
| 10 | A-02 confidence and missing reply on deposition rate; ref. 16 not opened | added; C-018 | group_A, synthesis, citations.json | A-02 | no (confidence only) |
| 11 | Sources named in the review without a table entry | added C-018 to C-026; C-013 read as abstract and confirmed | citations.json, ref files, synthesis | - | no |
| 12 | Page ranges said to be unrelated articles for ref. 21 included an unchecked second range | limited to 170-175 | checklist, ref_21 | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: refs 14, 21 and 28 (C-014 to C-016): C-10, C-11, D-08 and E-04 say only that these could not be assessed. Refs 18, 19, 22, 24, 27 and the Nature Physics paper (C-017, C-022 to C-026): record statements only (titles, existence). No Contradicted verdict or Critical severity rests on an unverified source. Also not checked: the MoS2 optical-phonon population lifetime in the literature, and any raw data.
