# Verification log

Done in a fresh context: yes (a separate agent that had the review files and the method files, not the reasoning that produced them)
Web access: yes (through an allow-list; the publisher sites of the paper's Refs. [1] and [3] and the repository of Ref. [4] were recorded as unreachable in the earlier phases and were not tried again)

Mechanical checks run first: `verify_citations.py` on `citations.json` (15 records match, 1 has no identifier, no correction or retraction returned) and `build_claims.py --paper … --write` (44 claims, 44 claim texts found exactly in the paper's text, 0 problems). Both were run again after the corrections, with the same result.

## 1. Sources

Every outside source named in phases 1 to 6 has an entry in `citations.json` (16 entries; a search of the files for citation ids, DOIs and arXiv identifiers found no other). Each source that could be reached was opened again in this phase, and each recorded quotation was matched against the text fetched.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Siebenaller, PhD dissertation, Ohio State University (2025); the paper's Ref. [4] | none | could not open | — | stays unverified; nothing is attributed to its content; A-03 and E-06 stay Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012, C-013, C-014, C-015, C-016 (15 sources).

Notes on the valid sources:

- C-011 (the paper's Ref. [40]) had been recorded as "metadata, unverified" with the remark that no abstract is deposited. The Crossref record does carry an abstract, which was read in this phase: "The shift current origin was confirmed by an analysis of the excitation power dependence." Access is now `abstract` and the status `confirmed`, for the statement that the abstract says this and does not give the form of the dependence. See correction 2.
- C-005 and C-006 (Refs. [38] and [41]), read in full again: beside the quoted transition, each says it agrees with a shift-current model ("which agrees well with the 'shift current' model for BPVE"; "consistent with the prediction of theoretical shift current model"). The reference files recorded this; the E-01 block and the synthesis did not. See correction 1.
- C-001: the Crossref abstract was read again and ends "Notable SHG signal from centrosymmetric CuScP2S6 is seen." C-002: the sentence "crystallizes in a monoclinic C2/c structure" is in the article's main text; neither "Cc" as a space group nor "centrosymmetric" occurs in it.
- C-004 was read again as arXiv:2110.13597; "are comparable", "often challenging" and "almost constant" are in the abstract and in the passage on Fig. 4(f), with the meaning the review gives them.
- Sources opened at abstract level only: C-001, C-003, C-008, C-009, C-011, C-014, C-015, C-016. No Contradicted verdict and no Critical severity has an outside source in its basis.

## 2. Numbers

Fig. 2a and Fig. A5 were digitized again from the 600 dpi crops with a new script (axis ticks located in the image; A5 frame = 650 to 1100 nm and 10⁻⁴ to 10⁻¹ W; 2a frame = 1.00 to 2.00 eV, 0 at the bottom, 3 nA/W at the tick). Fig. A1, Fig. A4, Fig. 1a, Fig. 1c, Fig. 3a and Fig. 3b were looked at again for the values named below.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-05: laser power minima | 1073, 1010, 938 nm; 0.44, 0.87, 2.2 mW | 1072.9, 1009.9, 937.8 nm; 0.437, 0.854, 2.17 mW | minima of the re-digitized log-scale curve of Fig. A5 | yes |
| I-1, C-05: peak positions and heights | 1075.5, 1013.5, 945 nm; 2.98, 1.16, 0.86 nA/W | 1075.5, 1012.4, 946.0 nm; 2.98, 1.16, 0.86 nA/W | topmost point of the trace in each window of Fig. 2a; λ = 1239.84 / E | yes (within ± 3 nm) |
| I-1: peak minus minimum | 2.5, 3.5, 7 nm | 2.6, 2.5, 8.2 nm | differences of the two rows above | yes; the third exceeds the combined reading uncertainty, as the block says ("within or close to") |
| I-1, C-05: implied current at peaks and baseline points | 1.4, 1.7, 1.2, 2.4, 2.4 pA | 1.44, 1.70, 1.08, 2.41, 2.50 pA | PR × P at 1075.5, 1042, 1012.4, 984, 946 nm | yes |
| I-1 (synthesis): implied current "at every point from 938 to 1080 nm" | 1.2 to 2.4 pA | 0.6 to 2.5 pA over 932 to 1078 nm (0.63 to 2.44 pA with the centre of the trace; 2.50 pA with its top at peak 3) | PR × P at every digitized column | no: the lower bound is 0.6 pA between the peaks; wording corrected (correction 3) |
| I-1: power ratio across the peaks | 17-fold | 16.8 | 7.4 mW / 0.44 mW | yes |
| I-1: does the ratio follow inverse power? (new check) | not stated | r = 0.93, greatest within 1 nm of zero offset; r falls to 0.85 at + 4 nm and 0.88 at − 4 nm; slope of log PR against log P = − 0.61 | correlation of log PR with log (1/P) on a 0.5 nm grid, 932 to 1078 nm, for wavelength offsets of − 12 to + 12 nm | supports the finding: a constant current gives slope − 1, a linear response 0, a two-photon response + 1 |
| C-02, I-2: power and current ratios, 1042 to 1075 nm | 10.5; about 110; 1.2 | 10.5; 110; 1.18 | 5.06 / 0.481; 10.5²; 1.70 / 1.44 | yes |
| C-02: apparent exponents | ≈ 0.1 and ≈ 0.4 | 0.07 and 0.39 | ln(1.70/1.44) / ln(10.5); ln(2.41/1.08) / ln(7.4/0.927) | yes |
| C-03, group C point 3: implied current 689 to 831 nm | 17 to 25 pA | 16.9, 21.5, 24.6, 21.1 pA at 831, 775, 729, 689 nm (14 to 25 pA over the whole stretch) | PR × P | yes |
| Methods: range of the laser power | 70-fold | 72.5 | 31.7 mW / 0.437 mW | yes |
| C-07: 85.4 ± 2.2 meV in wavenumbers | 689; 671 to 707 cm⁻¹ | 688.8; 671.1 to 706.5 cm⁻¹ | × 8.0655 cm⁻¹ per meV | yes |
| C-07: two-photon spacing | 170.8 meV = 1378 cm⁻¹ | 1377.6 cm⁻¹ | 2 × 85.4 × 8.0655 | yes |
| C-07: highest Raman feature | near 615 cm⁻¹; flat from 630 to 700 | small feature near 615 to 620 cm⁻¹; nothing above the noise to the end of the axis at 700 | Fig. A1 viewed again | yes |
| C-07: spacing of the power minima | 72 and 94 meV, mean 83 | 72.1 and 94.2 meV, mean 83.1 | 1239.84/1073, /1010, /938 = 1.1555, 1.2276, 1.3218 eV | yes |
| A-08: FWHM from σ | 3.5 to 4.0 nm | 3.53 to 4.00 nm | 2.355 × 1.5 and × 1.7; Fig. A4 panel c is labelled "Peak σ (nm)" | yes |
| E group: shift-current size | 3.6 × 10⁻⁴ A/W × A; 36 to 360 µA/W | 3.63 × 10⁻⁴; 36 to 363 µA/W | (1/3.06) A/W × 0.1 nm / 90 nm; × 0.1 and × 1 | yes |
| E group, I-3: ratio to the measured value | 10⁴ to 10⁵ | 5.5 × 10³ to 1.5 × 10⁵ | 36 µA/W / 6.6 nA/W; 363 µA/W / 2.5 nA/W | yes, as an order of magnitude; the range is now given |
| E group, I-3: fraction of full junction collection | about 10⁻⁷ | 0.8 × 10⁻⁸ to 2 × 10⁻⁷ | 2.5 to 6.6 nA/W / (0.327 A/W × A), A = 1 and 0.1 | no: corrected to 10⁻⁸ to 10⁻⁷ (correction 4) |
| I-3: sub-gap response in Fig. 3a | about + 1 nA/W; about 0.03 pA | points scatter between 0 and + 2.5 nA/W at 1.9 to 2.3 eV; 0.03 pA | 1 nA/W × ≈ 30 µW (Fig. A4 at 540 to 650 nm) | yes |
| I-3 (new wording): response at 405 nm in Fig. 3b | + 2.5 and − 0.7 nA/W | mean + 0.9, modulation ± 1.6 nA/W | (2.5 − 0.7)/2 and (2.5 + 0.7)/2 from the fitted sinusoid | yes |
| Others chosen at random: A-07 | 8997 | 8997 | 5.83 × 10⁻⁴ / 6.48 × 10⁻⁸ | yes |
| C-06 | 0.085 eV | 0.085 eV | (− 2 × 1.15 − 1.23 + 1.40 + 2 × 1.49) / 10 | yes |
| D-04 | offsets 0.06 to 0.12 and 0.14 to 0.19 eV | same | 2.65 − 2.59, 2.65 − 2.53; 3.35 − 3.21, 3.40 − 3.21 | yes |
| F-01 | about a thousand times below | 530 to 1400 | 3.5 µA/W / 6.6 nA/W and / 2.5 nA/W | yes |
| Methods Topic 3 | 0.6 pA at the positive maximum | 0.57 pA | 6.6 nA/W × ≈ 86 µW | yes |

## 3. Quotations

All 44 claim texts were matched mechanically against the paper's text: 44 exact. Every other passage in double quotation marks in the phase files (187 strings after the corrections below) was matched against the paper's text and against the sources re-opened in this phase: 133 are in the paper, 33 in a source, and the remaining 21 were checked by hand. Of those:

- Not verbatim, corrected: "secondary edge at ≈ 3.0 eV" in the synthesis (the paper has "secondary transition edge at ≈ 3.0 eV"); "total transition energies" in the C-04 block (the paper's column heading is "Total Transition Energy").
- Reviewer's own words inside quotation marks, marks removed: "transitions exist at these energies" in the B-03 block.
- Verbatim but not matched because of symbols or a line break in the paper: the two expressions with ∇k φvc (E-05 and the extraction), and "full-width-half-max" (A-08; the paper breaks the word across lines).
- The rest were text between two quotations picked up by the pattern, the abstract as reproduced in `00_extraction.md` (the paper's text extraction splits "two-photon" and "CuScP2 S6"), and the arXiv comment line.

The quotations behind the Critical and Major findings were read in their context: "The photocurent spectrum is normalized by the power spectrum that is obtained separately after the objective" (Sec. II E), "cannot conclusively determine the exact origins of peaks 1-5" (p. 5), "which corresponds to the energy of the involved phonon modes" (p. 5), "making the observed sign change difficult to explain …" (p. 6), "offer solid evidence for a polarization sensitive BPVE" (p. 6). All are verbatim and correctly located.

## 4. Consistency

None. The verdict, severity, confidence and tier of all 44 claims are the same in the scrutiny blocks, in Appendix A of the synthesis and in `claims.json` (compared by script). The twelve headline claims satisfy the headline rule (four Partially Supported are Major, one Unsupported is Critical). Each of the ten Critical or Major claims appears in exactly one issue heading of section 3. No blocked claim is Supported. `claims.json` was built by `build_claims.py` from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Critical) | The paper already says it "cannot conclusively determine the exact origins of peaks 1-5" (p. 5), so the excitonic reading is offered as a hypothesis; and a wavelength-dependent two-photon coefficient could make the current independent of the power. | yes, in the block: the caveat concerns which transition the peaks are, not whether they belong to the sample, and the abstract and conclusions drop it; a two-photon coefficient would have to rise more than tenfold at exactly the three wavelengths where the laser is weak. | none. Re-rated: the claim is a headline claim and no narrower form of "excitonic transitions" survives if the peaks are produced by the division, so Critical by the rubric's rule. The re-digitization in section 2 supports the finding (r = 0.93 with inverse power, greatest within 1 nm of zero offset). Confidence stays Medium: the raw current is not available. | — |
| C-07 (Major) | "Phonon modes" is plural: a sum of two modes, for example near 305 and 383 cm⁻¹, gives 689 cm⁻¹, and the Raman axis ends at 700 cm⁻¹. | no | answered with evidence, in the block: for sidebands of a two-photon transition, which is what the paper says the peaks are, the phonon energy is the spacing in total energy, 1378 cm⁻¹ (Table II), above twice the highest mode in Fig. A1 (≈ 1230 cm⁻¹). A two-mode sum at 689 cm⁻¹ is possible only if the peaks are not two-photon sidebands, and the paper names no mode. Contradicted is kept at Medium confidence; severity Major kept, because the even spacing is one of the two supports given for the headline reading in C-05 and is repeated in the conclusions. | — |
| C-02 (Major) | The one-photon spectrum shows no response below 2.1 eV, so a sub-gap current under femtosecond light must be non-linear; and plotted against twice the photon energy the spectrum follows the one-photon edge (Fig. 2a). | yes: the lamp spectrum's scatter below 2 eV is 30 to 80 nA/W against a signal of 0.3 to 3 nA/W (block; Fig. 1a looked at again), and the rise towards 1.8 eV coincides with falling laser power while the implied current stays at 17 to 25 pA (C-03 and point 3 of the group table). | none. Headline claim judged Partially Supported, so Major by rule. | — |
| E-01 (Major) | The paper's Refs. [38] and [41] say a linear to square-root transition agrees with the shift-current model, and the abstract of [40] says a power-dependence analysis confirmed a shift-current origin; so "characteristic" is fair, and the claim says only "consistent with". | in part: the block said that a square root "is not a prediction of that theory" and that the power law "is not diagnostic", without reporting what [38], [40] and [41] say. | answered with evidence, and the wording corrected (correction 1): the block and the synthesis now state that the cited works treat the transition as agreeing with a shift-current model; the objection that remains is that the paper's own explanation, recombination, also bends a junction photocurrent, so the power law does not separate bulk from contact. The verdict is unchanged: the claim also presupposes a bulk effect, which is not shown. Headline claim, Partially Supported, so Major by rule. | — |
| E-02 (Major) | Three separate dependences agree, and the sentence itself adds that "further theoretical studies are required to clarify the precise origin". | yes: none of the three separates a bulk from a junction current, and the caveat is about theory, not about the contacts. The paper's schematic (Fig. 1c, looked at again) draws opposed junction currents, and its I-V shows the junctions unequal. | none. Re-rated Major: the body's central conclusion must be weakened to "a polarization-sensitive zero-bias photocurrent of undetermined origin". | — |
| E-04 (Major) | With one junction clearly stronger (the I-V is strongly asymmetric), a junction photocurrent would keep one sign; two peaks of equal size and opposite sign are therefore unexpected for contacts. | yes, in the block and in I-3: the net sign of two opposed junction currents depends on where the light is absorbed, and the crossover lies just above the strong absorption at 3.35 to 3.40 eV. The review labels this an untested alternative (Appendix C). | none. Re-rated Major: this sentence is the paper's only argument against the ordinary explanation of its title result. | — |
| E-05 (Major) | The sentence says only "consistent with", and the review's own symmetry check agrees that a shift current in a Cc crystal may change sign between the in-plane axes. | yes: the block concedes that the sign change is symmetry-allowed, and judges the claim as written, which assigns it to one term of the shift vector that the paper's Ref. [5] says is not separately defined (E-08); no tensor, crystal axes or polarized absorption are given, so the statement cannot be tested as written (rubric rule on untestable statements). | none. Verdict kept; severity Major kept because the polarization sign change is what the title's "polarization-tunable shift current" rests on. | — |
| A-03 (Major) | The Cc refinement is in the dissertation, Ref. [4], and SHG is reported in Ref. [3]; the reviewer simply could not read [4]. | yes: the verdict is Cannot Evaluate for that reason, and the block says the dissertation "may well contain the Cc refinement". The abstract of [3] (read again) calls the crystal centrosymmetric while reporting SHG, and Ref. [2] gives C2/c. | none. Severity kept at Major: the paper shows no structural data of its own, and the bulk photovoltaic reading needs this premise. | — |
| A-04 (Major) | "Non-centrosymmetric" is taken from prior work; the new result is "optoelectronically-active". | yes: the sentence says the reported photocurrents establish both, and a photocurrent under bias says nothing about symmetry. | none. Headline claim, Partially Supported, so Major by rule. | — |
| F-01 (Major) | "Platform" is a forward-looking word, and a polarization-dependent zero-bias response is shown. | yes: the block grants exactly that narrower statement. | none. Headline claim, Partially Supported, so Major by rule. | — |

No verdict, severity or confidence was changed in this phase.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The E-01 block and I-3 said the power law "is not diagnostic" and that a square root "is not a prediction of that theory", without saying that the paper's Refs. [38] and [41], which the review had read in full, state that the transition agrees with a shift-current model. | Both passages now report what the cited works say and give the remaining objection (recombination bends a junction current in the same way). Appendix C notes that this objection is the reviewer's reasoning. The P-28 row of the checklist and the E-07 line of section 2 were brought into line. | `03_scrutiny/group_E.md`, `06_synthesis.md`, `01_checklist_and_references.md` | E-01, E-07 | no |
| 2 | Ref. [40] (C-011) was recorded as "record only; no abstract is deposited". The Crossref record has an abstract. | Abstract read; access `abstract`, status `confirmed`, quotation added; citation verdict for [40] changed from Could not access to Supports in part; the synthesis header, section 6, Appendix B and Appendix C updated. | `citations.json`, `04_references/ref_40.md`, `03_scrutiny/group_E.md`, `01_checklist_and_references.md`, `06_synthesis.md` | E-07, E-01 | no |
| 3 | The synthesis and the methods said the implied current is 1.2 to 2.4 pA "at every point" (or "flat") from 938 to 1080 nm. That range holds at the five points tabulated; between the peaks the re-digitized product goes down to 0.6 pA. | Reworded to the tabulated points; the result of the independent digitization and the correlation with inverse power added to I-1. | `06_synthesis.md`, `05_methods.md` | C-05, C-02 | no |
| 4 | "About 10⁻⁷ of full junction collection": the recomputed range is 10⁻⁸ to 10⁻⁷. "10⁴ to 10⁵" is 5 × 10³ to 1.5 × 10⁵. | Ranges corrected. | `03_scrutiny/group_E.md`, `06_synthesis.md` | E-01 | no |
| 5 | I-3 placed 405 nm "near the crossover". 405 nm is 3.06 eV, 0.35 eV below the 3.41 eV sign change, where the lamp spectrum gives about + 3.8 nA/W. | Replaced by what Fig. 3b shows: the laser response at 405 nm averages + 0.9 nA/W with a modulation of ± 1.6 nA/W, so the two signs are close to balance in that measurement. | `06_synthesis.md`, `03_scrutiny/group_E.md` | E-01, E-05 | no |
| 6 | The C-07 block did not answer the reply that a sum of two modes could give 689 cm⁻¹. | Answer added (see section 5); two sentences trimmed to stay within the block limit. | `03_scrutiny/group_C.md` | C-07 | no |
| 7 | Three quotations were not verbatim or were not quotations (section 3). | Corrected. | `06_synthesis.md`, `03_scrutiny/group_C.md`, `03_scrutiny/group_B.md` | C-03, C-04, B-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was), no remaining statement that Ref. [40] is a record only (other than the note in `ref_40.md` that records the correction), and none of the replaced wordings.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the dissertation that is the paper's Ref. [4]). No statement of the review rests on its content. Because it could not be read, A-03 (the cited Cc structure) and E-06 (the comparison with the SHG pattern) are Cannot Evaluate, and finding I-4 is a statement that the structure is not shown, not that it is wrong.

Not checked in this phase: the full text of the sources read as abstracts (C-001, C-003, C-008, C-009, C-011, C-014, C-015, C-016); the supplements of C-002 and C-012; the references of the paper that the earlier phases checked as records only; figure values behind Minor findings other than those listed in section 2. The alternative explanation in I-3 (two opposed junction photocurrents) remains an untested alternative supported by reasoning and by the paper's Ref. [37], as Appendix C of the synthesis says.
