# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: powder/single-crystal XRD, cross-sectional STEM, four-probe transport, STM topography with FFT analysis, STS with Dynes fitting and gap mapping. Ad hoc items are written for STM structural analysis and STS gap analysis (the headline). None for XRD, STEM or transport.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available in a usable form? | C-AVAILABILITY | p. 9 |
| P-2 | Is each processing step (FFT filtering, spectrum normalisation, Dynes fit) described with parameters? | C-PROCESSING | Figs. 2–4 |
| P-3 | Are unprocessed spectra and images shown or available for headline results? | C-PROCESSING | Figs. 2–4 |
| P-4 | Do results survive other processing or fit choices? | C-PROCESSING | Δ values, gap map |
| P-5 | Does each value carry an uncertainty with its origin? | C-UNCERTAINTY | 0.33 nm, Δ, Tc |
| P-6 | Are STM lateral and height scales and the bias/temperature calibrated? | C-UNCERTAINTY | Figs. 2–4 |
| P-7 | Is there a comparison where the effect should be absent (temperature, field)? | C-CONTROLS | STS |
| P-8 | Is each headline interpretation tested against ordinary alternatives? | C-CONTROLS | registry, relaxation, proximity |
| P-9 | Is it stated how many crystals, cleaves, areas and spectra stand behind each result? | C-STATISTICS | all |
| P-10 | Is the scatter in the data consistent with the measurement noise? | C-STATISTICS | Figs. 3, 4 |
| P-11 | Do text, captions, figures and conclusion agree in values and wording? | C-CONSISTENCY | all |
| P-12 | Can quoted numbers be recomputed from the figures and inputs? | C-CONSISTENCY | 0.33 nm, BCS estimate |
| P-13 | Are separately labelled panels distinct data? | C-CONSISTENCY | Figs. 2–4 |
| P-14 | Do conclusions go no further than the results? | C-EVIDENCE | Abstract, Conclusion |
| P-15 | Do two independent methods support each headline claim? | C-EVIDENCE | all |
| P-16 | Does any value lie beyond established limits without comment? | C-EVIDENCE | lattice constants |
| P-17 | Are surface lattice constants checked against the crystallographic subcell constants, with one stated FFT convention for square and hexagonal lattices? | ad hoc (benchmark: Meetsma et al. 1989, C-001) | p. 3–4 |
| P-18 | Are all Bragg peaks of each FFT indexed before a unit cell is assigned? | ad hoc (unverified judgement: standard crystallographic practice) | Fig. 2e |
| P-19 | Are Dynes fit parameters (Δ, Γ, temperature, background) reported and their correlation assessed? | ad hoc (unverified judgement) | p. 4 |
| P-20 | Is a null result for gap modulation given with a searched wavevector and an upper limit? | ad hoc (unverified judgement) | p. 4–5 |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Record checks by identifier lookup (verify_citations.py): all 30 listed references have an identifier; all 30 match a registry record (refs. [5] and [14] matched after restoring a hyphen lost at a line break in my text extraction). Ref. [16]'s DOI is printed with a stray trailing "、". No notice was reported by the lookup on any of them.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [14], [15], [16] | Bulk structure: the comparison behind "differs from bulk" | p. 2–4 | matches | none | high |
| [18] | Tc and anisotropy; non-centrosymmetry | p. 2, 4 | matches | none | high |
| [19], [20] | Basis of the relaxation explanation | p. 4 | matches | none | high |
| [25] | c-axis coherence length ~2 nm behind proximity argument | p. 5 | matches | none | high |
| [17] | Monolayer 1H NbS2 behaviour; previous Tc | p. 2, 4 | matches | none | medium |
| [22], [26], [27] | No CDW in bulk 2H-NbS2 | p. 5 | matches | none | medium |
| [21] | Fit formula | p. 4 | matches | none | medium |

Background, low priority: [1]–[13], [23], [24], [28]–[30] (all match, no notice found).

Incomplete or placeholder citations: none. The Dynes fit has no description beyond ref. [21].

Relevant uncited work (both found in this run):
- S. Sajan et al., arXiv:2603.05759: STM/STS on (PbS)1.13TaS2 and (SnS)1.15TaS2, with square rocksalt surface lattices, misfit moiré peaks in FFTs and proximity-type gaps in the SnS layer [C-002]. A reader would expect it because it studies the same questions on the sister compound.
- The (SnS)1.15TaS2 STS study arXiv:2509.13303 (Nature Communications, doi:10.1038/s41467-026-75677-3), which argues the SnS-layer gap is intrinsic and not proximity induced [C-009]. Both may be recent relative to this preprint.
