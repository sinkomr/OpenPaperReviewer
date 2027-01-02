# Checklist and reference triage

## Part A: Checklist

Core cards (none dropped). Techniques: powder/flake XRD with Rietveld, DC and AC SQUID magnetometry, heat capacity, Hall transport. Ad hoc items written for XRD, AC susceptibility, Hall.

- P-1 (C-AVAILABILITY): Are the data and analysis available? p. 13.
- P-2 (C-UNCERTAINTY): Do headline quantities carry uncertainties, carried through? p. 5-11.
- P-3 (C-CONTROLS): Are ordinary alternatives (second phase, clusters, ferrimagnetism, background) tested by measurement? p. 6-12.
- P-4 (C-PROCESSING): Are fits, antisymmetrisation and derivatives described? p. 8-11.
- P-5 (C-EVIDENCE): Do conclusions match results; is there more than one line of evidence? p. 12-13.
- P-6 (C-CONSISTENCY): Same values and units everywhere; can derived numbers be recomputed? throughout.
- P-7 (C-STATISTICS): Number of crystals; fit parameters reported; scatter consistent with the fit? p. 4, 21.
- P-8 (ad hoc, XRD; benchmark: Toby, Powder Diffraction 21, 67 (2006), doi:10.1154/1.2179804, abstract read): Is the refined model physically sensible, not only low in R?
- P-9 (ad hoc, AC susceptibility; benchmark: Topping and Blundell, arXiv:2203.00989): Is glassiness shown beyond a peak shift, and is a reentrant scenario distinguished from others?
- P-10 (ad hoc, AC dynamics; benchmark: Anand et al., arXiv:1407.5201, z nu typically 4 to 12): Are z nu, tau0 and T_SG all reported and in a physical range?
- P-11 (ad hoc, Hall; benchmark: Nagaosa et al., arXiv:0904.4154, rho_xy = R0 Hz + Rs Mz): Is the Hall signal decomposed, with rho_xx, before claims about anomalous or topological terms?

## Part B: Reference triage

Records were checked with `verify_citations.py` on all 66 entries: 64 match, [27] differs in year only as printed ("n.d.", record 2024), [56] (a book) has no identifier. [50] carries a correction notice on its record. [32] and [66] are the same paper listed twice. The title search gave [26] correctly once its DOI was supplied.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [39] | prior study of the same compound; growth recipe; XPS, antisite claim | p. 3-7 | matches | high |
| [40] | theory: structure, ground state, Weyl point | p. 3, 11-12 | matches | high |
| [26] | basis of the topological Hall / carrier density argument | p. 11-12 | matches | high |
| [38] | Mn2Bi2Te5 comparison; cited for a Mn2Sb2Te5 prediction | p. 3, 6, 10, 11 | matches | high |
| [56] | canonical spin-glass range | p. 8 | not checked (book) | medium |
| [46], [49], [50], [57], [58] | spin-glass dynamics method | p. 8-9 | match ([50] correction) | medium |
| [51] | reentrant spin-glass picture | p. 7 | matches | medium |
| [33], [42] | MnSb2Te4 disorder and glass | p. 3, 7 | match | medium |
| [63] | Mn-Sb antisite more pronounced than Mn-Bi | p. 10 | matches | medium |
| [64] | hole carriers in MnSb2Te4 | p. 11 | matches | medium |

Background, low priority, records matching: [1]-[25], [27]-[32], [34]-[37], [41], [43]-[45], [47], [48], [52]-[55], [59]-[62], [65], [66] ([7], [12] etc. not opened).

Incomplete citations: none in the text.
Uncited work a reader would expect: none beyond what is cited; Shi et al. [64] is cited for carrier type but its ferrimagnetic interpretation of Mn-Sb antisites is not discussed.
