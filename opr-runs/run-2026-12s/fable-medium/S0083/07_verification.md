# Verification log

Done in a fresh context: yes
Web access: yes

Scope: the mechanical checks, all nine sources in `citations.json`, the numbers and figure readings behind the Critical and Major findings and the Contradicted verdict, the quotations, consistency, and the defence pass for the two Critical and fifteen Major findings. Read in full: the synthesis, the citations table, all six scrutiny files, the reference files and the paper's text. The registry was searched, not read in full.

Mechanical checks, run first:

- `verify_citations.py citations.json`: 9 records, 9 match (first author, year and title agree for each; for C-004 the title was compared by hand and agrees).
- `build_claims.py --paper … --write`: 38 claims, 36 claim texts found exactly in the paper text, 2 not found (B-04, F-04), 0 problems. Both were checked by hand, see section 3.
- Every outside source named anywhere in phases 1 to 6 (C-001 to C-009) has an entry in the citations table. The paper's refs. [14], [21] and [28] have no entry of their own because no record of them was found; the nearest records to [14] and [21] are C-007 and C-008.

## 1. Sources

No source gave the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

What was opened in this phase, and what was confirmed in each:

- C-001 (Wang et al. 2015; behind D-02, E-06, B-05, A-04 and the Contradicted verdict F-03): full text at nature.com. Found verbatim: "Given the relatively small carrier mobilities and diffusivities in MoS2, the fast carrier recombination times determine the speed in our metal-MoS2 detectors"; "the device intrinsic resistances and capacitances are not expected to fundamentally limit the device speed"; "match well" (twice, for the agreement with optical pump-probe time scales); "The fast photodetector response is a result of the short electron–hole and exciton lifetimes in this material"; "intrinsic response times as short as 3 ps implying photodetection bandwidths as wide as 300 GHz"; fast time scales of 3 to 5 ps; bandwidths of 200 to 300 GHz; small internal quantum efficiency as the price of speed. The devices are on monolayer MoS2, which the review's wording did not always say (correction 3).
- C-002 (Massicotte et al.; F-03): abstract on the arXiv page of the same work. Quotation found verbatim.
- C-003 (Liu et al.; A-01, A-02): abstract at nature.com. Quotation found verbatim; the abstract describes laminated metal films, as the review says.
- C-004 (Kaasbjerg et al.; E-01, E-02, E-07, F-01): full text of arXiv:1201.5284. Found: mobility of about 410 cm² V⁻¹ s⁻¹; "The gap in the phonon dispersion completely separates the acoustic and optical branches"; optical modes at 48 and 50 meV; no occurrence of "MoSe" or "selen"; no gap value in THz.
- C-005 (Molina-Sánchez and Wirtz; E-01, E-02): full text of arXiv:1109.5499. Found: "The high frequency optical modes are separated from the low frequency modes by a gap of 49 cm−1"; Table II gives E1g/E″ at 288.7 and 289.2 cm⁻¹, A1g/A1′ at 412.0 and 410.3 cm⁻¹ and A2u/A2″ at 469.4 and 476.0 cm⁻¹. The review's "about 240 cm⁻¹" is 289 − 49 (correction 4).
- C-006 (Nie et al.; D-02, E-04): abstract in the Crossref record. Quotation found verbatim; the abstract also reports hot phonons in the cooling (used in the defence pass, correction 5).
- C-007 (Block et al.) and C-008 (Sung et al.), nearest records to refs. [14] and [21] (D-03): abstracts at nature.com. Quotations found verbatim; graphene and a lead halide perovskite, as the review says.
- C-009 (Klemens 1966; E-02): the draft had this as metadata, unverified. The abstract was read in this phase from the OpenAlex record and supports the one statement attached to it, that the channel is an optical phonon decaying into two acoustic phonons (correction 1). The publisher's page was not opened.
- Refs. [14], [21], [28] of the paper: a Crossref bibliographic search for each reference as printed was repeated. None returned an article with the cited title; for [14] the search returned C-007. The review's statement "could not be found as cited" stands, and it rightly does not say the works do not exist.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: distance diffused | 0.36 µm | 0.355 µm | √(26 cm²/s × 48.5 × 10⁻¹² s) = √(1.261 × 10⁻⁹ cm²) = 3.55 × 10⁻⁵ cm | yes |
| D-02, I-1: D needed for 4 µm | about 3600 cm²/s | 3590 cm²/s | (4 × 10⁻⁴ cm)² / (44.6 × 10⁻¹² s) = 1.6 × 10⁻⁷ / 4.46 × 10⁻¹¹ | yes |
| D-02: cooling time against decay | about eighty times | 81 | 48.5 ps / 0.6 ps | yes |
| D-02: Dcold | 2.6 cm²/s | 2.59 cm²/s | 100 cm²V⁻¹s⁻¹ × 0.0259 V | yes |
| B-03, I-5: bandwidth from 48.5 ps | 3.28 and 5.68 GHz | 3.28 and 5.68 GHz | 1/(2π × 48.5 ps) = 3.282 GHz; × √3 = 5.684 GHz | yes |
| B-03, I-5: bandwidth from 14.2 ps | 11.2 and 19.4 GHz | 11.21 and 19.41 GHz | 1/(2π × 14.2 ps) = 11.21 GHz; × √3 = 19.41 GHz | yes |
| B-03: half amplitude in dB | −6.0 dB | −6.02 dB | 20 log₁₀ 0.5 | yes |
| B-03: record length | 1.4 ns | 1.43 ns | 1 / 0.7 GHz | yes |
| A-04, I-5: RC example | 50 ps | 50 ps | 10⁴ Ω × 5 × 10⁻¹⁵ F = 5 × 10⁻¹¹ s (both inputs assumed, as the block says) | yes |
| C-09, I-4: fast decay at +0.3 V | 39 ps | 39.0 ps | 50 ps / ln(90/25) = 50 / 1.281 | yes |
| C-09, I-4: fast decay at −0.3 V | about 20 ps, at most 28 ps | 19.7 ps, 27.1 ps | 50 / ln(38/3) = 50 / 2.539; 50 / ln(38/6) = 50 / 1.846 | yes |
| E-02, I-2: optical modes in cm⁻¹ | 390 to 405 | 387 to 403 | 48 and 50 meV × 8.066 cm⁻¹/meV | yes |
| E-02, I-2: top of the lower branches | 230 to 250 cm⁻¹, "inferred" | 240 cm⁻¹ | 288.7 − 49 = 239.7 (C-005, Table II and text); twice that is 480 cm⁻¹, against 410 and 476 cm⁻¹ | yes; wording tightened (correction 4) |
| E-09, I-6: thickness range and material ratio | 2.4 and 3.4 | 2.41 and 3.42 | 70/29; 48.5/14.2 | yes |
| F-03, I-7: bandwidth ratio | forty to seventy | 40 and 68 | 300/7.5; 300/4.4 | yes |
| B-04 (other) | 3.9 ns and 39 ns | 3.86 ns and 38.6 ns | (10⁻⁴ cm)² / 2.59 cm²/s; × 10 | yes |
| E-01 (other) | 1.47 THz | 1.469 THz | 49 cm⁻¹ × 0.02998 THz/cm⁻¹ | yes |
| B-02 (other) | 48 ps | 48.0 ps | 50 ps / ln(0.34/0.12) = 50 / 1.041 | yes |
| C-08 (other) | about 7% | 7.1% | (165 − 154)/154 | yes |
| A-05 (other): pulse energy, fluence | 12.5 pJ; of order 1 mJ/cm² | 12.5 pJ; 0.6 to 3 mJ/cm² | 1 mW / 80 MHz; over a disc of diameter 1.66 µm (Airy first zero) or 0.7 µm | yes, as an order of magnitude |

Figure values looked at again, because Critical or Major findings rest on them (300 dpi crops):

- Fig. 2d (D-02): 235 pA at 0 µm; 200, 180, 68, 98, 37 pA at −1 to −5 µm on Au; 225, 162, 34, 12, 12, −6 pA at +1 to +6 µm. As stated.
- Fig. 2c and inset (D-02, C-05): the 4 µm trace peaks near 85 pA; lifetimes run from about 38 ps at 0 µm to about 50 ps at −5 µm, dashed line at 44.6 ps. As stated.
- Fig. 4a (E-04, E-05, E-06): at 50 ps the curves read 0.54, 0.36 and 0.13; they reach 1/e near 99, 49 and 17 ps for 5, 13 and 30 nm. As stated (0.13 against the review's 0.12, within its ± 0.02).
- Fig. 4c: τph-ph at 32, 45 and 65 ps; τPTE at 29, 45 and 70 ps with the bars given. As stated.
- Fig. 1c (B-03): dashed line at 0.50 on the logarithmic axis; first points near 0.24, 0.97, 1.7 and 2.4 GHz. As stated.
- Fig. 3e (C-09): the axis reads "PTE Current (pA)", values 150 to 168. Fig. 3a and 3c: fast components peak at 160 and 127 pA and read about 90 and 25 pA, and about 38 and 3 pA, at 50 and 100 ps. As stated.

Not recomputed: the rough two-exponential constants quoted in E-04 for Fig. 4a (27 and 200 ps; 16 and 76 ps). They are marked indicative in the review, and the finding does not need them: the tail slopes read here (about 200 ps for 5 nm and 50 to 100 ps for 30 nm between 100 and 150 ps) point the same way. The optical penetration depth of gold in D-02 is a recalled value and is marked as such in the block and in Appendix C.

## 3. Quotations

All 38 claim texts were compared with the paper's text mechanically. 36 match exactly. The two that did not match were checked by hand and are verbatim; in both the paper's text breaks a hyphenated word at a line end:

- B-04: "conventional cold-carrier diffusion requires hundreds of picoseconds …" (paper.txt lines 123 to 125, "cold-" / "carrier").
- F-04: "… zero-bias, ultrafast, self-powered devices." (lines 34 to 36, "self-" / "powered").

C-08 and C-09 quote one sentence with an ellipsis each, by design of the split; both parts are in the paper's sentence (lines 167 to 169).

Quotations from the paper used in the synthesis and in the blocks of Critical and Major findings were compared by search and are verbatim: the Fig. 3e caption, "PTE Current (pA)", "<2 ps", "sub-picosecond temporal resolution", "nanosecond tails", "free of slow drift tails", "an experimental blind spot", and the sentence of F-03. Quotations from outside sources are listed in section 1. None was misquoted or mislocated. Quotations in the blocks of Minor findings other than their claim texts were not checked one by one.

## 4. Consistency

`claims.json` was built from the registry and the blocks by `build_claims.py`, before and after the corrections. The verdict, severity and confidence of all 38 claims in Appendix A of the synthesis were compared with the blocks: no difference in the draft. After correction 2 the confidence of F-03 is Medium in its block, in Appendix A and in `claims.json`. The counts (9 Supported, 14 Partially Supported, 14 Unsupported, 1 Contradicted; 2 Critical, 15 Major, 12 Minor) are unchanged, section 3 names every Critical and Major claim in an issue heading, and section 9 agrees with the verdicts of the nine headline claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | The signal with the pump on gold or micrometres away comes from the wings of the spot or scattered light reaching the edge, and a thermoelectric current only needs a temperature gradient at the interface, which heating the metal also gives. | yes: the block says the scan then "does not test transport", and lists a thermoelectric current from the heated contact as alternative (b); neither is super-diffusion of photoexcited carriers in MoS2. No transport quantity is measured anywhere in the paper. | none | — |
| E-06 (Critical) | τph-ph is one component of the bi-exponential fit, so the 1/e times of Fig. 4a are the wrong comparison; and ref. [25] reports hot phonons in MoS2. | partly. The block already notes the unstated component. Checked here: no single rule gives 32, 45, 65 ps. The slow tails of Fig. 4a read about 200 ps (5 nm) and 50 to 100 ps (30 nm), the fast parts about 30 ps and under 10 ps; both shorten with thickness. C-006 puts cooling at about 0.6 ps with hot phonons included. | answered with evidence; one sentence on C-006 added to the block and to I-2 | — |
| A-01 (Major) | The slow photocurrent is linear in bias through zero (Fig. 3f), as for an Ohmic contact. | yes, in the block: a photocurrent amplitude from a fit is not a dark current-voltage curve. | none | — |
| A-02 (Major) | The MoS2/Au trace lacks the long tail of the WSe2/Au device. | yes, under C-03: the two devices differ in semiconductor. | none | — |
| A-04 (Major) | Decay times differ between devices on the same circuit, so the readout does not set them; ref. [7] argues that RC does not limit such junctions. | yes: the block grants the readout and asks for the device's own RC, which the paper does not estimate. The claim is a headline claim that stands in a narrower form, so Major by the rubric's rule. | none | — |
| B-03 (Major) | Half current is the optical 3-dB point in some detector work. | no | answered with evidence; the block and I-5 now say so. The mismatch with the lifetimes holds under either criterion (19.4 GHz expected against 7.5 GHz at half amplitude), and "intrinsic" still depends on A-04. Headline claim standing in a narrower form: Major. | — |
| B-05 (Major) | Ref. [7] concerns monolayers; in multilayer flakes lifetimes are longer, so a 48 ps decay is not obviously a lifetime. | partly. The argument does not need the monolayer value: a decaying photocurrent needs only a decaying population, and the paper measures no lifetime under matched conditions. | none to the verdict; wording corrected to say that ref. [7] is on monolayer MoS2 (correction 3) | — |
| C-03 (Major) | The Schottky control shows what a drift response looks like. | yes: the control changes the semiconductor as well as the contact. | none | — |
| C-09 (Major) | The caption of Fig. 3e says it shows the response time. | yes: the plotted axis is a current in pA. No panel of the paper shows a lifetime against bias, so nothing answers the objection. | none | — |
| D-01 (Major) | Position independence and bias immunity are both shown. | yes: both are granted (C-05, C-08); a built-in contact field gives the same behaviour. Headline claim standing in a narrower form. | none | — |
| D-03 (Major) | The premise is established in the cited literature. | yes: neither [14] nor [21] can be found as cited (search repeated here), and the nearest records are other materials on sub-picosecond scales. | none | — |
| E-02 (Major) | The gap is real (ref. [5]). | yes: granted; the energy-conservation check stands on C-004 and C-005 (480 cm⁻¹ against 410 and 476 cm⁻¹). | none; numbers tightened (correction 4) | — |
| E-04 (Major) | The Methods state a bi-exponential fit. | yes: the component is not stated, and the assignment to phonon-phonon scattering has no test. | none | — |
| E-05 (Major) | The three pairs agree within error bars. | yes: granted, which is why the verdict is Partially Supported and not Unsupported. | none | — |
| E-09 (Major) | MoSe2 is faster, as the picture predicts. | yes: metal and thickness also differ, and thickness alone changes the MoS2 lifetime by 2.4. | none | — |
| F-03 (Major, Contradicted) | The sentence is about hot-carrier extraction at metal-TMDC interfaces; ref. [7] is on monolayers and treats recombination, ref. [15] is a vertical graphene/WSe2 device. | partly: the block names this reading and notes that the sentence is not worded that narrowly. C-001 (full text) is a time-domain measurement of what limits the speed of a metal-MoS2 junction; C-002 (abstract) says it follows "in time the extraction of photoexcited carriers". The verdict stands on a source opened in full. Experts could weigh the scope of the sentence differently, and one of the two sources was read as an abstract. | confidence lowered from High to Medium; verdict and severity unchanged | — |
| F-04 (Major) | Thickness and material both tune the speed. | yes: thickness does not change the phonon gap, and the claim is blocked by E-06. | none | — |

Severity was re-rated for each of the seventeen on the rubric's tests. No severity was changed: for none of them does a passage of the paper answer the objection, and each either is a headline claim (Critical if it does not stand, Major if a narrower form does) or removes evidence that a headline conclusion needs. C-09 is the closest to Minor, since the polarity and amplitude parts of "bias-immune" stand (C-08); it stays Major because the paper asserts the lifetime part in the same sentence, shows no panel for it, and its own drawn fits differ by a factor of 1.4 to 2.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-009 (Klemens) was recorded as metadata, unverified, and never opened. | Abstract read from the OpenAlex record; access abstract, status confirmed, quotation and URL recorded. Reference file verdict changed from Could not access to Supports in part. | citations.json; 03_scrutiny/group_E.md (E-02); 04_references/ref_23.md; 06_synthesis.md (header, section 6, Appendix B, Appendix C); run.json | E-02 | no |
| 2 | F-03 had confidence High, although it rests partly on an abstract (C-002) and on a reading of the sentence's scope that experts could weigh differently. | Confidence set to Medium. | 03_scrutiny/group_F.md; 06_synthesis.md (Appendix A); claims.json (rebuilt) | F-03 | no (confidence only) |
| 3 | The review called the devices of ref. [7] "the same device type" and "the same kind of device". They are metal-MoS2 junctions on monolayer MoS2; the paper's flakes are 5 to 30 nm thick. | Wording changed to say so in each place. | 03_scrutiny/group_B.md (B-05); 03_scrutiny/group_F.md (F-02); 06_synthesis.md (section 1, I-7, section 6); 01_checklist_and_references.md (row for [7]); citations.json (note of C-001) | B-05, F-02, F-03, D-02 | no |
| 4 | E-02 gave the top of the lower phonon branches as "230 to 250 cm⁻¹ (inferred … not read from a table)" and the upper modes as "near 300 and 410". C-005's Table II gives the values. | Replaced by 289 − 49 = 240 cm⁻¹, with the highest listed mode (469 to 476 cm⁻¹) named, since twice 240 is only just above it. | 03_scrutiny/group_E.md (E-02); 06_synthesis.md (I-2, Appendix C); citations.json (note of C-005) | E-02 | no |
| 5 | E-06 and I-2 did not answer the reply that the paper's ref. [25] reports hot phonons in MoS2. | One sentence added: C-006 reports them with cooling over in about 0.6 ps. C-006 now lists E-06 under used_for. | 03_scrutiny/group_E.md (E-06); 06_synthesis.md (I-2); citations.json | E-06 | no |
| 6 | B-03 and I-5 called the half-amplitude point a 6 dB point without noting that some detector work calls it the optical 3-dB point. | Caveat added in both places; the mismatch between bandwidths and lifetimes is stated to hold under either reading. | 03_scrutiny/group_B.md (B-03, check 1 and Summary); 06_synthesis.md (I-5) | B-03 | no |
| 7 | Run record and header said citation verification partial. | Set to all, following citations.json; review.finished read from the clock (2026-12-20). | run.json; 06_synthesis.md (header) | — | no |

`claims.json` was rebuilt with `build_claims.py` after the corrections.

Final sweep: no source was marked as an error, so there is none to remove. After corrections, a search of every phase file found no remaining statement that C-009 is unverified or read as a record only, except the Phase 1 list of what was opened in that phase (01_checklist_and_references.md), which is a record of that phase and is left as written.

## 7. Outcome

Citation verification: all.

Sources still unverified and the statements that rest on them: none in the citations table. Six of the nine sources were read as abstracts only (C-002, C-003, C-006, C-007, C-008, C-009); C-001, C-004 and C-005 were read in full text. Outside the citations table, and stated in Appendix C of the synthesis: the paper's refs. [14], [21] and [28] could not be found as cited, so what they say is unknown; refs. [6], [8], [9], [10], [12], [16], [18], [24] and [27] were not opened; and the optical penetration depth of gold used in D-02 is a recalled value, not a cited one. No verdict of Contradicted and no Critical severity rests on any of these: F-03 rests on C-001 (full text) and C-002, and D-02 and E-06 rest on locations in the paper.
