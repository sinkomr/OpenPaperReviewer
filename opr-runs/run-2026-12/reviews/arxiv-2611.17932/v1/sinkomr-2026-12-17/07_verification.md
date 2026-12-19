# Verification log

Done in a fresh context: yes (a separate agent that had the skill files and the review's files but not the reasoning that produced them).
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Ivanov et al., J. Appl. Phys. 110, 083505 (2011) | abstract | error | unsupported | The review (A-02, group A) said the source concerns the Cu/Si(111) growth mode; its abstract concerns Co growth on Cu(111) buffers. Statement corrected; A-04 already said the abstract does not give the 2 nm value. Status corrected. |
| C-011 | Krim and Palasantzas, Int. J. Mod. Phys. B 9, 599 (1995) | abstract | error | unsupported | The one-sentence abstract does not address the scan-size dependence of Sq it was cited for (ad hoc item P-27, methods Topic 2). Citation dropped, point kept as an unsourced standard-practice judgement. Status removed. |

Valid: C-001, C-002, C-003 (full text: arXiv v3, v2, v2 opened and the quoted passages found), C-004, C-005, C-006, C-008, C-009, C-010, C-012, C-013 (abstracts via OpenAlex opened; quotations found; 11 sources). All 12 records match their references (`scripts/verify_citations.py`; the title of C-008 carries MathML and was compared by hand). No correction or retraction was reported for any of them (OpenAlex is_retracted false for the ten checked there). Access for C-004 to C-010, C-012 and C-013 is the abstract only, so they support only what their abstracts say; the review marks this in each use. The value A = 25 pJ/m taken by the paper from [24] is not in the abstract and was not checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | Keff 0.95, 0.83, 0.82 MJ/m³ | 0.954, 0.832, 0.824 | Ms μ0Ha/2 | yes |
| C-04, F-06 | Δ 5.2, 5.5, 5.5 nm; HK 59, 55, 55 mT | 5.16, 5.49, 5.52 nm; 58.6, 55.3, 55.4 mT | sqrt(25e-12/Keff); μ0Ms dCo ln2/(πΔ) with μ0Ms = 1.97 T | yes |
| B-04 | periodicity averages 69 and 90 nm, ratios 2.0 and 2.65 | 69.3, 90.0; 2.04, 2.65 | (60+63+85)/3; (89+82+99)/3; divided by 34 | yes |
| F-07 | Lc 80, 116, 127 nm (stated 81, 117, 130) | 79.5, 116, 127 | sqrt(σξ/(2 Ms μ0Hd)), σ = 4 sqrt(A Keff) | yes; the agreement is within 3%, not 2% as the review said (corrected in F-07 and Topic 3) |
| F-08 | Lc 37, 34, 33 nm with ξ = 6 nm; Lc/ξ 2.9, 1.7, 1.4 | 36.8, 34.1, 32.9; 2.9, 1.67, 1.44 | same formula | yes |
| E-01 | ratio about 12; 7.6 against 6600 | 12.2; 7.6 | 5.0e4/4100; 5.0e4/6600 | yes |
| E-03 | slopes 0.517 and 0.141 decades/nm, ratio 3.7; 2.9 without Cu(7) | 0.5166, 0.1411, 3.66; Cu slope without Cu(7) 0.404 so ratio 2.9 | least squares on log10 Asat of the Fig. 6d readings | yes |
| D-05 | ln(5e4) = 10.8 | 10.82 | | yes |
| D-05 | misalignment: 1° at 100 mT adds 1.7 mT, d ln v/d ln H about 19, A about 20 | 1.75 mT; 0.25 x 68 x 1.111 = 18.9; exp(2 x 8.3% x 19) = 22 | barrier 7.6 kBT from ln(2e-3/4) at Hz/Hd = 0.656 gives kBTd/kBT = 68 | yes (approximate, by design) |
| F-01 | D = 6.9e-5 J/m²; 2πD = 4.3e-4 J/m², 2.4% of σ | 6.9e-5; 4.3e-4; 2.4% | 8e-3 x 1.57e6 x 5.5e-9; 2π D; σ = 0.0181 | yes |
| F-01 | ln A changes by about 0.5 to 1 | 0.23 (1.25 x 0.024 x 7.6); 0.4 if the barrier scales as σ² | | no: overstated. Corrected to "about 0.2 (about 0.5 if ∝ σ²)"; the conclusion (an order of magnitude or more below 10.8) stands |
| E-04 | Cu(4) lies on the Pd-series curve (added in Phase 7) | ln A interpolated between Pd(5) (0.33, 420) and Pd(10) (0.69, 1180) at Sq 0.59 gives A = 880 | 6.04 + 2.86 x 0.26 = 6.78 | measured 880 |
| E-04 | Pd(15) extrapolation about 8e3; ln A slope 5.4 per nm over the Pd-series; 21 and 29 per nm over the top two segments (added in Phase 7) | 7976; 5.39; 20.8, 29.4 | least squares on the four Pd(3, 5, 10, 12.5) points in Fig. 6d; ln(4100/1180)/0.06; ln(5e4/4100)/0.085 | yes |
| D-02 | Hz/Hd 0.52, 0.50, 0.66 | 0.519, 0.500, 0.656 | 14/27, 15/30, 21/32 | yes |
| G-02 | S2 velocities at ±150 mT: Cu(7) 66 and 85 m/s, Cu(4) 77 and 75 m/s | read from the 200 dpi page: Cu(7) 66 and 85, Cu(4) 77 and 75 | | yes |
| D-02 | depinning velocity of about 3 to 5 m/s | about 4 to 6 m/s at the end of the creep fits at Hd in Fig. S1 | | adjusted to 4 to 6 m/s; no effect on the verdict |

Figure readings checked at 300 dpi (Figs. 4, 6) and 200 dpi (Figs. 5, S1, S2): the Sq, periodicity, Hc, Ha, Asat, Hd and DMI-field values quoted in the review agree with the plots within the stated reading error; Fig. 6b velocities at 100 mT read slightly higher for Cu(2) (about 0.07 m/s against the review's 0.05) and do not change any ratio used.

## 3. Quotations

All 41 claim texts were matched mechanically against `paper.txt` after normalising whitespace and symbols (build_claims.py: 41 exact, 0 not found), and the claim-block and synthesis quotations from the paper were matched the same way. Three were not verbatim and were corrected: "remains to be established" (the paper has "remain to be established", p. 18; synthesis I-1, also relocated from pp. 17-18 to p. 18); the heading quotation of E-04 omitted "of the magnetic interfaces" (an ellipsis was added in group E and the synthesis). The abstract quotation "comparable root-mean-square" differs from the text file only by a line-break artifact ("rootmean-square"); the PDF reads correctly. Quotations from sources were found in the source texts (full text for C-001 to C-003, abstract for the others), with one remark: the Skaugen fraction ln 2/π is typeset stacked and extracts as "lnπ2" (the value 0.22 confirms ln 2/π).

## 4. Consistency

Verdicts, severities and confidence agree between the scrutiny blocks, the synthesis table (Appendix A and the section 9 table) and `claims.json`, which was built by `build_claims.py --write` after the corrections below. Before the E-04 change the Group E summary counts, the synthesis summary and the section 3 headings all carried "Critical"; they were updated together (see section 6). Cu(3) occurs in Figs. 5c, 6a and 6d only; this is recorded as a minor point.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (was Unsupported, Critical) | At equal Sq (Cu(7) 0.835 and Pd(15) 0.82 nm) the Pd-series line of Fig. 6d extrapolates to about 8e3 at Pd(15) against 5e4 for Cu(7); the Pd(12.5) measurement gives a factor 12; the paper itself says the two series have "comparable" Sq and that Cu "shows a considerably stronger enhancement". The review's reply had relied on the steepest segment of A(Sq) alone (21 per nm), while the whole Pd-series gives 5 per nm. | no (the extrapolated Pd(15) value was not addressed and the steepness argument was selective) | verdict lowered to Partially Supported, severity lowered to Major, with the argument rewritten | Figs. 4a (p. 10) and 6d (p. 15) with Sec. 3 (pp. 15-16): the excess of Cu(7) over the extrapolated Pd-series trend at the same Sq is a fact the evidence supports and is suggestive of a second variable, so a narrower form stands; the inference as worded ("demonstrate", "cannot") does not follow because the Sq error bars (±0.07 to ±0.085 nm) exceed the Sq steps between the top points, the Pd(15) value is an extrapolation of a four-point line, and Cu(4) lies on the Pd-series curve (880 against 880 interpolated) despite a doubled periodicity. The same weaker form was already treated as standing in F-03, so the two verdicts are now consistent. |
| E-05 | The 12-fold increase and the periodicity change are plain observations, and "broadly comparable" is the authors' own reading of Sq, Hc and Ha (Table 1, Fig. 5). | yes, in the block (the unmeasured parameters, and that periodicity is not varied alone) | none | n/a |
| F-03 | The sentence is a proposal ("We propose"), and p. 18 says the mechanisms "remain to be established" and that further measurements are needed. | yes, in the block (strongest reading; the conclusion G-04 carries the stronger "demonstrate") | none: the finding concerns the interpretation's support and not a fault in a hedged sentence; Partially Supported with Major is the rubric's level for a headline claim of which only a narrower form stands | n/a |
| G-03 | "Suggest" is a hedge, and the paper states on p. 18 that mechanisms remain to be established. | yes, in the block ("Suggest fits that") | none: the narrower form (Cu thickness is an effective knob) stands, the independent role of lateral correlations is not shown | n/a |
| G-04 | The data show that Cu thickness tunes the asymmetry, which is what "tailored" means in practice. | yes, in the block (narrower form stated) | none | n/a |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 rested on a selective steepness argument and did not address the extrapolated Pd(15) value or the Cu(4) point; narrower form stands | Block rewritten; verdict and severity re-rated on the merits (see section 5) | `03_scrutiny/group_E.md`, `06_synthesis.md` (summary, section 3, section 9 table, Appendix A) | E-04; consistent with F-03, G-03, G-04 (blocked-by kept) | yes: Unsupported to Partially Supported; Critical to Major |
| 2 | F-01 estimate of the change in ln A (0.5 to 1) overstated | Replaced by 0.2 (0.5 if barrier ∝ σ²) | `03_scrutiny/group_F.md` | F-01 | no |
| 3 | F-07 and Topic 3 said Lc agrees to 2%; the difference is up to 2.4% | "within 3%" | `03_scrutiny/group_F.md`, `05_methods.md`, `06_synthesis.md` | F-07 | no |
| 4 | A-02 described [22] as concerning the Cu/Si(111) growth mode | Reworded to what the abstract says (C-007 corrected) | `03_scrutiny/group_A.md` | A-02 | no |
| 5 | C-011 cited for a statement its abstract does not address | Citation dropped; P-27 and Topic 2 reworded as unsourced judgements (C-011 removed) | `01_checklist_and_references.md`, `05_methods.md`, `06_synthesis.md` | none | no |
| 6 | D-02 depinning velocity 3 to 5 m/s | 4 to 6 m/s (Fig. S1) | `03_scrutiny/group_D.md` | D-02 | no |
| 7 | Recalled value "10 to 20 pJ/m for thin Co" was not marked as recalled | Marked "recalled, not checked in this run" | `03_scrutiny/group_C.md` | C-04 | no |
| 8 | Two quotations from the paper not verbatim | See section 3 | `06_synthesis.md`, `03_scrutiny/group_E.md` | E-04 | no |
| 9 | Synthesis status lines said Phase 7 pending; sources unset | Citation table statuses, header line and Appendix C updated | `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-011 as a source, and the only remaining mention of C-007 is its corrected use (the abstract concerns Co growth on Cu buffers; it does not give the 2 nm value).

## 7. Outcome

Citation verification: all (12 sources opened and confirmed or corrected; one removed).
Sources still unverified and the statements that rest on them: none unverified by status. Nine sources were read at abstract level only (C-004 to C-010, C-012, C-013); statements that rest on them are limited to what their abstracts say, which the review marks. The Pd-series data of [19] and the exchange constant of [24] were not checked.

Result of the pass: 41 claims, 30 Supported, 8 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate; severities 6 Minor, 5 Major, 0 Critical. The only change of verdict or severity is E-04 (Unsupported, Critical to Partially Supported, Major).
