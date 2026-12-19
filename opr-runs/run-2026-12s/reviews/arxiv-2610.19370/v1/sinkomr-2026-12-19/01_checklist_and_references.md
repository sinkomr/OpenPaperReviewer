# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: MBE growth with RHEED and room-temperature STM; He I ARPES (maps, EDCs, second derivatives, Fermi-edge widths, temperature series); tight-binding plus RPA and mean-field modelling of a bilayer. Ad hoc items were written for ARPES at the Fermi edge and for thickness-controlled film growth, and for the modelling; they are tagged `ad hoc`. All seven core cards apply (no user concerns: standard review).

### Core-card items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is the place stated? | C-AVAILABILITY 1 | whole paper; no statement is given |
| P-2 | Is the analysis code available, or the analysis described precisely enough to repeat? | C-AVAILABILITY 2 | Figs. 2g-m, 3, S3; SI part G |
| P-3 | Does each headline quantity carry an uncertainty, with its source stated? | C-UNCERTAINTY 1 | widths ~40/~140 meV; 250 K; Fig. 3g; a = 3.57/3.54 Å |
| P-4 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | Fig. 3g W and E10%; k_F; lattice constants |
| P-5 | Is the calibration of each instrument described (reference, date, effect on result)? | C-UNCERTAINTY 3 | E_F reference, resolution, temperature reading |
| P-6 | Is there a comparison in which the claimed effect should be absent, and shown absent? | C-CONTROLS 1 | odd layers as the null; Fig. 2, 3d, S5 |
| P-7 | Were randomisation, blinding or a prefixed analysis used? | C-CONTROLS 2 | choice of EDC cuts, momentum positions, T grid |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | exciton vs CDW, subbands, mixed thickness, E_F offset |
| P-9 | Is each step from raw data to figure described (normalisation, smoothing, background, second derivative, fits)? | C-PROCESSING 1 | Figs. 2f-m, 3, S3-S6 |
| P-10 | Is unprocessed data shown next to the processed version for the headline results? | C-PROCESSING 2 | second-derivative images; 10 %/90 % points |
| P-11 | Do the features survive reasonable changes to the processing? | C-PROCESSING 3 | notch (second derivative); E10% and W definitions |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | F-01, F-02, E-02, E-04 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | ARPES only; STS (ref. 28) is background |
| P-14 | Does each conclusion in the abstract and conclusions correspond to a specific result stated no more strongly? | C-EVIDENCE 3 | abstract; Conclusions p. 10 |
| P-15 | Does any value lie beyond an established limit, and is it explained? | C-EVIDENCE 4 | intensity above E_F at 10 K; T = 250 K vs bulk |
| P-16 | Are the same samples and values given everywhere (abstract, text, figures, SI)? | C-CONSISTENCY 1 | 1L-6L lists; widths; SI captions |
| P-17 | Can quoted numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | lattice constant (S2), Fermi-function widths, k_F, m* |
| P-18 | Does each figure show what the text says, with axes and legends that allow checking? | C-CONSISTENCY 3 | Fig. 3g legend, Fig. S3, S4, S5 captions |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2k and S3a (2L EDC); Figs. 2/S4/S5 |
| P-20 | Is the number of independent samples stated for each result, with what counts as one? | C-STATISTICS 1 | one film per thickness; no repeats stated |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | W comparisons; the 250 K dip |
| P-22 | Are analysis choices (which cut, which film, which temperatures) fixed in advance or disclosed? | C-STATISTICS 3 | EDC positions "M - 0.25 Å^-1" for 2L and "M - 0.20 Å^-1" for 3L |
| P-23 | Is the scatter consistent with the stated measurement? | C-STATISTICS 4 | Fig. 3g point-to-point scatter, no error bars |

Dropped core items: none.

### Ad hoc items

Technique 1: ARPES at the Fermi edge (items P-24 to P-27). Benchmark: B1 = Damascelli, Hussain and Shen, ARPES of the cuprate superconductors (arXiv cond-mat/0208504; Rev. Mod. Phys. 75, 473 (2003)); B2 = Monney et al., Phys. Rev. B 81, 155104 (2010), a He I ARPES study of TiSe2 (ref. 25 of the paper).

- P-24 (ad hoc): Is the Fermi-Dirac factor applied to the photoemission intensity, so that intensity above E_F at 10 K is either excluded or explained? Where: Figs. 2k, m, 3c, e; theory panel 4f. Benchmark B1 (Fermi function "accounts for the fact that direct photoemission probes only the occupied electronic states"), B2.
- P-25 (ad hoc): Are the energy resolution and E_F reference (clean-metal edge, same session, same temperature) stated and shown, and is it shown that the sample Fermi level equals the reference for every film? Where: Methods p. 11; Fig. S3. Benchmark B1 (resolution is described as needing careful treatment; the analysis divides by f convoluted with the resolution), B2 (resolution better than 10 meV with the same photon energy).
- P-26 (ad hoc): Is a Fermi-edge width extracted by a method that separates the band's own line shape from resolution and temperature, for example a fit of f(E,T) convoluted with a Gaussian times a model spectrum, applied to every film? Where: W = E10% - E90%, Fig. 3g, S5h. Benchmark B1.
- P-27 (ad hoc): For a temperature series, is the sample temperature read on the sample, and is the series monotonic and repeated? Where: Figs. 3, S5, S6; Methods p. 11. Benchmark: none needed (matter of logic).

Technique 2: thickness-controlled epitaxy (items P-28 and P-29). Benchmark: B3 = Chen et al., Nano Lett. 16, 6331 (2016) (ref. 17), unverified (metadata only).

- P-28 (ad hoc): Are the area fractions of each layer number given for the film that was measured by ARPES, and is the ARPES spot (about 1 mm^2) matched to the STM statistics? Where: Fig. 1g-i, S2; Methods p. 11. Benchmark: B3 (unverified judgement).
- P-29 (ad hoc): Are substrate-induced doping and its layer dependence characterised (carrier density from k_F or Luttinger counting for every thickness)? Where: Fig. 2, Fig. 4c; Methods p. 10 (0.7 % Nb-doped SrTiO3). Benchmark: none needed (matter of logic); statement in the paper at SI p. 5 (interfacial charge transfer).

Technique 3: mean-field/RPA modelling (items P-30 to P-32). Benchmark: B4 = Monney et al., Phys. Rev. B 79, 045116 (2009) (ref. 22), whose model is compared with ARPES with fixed band parameters from earlier work.

- P-30 (ad hoc): Are model parameters fixed independently of the data they are compared with, and is the number of free parameters stated? Where: SI part G (kappa = 5, Delta_eff = 0.2 eV, Gamma = 0.2 eV, eta_c = 0.2 eV, Q). Benchmark B4.
- P-31 (ad hoc): Is the order parameter obtained self-consistently (gap equation) and its dependence on the interaction strength shown, or is it imposed? Where: SI G2-G3, Fig. S9. Benchmark B4.
- P-32 (ad hoc): Does the model include the competing orders of the real material (the CDW in the same calculation) and the photoemission intensity factor (matrix elements and Fermi function), and is it compared quantitatively with the data? Where: Fig. 4c, 4e, 4f. Benchmark B1, B4.

All ad hoc benchmarks are opened in Phase 4 or recorded as unverified; B3 is unverified.

## Part B: Reference triage

Record checks were made by DOI lookup (Crossref; a bibliographic search for each reference first found its DOI, and `verify_citations.py` then compared the record with the printed reference). Notices: no correction, expression of concern or retraction was found on any record the script returned. A first, unfiltered search wrongly attached [22], [25] and [26] to a thesis record; each was looked up again by its own DOI and then matched.

### Reading list candidates

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Monney 2009, PRB 79, 045116 | theoretical basis (BCS-like exciton condensate, spectral function); cited for "chemical potential lift" | p. 6; Fig. 2n discussion | matches | none found | high |
| [25] Monney 2010, PRB 81, 155104 | supports bulk ARPES signatures; cited for "chemical potential lift" and exciton signatures | p. 2, p. 6 | matches | none found | high |
| [27] Kogar 2017, Science 358, 1314 | supports bulk exciton condensation (M-EELS) | p. 2 | matches | none found | high |
| [28] Zhu 2023, Chin. Phys. Lett. 40, 057101 | STS evidence for electron-exciton coupling in the TiSe2 bilayer; cited for the CDW folding and as background to the parity effect | p. 2, p. 4 | matches | none found | high |
| [29] Lian 2019, PRB 100, 205423 | cited for the debate whether excitons exist in TiSe2, especially monolayer | p. 2 | matches | none found | medium |
| [17] Chen 2016, Nano Lett. 16, 6331 | basis for the thickness evolution of the VB (cited for "precisely control of the film thickness") and for 2 x 2 CDW | p. 3, p. 4 | matches | none found | medium (metadata only in this run) |
| [8] Moon 2025, Nat. Rev. Phys. 7, 388 | cited for BEC and for the discussion of E10% upturn | p. 7, p. 10 | matches | none found | low |
| [34] Kaneko 2018, PRB 97, 155131 | source of the tight-binding model | p. 8 | matches | none found | medium |
| [35], [36] Wang et al. 2024, 2023 | support for the electron-exciton damping (Gamma = 0.2 eV "reflecting the significant damping") | p. 9, p. 12; SI G4 | [36] matches; [35] not found by the Crossref lookup used (not checked by identifier) | none found | medium; by the same group as the paper, not opened |
| SI [8] Hwang 2011, PRB 84, 245441 | source of the coupled-layer dielectric function in graphene | SI p. 9 | matches | none found | medium |

Background, low priority: [1]-[4], [6], [7], [9]-[16], [18]-[21], [23], [24], [26], [30]-[33] and SI [1]-[7], [9]-[12]. Records of these were checked where an identifier could be found: all match, except the items below.

- [5] Kaneko and Ohta, J. Phys. Soc. Jpn. 94, 012001: printed year 2024, record year 2025 (volume 94 is the 2025 volume). Cosmetic.
- [32] Akhanda et al.: the lookup landed on a preprint record (2024); the published Energy & Environmental Materials record (2025) was not found by that lookup. Not checked beyond the preprint.
- [2] and [13] were found only on a second search (matching); [20] and [35] were not found by Crossref search and are marked not checked.
- [24] (Phys. Rev. B 113, 235406 (2026)) and [13] (Nature 654, 629 (2026)) are dated after the paper's earliest submission; their records exist.
- SI [9] Riekel (J. Solid State Chem. 1976) and SI [10] Bruus and Flensberg (book) have no DOI and were not checked.

### Incomplete or placeholder citations in the text

None found. One is loose: SI p. 9 gives "Ref. [8]" for the coupled-layer dielectric function, which in the SI list is a graphene Coulomb-drag paper (Hwang et al.), not a TiSe2 paper.

### Relevant work not cited

- The 2 x 2 x 2 CDW structure (cited at p. 2) implies a two-layer period; the paper does not cite or discuss thickness-parity effects in the CDW of TiSe2 thin films. The bilayer STS work (ref. 28) is cited only for the existence of electron-exciton coupling. No specific missing source is claimed.
