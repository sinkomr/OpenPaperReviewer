# Phase 1: Checklist and reference triage

## Part A: Checklist

No concerns were given (standard review), so there are no `user` items. All seven core cards apply: the paper reports measured and derived quantities and processed spectra, and it is an empirical paper. No core item was dropped. Where an item is marked "not applicable" below it is closed out in Phase 5.

Techniques the paper uses: XPS quantification (Scofield factors, background subtraction); Zr 3d peak fitting; angle-resolved XPS and attenuation-based overlayer thickness; in-situ gas dosing of sputter-cleaned single-crystal surfaces; Laue orientation of single crystals. Ad hoc items were written for peak fitting, angle-resolved depth analysis and dosing/surface preparation, the three that carry the headline. None was written for Laue orientation or for crystal growth, which are background in this paper.

### Core items

| Item | Card | Question | Applies to (paper location) |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind the main results available, with where and in what form? | Data availability, p. 11 |
| P-2 | C-AVAILABILITY 2 | Is the analysis described precisely enough to repeat (fits, thickness expression)? | Sec. 2.3, pp. 3–4 |
| P-3 | C-UNCERTAINTY 1 | Does each headline quantity (O at.%, component %, BE, thickness) carry an uncertainty, with its origin stated? | Tables 1–3, Fig. 1, 3–5 |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried into derived quantities (thickness, Z2 – Z1 differences)? | Table 3, Sec. 3.4 |
| P-5 | C-UNCERTAINTY 3 | Is the calibration described (BE scale, analyser transmission, pressure gauge, exposure)? | Sec. 2.2 |
| P-6 | C-CONTROLS 1 | Is there a comparison in which the effect should be absent (replicate specimen of the same orientation, a second basal and second prism crystal)? | Sec. 3.1, Conclusions |
| P-7 | C-CONTROLS 2 | Were ordering, blinding or analysis fixed in advance (measurement order of Z1 and Z2, fit protocol)? | Sec. 2.2–2.3 |
| P-8 | C-CONTROLS 3 | For each headline interpretation, is each ordinary alternative tested by a measurement (surface preparation, contamination, roughness, sampling position)? | Sec. 3.1, 3.3, 4 |
| P-9 | C-PROCESSING 1 | Is each step from raw spectrum to quoted number described (background, line shapes, constraints, quantification)? | Sec. 2.3 |
| P-10 | C-PROCESSING 2 | Are unprocessed data shown or available alongside processed ones for the headline results (Zr 3d raw spectra at each step; O 1s)? | Fig. 2; Data availability |
| P-11 | C-PROCESSING 3 | Do the components survive reasonable changes to the fitting choices (alternative line shapes, constraints)? | Fig. 2, 3; Table 1 |
| P-12 | C-EVIDENCE 1 | For each tier-3 claim (H8, H9), is the evidence strong enough to exclude ordinary explanations? | Conclusions |
| P-13 | C-EVIDENCE 2 | Does more than one independent kind of measurement support each headline claim (O 1s vs Zr 3d; ARXPS vs attenuation; independent crystals)? | Sec. 3.1–3.4 |
| P-14 | C-EVIDENCE 3 | Does each conclusion in the abstract and the final section correspond to a result in the body, stated no more strongly? | Abstract; Conclusions |
| P-15 | C-EVIDENCE 4 | Does any quoted value lie beyond an established limit (O/Zr above what the speciation allows; oxide inventory above the delivered O dose)? | Fig. 1, 3, 5; Tables 2, 3 |
| P-16 | C-CONSISTENCY 1 | Are the same samples and values given everywhere (0 L state; Fig. 1 vs 3 vs 5; text vs tables; pressures shown)? | Whole paper |
| P-17 | C-CONSISTENCY 2 | Can the derived numbers be recomputed from the inputs (Table 3 from Table 2; O/Zr; ratios)? | Tables 2, 3 |
| P-18 | C-CONSISTENCY 3 | Does each figure show what the text says (axes, scales, 0 L points, pressures covered)? | Fig. 1–5 |
| P-19 | C-CONSISTENCY 4 | Where panels are presented as separate measurements, do they show different data? | Fig. 1, 3, 4, 5 |
| P-20 | C-STATISTICS 1 | Is the number of independent samples stated, with what counts as one? | Sec. 2.1, 3.1 |
| P-21 | C-STATISTICS 2 | Are conclusions based on effect sizes with uncertainties (Z2 – Z1 differences)? | Sec. 3.1, 3.4 |
| P-22 | C-STATISTICS 3 | Are analysis choices disclosed (which scans, exclusions, representative spectra, stopping exposure)? | Sec. 2.2–2.3 |
| P-23 | C-STATISTICS 4 | Is the scatter in the data what the measurement should give (neither larger than the stated uncertainty nor too smooth)? | Fig. 1, 3, 5 |

### Ad hoc items (technique-specific)

Each names a benchmark source. Sources were opened at abstract level only in this run unless Phase 7 says otherwise (see Appendix B).

| Item | Technique | Question | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | XPS peak fitting | Is the necessity of each fitted component shown (alternative models, residuals, fit statistics, parameter correlation) and is the physical meaning of a component justified beyond its energy? | Major et al., J. Vac. Sci. Technol. A 38, 061203 (2020), doi:10.1116/6.0000377 | Sec. 2.3; Fig. 2; Table 1 |
| P-25 | XPS peak fitting | Does the reference metal line shape include the asymmetry (and loss structure) of a metal core line, so that an intrinsic tail is not assigned to oxide components? | Doniach and Šunjić, J. Phys. C 3, 285 (1970), doi:10.1088/0022-3719/3/2/010; Major et al. 2020 | Sec. 2.3; Fig. 2a, 2c |
| P-26 | ARXPS | Is the depth model (sampling depth Λ = λ sin α, uniform films) valid at the angles used, given elastic scattering and the effective attenuation length, and are layered models fitted to the angle data to separate "homogeneous" from "layered" distributions? | Jablonski and Powell, J. Vac. Sci. Technol. A 27, 253 (2009), doi:10.1116/1.3071947 | Sec. 3.3; Fig. 4 |
| P-27 | ARXPS / overlayer thickness | Do thicknesses from the metal attenuation agree with the angle-resolved data and with a second line (O 1s/Zr 3d ratio)? | Jablonski and Powell 2009 | Sec. 2.3, 3.3, 3.4 |
| P-28 | Dosing | Is the exposure consistent with the oxygen inventory of the film (sticking coefficient ≤ 1; monolayer density), and is background-gas adsorption during acquisition small against the dose step? | Zhang et al. [6] (Zr(0001) initial oxidation, reference of the paper); Hertz–Knudsen flux, a standard result (calculation in Phase 3) | Sec. 2.2; Fig. 1, 5 |
| P-29 | Single-crystal surface preparation | Was crystalline order restored after sputtering (anneal) and verified (LEED or equivalent), and was each series started from a cleaned, ordered surface? | Bakradze et al. [12], which used alternating sputter and anneal cycles on Zr(0001) and Zr(10-10) | Sec. 2.1 |

P-28's benchmark is the paper's own reference [6] and a physical constant calculation, so it is marked unverified judgement for the Zr(0001) sticking comparison (the full text of [6] was not reached; no abstract is available through the services used).

## Part B: Reference triage

Record check by `verify_citations.py` (Crossref/arXiv lookups, run 2026-12-19) on all 24 references with a DOI: all 24 match (author, year, title). [9]'s title is not found by the script's automatic comparison; compared by hand, the record is the cited paper. [25] (Douglass, a book, no DOI) not checked. No correction, expression of concern or retraction was reported for any record by the script.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [4] Oviedo de González, García, Surf. Sci. 193 (1988) | comparison/benchmark (polycrystalline thicknesses in Table 3, headline H7); basis of the two-sub-oxide fit scheme and of "texture described qualitatively in [4]" | Sec. 2.3; 3.4; Table 3; Sec. 4 | matches | none reported | high |
| [5] Kumar, Sarma, Krummacher, Appl. Surf. Sci. 32 (1988) | basis of a method (thickness expression); sub-oxide count; stage model | Sec. 2.3; 3.4 (Fig. 5 caption); Sec. 4 | matches | none reported | high |
| [12] Bakradze, Jeurgens, Mittemeijer, J. Appl. Phys. 110 (2011) | comparison/benchmark; novelty statement | Sec. 1; Sec. 4 | matches | none reported | high |
| [14] Chiang et al., Comput. Mater. Sci. 98 (2015) | theoretical basis of the mechanism ("supported quantitatively") | Sec. 1; Sec. 4 | matches | none reported | high |
| [20] Liu, Han, Commun. Mater. 7 (2026) 137 | framing of the "open question" (sub-oxide identity; texture effect); cited four times | Sec. 1; 4 | matches | none reported | medium |
| [3] Sanz et al., Surf. Interface Anal. 10 (1987) | one of several supports (sub-oxide count; stage model; kinetics) | Sec. 1; 2.3; 4 | matches | none reported | medium |
| [11] Pemsler, J. Electrochem. Soc. 105 (1958) | sole support for one background statement | Sec. 1 | matches | none reported | medium |
| [21] Balart et al., J. Nucl. Mater. 119 (1983) | basis of crystal growth and of the crystal-quality statement | Sec. 2.1 | matches | none reported | medium |
| [17] Wei et al., J. Nucl. Mater. 571 (2022) | cited for the location of ZrO near the interface (Sec. 3.3) | Sec. 3.3; Sec. 1 | matches | none reported | medium |
| [2], [10] | sub-oxide count (one continuous; three) | Sec. 1; 2.3; 4 | matches | none reported | low (background) |
| [24] Perlovich et al., Inorg. Mater. Appl. Res. 6 (2015) | cited for a quantitative texture–oxidation correlation as future work | Sec. 3.4 | matches | none reported | low |

Background, low priority, record matches and no notice: [1], [6], [7], [8], [9], [13], [15], [16], [18], [19], [22], [23]. [25] not checked (no identifier).

**Incomplete or placeholder citations in the text:** none found. Every in-text number 1–25 has a list entry.

**Citations that appear internally inconsistent:** [3] is cited for a two-sub-oxide scheme (Sec. 2.3, p. 4) and for three discrete sub-oxides (Sec. 1, p. 2; Sec. 4, p. 9). Carried to Phase 3 (claim F-06).

**Relevant work the paper does not cite:** no specific source that I could open and name was identified.
