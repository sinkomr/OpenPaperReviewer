# Verification log

Done in a fresh context: yes (separate agent with the phase files, not the reasoning behind them)
Web access: yes (some hosts refused by the network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | arXiv:2406.05715, CEPC 650 MHz error analysis | full_text | error | other (authors omitted from the reference) | patched; the statement it supports is unchanged |
| C-008 | AD8302 data sheet | none | could not open | | stays unverified, marked in B-01 |
| C-010 | Seol and Kim, J. Korean Phys. Soc. 73, 1107 | metadata | could not open | | stays unverified; no verdict rests on it |

Valid: C-001 to C-007 (7 sources). Record lookup: identifiers of C-003 to C-007 and C-010 match; C-001 and C-002 have no identifier and were matched on the downloaded proceedings text. Quotations of C-001 to C-007 and C-009 were checked against the downloaded texts (C-001 and C-002 by eye, because of two-column layout). The statements resting on C-001, C-002, C-003 and C-005 were re-read in those texts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods Topic 2, table 1; C-04; I-3 | β error for 0.001 to 0.1 dB (e.g. ±5.8 % at β=0.01, ±58 % at 0.001 for 0.01 dB) | same, all 30 cells | β'=(1−Γ')/(1+Γ'), Γ'=Γ·10^(±x/20), Γ=(1−β)/(1+β) | yes |
| Methods Topic 2, table 2, weak ports | −26/+53, −10/+12, ±3, ±1 % at 10 to 40 dB | −24…−26/+46…+53; −9…−10/+11…+12; −3.1…−3.4/+3.3…+3.6; ∓1.0 | Γm=\|Γ±e\|/\|1±e\|, e=10^(−(I−L)/20), β=0.001 to 0.1 | yes, except ±3 % should read −3/+4 % |
| Methods Topic 2, table 2, matched port, 10 dB | 0.61 to 1.63 | 0.37 to 2.72 | Γm=e/(1∓e), e=0.316; both coupling branches | **no**, corrected |
| Same, 20 to 40 dB; C-01 | 0.80–1.25; 0.94–1.07; 0.98–1.02 | 0.80–1.25; 0.94–1.07; 0.98–1.02 | as above | yes |
| Topic 2 formula | dβ/β = −[2Γ/(1−Γ²)] dΓ/Γ, ≈1/(2β); dΓ/Γ = 0.115x | same | derivative of ln[(1−Γ)/(1+Γ)]; ln10/20 = 0.115 | yes |
| B-05; B-07 | 0.798 V, 0.876 V; 669 kHz; sum 1.67 V | same | 319059/400000; 350208/400000 | yes |
| B-05 | "other decades give 0.797–0.798 and 0.876" | 0.797–0.798 and 0.876–0.878 for 1–100 kHz/V; 0.7–0.79 and 0.88–0.9 at 10 and 100 Hz/V | Fig. 6 labels divided by the setting | **no**, wording corrected (small-value rounding) |
| B-06 | 1.3×10⁴ | 1.30×10⁴ | 300 000/23 | yes |
| C-05 | 0.25 % change in Q0 | 0.249 % | 0.5×0.01/2.01 | yes |

Values read from Fig. 6 (all twelve labels) and Fig. 7 (power-meter readings and frequencies, deviation 500 kHz, temperature traces) were checked on the page images and agree.

## 3. Quotations

All 31 claim texts were matched by script against a `pdftotext` extraction: 23 exact, 2 as words only (A-05, C-02), 6 not found (A-02, A-03, C-01, C-04, C-05, C-06). The unmatched ones were compared by hand with the text and the page images. A-03, C-01, C-02, C-04, C-05, C-06 and A-05 are verbatim; they differ only in mathematical typography. A-02 held a reviewer's note inside the quotation ("and the same with in and out exchanged"); it now gives both equations of Eq. 3. After that change the script still cannot match equation text; it was checked by hand. Other paper quotations used by the Critical findings (the cryogenic-system caveat, footnote 1, the Sec. 3 rack-access sentence) are verbatim.

## 4. Consistency

No verdict, severity or confidence differed between the blocks, the synthesis table and `claims.json`. `claims.json` was rebuilt from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | The pickup-side circulator and two switches are new (Sec. 2.2; Fig. 4 caption) | partly | answered with evidence: block states what the paper says about prior practice; "no prior-work comparison" narrowed to calibration schemes. Stays Critical: a statement of novelty is not a comparison, and neither [26] nor SRF2005 was compared | — |
| D-03 (Critical) | Eqs. 8–10 correct for loss drift by construction | no | answered in the block: neither drift nor correction uncertainty is given | — |
| B-03 (Major) | VCO-PLL is established practice [26, 28] | yes | none | — |
| B-05 (Major) | The range is stated as a test result | yes (bench-only, no resonator) | none | — |
| B-06 (Major) | 300 kHz exceeds 23 Hz by four orders | yes | none | — |
| C-04 (Major) | The claim is only that the design allows it, and Fig. 1 shows the path | yes (path exists; no measurement, front-panel selector) | none | — |
| C-06 (Major) | Eq. 10 follows exactly when L_var = L_hot, and L_hot is in an accessible section | yes (block grants the algebra and cites the one-way measurement practice) | none: the paper neither says how L_hot is obtained nor shows a calibration | — |
| D-01 (Major) | Knobs may be set once; the RF paths need no re-cabling | yes | none | — |
| D-04 (Major) | Sec. 2.3 and 3: operation from outside the radiation area | yes | wording on the comparison source narrowed to what it shows | — |

Each severity was re-rated on the rubric's tests; none changed. D-06 (Contradicted, Minor): the reply that "other" means other cooling schemes was added to the block; the filter band still limits "any", so the verdict stands.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Matched-port bound at 10 dB wrong; a ±3 % cell understated | 0.37 to 2.72; −3/+4 % | 05_methods.md | C-01 (supporting table) | no |
| 2 | B-05 said all decades give 0.797–0.798 and 0.876 | restricted and qualified | 03_scrutiny/group_B.md | B-05 | no |
| 3 | Reviewer's note inside the A-02 quotation | both equations quoted | 02_claims_registry.md, claims.json | A-02 | no |
| 4 | "permanent cable calibration capability" not in [26] | replaced by what [26] says | group_D.md | D-02 | no |
| 5 | "No prior-work comparison" too broad | narrowed; paper's statements added | group_D.md, 06_synthesis.md, claims.json | D-02 | no |
| 6 | One source cited for what is "standard" in vertical stands | stated as that stand's practice | group_D.md | D-04 | no |
| 7 | Authors' replies not addressed | added | group_D.md | D-03, D-06 | no |
| 8 | "Added circulators" (the paper adds one) | singular | 06_synthesis.md | D-03 | no |
| 9 | C-009 reference lacked authors | added; status corrected | citations.json | C-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its uncorrected form, and no remaining use of the corrected values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (AD8302 data sheet): the recalled mid-scale phase in B-01, marked as recalled; B-01's verdict rests on the paper's own voltage range. C-010 (Seol and Kim): only that the paper cites it for a similar PLL approach; no verdict rests on it.
