# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Krasnov, Phys. Rev. B 63, 064519 (2001) | metadata (Phase 4; not reopened) | could not open | none | kept as unverified; no verdict rests on it (D-02 is recomputed from the stated parameters) |
| C-010 | Charikova et al., in press | none (Phase 4; not reopened) | could not open | none | kept as unverified; cited only as unavailable (C-02); C-04 is judged from the paper's figures |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Record lookup (`verify_citations.py`): 9 of 9 entries with an identifier match; C-010 has none. Quotations: C-001 to C-006 matched in the downloaded copies; C-007 and C-008 matched in the abstracts fetched again from OpenAlex, which lists no open copy for either.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | periods are 0.51 mA / 4 to 12 | 0.1275, 0.0850, 0.0638, 0.0510, 0.0425 mA | 0.51/n | yes |
| B-04 | inset step 2.04 mA^-1 | 2.04 in both insets | marker pixel spacing | yes |
| B-04, I-1 | listed values do not follow from the inset maxima | they are within 4% of inset-grid reciprocals | 1/8.16 = 0.1225 against 0.127; same ratio for the other four | no; reworded |
| B-03, I-1, Topic 3 | j+ p = 0.04 to 0.64 | 0.08 to 0.80 | two by-eye points (0.372, 0.391 mA) were wrong: 0.317, 0.474 mV replaced by 0.383, 0.316 mV; test rerun | no; corrected |
| B-03, I-1 | j- p = 0.47 to 0.96; strongest j+ near 1.7e-4 A | same | rerun | yes |
| D-05 | Neff 2.3e3 to 2.5e3 | 2332, 2462, 2338, 2369, 2436 | dUH 2L / (cbar Phi0), five rows | yes |
| A-04 | lambda_J = gamma s = 11 nm | 10.8 nm; ratio 9.3e3 | 18 x 0.6 nm | yes |
| D-01 | c0 = 5.4e-3 c, cN = 3.8e-3 c | 5.37e-3, 3.80e-3 | sqrt(36 / (20 x 250^2)) | yes |
| D-02 | 0.80e-3 c | 0.80e-3 | 0.5 sqrt(12 x 15.5 / (25 x 1700^2)) | yes |
| E-01, I-2 | m* = 7.5e3; m = 1.4 reached | 7478; 1.38 | 2 B L s / Phi0; 2 L V / (Phi0 cN) | yes |
| C-04, I-2 | UH = 8.8 mV; Uy/j 1.5 to 70 ohm | 8.8; 1.55, 70 | 15 x 0.587; 0.91/0.587; 41/0.587 | yes |
| C-04, I-2 | Uy(+3 T) near 19 mV | 17 to 19 mV, by sign | UH = (Uy(B) - Uy(-B))/2 | reworded |
| D-06 | about 1e6 layers | 1.3e6 | 800 um / 0.6 nm | yes |
| C-02 | 60% at 3 T, 87% at 4 T | 64%, 87% | (Uy(+B)+Uy(-B))/2 over Uy(-B) | yes |

## 3. Quotations

All 32 claim texts were matched against the paper text: 29 exact. B-03, B-04 and B-07 were checked by hand and are verbatim; the misses come from doubled math glyphs (B-03, B-04) and a hyphen at a line break in "self-consistency" (B-07). Page check: claims located in the Conclusions were given as p.15 but are on PDF page 14; corrected.

## 4. Consistency

No verdict, severity or confidence differed between scrutiny blocks and the synthesis table before the changes below. `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The periods are reciprocals of spectral peaks (App. 2) | no | answered with evidence: partly true (within 4%); the list still omits the highest j- peak and gives j+ a value with no peak; no noise test | — |
| B-05 | The paper claims only no systematic trend | yes, in B-05 | none | — |
| B-03 | Structure is visible to the eye; a one-component test cannot reject several | partly | test limitation stated | — |
| C-03 | Uy contains j_y R_yy, so it measures the Josephson current | yes, in C-03 | none | — |
| E-01, E-02 | Only the Hall part of Uy is the relevant voltage; high fields fit 15 ohm | partly | answered with evidence: 40% bound at 3 to 4 T; the junction voltage is total Uy | — |
| D-03 | c0 is in Eq. (6); c0/cN = 1.5 is close to 1.41 | partly | wording on c0 corrected | — |
| E-03 | Few modes is what locking predicts | yes, in E-03 | none | — |
| A-03 | The Fiske argument uses the leakage current, not motion along c | no | severity lowered Major to Minor | App. 1 (p.18) and Sec. 4.2 (p.13): j_y across the layers, which drives motion along them; the sentence on p.7 carries no conclusion |
| A-05 | 25 nm is consistent with lambda_c = 450 nm and gamma = 18 | yes: A-05 rests on outside measurements | none (Confidence already Medium) | — |
| B-07 | The paper claims only self-consistency | no | verdict Unsupported to Partially Supported; severity Major to Minor | App. 2 (p.20-21): the claim is self-consistency of processing; no conclusion cites it, and B-03 to B-05 are judged without it |
| C-04 | 15 ohm was measured at other fields | partly | narrowed to 3 to 4 T; Major kept, since Table 4 applies one value to all fields | — |
| D-05 | ~1e4 is an order of magnitude; with 250 nm one gets 2.4e4 | partly | answered: the paper's stated 250 Å gives 2.4e3 | — |
| D-01 | Arithmetic is right | yes | none | — |
| E-05 | Other works mainly see the lowest mode (p.13) | yes | none | — |

A-04 and F-04 (Minor, Contradicted): confidence High to Medium, because an expert could dispute the definition of lambda_J meant, and the reading of "most stable".

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Two digitised j+ points misplaced | points fixed, test rerun, p-values updated, test limitation added | 05, 06, group_B | B-03 | no |
| 2 | "Listed values do not follow from the inset maxima" overstated | restated with the 4% relation and the remaining mismatches | 05, 06, group_B | B-04 | no |
| 3 | A-03 severity too high | Minor, with reason | group_A, 06 | A-03 | severity only |
| 4 | B-07 judged beyond the claim as written | Partially Supported, Minor | group_B, 06, 05 | B-07 | yes |
| 5 | Voltage argument leaned on Fig. 4a alone and read as covering all fields | 40% bound added; limited to 3 to 4 T; required Uy(+3 T) restated | 06, group_C, 05 | C-04, E-01 | no |
| 6 | c0 described without noting it is the middle mode of Eq. (6) | reworded | group_D, 06 | D-03 | no |
| 7 | D-05 and A-04 did not state the strongest alternative | added | group_A, group_D, 06 | A-04, D-05 | A-04 confidence only |
| 8 | F-04 confidence too high | Medium | group_F, 06 | F-04 | confidence only |
| 9 | Conclusions cited as p.15 | p.14 | 00, 02, group_B, D, E | B-03, B-05, D-03, D-06, E-03, E-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (listed as the paper's source for the Bi-2212 velocity, D-02; not used to judge it); C-010 (the paper's source for Ryx and the 60% share; C-02 is Cannot Evaluate for that reason). No Contradicted verdict or Critical finding rests on either. C-007 and C-008 were read as abstracts only.

Not verified: how the authors extracted their periods; the sign of the field in Fig. 4a (inferred); the noise test covers -3 T only.
