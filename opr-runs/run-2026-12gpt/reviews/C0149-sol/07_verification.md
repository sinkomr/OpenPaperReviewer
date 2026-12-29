# Verification log

Done in a fresh context: yes. The verifier received the phase files without the reasoning that produced them and worked alone.  
Web access: yes.

## 1. Sources

The Phase 1 ledger and the printed bibliography cover every outside work cited in Phases 1–6. I searched the claim blocks, reference files, methods, synthesis and registry, including grouped references. I ran verify_citations.py on the complete table before building the claims. The lookup matched 50 DOIs and one arXiv id. For C-007 and C-043 I checked the English JETP issues directly, including the first and last pages. The records agree in work identity. I checked the printed authors, titles, venues and dates against the retrieved records, including the two publication years for C-031.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-031 | Du et al., Nature Physics 14 | abstract | error | misattributed | Use 2018 with the issue pagination. Retain 2017 as the online year in the note. The sign inference concerns the intercalated material. |
| C-043 | Ivanchenko and Zil’berman, Sov. Phys. JETP 28 | full_text | error | misattributed | Give the English issue title and initials from p.1272. Use §2, Eq.9 for the small-coupling limit. The manuscript's alternate translation identifies the same source. |

Valid: C-001–C-030, C-032–C-042 and C-044–C-053 (51 sources). Both corrected entries also support their recorded uses. No source was removed.

I reopened the versions behind the high-impact comparisons, including the signed projection in C-015, the circuit response in C-013 and C-043, the height and channel tests in C-019 and C-021, gap evidence in C-027 and C-030, and the band assumptions in C-040 and C-050. C-002 and C-003 establish how the conventional reference experiments were arranged. C-023 and C-041 supply context for the gap and sublattice-resolved spectra. C-028, C-029 and C-031 concern other specimens. C-047 and C-049 address pairing calculations in other settings. The abstract-level comparisons do not supply a measurement or calculation missing from v1. In particular, D-13 turns on the availability of Supplementary Fig.5. I checked the other contextual uses against the recorded passages, replacing generic openings with more specific extracts where needed. The versions, supporting text, links and uses appear in [citations.json](citations.json).

## 2. Numbers

I reread the plotted scales in the 300 dpi crops of Figs.2 and 3. All reading tolerances below describe the plot resolution. The residual and the scalar transfer model are sensitivity examples. Neither is a fitted experimental limit.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-09, Methods 2 | 0.0026 meV and ~9 µeV | 0.002585 meV and 9.05 µeV | 0.030 K × 86.1733 µeV/K = 2.585 µeV. Multiply by 3.5 for the thermal width. | Yes |
| A-09, I-4 | ±2 mV | 4 mV total | Fig.2e runs from −2 to +2 mV. A single electron samples at most 2 meV in bias magnitude versus the reported 10 and 15 meV scales. | Yes |
| C-06, I-2 | trough within ~5 nS, peaks ~35 and ~70 nS | a few nS, ~32–40 and ~66–72 nS | Fig.2f has 20 nS ticks. The orange trace stays within about a quarter tick of zero. The cyan crests alternate around 1.75 and 3.5 ticks. Fig.2b starts at −2.2 nS. | Yes |
| C-06, I-2 | 27% current | 26.73% | √(5/70) = 0.2673 for zero background and uniform conversion. The negative colour limit gives no uncertainty estimate. | Yes |
| C-12, E-01, E-02, I-1 and Methods 4 | 130 nS falls to about 9 nS | 9.29 nS | A common conductance factor of √(5/70) in two quadratic channels gives 130 × 5/70. Fig.2f supplies the 70 nS illustration and Fig.2e the side scale. | Yes, conditional |
| Same test confined to Fig.2e | ~11 nS expected, two sites retain ~35–40 nS | 10.83 nS | The tallest central feature is about 1.5 divisions of 40 nS. Its positive side is about 3.25 divisions. 130 × 5/60 = 10.83. Two weak-centre curves retain about one division. | Yes, scalar scaling is strained |
| C-12, Methods 4 | FeSe 375 kΩ, NbSe2 500 kΩ | 375 and 500 kΩ | Fig.2 caption gives 30 mV / 80 nA and 5 mV / 10 nA. Their reciprocal conductances are 2.667 and 2 µS. The squared ratio is (2/2.667)² = 0.5625 and the voltage ratio is 30/5 = 6. | Yes |
| D-04, I-3 | doubling width quarters the slope | 0.25 | From C-013 Eq.2, I = A V/(V² + Vp²) gives g0 = A/Vp². At fixed A, g0(2Vp)/g0(Vp) = 1/4. | Yes |
| D-04, D-06, I-3 | 0.5 current gives 0.25 conductance | 17.5 nS at 70 nS peak | 70 × 0.5² = 17.5 versus 70 × 0.5 = 35. Alternating crests have ratio 35/70 = 0.50. Two unit maxima in Fig.3d still give 1²/1² = 1. | Yes |
| D-04, Methods 7 | illustrative half-height widths a/3 and a/4 | 0.333a and 0.250a | For a cosine magnitude the full width is 2a arccos(1/2)/(2π). For its square replace 1/2 by 1/√2. A linear current J = ct gives c²t² in the signal. | Yes |
| D-06, Figs.2f and 3d | spacing ~0.19 nm | 0.190 nm | A Se repeat of about 0.38 nm gives a = 0.38/√2 = 0.269 nm. Fig.3d spans three intervals in 1.50 projected units. Along the diagonal 0.50 × √2 × 0.269 = 0.190 nm. Fig.2f gives ~1.14/6 nm. | Yes |
| E-01, E-04 | 4w² or 0 | 4w² or 0 | Expand (a+b exp(iφ))(a+b exp(−iφ)) = a²+b²+2ab cos φ. For a=b=w this gives 4w² at 0 and zero at π. Both 1−1 and 0−0 vanish. | Yes |
| E-02, E-03, Methods 6 | same extrema, quadratic and quartic rises | both peak at magnitude 2 | At (½,0) and (0,½), u = cos(2πx)−cos(2πy) takes ∓2 and u²/2 = 2. Both vanish for x = ±y modulo 1. At a generic crossing u ≈ ct, so the squared signals scale as c²t² and c⁴t⁴/4. | Yes |
| E-05 | zero spin trace | 0 | For a spin-independent contact, (iσy)† times (d·σ)iσy has trace tr(d·σ) by cyclicity. Each Pauli matrix has trace zero. | Yes for a pure triplet in this limit |
| Extra check, C-01 | 2.67 µS | 2.667 µS | 80 nA / 30 mV = 2.667 µS. | Yes |
| Extra check, Methods 3 | 136 kΩ | 136.43 kΩ | 1/(7.33 µS) = 0.13643 MΩ. | Yes |
| Extra check, Methods 3 | 0.1 nA | 0.10 nA | (1 µS)(0.2 mV)/2 = 0.10 nA. | Yes |
| Extra check, Methods 3 | 10 nA | 10.29 nA | 1.4 mV / 136 kΩ = 10.29 nA. | Yes |
| Extra check, B-08 | tunnel conductance fraction 0.034 | 0.0344 | 2.667 µS / 77.48 µS = 0.0344. | Yes |

## 3. Quotations

The builder found all 48 claim texts exactly in the PDF extraction. I also compared every registry and scrutiny quotation, checked its page after splitting the text at form feeds, and searched all quoted paper passages in the phase files. The abstract and eight headline quotations in the extraction now use the supplied text layer, including its fused words. The separately labelled listing has different typography and citation markers. A-01 is on p.1, C-02 on p.3 and E-01 on p.2. The C-02 figures are discussed on p.4. The A-03 magnitude argument begins on p.2. No unmatched manuscript quotation remains.

The 13 reference-file quotations matched the copies read, allowing for PDF line breaks, hyphenation and ligatures. I also compared the indexed excerpts with their saved abstracts and the newly recovered works with the linked copies.

## 4. Consistency

The original three-way comparison found no verdict, severity or confidence discrepancy. After the D-06 change, I rebuilt claims.json from the registry and scrutiny files and compared all 48 entries with Appendix A. The eight headline assessments agree with the detailed rows. Each JSON summary comes from its block.

## 5. Defence pass

I reassessed all eleven original Major findings. There were no Critical findings or Contradicted verdicts.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-09 | The authors used a normal-metal tip on their own film, report two gap scales and cite related spectra. | Yes. The normal-tip trace is assigned to Supplementary Fig.1. The Nb-tip window cannot bound this film’s residual density. | Retain Major. The full-gap premise is central. | pp.3,5 and Fig.2e |
| C-06 | Several unit cells, the dip map and six spectra agree. The authors distinguish variable intensities from stable positions. | Yes. The images establish deep registered troughs in one field. Their repeated stability is attributed to Supplementary Fig.4. | Retain Major for the headline robustness inference. | p.4 and Fig.2b,c,e,f |
| C-12 | With the same tip on NbSe2 the troughs disappear, even with atomic topography. | Yes. That control tests a generic tip effect. Feedback samples different energies and orbitals on FeSe. | Retain Major. The pattern can be assigned to this junction, with condensate attribution still open. | p.5 and Fig.2g–i, caption p.12 |
| D-04 | The fixed-point sweep shows both expected powers and Methods explicitly states the square. The spatial inference mainly uses darkness. | Yes. A fixed environment gives the stated law. A spatially varying background, transfer or width changes the bound on a dark line and the inference of local current. | Retain Major for spatial inference. The single-position trend stands (B-05). | Fig.1d, pp.11,15–16 |
| D-06 | The authors specify precisely which principal features they mean, and acknowledge variable bond intensities. | The earlier block accepted the geometry but demanded a quantitative profile fit beyond the quoted claim. | **Verdict raised to Supported. Major removed.** | p.6 names the bond centres and mirror directions. Figs.2f and 3a,c,d agree on those positions and periodicity. Squaring preserves both. Page 4 flags intensity variation. D-04 covers quantitative conversion. |
| D-13 | Three s states transform trivially, so mirror exchange imposes no odd sign. The authors explicitly cite their calculations. | Yes. That rule establishes D-12. Testing the actual three profiles requires Supplementary Fig.5. | Retain Major because those maps are the direct competing-state comparison. | p.7, Fig.3e and Supplementary Fig.5 |
| E-01 | Two mirror families and an independent control are predicted by the opposite-sign model. | Yes. The geometry favours cancellation. Neither of the separate amplitudes is measured on the dark lines and the finite-bias channel also fades. | Retain Major. The mechanism remains plausible. | pp.4–7 and Figs.2–4 |
| E-02 | The symmetry-locked network is hard to explain by random junction minima. | Yes. A periodic even transfer function can share the mirrors. The fixed setpoint constrains an integral. It supplies no channel-by-channel lower bound. | Retain Major. Eliminating the alternative would materially strengthen the inference. | pp.4–7,15–16 and Fig.2d,e |
| E-03 | Small pockets avoid the gap zeros. The model reproduces the geometry and the proposed s alternatives lack the same selection rule. | Yes. The calculation establishes compatibility. The same-film gap floor and direct competing calculations are missing, and the calculation assumes the sign. | Retain Major. A viable candidate survives. | pp.3,5–7 and Figs.3–4 |
| E-04 | Interference can detect phase through intensity alone. A signed current is unnecessary if the channel weights are known. | Yes. Equality at fixed finite weights makes phase observable in this model. One squared sum with unknown components cannot reconstruct the local phase. | Retain Major. Conditional phase sensitivity survives. | pp.6–7,16 and Fig.4 |
| E-05 | The conclusion presents future applications, and a redesigned interface could couple to a different pairing class. | Yes. The stated singlet junction can give zero first harmonic everywhere for a pure triplet. No alternate coupling or twist calculation is specified. | Retain Major. The broad claim of resolving competing symmetries needs a specified working junction. | p.7 closing paragraph and p.16 spin trace |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Three metadata-only records and a partial JETP article | Recovered C-001, C-007 and C-043 in full and C-035 as an author abstract. Updated the access notes and the fixed-circuit argument. | 01, scrutiny A/B/D, ref_43, 06, citations.json, claims.json | A-01, A-03, B-06, D-01, D-04 | No |
| 2 | C-031 used the online year with issue pages. C-043 used variant English wording and initials. | Used the 2018 issue date and the JETP translation’s title and initials. For C-007 standardized the surname transliteration. | 01, ref_43, 06, citations.json | B-06, D-04, E-03 | No |
| 3 | Several opening fragments gave only the topic. The E-04 description could imply that junction design fixes the phase in advance. | Selected passages on actual findings and clarified which phase information follows from the geometry. | 01, scrutiny E, citations.json | E-04 and background comparisons | No |
| 4 | The extraction normalized some signs and breaks. Three claim locations were broad or misplaced and one evidence pointer was off by a page. | Aligned the abstract and headline excerpt with the PDF text, narrowed A-01 and E-01, moved C-02 to p.3 and corrected the A-03 pointer. | 00, 02, scrutiny A/C/E, claims.json | A-01, A-03, C-02, E-01 | No |
| 5 | The map assessment required agreement beyond the principal features named on p.6. | Accepted the stated geometry. Kept the spatial calibration issue under D-04 and the state inference under E-03. | scrutiny D, 06, claims.json | D-06 | Yes, Partially Supported / Major to Supported / none |
| 6 | The scalar example mixed line and site values. | Labelled the illustration and repeated it within Fig.2e. The residual side peaks still constrain an energy-independent scalar. | 05, 06 | C-12, E-01, E-02 | No |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The two corrected records now point to the verified editions. No judgement depends on an obsolete record.

## 7. Outcome

Citation verification: all.  
Sources still unverified and the statements that rest on them: none. The scope of each check is in the [ledger](01_checklist_and_references.md#source-ledger). The unavailable supplement prevents assessment of A-08, A-09, B-03, D-07 and D-13. The data, code and a qualified human check remain outstanding.

Across 48 claims, 28 are Supported, 13 Partially Supported, 5 Cannot Evaluate and 2 Unsupported. There are 10 Major and 10 Minor findings. The [synthesis](06_synthesis.md) reports the eight headline assessments.
