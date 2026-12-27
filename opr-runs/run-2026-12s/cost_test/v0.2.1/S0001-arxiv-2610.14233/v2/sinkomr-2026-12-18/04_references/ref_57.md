# Reference 57: Liu et al., npj Quantum Mater. 9, 57 (2024)

**Why it is on the reading list.** High priority in Phase 1: same Bi2Te3-buffer system / alternative (bulk or buffer) explanation for the WAL signal (claims C-01, C-02, C-06, C-07, F-01). The paper cites it for "a three-dimensional bulk contribution to WAL has also been reported in SnTe thin films [57]".

## 1. Record

Record check: matches. S. Liu, E. Zhang, Z. Li, X. Zhang, W. Liu, A. Narayan, Z. G. Chen, J. Zou, F. Xiu, "Cr doping-induced ferromagnetism in SnTe thin films", npj Quantum Materials 9, 57 (2024), https://doi.org/10.1038/s41535-024-00667-x. The title, volume, article number and year agree with the paper's reference.
Notices on the source: none found on the publisher page or in the PDF.

## 2. Access

Level reached: full text (7-page open-access PDF). The Supplementary Information (Notes 1-4, Fig. 3 HLN analysis of the SnTe WAL) was not opened. Read at: https://www.nature.com/articles/s41535-024-00667-x and the .pdf of that page.

## 3. What the source reports

- System, material or population: pure and Cr-doped SnTe films, (111)-oriented, about 30 nm thick (X-ray reflectivity), grown by MBE on mica at 400 C. No Bi2Te3 buffer, no sapphire. Hall bars of 1 x 1 mm^2. The undoped film is the one with the WAL angle study (Fig. 2b,c).
- Method: magnetoconductance at 2 K for field angles theta = 0 to 90 degrees to the film normal (Fig. 2b); subtraction of the theta = 90 degrees curve from the others (Eq. 1: Delta G(B, theta) = G(B, theta) - G(B, 90 degrees)); plot against B cos(theta); HLN fit to the subtracted curve.
- Conditions or regime: 2 K, 9 T. p-type, hole mobility 10-20 cm^2/Vs for the SnTe and Cr-doped films (text; Fig. 3e carries the carrier densities, which I could not read from the figure). The undoped film's R_xx(T) is metallic and the text says this is "similar to the other reported SnTe films grown on Bi2Te3 or BaF2".
- Main results: a large low-field cusp (WAL) in undoped SnTe. At theta = 90 degrees the magnetoconductance "does not completely vanish", which they read as a 3D bulk WAL contribution alongside a 2D part. After subtraction the 2D part collapses vs B cos(theta) within 0.2 T and the HLN fit gives alpha = 0.51 +- 0.01 ("one conductance channel"). With Cr doping the MC goes to a parabolic form (Cr 0.04) and then to WL (Cr 0.06); Curie temperature about 140 K at Cr0.17Sn0.83Te.
- Limitations its authors state: the low mobility is discussed in Supplementary Note 3 (not read). No uncertainty analysis of the 3D component is given in the main text; the 3D WAL is inferred from a single residual curve at 90 degrees and not from a 3D WAL fit.

Supporting quotation: "the MC curve behavior does not completely vanish in the entire field range, suggesting that it is not a pure 2D WAL behavior and still contributed by the 3D WAL behavior of bulk carriers" (Results, Evolution of ferromagnetism in Cr-doped SnTe films, p. 2)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Results, p. 8: "However, a three-dimensional bulk contribution to WAL has also been reported in SnTe thin films [57] and In-doped SnTe nanoplates [58]." | A bulk (3D) contribution to the WAL in SnTe thin films | C-01, C-02, C-06, C-07 (context for the surface-channel interpretation) |

## 5. Alignment

- Same system, material or population? Partly. Undoped SnTe (111) film, so the material is the same; the growth (MBE on mica at 400 C), thickness (30 nm vs nominal 50 nm), mobility (10-20 vs 15-31 cm^2/Vs) and substrate (no Bi2Te3 buffer) differ. The paper's own hole mobility is in the same range as the source's.
- Same regime (temperature, scale, geometry, dose, population)? Yes: 2 K vs 2.5 K, fields up to 9 T, similar low-mobility p-type SnTe.
- Same quantity? Yes for the sentence the paper writes: a bulk contribution to the WAL cusp. The source's alpha = 0.51 after subtracting the bulk part is a useful comparator: the paper reports 2alpha about 3.5 (alpha about 1.75) for the 100 C film without any bulk subtraction.
- Experiment or theory, and does the paper treat it as the right one? Experiment. The paper uses it as a caveat, appropriately.
- Does the source report the opposite, or a null result? No. It does something the paper does not: separate a field-angle-independent part before the HLN fit. The paper contains no field-angle data (search of paper.txt for angle, tilt, parallel, in-plane field found none), so its HLN fits have no such separation.

## 6. Citation verdict

Supports. The source reports a 3D bulk WAL contribution (inferred from the non-vanishing magnetoconductance at theta = 90 degrees) in an undoped SnTe thin film.

## 7. Consequence

No change to the citation status. For C-01, C-02, C-06 and C-07: the source shows that for a comparable SnTe thin film a field-angle-independent component exists and that, once removed, the 2D HLN alpha is 0.51 (one channel). The paper does not repeat that step and fits the total cusp, so its alpha = 1.75 (2alpha = 3.5) for the 100 C film cannot be read as a count of surface channels without it. This supports keeping C-02 and C-06 at or below Partially Supported (Unsupported for the channel-count reading) and C-07 Unsupported; the cited source does not make the paper's data "contradicted". The paper's own sentence (p. 8) already concedes the bulk contribution, so the limitation is stated by the paper, but its conclusions (abstract, p. 14) go on to ignore it.

Citation id in the citations table: C-012
