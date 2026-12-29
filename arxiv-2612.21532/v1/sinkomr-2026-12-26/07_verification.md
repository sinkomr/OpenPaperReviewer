# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the draft, not the reasoning that produced it)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Wölfle et al. (2010) | abstract | error (one use, in D-02) | unsupported | Patched: D-02 said the source relates the width to about 2 T_K (34 meV). It states a width of order T_K; its T_K = 130 K example gives about 20 meV. Other uses hold. Marked corrected. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-012 (11 sources).

Records: verify_citations.py reported 12 matches; for C-009 and C-010 the titles contain markup and were compared by hand. Quotations: matched mechanically against the downloaded texts for all but C-004 (line breaks and symbols; checked by eye in arXiv:1501.03031v2) and C-009 (checked against the OpenAlex abstract, fetched again). Ref. [35] (C-002): Fig. 2 was rendered and read. It shows Yb2+ surface markers near 0.4 and 1.65 eV on the 1400 K spectrum, and the text concludes desorption "with annealing up to 1650 K". Ref. [34] (C-001): the surface-state c-f hybridization and the 5.28 Å in-plane constant were read in the text. The publisher correction to C-012 was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 2, thermal FWHM 5 K, 80 K | 1.52, 24.3 meV | 1.52, 24.3 | 3.53 × 0.0862 × T | yes |
| Topic 2, 5 K total | 2.3 (2.9) mV | 2.30 (2.88) | quadrature of 1.52 with √3 × 1 (× √2 if rms) | yes |
| D-02, width with 20 mV | 38 meV | 37.8 | numerical convolution | yes |
| C-04, Gaussian centres | -2.3, -0.6 mV | -2.3, -0.65 | pixel positions of the dashed lines, Fig. 6(b) | yes |
| 80 K slopes | -0.062, +0.071/mV | -0.063, +0.074 | straight-line fits to the PDF's vector curve | yes |
| Slope difference per unit J | 0.143, 0.099 | 0.143, 0.099 | numerical convolution | yes |
| "J at least four times that of the whole curve" | ≥ 4× | 1.4× to 5.7×, by window and kernel | windows of 4 to 17 mV; J needed 0.34 to 1.37 against 0.24 visible | no: window-dependent and assumes one kink |
| Fig. 8(b) shoulder | -0.5 to -2.75 mV | 0 to -2.5 mV | local quadratic fits to vector points | within 0.5 mV; restated |
| Fig. 8(b) flanking steps | +1.75→-1.25; -9.25→-6.0 | +1.5→-1.25; -9.5→-6.0 | same | yes |
| Fig. 8(d) scale | 10 nm bar wrong by about 3.4× | 3.35× | column period 47.6 px, bar 187 px: 2.5 nm against 0.76 nm | yes |
| Fig. 8(e) period | 0.76 nm | 0.74 nm | 64 px, 2 nm bar 172 px | yes |
| Fig. 5 unit | ħv about 4 eV nm if nm^-1 | about 4 | ΔE 0.3 eV over Δk 0.07 | yes |
| A-05 | a = 0.747 nm | 0.7467 | 0.528 × √2 | yes |
| B-06 | 0.05 nm at 4.5 eV; φ about 1.8 eV | 0.051; 1.80 | ln 3 / (2 × 0.512 √φ) | yes |

The B-04 argument was also tested without assuming a shape (05_methods.md, Topic 2). The result depends on the unstated vertical offset of the 80 K curve: with the plotted zero taken as true zero the minimum cannot be reproduced; with a baseline of the size Fig. 4(b) suggests, the misfit near the minimum is about that of other wiggles. The original reasoning (compare a needed kink with the visible one) holds only for a single-kink density of states.

## 3. Quotations

All 34 claim texts were matched by build_claims.py: 33 exact, D-04 as words only (spacing of "f -d" in the text layer; checked by eye, verbatim). The paper quotations in the D-04 and C-04 blocks ("have not been quantitatively discussed", "makes it difficult to analyze in detail the origin", "for simplicity") are verbatim. Other short quotations in the blocks were not checked one by one.

## 4. Consistency

The draft's scrutiny blocks, synthesis table and claims table agreed on inspection. After the corrections claims.json was rebuilt from the registry and blocks, and the synthesis table edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (Critical) | The abstract only says "suggesting"; the text states what is not quantified; f-d hybridization of surface states on this face is independently observed | no | verdict Unsupported → Partially Supported; severity lowered Critical → Major | Abstract ("suggesting"); Sec. III.2 ("At present, the parameters ..."); Sec. IV does not repeat the inference; Ref. [34] [C-001]. A narrower form (compatible with f-d hybridized surface states) therefore stands. Not Minor, because the Abstract still draws the inference. |
| B-04 (Major) | The curves are stacked with unstated offsets; the same surface at 80 K shows only a shallow dip; sharp structure may be noise | no | verdict Contradicted → Cannot Evaluate; severity lowered Major → Minor; confidence High → Medium | Fig. 4(a) (stacked curves, offsets not given) and Fig. 4(b) (dip of about 20%). No conclusion rests on the sharpness of the minimum; D-01 and D-02 are judged separately. |
| C-04 (Major) | Two Gaussians are a parametrisation of an asymmetric peak, as the text says; no claim of two states is made | partly | verdict Unsupported → Partially Supported; severity lowered Major → Minor; confidence High → Medium | Sec. III.2 ("two Gaussian curves were used for simplicity ..."); Sec. IV attaches no physical meaning to the two curves, so every conclusion stands with that caveat. |
| D-02 (Major) | A one-line order-of-magnitude remark that no conclusion repeats | no | severity lowered Major → Minor | Sec. III.2 is its only occurrence; Abstract and Sec. IV do not use it, and the Kondo-lattice conclusion is judged under D-01. |
| A-02 | 1 h at 1200 °C is far longer than the anneals of Ref. [35] | yes, in the block | none | — |
| C-01 | All four curves of Fig. 4(a) show structure near zero | yes: no Surface#2 decomposition is shown | none | — |
| C-03 | The raw spectra visibly change with current | yes: the narrower statement says so | none | — |
| D-01 | Co-tunneling is the expected lineshape for a Kondo insulator, and the text asks for further study (Sec. III.2, end) | yes; the Abstract and Sec. IV state it without that caveat | none | — |
| D-03 | Surface states on YbB12(001) are reported by ARPES and planar tunneling; the text asks for further study | yes, in Literature; the Summary states the assignment without the caveat | none | — |
| D-05 | Raw spectra differ visibly between α, β and γ | yes: no surface-state energy is extracted | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 claimed the 80 K curve could not have the stated conditions; "four times" was window-dependent and the argument assumed one kink and an unstated offset | Restated with both cases | group_B, 05_methods, 00_extraction, group_D (D-01), synthesis | B-04, D-01 | B-04 yes |
| 2 | D-04 rated Critical although a narrower form stands; Ref. [34]'s surface-state hybridization not used | Re-rated; narrower statement written | group_D, synthesis, ref_34, citations | D-04 | yes |
| 3 | C-04 treated a stated parametrisation as a claim of two states; "two fixed components can only imitate the motion by trading weight" ignored the changing background and widths | Re-rated; wording softened in C-03, C-04 and I-2 | group_C, synthesis | C-03, C-04 | C-04 yes |
| 4 | D-02 misdescribed Ref. [43]'s width relation | Corrected | group_D, citations, ref_43 | D-02 | no (severity lowered) |
| 5 | Digitised Fig. 8(b) values stated to ±0.3 mV | Vector values, ±0.5 mV | 00_extraction, group_C, synthesis | C-03, C-04 | no |
| 6 | Synthesis: doubled "et al."; section 2 omitted several supported claims; verification line "partial" although every listed source is confirmed or corrected | Fixed; line and run.json set to "all" | synthesis, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the table. Several were read only as abstracts or preprints (see citations.json); the abstract of Ref. [40] (C-009) does not address the 0.5 eV statement, which D-07 says. The published version of the paper was not opened.
