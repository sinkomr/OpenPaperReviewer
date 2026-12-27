# Review of "The effect of isotopically-enriched 70Ge on the Raman scattering in Cr2Ge2Te6"

| | |
|---|---|
| Paper | arXiv:2611.30688v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper replaces natural germanium in Cr2Ge2Te6 with 70Ge to test whether the narrow multiplet of the highest A_g Raman mode (A5g) comes from mixed Ge isotope pairs. The central result holds well: at 10 K one narrow line replaces the multiplet, it sits where the 70-70 pair is expected, and modes without appreciable Ge motion do not move. The problems are around that result. No finding is Critical or Major. The most important correction: the outlook cites two works as having observed Si-isotope fine structure, but both attribute their lines to a phonon frequency comb and one rejects isotopes (F-02). The paper also does not say that a comb explanation had been proposed for this very multiplet, which its experiment argues strongly against. Two quoted room-temperature numbers and the weighted means of Table I do not match the paper's own figure and table.

**In plain language.** Germanium comes in several atomic weights, and the authors asked whether that mix is why one vibration of this crystal looks like a row of thin lines. They grew a crystal from mostly one weight, and the row became a single line. That is convincing. Some side statements and numbers need correcting.

## 2. What the paper establishes

- Eg5 and A5g move to higher frequency on 70Ge enrichment (C-03, D-04), and A5g narrows from about 7 to 3 cm^-1 at 300 K (C-05).
- At 10 K the A5g multiplet becomes a single line about 0.8 cm^-1 wide (D-05), at the top of the pair sequence (D-06, read with ref. [14]).
- One rigid offset to the calculated pair frequencies places the natural lines (E-04); the multiplet is therefore an isotope effect (E-05).
- The unaffected lower modes serve as a good internal control (C-01, D-01), and DFT isotope shifts agree with experiment (E-03, E-06, E-07, E-08).
- The pseudo-molecule picture is sound: from Table I the A5g isotope shift is about 97% of that of a free Ge-Ge stretch (A-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- **The Si precedent is attributed to sources that say otherwise (F-02).** The conclusions say Si-isotope fine structure "has already been observed in CrSiTe3 [13] and InSiTe3 [21]". Both works observe satellite lines. Ref. [13] (read as arXiv:2410.03128v2) calls them a phonon frequency comb and does not discuss isotopes. Ref. [21] (arXiv:2602.20747v1) also calls them a comb and argues that they are not isotope satellites, from their spacing and from the temperature dependence of their intensities and widths. The isotope reading may well be right. *Calculation by this review:* for a Si-Si dimer with frequency proportional to the inverse square root of the reduced mass, 28-29 and 28-30 pairs lie 4.3 and 8.4 cm^-1 below 28-28 at 500 cm^-1, with relative weights about 10% and 7% from natural abundances. These match the spacings [21] reports. The 9 and 17 cm^-1 that [21] expects correspond to substituting both atoms. Ref. [16] makes the isotope argument for both compounds and already notes this omission in [21]. The temperature-dependence argument of [21] was not assessed here. To fix: say that [13] and [21] proposed a comb, cite [16] for the isotope reading, and present it as a proposal. No conclusion of the paper rests on the sentence.

- Fig. 1 gives enriched A5g at about 299.5 cm^-1, not 300.1, and natural Eg5 at about 233.9, not 233. The A5g shift at 300 K is then about 5.2 cm^-1 (C-04).
- The abundance-weighted means of Table I recompute to 131.311, 225.352 and 276.173 cm^-1, not 131.306, 225.153 and 275.789 (E-02).
- The isotopic purity of the source and crystals is not given (B-02); "high quality" is not quantified (B-03).
- The magnetic state and isotope assignment in the DFT are not stated (B-04); values for the other modes are not shown (E-09).
- A weak 217 cm^-1 shoulder is visible in the natural 10 K trace too (D-03).
- The data-availability statement is an unfilled template (B-05).
- Presentation: state that ref. [13] reads the CGT multiplet as a frequency comb, and that enrichment argues against it (E-05; the earlier work [14] mentions the model, this paper does not). State spectrometer resolution and calibration. Overlay the higher-resolution natural spectrum of [14] on Fig. 3c, since no natural line is visible there at the enriched position (D-06). Ref. [15], a submitted manuscript without a title, cannot be checked (E-01).
- Wording: "unique lineshape" in the abstract sits uneasily with the similar structures cited in Sec. III; "for for", "nultiplet", "Raman-ctive", "spectrosocpy", "Pedew".

## 6. References

- [14] (read as arXiv:2510.01881v4) supports the eleven lines and the isotope assignment.
- [13] supports that the fine structure exists; neither it nor [21] supports the Si-isotope attribution.
- [16] supports the isotope proposal; [17] supports the eigenvector for the Si analogue; [20] and [25] support their uses.
- [15] could not be accessed: no title or identifier.

## 7. Methods

The substitution experiment with unaffected modes as a control is the strength of the paper. Gaps: resolution and calibration not stated; one crystal of each kind with no composition data; no fit description or uncertainties; two DFT settings missing; no data deposit.

## 8. What would settle the open questions

No finding is Critical, so no item is required to rescue a headline claim.

1. Corrected attribution for the Si compounds, with the comb reading stated; a 28Si-enriched sample to test the isotope reading.
2. A table of fitted positions and widths with errors, and the raw spectra.
3. The measured or certified isotopic composition.
4. The weights behind the Table I means, and the DFT magnetic state and mass assignment.
5. Spectra of several natural and enriched crystals at stated resolution.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: Eg5 and A5g blue-shift | established |
| C-05: A5g narrows at room temperature | established |
| D-05: single line replaces the multiplet | established |
| E-05: multiplet originates from Ge isotopes | established |
| E-06: observations align with DFT | established |
| F-01: similar splitting may occur in analogues | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | fine structure of the top A mode | 1 | Supported | none | High |
| A-02 | isotope origin previously proposed | 1 | Supported | none | High |
| A-03 | pseudo-molecule description | 1 | Supported | none | High |
| A-04 | fifteen pairs, eleven lines | 1 | Supported | none | High |
| A-05 | direct evidence lacking | 1 | Supported | none | Medium |
| A-06 | background on CGT | 1 | Supported | none | Medium |
| B-01 | growth method | 1 | Supported | none | High |
| B-02 | enrichment of the crystal | 2 | Partially Supported | Minor | High |
| B-03 | sample quality | 1 | Partially Supported | Minor | Medium |
| B-04 | phonon calculation | 1 | Partially Supported | Minor | High |
| B-05 | data availability | 1 | Unsupported | Minor | High |
| C-01 | no change below 220 at 300 K | 1 | Supported | none | High |
| C-02 | room-temperature mode energies | 1 | Supported | none | Medium |
| C-03 | blue shift of Eg5 and A5g | 1 | Supported | none | High |
| C-04 | quoted 300 K positions | 1 | Contradicted | Minor | High |
| C-05 | narrowing at 300 K | 2 | Supported | none | High |
| D-01 | lineshapes below 150 at 10 K | 1 | Supported | none | High |
| D-02 | 10 K mode energies | 1 | Supported | none | High |
| D-03 | E4g/A4g resolved only when enriched | 1 | Partially Supported | Minor | Medium |
| D-04 | Eg5 shift at 10 K | 1 | Supported | none | High |
| D-05 | one line replaces the multiplet | 2 | Supported | none | High |
| D-06 | surviving line is the top component | 2 | Supported | none | Medium |
| E-01 | prior spring model | 2 | Supported | none | Medium |
| E-02 | weighted means in Table I | 1 | Contradicted | Minor | High |
| E-03 | mass effect reproduces the data | 2 | Supported | none | High |
| E-04 | correspondence of the other lines | 2 | Supported | none | High |
| E-05 | isotope origin of the multiplet | 2 | Supported | none | High |
| E-06 | alignment with DFT | 2 | Supported | none | Medium |
| E-07 | Eg5 components unresolved | 1 | Supported | none | High |
| E-08 | little broadening of A3g | 1 | Supported | none | High |
| E-09 | other low modes in the calculation | 1 | Cannot Evaluate | Minor | High |
| F-01 | splitting may occur in analogues | 2 | Supported | none | Medium |
| F-02 | precedent in CrSiTe3 and InSiTe3 | 2 | Partially Supported | Minor | Medium |
| F-03 | materials still open | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Krasucki et al., Sci. Rep. (2026), read as arXiv:2510.01881v4 | full text | confirmed |
| C-002 | Chen et al., Nat. Commun. 16, 5795, read as arXiv:2410.03128v2 | full text | confirmed |
| C-003 | Belojica et al., Sci. Rep. 16, 13944, read as arXiv:2602.20747v1 | full text | confirmed |
| C-004 | SS et al., arXiv:2609.17707v1 | full text | confirmed |
| C-005 | Milosavljević et al., PRB 98, 104306, read as arXiv:1807.05447v1 | full text | confirmed |
| C-006 | He et al., PRB 89, 064305, read as arXiv:1309.4805v1 | full text | confirmed |
| C-007 | Zeisner et al., PRB 99, 165109, read as arXiv:1810.02560v3 | full text | confirmed |
| C-008 | Krasucki et al., submitted manuscript (paper ref. 15) | none | unverified |

## Appendix C: Limits of this review

- Refs. [13], [14], [17], [20], [21] and [25] were read as arXiv versions; published versions were not opened. F-02 rests on the preprints of [13] and [21], which may differ from the published articles.
- Ref. [15] could not be accessed. Background references [1]-[12], [18], [19], [22]-[24], [26]-[32] were not read.
- Peak parameters attributed to this review come from fits to the vector traces in the PDF, with baselines and line shapes chosen here; they are not the raw data.
- No underlying data are available. No supplementary material exists for this version.
- The novelty statement (A-05) rests on the cited works and one web search.
