# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Gruber et al., Nature Materials (2026) | abstract | could not open | none | stays unverified; A-05 stays Cannot Evaluate |
| C-012 | Kaplan et al., Nature Photonics (2023) | metadata | could not open | none | stays unverified; A-07 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-013, C-014, C-015, C-016, C-017, C-018, C-019 (17 sources).

Method: `verify_citations.py` returned 19 matches of 19 records. Full-text quotations were matched against the downloaded copies (C-017 by eye, because its two-column layout splits the sentence). Abstract quotations for C-007, C-008, C-010, C-015, C-016, C-018 and C-019 were matched against the OpenAlex abstracts. C-001, on which the Major findings rest, was reopened: its Fig. S14 (mode orders and per-mode estimates) and its "40±10 µeV" sentence were read. Its record was right but two statements the review attached to it were not (corrections 1 and 2).

## 2. Numbers

Values from Figs. 3 and S5 were re-extracted from the vector paths with the verifier's own script; Fig. 4b was re-read from a 600 dpi render.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | p x λ³/V = 0.824 to 0.903, a 10% rise | 0.824 to 0.903 | 26 x 0.0317; 15 x 0.0602; ratio 1.096 | yes |
| D-02 | Fig. 4b reproduced to within 1% with κ = 106 x 15/p | within 1.0-2.1% | Eq. S11 per acquisition, γ+γ* = 250 µeV: 370, 561, 1029, 776, 584, 1014, 995, 1402 µeV² for p = 26...15 against 362, 554, 1015, 764, 578, 996, 981, 1383 read | yes, restated as about 2% |
| D-02 | a1 rises by 1.60, a2 by 1.65, C by 0.095 to 0.21 | 1.60, 1.64, 0.097 to 0.209 | 9.49/5.94; 7.18/4.37; C = 4g²/(κγ_total) | yes |
| D-03 | slope 296 per 0.01, intercept -555, g² x4 for 1/V x1.9 | 296, -556, x3.8, x1.9 | unweighted line; 1383/362; 6.02/3.17 | yes |
| D-03 | proportional fit "worse but not excluded" | chi² at least 25 for 7 d.o.f.; free line 13 for 6 | weighted by plotted error bars, p = 26 error taken as 20-100 µeV² | no; corrected |
| B-07 | 11.36 ... 10.36% for 0-6 meV | 11.36 ... 10.36% | direct average of Eq. (1) over Eq. (6) | yes |
| D-01 | slopes 0.9±0.3, 1.1±0.25; middle modes 0.15±0.46, 0.46±0.40 | 0.90±0.28, 1.14±0.25, 0.15±0.46, 0.46±0.40 | least squares on the 33 and 22 points | yes |
| E-01 | 262/242 µeV are averages over spectra | spectra 262.3, 242.5; modes 249.9, 248.1 | Γ/sqrt(1+C) averaged both ways | yes |
| E-02 | 16%, ts 4.98 and 1.40 | 15.8%, 4.98, 1.40 | (311-262)/311; 49/sqrt(9²+4²); 20/sqrt(14²+3²) | yes |
| B-03 | Q = 22 500 at p = 15 | 22 490 | 2.384 eV / 106 µeV | yes |
| F-03 | about 8 x 10⁻⁴ | 8 x 10⁻⁴ | 0.1 x (10/250) x 0.2 | yes |
| C-02 | one raw point of Fig. 2a about 14% deep, Fig. 2c near 11% | about 13% and 10.6% | 900 dpi render: 4.82/5.56; deepest dot of Fig. 2c | yes, values tightened |

## 3. Quotations

`build_claims.py --paper` on all 33 claim texts: 32 exact, 1 as words only (D-02, because of λ3/V), none missing. D-02 was checked by hand against p. 4 and is verbatim. The B-07 and D-06 texts were also read against the page. Other short quotations inside the blocks were not all matched.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before correction. After correction D-03 confidence is Medium in all three; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Major) | The text claims a signature of cavity coupling, not a 1/V law for extinction, and κ is "measured for each longitudinal mode" (Results p. 6); if κ were nearly constant, C would follow 1/V | in part: scaling yes, the constant-κ case no | answered with evidence: with κ = 106 µeV at all modes the data give g² of about 640, not the plotted 360, at p = 26, so the plotted values use κ falling with p; the paper's Q range (Methods p. 7) also varies with p. Severity Major and confidence High kept: the headline explanation must be narrowed and survives | — |
| D-03 (Major) | The paper says "linearly", not "proportionally", and draws a line with a free intercept (Fig. 4b); emission data show the same offset | partly | answered with evidence: cQED scaling needs proportionality, which a weighted fit disfavours. The literal reading is one experts might weigh differently, so confidence lowered to Medium; severity Major kept | — |

B-07 (Contradicted, Minor) was also tested. Reply: the Fig. S6b legend reads 11.3 to 11.1%, a 0.2-point spread, as the caption says. The review had not reported the legend. The verifier reproduced the legend to within 0.1 point only by adding a uniform background (about 0.3 of the Gaussian peak) to the cavity-frequency distribution, which also gives the floor seen in Fig. S6a; neither Eq. (6) nor the caption states one. The verdict stays Contradicted against the model the paper states, severity Minor, and the block now says all of this.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [17]'s "40 ± 10 µeV" presented as matching the value at p = 15; it is for p = 14 | stated that [17] gives 27-34 µeV at p = 15, below 37 | group_D, ref_17, synthesis | D-04, D-06, F-01 | no |
| 2 | "Mean offset inside [17]'s spread; only p = 19, 20 outside" | extinction lies above all four estimates at p = 15, 17, 19, 20; summary and synthesis reworded | group_D, synthesis | D-06 | no |
| 3 | B-07 omitted the legend values of Fig. S6b | legend and background explanation added | group_B, 05_methods, synthesis | B-07, F-02 | no |
| 4 | Proportional fit called "not excluded" | weighted-fit result given; "linearly" versus "proportionally" acknowledged | group_D, synthesis table | D-03 | no (confidence High to Medium) |
| 5 | "Within 1%" reproduction; κ(p) presented as if given | "about 2%"; marked as inferred | group_D, synthesis | D-02, D-05 | no |
| 6 | Eq. (4) error given as 3-9%; SI sentence tying Eq. (4) to g² not mentioned | 2-8%; sentence added | group_D | D-05 | no |
| 7 | Fig. 2a/2c values 14% and 11% | 13% and 10.6% | group_C | C-02 | no |

Final sweep: no source was found to be an error, so none needed removal; the corrected statements about C-001 were searched for in all phase files.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-011 (quantum yield up to about 80%, A-05) and C-012 (50% indistinguishability, A-07). No Critical, Major or Contradicted finding rests on them. C-001 was read only as arXiv:2503.20411v1; the mode orders and emission comparisons in D-02, D-04 and D-06 rest on that version.

Not checked: the B-02/B-05 fit-bias simulation, the literature search behind A-04, and the existence-only reference records of Phase 1.
