# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 16 of 16 entries match. Where it could not match a title in the reference text (C-004, C-009, C-010, C-014, C-015), the difference is markup or truncation, compared by hand.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Geselbracht et al. 1990 | metadata | could not open | — | stays unverified |
| C-007 | Kumada et al. 2000 | metadata | could not open | — | stays unverified |
| C-008 | Xue et al. 2009 | metadata (title) | could not open | — | stays unverified |
| C-015 | Chan et al. 1985 | metadata | could not open | — | stays unverified |
| C-016 | Shank et al. 2016 | metadata | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-009, C-010, C-011, C-012, C-013, C-014 (11 sources).

C-004 and C-014 were raised from metadata to abstract in this phase (OpenAlex records). C-005 was fetched again and its quotation found; the saved copy of that page in the scratch folder was a bot-check page and was not used. C-001 to C-003 and C-009 to C-013 were checked against the saved full texts for the passages the review relies on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | (006) 38.90°, (104) 32.67° | 38.90°, 32.67° | 2 asin(1.5406/2d), a = 5.151, c = 13.879 | yes |
| B-02 | LiNbO2 (002), (004) 16.94°, 34.27° | 16.94°, 34.27° | c = 10.457 | yes |
| A-07, I-3 | Nb (110) 38.5° | 38.55° | a = 3.300 Å (recalled) | yes |
| C-02 | 12-22 times | about 12-24 | 5-6 over 0.25-0.4 (Fig. 5a) | yes |
| C-03 | 30-80 times | 28-70 | 0.9/0.032 to 2.2/0.031 (Fig. 5b) | yes, within reading error |
| C-05 | Nb5+ fraction 0.43 | 0.43 | (3.86 - 3)/2 | yes |
| C-06 | Nb +2.70; 1.2 H- per Nb | +2.70; 1.16 | 2 x 1.83 - 0.96; 3.86 - 2.70 | yes |
| E-02 | N = 0.86; 0.82 for 0.5 mm | 0.861; 0.821 | 4ab/(4ab + 3c(a+b)) | yes |
| E-02 | fraction 0.71 for 0.5 mm slab | 0.71 or 0.73 | susceptibility inversion, or moment ratio; the paper gives no correction formula | corrected (row 3 of section 6) |
| E-05 | Hp 27 T, α 1.37, Hc2 15 T | 26.8 T, 1.37, 15.3 T | 1.86 x 14.4; √2 x 25.92/26.8; 25.92/√(1+α²) | yes |
| F-01 | D ratio 2.2e3, 1.0e5; 2.7e5 h, 6e3 h; 1.8 eV | 2.17e3, 1.01e5; 2.8e5 h, 5.9e3 h; 1.83 eV | exp[Ea/k (1/573 - 1/923)]; 6 h x 1e8 / ratio | yes |

Figure readings behind Critical and Major findings (Figs 3, 4, 5, 6, 8) were looked at again; the small powder peak near 38.6° is visible in the difference curve of Fig. 3.

## 3. Quotations

All 39 claim texts were matched against the paper's text: 32 exactly, 5 as words only (A-06, C-03, C-05, C-09, D-07: subscripts, superscripts, page or reference marks), 2 not found (E-04, F-02). E-04 and F-02 were checked by hand: they are verbatim, with a hyphenated word broken across a line.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | Two phases account for the pattern; the residual at 38.6° is very small and no other Nb line is seen | partly | verdict lowered to Partially Supported; severity stays Major | Fig. 3, p.5: the narrower "no major Nb or NbOx phase" holds; the peak still leaves Nb open |
| B-02 | Surface grains could be strained, or the scan offset | yes for offset (LiNbO2 and (110) lines agree) | none | — |
| C-01 | SIMS depletion and Nb above +3 point to holes; local Li deficiency resolves the average | yes | answered with evidence (XPS range does not exclude deficiency either); severity stays Critical | — (carrier sign and bulk Li are nowhere given) |
| C-04 | The changes are very large; p.6 already limits SIMS to the upper region | yes | none: the abstract and conclusion go beyond that limit, and the wash and matrix effects are not stated | — |
| C-05 | Fit anchored to a control, refs 32 and 33 | yes | none | — |
| C-06 | The paper says "suggests" and gives uncertainties, range and line overlap | partly | severity lowered to Minor | p.7: the caveat is stated; polished-surface Li/Nb of order one stands, and doping is carried by C-01 and C-05 |
| C-08 | XPS shows no metallic Nb, powder XRD no Nb | partly | verdict lowered to Partially Supported; severity stays Major | Figs 6c, S1b, 3: none detected in the outer nanometres and no major phase; nothing excludes buried or minor Nb |
| C-09 | Offered as the way to reconcile SIMS and XPS; Fig. S3 shows clustering | yes | none | — |
| E-01 | 77 % shielding of a sample with 370 µm of reduced layers, and TDR onset near 12 K, cannot come from a trace filament | yes (screening cannot tell shell from bulk; no FC or heat capacity) | answered with evidence (different samples, Fig. 7c); severity stays Critical | — |
| E-02 | The number is measured and the demagnetization factor is referenced | yes | none | — |
| E-03 | ZFC diamagnetism is often loosely called the Meissner effect | yes | none: no flux expulsion is shown | — |
| E-05 | The paper says "approximate Helfand-Werthamer" and "approaching" | yes | none; WHH abstract added as support | — |
| G-02 | The abstract says "can be used", a capability one case shows; other oxides are offered as future work | no | verdict raised to Supported (was Partially Supported, Major) | Abstract (p.1) and Sec. 4 (p.12): with A-01 and D-01, one demonstrated case carries the sentence as written |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-07 and C-08 were Unsupported although each block stated a narrower form that holds | Partially Supported | group_A, group_C, synthesis, claims | A-07, C-08 | yes |
| 2 | G-02 read a capability statement as a claim of generality | Supported; main problem I-5 removed | group_G, synthesis, 05, claims | G-02 | yes |
| 3 | E-02 gave one full-thickness estimate and a raw-signal factor that depend on an unstated correction formula | range 0.71-0.73; factor removed | group_E, synthesis | E-02 | no |
| 4 | C-06 severity overrated given the stated caveat | Minor | group_C, synthesis, claims | C-06 | no (severity) |
| 5 | C-004 rested on a title only although D-08 is Contradicted on it | abstract read and recorded | citations, group_D, synthesis | D-08 | no |
| 6 | WHH (1966) unread | abstract read and recorded | citations, group_E, 05, synthesis | E-05 | no |
| 7 | Soma et al. described as giving the below-5 K value for powder | "a Li-deficient phase" | group_D, ref_27 | D-07 | no |
| 8 | Embedded figure cut off the temperature axis of the resistivity panel | cropped again from the paper | figures | E-01 | no |
| 9 | "Transport samples" at 10-13 K overstated | "the Fig. 7a sample"; sample differences added to E-01 | synthesis, group_E | E-01 | no |
| 10 | XPS Li content read only one way | noted that it does not exclude a deficiency either | group_C, synthesis | C-01 | no |

Final sweep: no source was found in error, so none marked as such is in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Xue et al., title only: the 14-17 K benchmark in D-01, D-07 and the references section); C-006 and C-007 (Geselbracht, Kumada: listed for the 5.5 K values, which are also reported by C-002); C-015 (Chan et al.: the paper's citation for surface impurities, B-03); C-016 (Shank et al.: the paper's XPS valence citation, C-05). No Critical severity or Contradicted verdict rests on any of them.
