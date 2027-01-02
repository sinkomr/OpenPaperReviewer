# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Wierman and Kirby 1996 | metadata | could not open | none | stays unverified; no finding rests on it (B-03 rests on the paper's own two statements) |
| C-007 | Liu et al. 2018 | metadata | could not open | none | stays unverified; F-05 remains Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-006, C-008 (6 sources). `verify_citations.py`: 8 of 8 records match (for C-004 the title differs only by markup in the record).

Opened again in this phase: C-001 (Figs. 2 and 5, text), C-002 and C-003 (preprint text), and the abstracts of C-004, C-006 and C-008. The C-002 quotation is split by the two-column layout and was checked by eye.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, +2.9 T, 50 nm, total at 200 and 300 K | 0.410, 0.159 uOhm cm | 0.409, 0.157 | pixel centres of Fig. 3g at 600 dpi | yes |
| C-04, anomalous at 200 and 300 K | 0.470, 0.196 | 0.467, 0.196 | same for Fig. 3k | yes |
| C-04, 100 K pair | 0.442, about 0.455 | 0.441 (may be lower, trace partly hidden), about 0.44-0.45 | overlapping markers | within reading limits |
| B-01 steepest M(T) slopes | 228, 224/300, 302, 300 K | 226, 230/294, 304, 300 K | local linear fits to digitized Fig. 2 | yes, within 10 K |
| B-01 slope at marked TC | 20-35 % of maximum | 20, 34, 28, 25 % | same | yes |
| D-09 span of rho_xx squared | 23-30 % | 30 % for 20 nm | 1170/897 | yes (20 nm) |
| D-09 magnetization sensitivity | 191-202 S/cm | 191-201 | 180 + (1 to 2 % of 0.29 uOhm cm)/(273 uOhm^2 cm^2) | yes |
| D-09 phonon term | about 40 S/cm | 41 | 2.65e-3 / (2 x 32e-6 Ohm cm) | yes |
| C-08 totals | 268.5, 349.8, 371.7, 419.1 S/cm | same | a1/rho_xx0 + b1 | yes |
| D-09 ratio to theory | 3.6 to 7 | 3.6 to 6.7 | 1200/333, 1200/180 | yes |
| E-01, E-02 correlations | 0.97; 0.99 | 0.970; 0.986 | Pearson r, four points | yes |
| D-03 | 993 x 0.01 = 10 S/cm | 993 | (e^2/h)/3.9e-8 cm | yes |
| E-05, C-001 Fig. 2c | about 2500 maximum, 1200 at EF | about 2460, 1170 | re-read from a 900 dpi crop | yes |

## 3. Quotations

All 47 claim texts were matched against the paper's text: 30 matched exactly and 2 as words only (B-02, C-03). The other 15 were compared with a column-wise extraction, the raw text and page images; the differences are superscripts, extraction order and two-column interleaving. No claim text was changed. E-06 quotes the abstract; Section IV words the sentence differently ("one of the effective methods", "topological magnetic semimetals"), now noted in the registry, the block and the synthesis.

## 4. Consistency

`claims.json` was built from the registry and blocks. No mismatch with the synthesis table remains (D-03 severity and E-06 confidence changed here in both).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 (Critical) | An outlook, hedged by "most likely" and "implying"; Sec. III asks for other substrates and theory | partly | answered in the block; verdict and severity kept (no narrower form about band topology has evidence; conclusion repeats it); confidence High to Medium | — |
| C-04 (Major) | R0 could be negative, or 100-300 K data do not enter the fits | yes, second point; first added | kept Major: D-07 needs the raw low-temperature 50 nm traces; a negative R0 does not fit the rising total traces | — |
| E-01 (Major) | "Most likely" already hedges, and chemical order is mentioned | yes | kept: abstract and Sec. IV name only strain | — |
| B-01 (Major) | TC is an onset from derivative plots in the supplement; Hall signals persist at 300 K | partly | answered in the block; kept | — |
| D-07 (Major) | Total conductivity at 10 K also rises | yes | kept | — |
| D-09 (Major) | The slope term exceeds the extrinsic one by a wide margin | yes | kept; side-jump wording corrected | — |
| D-03 (Major) | In the paper's form of the fit, impurity side jump is not in the slope | no | severity lowered to Minor | Sec. III, Eq. 2, p. 5, and Table I: b1 multiplies rho_xx squared and a1 rho_xx0; C-002 Eq. 2A puts impurity side jump in the rho_xx0 term, so b1, its thickness trend and the dominance statement survive a larger side jump |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the fitted slope contains side jump, against its own source C-002 | Reworded: impurity side jump is in the a1 term; phonon terms remain an assumption | group_D, synthesis, ref_56, ref_51, checklist P-10 wording | D-03, D-07, D-09, D-08 description | no; D-03 severity Major to Minor |
| 2 | E-06 confidence High for a severity experts might weigh differently | Medium, with the defence stated | group_E, synthesis | E-06 | no |
| 3 | E-05 named a "published PRB version" of C-001, which is a Commun. Phys. paper | Now refers to the reviewed paper's published version | group_E | E-05 | no |
| 4 | Garbled F-03 summary | Reworded | group_F | F-03 | no |
| 5 | E-06 location implied identical wording in Sec. IV | Noted as reworded | registry, group_E, synthesis | E-06 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the bulk value cited in B-03, not judged) and C-007 (the Mn3Pt value in F-05). The reviewer's recollection of Pt spin-orbit energies (D-03) is marked unverified.
