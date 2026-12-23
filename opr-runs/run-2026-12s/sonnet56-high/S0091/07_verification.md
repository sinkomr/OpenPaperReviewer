# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Kelley et al., Nat. Mater. 22, 1144 (2023), preprint | full_text | error | unsupported | cited for tip-induced deformation, thermal effects and topography, which it does not study; C-01 and G-07 statements removed or reworded, C-10, D-02, F-05 and I-6 narrowed to PFM response and surface electrochemistry |
| C-009 | Varela et al., Phys. Rev. B 79, 085117 (2009) | metadata | could not open | none | kept as unverified; no verdict rests on it |
| C-010 | Shao et al., Nano Lett. 24, 1231 (2024) | metadata | could not open | none | kept as unverified; nothing is said about its content |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-011, C-012, C-013 (10 sources).

C-012 (publisher correction of the paper's reference 14) and C-013 (the paper's reference 35) were cited in phases 1 and 6 without an entry; both were opened and added. The record lookup on `citations.json` gave 13 matches out of 13, and the preprint identifiers used to read C-002, C-003, C-006, C-007 and C-008 also matched. Preprint or accepted-manuscript texts downloaded earlier in the run were searched for each recorded quotation; C-001, C-005, C-012 and C-013 were opened at the publisher or the U.S. Department of Energy repository in this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, I-2 | +6.8 %, +2.0 nm; Δδ = 0.1 gives −0.4 nm | 6.8 %, 2.03 nm, 0.41 nm | (410 − 384)/384; × 30 nm; × 0.1/0.5 | yes |
| F-02 | YHO would need to swell by > 20 % | 24 % or more | (2.0 + 0.4) nm / 10 nm | yes |
| F-06, I-3 | 1.3 × 10⁷ O atoms, 4 pC, 80 µs | 1.30 × 10⁷, 4.2 pC, 83 µs | 300 × 20 nm × (30 nm × 52 + 10 nm × 61 O/nm³); 2e per O; ÷ 50 nA | yes |
| F-06, I-3 | 12–370 times (2.5–74 for 100 nm) | 12–360 (2.4–72) | 50 nA × 1–30 ms ÷ 4.2 pC | yes, within rounding |
| F-06 | 0.3 µm streak, 20 nm width | streaks mostly 0.2–0.5 µm on a 5 µm image | 600 dpi crop of Fig. 2K, 1 µm scale bar | yes |
| E-07, E-08, F-01 | pristine 2.78 (SD 0.09), scanned 2.39 (0.27; 0.09 without R2) | same | means and sample SDs of the nine points read from Fig. 5D | yes |
| E-10, F-04 | leaky pristine 2.42 (0.27), scanned 2.56 (0.28) | same | six points of Fig. 5G | yes |
| E-09 | peak about 3.945 Å; XRD c = 3.857 Å | peak about 3.94 Å; 3.857 Å | Fig. 5F crop; 1.5406 / (2 sin 11.52°) | yes |
| G-04 | 69–100 %; p = 0.18, 0.011, 1 × 10⁻⁵ | 69.2 %; 0.183, 0.0108, 1.1 × 10⁻⁵ | 0.025^(1/10); hypergeometric: 28/153, 126/11628, 1/92378 | yes |
| A-03 | 29.80° gives 3.00 Å; 30.5° gives 2.93 Å | 2.996, 2.929 Å | 1.5406 / (2 sin θ) | yes |
| D-03 | rise of about 40 % after scan 4 | 42 % | (2.92 − 2.05)/2.05 | yes |
| B-02 | 0.12–3 nC, 5–120 ns | 0.12–3.0 nC, 4.8–120 ns | 17 µC/cm² × disc area (30, 150 µm); ÷ 25 mA | yes |
| D-01, E-02 | +2.8 nm in Fig. S6 | 2.80 nm | 36.45 − 33.65 | yes |
| F-02, E-02 (added) | YHO about 9.3 and 9.5 nm; below it about 25.6 and 27.3 nm | — | averaged column profiles of the embedded S6 image, 0.331 nm per pixel from the labelled 33.65 nm arrow and the 20 nm bar | new, ±0.5 nm |
| C-09 (added) | Fig. 3I ferroelectric points 5–9 about 1.48, 1.50, 1.58, 1.85, 1.70 Å | 3H scans 7–11: 1.49, 1.52, 1.58, 1.86, 1.69 Å | 600 dpi crops of Fig. 3H and 3I; 3H scans 5–9 are 1.35, 1.41, 1.49, 1.52, 1.58 Å | contradicts the review's "equal scan numbers" |

Plot values behind Critical and Major findings (Figs. 2K, 4B, 5D, S6) were re-read from crops of `paper.pdf` at 300 dpi or more, or from the embedded image; no reading differed beyond the stated tolerance except the Fig. 3I point above.

## 3. Quotations

All 57 claim texts were matched against the paper's text by `build_claims.py`: 57 exact. Other quoted phrases in the blocks and synthesis were compared by hand with the text and are verbatim. Page locations were checked against a page-by-page text extraction. Several were one page out and were corrected (PDF page numbers): B-01, B-02 (p. 5); D-01, D-03 (p. 7); D-04 (p. 9); F-01, F-02, F-08 (p. 11); G-01, G-02, G-03 (p. 12), with the same pages where the blocks, synthesis, methods and extraction repeat them.

## 4. Consistency

After the corrections, `build_claims.py` reports no difference between blocks, registry and `claims.json`, and the validator compares the synthesis table with them. No claim had differed before the corrections. One verdict changed: C-09.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (Critical) | "Manifested" means the rise accompanies the oxidation and may come from the interface or from YHO taking vacancies | partly | answered with evidence: Fig. 6B draws LSMO itself thickening as δ falls; the YHO layer in Fig. S6 does not thicken | — |
| F-06 (Critical) | The paper says the reaction electrons "contribute", not that they are all the current; the estimate depends on an unstated scan rate | scan rate yes, wording no | answered in the block: the estimate does not exclude a small share, but no measurement identifies any; the abstract's "produces leakage" is the stronger statement | — |
| G-02 (Critical) | The "ferroelectric sample" of Figs. 4 and 5 may be the optimized film; 100 % yield indicates better stoichiometry | no | answered: no data are identified as from that film, and the optimization is presented as following from those figures (p. 12; Fig. 6F) | — |
| G-06 (Critical) | No leaky capacitor among ten shows the pathway is suppressed | partly | answered: a count shows no leaky capacitor was seen, not which process was removed | — |
| C-05 (Major) | "Transient" refers to the local current during scanning (pp. 6, 12) | yes | none | — |
| C-10 (Major) | The region next to a leaky electrode stands for the device (p. 6) | yes | none | — |
| D-02 (Major) | The scanned region of a ferroelectric film stands for a waking device | yes | none | — |
| D-08 (Major) | The sentence is hedged ("suggest") | yes: the end-state comparison is granted | none; the link is still not traced | — |
| E-04 (Major) | A cavity under a domed film is the usual sign of gas | yes | none | — |
| E-07 (Major) | Text and figure agree that the ratio falls, so only numbers need correcting | partly | answered: the plotted spreads widen where the text's narrow, which bears on "homogeneous"; stays Major | — |
| F-01 (Major) | Eight of nine scanned points are uniform and lower | yes (E-08) | none; one lamella | — |
| F-03 (Major) | The abstract's migration is the later to-and-fro exchange during switching (p. 12) | no | reading added; "inconsistently" softened to "not clearly"; stays Major because oxygen in YHO is not measured | — |
| F-04 (Major) | The leaky spread far exceeds the error bars (Fig. 5G) | yes (E-10) | none; one specimen of each kind | — |
| F-05 (Major) | The largest roughening is at +9 V, the sign the reaction needs | no | added to the block and synthesis; stays Major because no product is detected and onset and later growth occur at −9 V | — |
| F-09 (Major) | It is offered as an explanation within a mechanism, shown in Fig. 6C | yes | none; no device is linked to its LSMO | — |
| G-01 (Major) | The Methods give the recipe (p. 13) | yes | none; no baseline or series | — |
| G-04 (Major) | Ten of ten is far better than the leaky film | yes | none; one film | — |
| G-05 (Major) | Ten ferroelectric capacitors show the phase was kept | no | answered in the block: presence is not absence of change | — |
| G-07 (Major) | The topographic contrast alone shows the method works | yes | none | — |

No severity of a Critical or Major finding was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-006 cited for results it does not report | removed or reworded; status corrected | 03 C, D, F, G; 05; 06; citations.json | C-01, C-10, D-02, F-05, G-07 | no |
| 2 | Review said Fig. 3I plots equal scan numbers and compares unequal voltages; its ferroelectric points are 3H scans 1–4 and 7–11 | block rewritten; the renumbering reported; minor-point list, appendix and extraction updated | 00, 03 C, 05, 06 | C-09 | yes: Partially Supported (Minor) to Supported |
| 3 | Page numbers one out | corrected | 00, 01, 02, 03 B, D, F, G, 04 ref_25 and ref_34, 05 | B-01, B-02, D-01–D-04, F-01–F-03, F-08, F-09, G-01–G-06, G-09 | no |
| 4 | "The added thickness is in the dark layer" was asserted without a layer-by-layer reading | S6 layers measured; statement narrowed to "below the YHO, where the dark layer appears" | 03 E, F; 05; 06 | E-02, F-02 | no |
| 5 | Defence-pass points missing (F-02 schematic, F-03 two-step reading, F-05 +9 V, F-06 "contribute", G-02, G-05, G-06, E-07) | added | 03 E, F, G; 06 | those named | no |
| 6 | "No measurement of the optimized film" although a device count is reported | "nothing but a device count" | 06 | G-02, G-06 | no |
| 7 | Fig. 1A scan range misworded; C-002's as-grown value is for Nb-doped SrTiO3 | reworded | 03 A, E | A-01, E-09 | no |
| 8 | Two cited sources lacked entries; publisher correction said to be unreached | C-012 and C-013 added; content of the correction stated | 01, 06, citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-006 remains only for what it reports.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-009 (Varela et al.): that it is the procedure the paper names for the L3/L2 ratio. E-07 rests on the paper's own figure against its text, not on this source.
- C-010 (Shao et al., Nano Lett.): that the paper cites it for oxygen exchange. The review states nothing about its content; support for exchange is taken from C-002 and C-011.

Journal versions behind C-002, C-003, C-006 and C-008 were not read.
