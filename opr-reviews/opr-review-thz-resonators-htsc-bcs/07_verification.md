# Verification log

Done in a fresh context: no (no sub-agent tool was available in this session; the whole method, including this phase, ran in one agent, as SKILL.md allows)
Web access: yes

## 1. Sources

All nine sources in `citations.json` were re-opened (OpenAlex records and abstract fields; WebFetch of the IOP page for C-005) and their records re-checked with `scripts/verify_citations.py` (9 matches, no notices).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Pechen et al., Z. Phys. B 94, 13 (1994) | metadata | could not open | | kept as unverified; D-09 is Cannot Evaluate and no verdict rests on the source's content |
| C-004 | Braakman & Blake, J. Appl. Phys. 109, 063102 (2011) | abstract | could not open (full text blocked); abstract does not support the ad hoc checklist items | | kept as unverified; P-39 and P-40 marked as unverified judgement |
| C-009 | Basov & Timusk, RMP 77, 721 (2005) | abstract | could not open (full text); abstract does not cover the specific statements | | kept as unverified; B-07, C-09, D-07 say so and none rests on it for a negative verdict |

Valid: C-001, C-002, C-005, C-006, C-007, C-008 (6 sources). Each is used only for what its abstract states.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, C-03, App. B | FSR ≈ 3.58 cm-1 | 3.584 | 1/(2 × 3.1 × 0.045 cm) | yes |
| A-04 | BWO resolution 0.2–2 MHz at 7.2 cm-1 | 0.22–2.2 MHz | 7.2 cm-1 × 30 GHz/cm-1 = 216 GHz; × 10^-6 to 10^-5 | yes |
| A-04 | 0.043 cm-1 ≈ 1.29 GHz | 1.29 GHz | 0.043 × 29.98 GHz | yes |
| B-02 | λL ≈ 0.32 µm at 5 K | 0.316 µm | νpl = 7.2 × √(4.9 × 10^5) = 5040 cm-1; 1/(2π × 5040) cm = 3.16 × 10^-5 cm | yes |
| C-02 | Q = 167, 301, 263, 154 | 167.4, 300.8, 262.7, 154.3 | νpeak/FWHM from Table I | yes |
| C-03 | F = 83, 60, 33, 17 | 83.3, 59.7, 32.6, 17.1 | 3.584/FWHM | yes (table: 84, 61, 32, 17) |
| C-10 | δν ≈ −0.29 cm-1 | −0.291 | −(6.968 − 6.458)/(4π × 3.1 × 0.045) = −0.510/1.753 | yes |
| D-01, D-06 | 2Δ(0) ≈ 21.7 cm-1 for MoRe | 21.7 | 4.05 × 0.695 cm-1/K × 7.7 K | yes |
| D-04 | Si FSR ≈ 2.92 cm-1; F ≈ 86; ≈ 91 | 2.924; 86.0; 91.4 | 1/(2 × 3.42 × 0.05); 2.924/0.034; FWHM = 5.8/180 = 0.0322, 2.924/0.0322 | yes |
| D-04 | other MoRe F: 24, ≈ 3 | 24.4, 2.9 | 2.924/0.12; 2.924/1 | yes |
| D-05 | ratios 2.0, 5.6, 9.1, 4.8, 4.6, 4.1 | 2.00, 5.56, 9.07, 4.81, 4.56, 4.08 | from Table I | yes |
| D-08 | T/Tc = 0.65 | 0.649 | 5/7.7 | yes |
| E-03 | insertion loss 11–23 dB | 11.4, 23.3 dB | 10 log10(1/0.073), 10 log10(1/0.0047) | yes |
| C-01 | narrowing > 20× at 7 cm-1 | ≈ 22 | ≈ 1 cm-1 / 0.045 cm-1 (Fig. 7c) | yes |

## 3. Quotations

All 37 claim texts in `claims.json` were compared programmatically with a reading-order text extraction of the PDF after normalizing whitespace and Unicode. 33 matched directly; the other four (B-05, C-10, D-05, D-06) were checked by hand and differ only by page breaks or by sub/superscript rendering (νpl SC, ^2), so they are verbatim. D-04's text is the table cell "84 (100)". Quotations from sources (C-001, C-002, C-005 to C-008) were checked against the abstracts as retrieved.

## 4. Consistency

Verdict, severity and confidence of every claim were generated into `claims.json` directly from the Phase 3 blocks and compared with Appendix A of the synthesis: no differences. Verdict counts agree (28 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-09 (Major) | The paper says "consistent with" nodal absorption and repeatedly acknowledges film imperfections; it never claims the loss is purely intrinsic. | yes, in C-09 block: the Conclusion sentence states the limit is "by residual sub-gap quasiparticle absorption consistent with the nodal structure", assigning the cause; the review's narrower reading (residual absorption of undetermined origin) is what the evidence supports | none; Partially Supported and Major kept, as the rubric requires for a headline claim that holds only in narrower form |
| B-03 | The full text of [26] may give 1750 and 3600 Å (e.g., from a different fit). | yes: the block says the mismatch is with the abstract and the full text could not be checked | none; kept Minor, Medium confidence |
| D-04 | The MoRe FSR may differ (different plate thickness or index). | yes: Table I caption gives 0.5 mm; the other two MoRe finesse values agree with FSR 2.92 cm-1 | none; Cosmetic |
| A-02 | The single sharp transition near 89 K in Fig. 3 shows both films superconduct similarly. | yes: noted in the A-02 block; a sharp averaged transition does not exclude different residual losses | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Claim count in the registry header was 32 | changed to 37 | 02_claims_registry.md | none | no |
| 2 | Plain-language summary contained an unsupported descriptor of the MoRe device | wording corrected to "the authors' earlier MoRe-based device" | 06_synthesis.md | none | no |
| 3 | Synthesis lacked section 5 | added "Not applicable: standard review" | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-003 (Pechen 1994): D-09 (Cannot Evaluate); E-02 (the description of the earlier work in the paper's Introduction is unverified).
- C-004 (Braakman & Blake 2011): ad hoc checklist items P-39 and P-40 are unverified judgement.
- C-009 (Basov & Timusk 2005): the established-knowledge points in B-07, C-09 and D-07 (YBCO gap far above 33 cm-1; nodal residual absorption).
