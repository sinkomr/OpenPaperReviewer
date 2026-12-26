# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source is in error or could not be opened. Record lookup (`verify_citations.py`): 18 of 18 match; C-003 carries a correction notice, whose content was not read.

Valid: C-001 to C-013 (13 sources). Quotations were matched against the copies of the sources saved during this run; C-005 and C-007 were re-read from their OpenAlex abstracts, and C-002, C-003 and C-013 were read at the passages used.

Recorded as unverified (bibliographic record only): C-014 to C-018, the paper's references [16], [24], [35], [38], [42]. The review names them as not read. They had no entry and were added. No finding of severity Major rests on them.

C-002, C-003 and C-013: see corrections 1, 3 and 4 for statements that did not reflect what these sources say.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | peak separation 35 times its error | 35 | 0.175 / 0.005 | yes |
| B-01, Fig. 3(a,b) | separation 0.21 to 0.175 eV, then 0; single peak near 0.245 eV | same | read from a 300–600 dpi render; peak 46 px right of EF at 75 px per 0.4 eV | yes |
| D-01, D-02, synthesis I-2 | −5 ps intensity ratio (−0.2 eV / −0.03 eV) about 1.0 to 2.0 | 1.0 to 2.0 | pixel rows on a 900 dpi render of Fig. 3(c): lowest curve (1430−1380)/(1430−1380) = 1.0; top curve (300−208)/(300−254) = 2.0 | yes |
| D-02 | heating of order 100 K or more | about 117 K | 0.7 mJ/cm² / 30 nm = 233 J/cm³; / 2 J cm⁻³ K⁻¹ | yes, as an order of magnitude with assumed values |
| C-02 | quarter period about 104 fs | 104 fs | 1 / (4 × 2.4 THz) | yes |
| C-04 | 7.4, 9.9, 13.6 meV | 7.4, 9.9, 13.6 | THz × 4.136 | yes |
| E-08, methods | calibration uncertainty about 4.2% | 4.2% | √(2×0.025² + 0.01² + (tan 50° × 1°)²) | yes |
| C-003 entry | 0.92 per star-of-David | 0.92 | 0.071 × 13 | yes |

## 3. Quotations

All 34 claim texts were matched mechanically: 24 exact, 5 as words only, 5 not found (A-06, C-02, C-03, C-08, D-06). The five not found were compared by hand with the paper text (C-08 with the supplement's Fig. S2 caption) and are verbatim; line breaks, figure captions and symbols defeat the match. Quotations of outside sources: see section 1.

## 4. Consistency

A-02's block and basis cited "C-014", which did not exist; the source meant is C-013. After the corrections below, blocks, synthesis table and `claims.json` (built by script) agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Major) | Equilibrium photoemission at 4.5 K is cut off at EF, so peaks at or just below EF do not place the band edge; the pumped spectra, which see above EF, put it above. The paper's own reference [25] finds a 1T-layer peak above EF. | no | verdict lowered to Supported (none) | p. 2: "To access the electronic states above EF at low temperature, we use TRARPES", and the 0 ps fit of +0.01 eV (Fig. 2(b)). The abstract's statement is made for time-resolved spectra and no later conclusion depends on the sign. [C-013] agrees. Missing uncertainty kept as a minor point. |
| B-01 (Major) | The paper says "resolvable" gap and defines Fc operationally as the loss of two resolved peaks. | partly | none; kept Major | p. 3 gives the operational wording, but the abstract's "indistinguishable from zero" reads as a separation going to zero, which Fig. 3(b) does not show. A headline claim that stands only in narrower form is Major. |
| D-01 (Major) | Each fluence is compared with its own −5 ps spectrum, and Fig. S4(a–e) shows the carriers above EF decaying while the excess below EF stays. | no; the review said hot-carrier decay was never measured | verdict lowered to Supported (none) | Supp. Fig. S4(a–e) and Fig. 4(d): the persistence and the decay are both shown. The fluence dependence of the −5 ps reference is a caveat on interpretation, carried under D-02 and as a minor point. |
| D-02 (Major) | "Metastable" is an operational term, and the paper says no single observable identifies a hidden-state analogue (pp. 3–4). | yes | none; kept Major | The abstract and summary still state that a state is identified, and heating as the origin of the long-lived signal itself is not addressed. |
| E-01 (Major) | The statement is only "consistent with", and H-layer channels are named. | partly | none; kept Major | p. 4 names H-layer channels but not the difference in T-layer band filling between the two materials. |
| E-02 (Major) | Comparing 4Hb with bulk 1T is itself a change of interlayer environment. | partly | wording corrected; kept Major | The comparison changes several things at once, and the state compared is not established (D-02). |
| C-02 (Major) | The paper's headline conclusion is only that the dynamics are consistent with a displacive response, and the amplitude mode supports that. | no | severity lowered to Minor | p. 1: "with dynamics consistent with a displacive lattice response" (C-01, Supported). The conclusion survives because it rests on the coherent mode (Fig. 4(a,b)), not on the timescale selecting the mechanism. |
| E-03 (Major) | The paper calls the benchmark "not a fully matched dynamical control" and claims only that it disfavors a sole cause. | yes | none; kept Major | p. 4 states a mismatch, but not that Fig. S10 is read with the pump blocked, so heating under pumping is not tested at all. E-01 leans on this control. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 treated equilibrium peak positions as measuring a band edge above EF despite the Fermi cut-off, and omitted the STM result in the paper's reference [25] | Reasoning rewritten; Major problem I-6 removed; minor point added | group_A.md, 06_synthesis.md, sources.md | A-01 | yes: Partially Supported / Major to Supported; confidence Medium |
| 2 | D-01 said no unoccupied population is shown against delay; Fig. S4(a–e) shows it at five delays. D-01 also disagreed with D-03 on the same observation | Reasoning rewritten; I-2 now concerns D-02 only | group_D.md, 06_synthesis.md | D-01, D-02 | yes: D-01 Partially Supported / Major to Supported; confidence High to Medium |
| 3 | A-06 and the [22] deep-dive presented [22] as against "nearly complete" transfer; [22] says the 1T layers are depleted "almost completely". [29] judges the filling much less than one electron | Source reading, quotation and A-06 reasoning corrected; [22] now "Supports" | group_A.md, ref_22.md, sources.md, 06_synthesis.md | A-06 | no |
| 4 | C-013's quotation (a phase-diagram sentence) did not show the statement it was cited for | Replaced by the sentence on the 1T-layer peak above EF | sources.md, citations.json | A-01, A-02 | no |
| 5 | A-02 cited a nonexistent id C-014 | Changed to C-013 (C-014 is now the entry for [16]) | group_A.md | A-02 | no |
| 6 | C-02 rated Major although the headline conclusion stands | Severity Minor; I-4 removed and the later problem renumbered; minor point added | group_C.md, 06_synthesis.md | C-02 | severity only |
| 7 | B-01 did not say that the paper attributes the 0.8 mJ/cm² loss of the upper feature to population decay | Added | group_B.md, 06_synthesis.md | B-01 | no |
| 8 | E-02 said the interlayer environment is never varied; it is varied in the cross-material comparison, with confounds. The S10(c) initial spectrum also has a shoulder near −0.2 eV that was not mentioned | Wording corrected | group_E.md, 06_synthesis.md | E-02, E-03 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining "C-014" used in its old sense. `00_extraction.md`, `01_checklist_and_references.md` and `05_methods.md` were not changed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [16] and [35] (cited by the paper for C-03; not used for its verdict), [24] (cited for A-06; not used), [38] (E-07, Cannot Evaluate partly because it was not read), [42] (not used). Other references of the paper were checked for record only.
