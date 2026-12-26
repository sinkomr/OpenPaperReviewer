# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-011 (11 sources). The mechanical record lookup first reported one mismatch, C-010 (year): the entry's identifier was the arXiv record (2011) while the reference gives the journal year (2012). The identifier is now the journal DOI, doi:10.1063/1.3692073, whose record agrees in first author, year and title. The citation itself was right. The lookup now gives 11 matches.

How each was checked: C-001 to C-006 and C-009 to C-011, the recorded quotation or statement was found in the downloaded copy of the version named in `citations.json` (C-001, C-002 and C-011 read around every statement the review attaches to them). C-007 was re-opened at PubMed Central (10% error, 20 to 70 K, up to 9 T, about 8 GHz). C-008 was not re-opened: it is read as an abstract, supports only a Supported claim, and its recorded quotation covers the statement. Several sources were read only in the relevant sections; Appendix C of the synthesis now names them.

The paper's reference list was also looked up: 46 of the 47 entries with a DOI or arXiv identifier matched in one pass, and the 47th ([51]) is C-010.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07 seam-face loss, No. 4 | 2.0 to 4.1 µΩ | 2.0 to 4.1 µΩ | 14 × (1–2)e-5 m × 6e-3 Ω / (2π² × 0.021 m) | yes; a mode-matched version with end seams gives about 4 to 8 µΩ, inside the stated factor of 2 or more |
| A-07 fraction below film | 0.21 to 0.46 | 0.21 to 0.46 | exp(−2π × 2.5/w), w = 10, 20 µm | yes; the wording about where the loss sits was wrong (correction 1) |
| A-07 substrate in place of copper (added) | about 10 to 40 µΩ | 7 to 50 µΩ depending on assumed depth of substrate | Rs = (πνµ0ρ)^0.5 = 0.16 Ω at ρ = 125 µΩ·cm; (2.0–4.1) × 27 × exp(−2πd/w), d = 2.5 to 3.2 µm | order of magnitude only |
| A-08 G and Rs of No. 1 | 389 Ω, 1.2 mΩ | 389 Ω, 1.18 mΩ | 453/(1 + 16.5/100); 389/3.3e5 | yes |
| A-08 slot faces of Ni-W | 0.07 mΩ | 0.074 mΩ | 12 × 2e-5 × 0.1/(2π² × 0.0165) | yes |
| A-08 step in the source (added) | about 1.0 mΩ | 1.00 mΩ | 389 × (1/1.8e5 − 1/3.35e5); 1.5 Ω = 0.1 × 1.0/0.07 | yes |
| C-05 Rs of No. 3; scaled film value | 103; 5.5 µΩ | 102.5; 5.54 µΩ | 359/3.5e6; 31.36 × (2.27/5.40)² | yes |
| C-05 seam loss and gap needed | 3 µΩ; 0.6 mm | 3.1 µΩ; 0.65 mm | 34 × 2e-5 × 4.5e-3/(2π² × 0.05); 20 µm × 100/3.1 | yes |
| C-06 shares | 29%, 71%, about 40% | 28.9%, 71.1%, 40% | 9.06/31.36; 446.7/1.20e7 = 37.2, (37.2 − 22.3)/37.2 | yes |
| C-07 | 0.70; 0.23; 14 mΩ | 0.70; 0.225; 14 mΩ | 359/5.1e5; 0.05 × 4.5; 0.70/0.05 | yes |
| E-02, E-03 | 4.1; 4.8; 1.7; 8.3; 7.3 | 4.13; 4.84; 1.72; 8.33; 7.34 | products of Table 4; 8.33 × (220/177)²/1.748 | yes; the reading of the split was overstated (correction 3) |
| Fig. 2a reading (C-06, B-04) | 1.20e7 ramping, 1.37e7 held | consistent | image inspected | yes |
| G-01 copper comparison (added) | about 40 times | 44 | 3.5e6/(359/4.5e-3) | yes |
| B-01 (sample) | −11 µΩ | −11.2 µΩ | 104.8 × (1/1.18e6 − 1/1.05e6) | yes |
| B-02 (sample) | about 160 µΩ | 160 µΩ | 104.8 × (1/0.29e6 − 1/0.52e6) | yes |
| C-02 (sample) | about 190 | 191 | 1.42e7/(446.7/6e-3) | yes |
| E-04 (sample) | 0.879, 0.870 | 0.879, 0.870 | (1 + 0.15²)^0.5/1.15; 1/1.15 | yes |
| D-03 (sample) | 4.7e-7 | 4.69e-7 | 1/4.05e5 − 1/5.0e5 | yes |
| Synthesis §2 band | 12 MHz | 13 MHz | 2.295 − 2.282 GHz | no (correction 5) |

## 3. Quotations

All 45 claim texts were matched by script against the plain-text extraction: 35 exact, 6 as words only (C-09, C-10, D-01, D-03, D-05, E-04), 4 not found (C-08, E-01, F-03, G-02). The ten unmatched or partly matched ones were compared by hand: they agree with the paper, the differences being hyphenation, symbols and line breaks; D-03 uses an ellipsis for omitted words. None belongs to a Major finding. Page locations of the Major claims were checked. Quotations in the source summaries were compared with the downloaded copies.

## 4. Consistency

Before this phase no verdict, severity or confidence differed between blocks, synthesis and `claims.json`. One inconsistency of designation: Phase 0 listed the scalability claim among the headline claims, but G-01 was marked not headline and was missing from the synthesis table of headline claims. G-01 is now headline; its severity (Major) is what the rubric's headline rule requires. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | Copper replaces a resistive substrate at the depth the seam field reaches; No. 4 reaches 1.4e7 with 14 seams. | no, the substrate comparison was missing | answered with evidence: the model favours the authors but is unmeasured; verdict and severity kept | — |
| A-08 | The source shows the Ni-9W substrate costs a factor of about 1.9 in Q at low field, so fields do reach it. | only in passing | verdict raised in the authors' favour from Unsupported to Partially Supported; Major kept, since gap depth as the route and the 8 T limit remain unshown and this comparison carries the claim for the backing | — |
| C-05 | The long wedges were seen to distort on cool-down, and the clamped short-wedge cavity did better. | yes | none; noted that the gap estimate is rough and the verdict rests on the missing measurement | — |
| C-06 | "Performance" means what is left once seam leakage is below film loss, or the field dependence. | yes | answered with evidence: the paper calls the 22.30 µΩ seam and test-cell losses (Methods p. 16) | — |
| C-07 | About 5% of the surface is normal metal, which a sound superconducting cavity would not have. | yes | none; added that the sweep temperature, which decides whether indium superconducts, is not stated | — |
| E-02 | The abstract names the noise temperature as well as Q, and Table 4 and Results p. 12 list every factor. | partly; the review said the abstract tied 8.3 to QL alone | wording corrected; verdict and Major kept (Fig. 5 legend generalises to conventional copper haloscopes; degraded comparator); confidence High to Medium | — |
| E-03 | All factors are stated, and volume and noise belong to the system built. | yes | none beyond correction 3 | — |
| G-01 | 1.5 L cavities at 5e5 and 3.5e6 were built and one was operated; the Discussion says validation is still needed. | partly | 3.5e6 at 1.5 L now credited; verdict and Major kept: the paper still concludes "scalable" after its caveat, and the claim is a headline claim | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said seam-face loss sits where silver and copper are the conductors; 54 to 79% of it falls on the film edge. The model's support for copper over substrate was left out. | Restated; substrate estimate added | group_A, 06 | A-07 | no |
| 2 | A-08 did not report the size of the substrate effect in the source, which its own slot estimate cannot explain. | Reported; verdict revised; model weakness stated in limits | group_A, ref_22, 06 | A-08, C-05 | A-08: Unsupported to Partially Supported |
| 3 | "Mostly not from the quality factor" depended on charging the whole filter penalty to Q; non-Q factors 4.8 against Q factors 4.1. "Abstract presents 8.3-fold as corresponding to the loaded-Q gain" omitted the noise temperature. | "About half or more"; Q part 1.7 to 4.1 | group_E, 06 | E-02, E-03 | no (E-02 confidence High to Medium) |
| 4 | "High Q shown only at 0.12 L" overlooked 3.5e6 at 1.5 L; G-01 headline designation inconsistent. | Restated; G-01 marked headline | registry, group_G, 06 | G-01 | no |
| 5 | Band given as 12 MHz. | 13 MHz | 06 | — | no |
| 6 | Ref. [21] summary said depinning frequencies "far above" 8 GHz. | "Above 8 GHz" | ref_21 | — | no |
| 7 | C-010 identifier and record year disagreed. | Journal DOI used | citations.json | — | no |
| 8 | Indium assumed superconducting at an unstated sweep temperature. | Made conditional | group_C | C-07 | no |
| 9 | "The first three items would resolve the Major findings" left out scalability; "typical of the method" overstated one study. | Items 1 to 3 and 6; "stated for this kind of measurement" | 06 | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified: none of those in the citations table. Two statements rest on recall and are marked as such where used: indium's transition temperature (C-07) and sapphire's cryogenic loss tangent (D-07); neither carries a Critical or Contradicted finding. [38] was read as an abstract only.
