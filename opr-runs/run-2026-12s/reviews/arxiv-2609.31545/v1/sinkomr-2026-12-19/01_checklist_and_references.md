# Phase 1: Checklist and reference triage

## Part A: Checklist

Every card in `references/checklists/INDEX.md` applies to this paper (all seven apply: it reports measured and derived quantities, and shows processed data). No core-card item was dropped. There is no user concern (standard review).

### Core cards

| Item | Source | Question | Where it applies |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind the main results available, with a stated place? | whole paper; no availability statement (pp. 1–7, SM) |
| P-2 | C-AVAILABILITY 2 | Is the analysis described well enough to repeat (Ms, Ku, σ, λ extraction; DFT settings)? | Fig. 4; SM S7–S8; p. 2 DFT |
| P-3 | C-UNCERTAINTY 1 | Does each headline quantity carry an uncertainty and a stated way of obtaining it? | Ms, Ku, λ, Mr/Ms, Hc (Figs. 3, 4); DFT moments (Table I) |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried into derived quantities (Ku, σ, λ)? | Fig. 4b, 4c |
| P-5 | C-UNCERTAINTY 3 | Is calibration described (strain, thickness/volume for Ms, SQUID/MOKE)? | p. 2; SM S2, S7, S8 |
| P-6 | C-CONTROLS 1 | Is there a comparison in which the claimed effect should be absent (e.g. stoichiometric Co2FeAl film, same protocol)? | claim of unconventional response, Fig. 4a |
| P-7 | C-CONTROLS 2 | Randomisation, blinding or fixed analysis? | all measurements |
| P-8 | C-CONTROLS 3 | Is each ordinary alternative for the Ms trend tested by measurement? | Fig. 4a |
| P-9 | C-PROCESSING 1 | Are all steps from raw data to Ms, Hs, Ku, Hc described? | SM S7–S8 |
| P-10 | C-PROCESSING 2 | Is unprocessed data shown or available for the headline results? | SM Fig. S8, no raw moments |
| P-11 | C-PROCESSING 3 | Do the results survive reasonable changes in processing (substrate subtraction, Hs choice)? | Fig. 4 |
| P-12 | C-EVIDENCE 1 | Is the evidence for each tier-3 claim stronger than for a routine result? | headline claims 1, 2, 5, 7–10 |
| P-13 | C-EVIDENCE 2 | Does more than one independent measurement support each headline claim? | Ms inversion; sublattice reconfiguration |
| P-14 | C-EVIDENCE 3 | Does each conclusion match a result, stated no more strongly? | abstract; pp. 5–6 |
| P-15 | C-EVIDENCE 4 | Does any quoted value lie beyond an established limit, and is it accounted for? | Ms ≈ 1.0 × 10^6 A/m at 52 at.% Al; Ku ≈ 10^6 J/m³ |
| P-16 | C-CONSISTENCY 1 | Same samples, compositions, values and units everywhere (main text, SM, figures, model)? | Co:Fe ratio; strain type; Table I vs Fig. 5b |
| P-17 | C-CONSISTENCY 2 | Can derived numbers be recomputed from the given inputs? | σ in Fig. 4c; λ; Ku |
| P-18 | C-CONSISTENCY 3 | Does each figure show what the text says? | Fig. 2, 3a vs text on squareness; Fig. S9 vs text on DOS |
| P-19 | C-CONSISTENCY 4 | Do panels shown as separate measurements show different data? | Fig. 2 a/b, c/d zero-strain loops; Fig. S7 a/e |
| P-20 | C-STATISTICS 1 | Is the number of independent samples per result stated? | Figs. 2–4 |
| P-21 | C-STATISTICS 2 | Are conclusions based on effect sizes with uncertainties? | Ms change of −22% / +14% |
| P-22 | C-STATISTICS 3 | Are analysis choices (which loops shown, which strains) disclosed? | Figs. 2, 3b |
| P-23 | C-STATISTICS 4 | Is the scatter consistent with the measurement? | Fig. 3 (few points, no error bars), Fig. 4 |

### Techniques used by the paper, and ad hoc items

Techniques: (i) sputter deposition and EDXS composition; (ii) bending-induced strain on flexible substrates; (iii) MOKE loops and microscopy, SQUID-VSM; (iv) magnetoelastic analysis of Ku against stress; (v) DFT+U with ordered model structures; (vi) a phenomenological Landau model. Items were written for (ii)/(iii), (iv) and (v). Technique (i) and (vi) were covered by core items; no ad hoc items were written for them.

| Item | Source | Question | Where it applies |
|---|---|---|---|
| P-24 | ad hoc (bending strain). Benchmark: C-001 (bending of a Co2FeAl film on Kapton with defined radii, magnetic anisotropy by FMR) | Is the film strain determined with uncertainty (radius, substrate thickness, transfer) and is each strain state measured on the same film, or on separate films? | pp. 2–3; SM S2, Table S1 |
| P-25 | ad hoc (SQUID of thin films). Benchmark: unverified judgement (standard practice for thin-film moments: volume from measured thickness and area, background subtraction shown) | Is Ms based on a measured volume, with substrate subtraction shown, and does it fit the composition (moment per transition-metal atom against known limits)? | Fig. 4a; SM S8 |
| P-26 | ad hoc (anisotropy constant). Benchmark: unverified judgement (Ku = µ0 Ms Hk/2 from the hard-axis anisotropy field, textbook) | Does Hs from the loops shown reproduce the plotted Ku? | Fig. 4b; Figs. 2, S8; SM S7 |
| P-27 | ad hoc (magnetostriction). Benchmarks: C-001 (λ ≈ 14 × 10^-6 for Co2FeAl on Kapton; two ways of getting λ), C-002 (calculated λ for Co2XAl) | Is λ obtained from the slope of the strain-induced change of anisotropy against a stated stress (E, ν, units), with sign consistent with the easy-axis behaviour, and does it match the order of the literature values? | Fig. 4c; p. 3; SM S2, S8 |
| P-28 | ad hoc (DFT strain response). Benchmark: C-003 (DFT of strained Co2FeAl, uniform and non-uniform strain) | Is the calculated strain type and range comparable to the experiment, and are magnetic states compared by energy at each strain? | pp. 2–4; Table I; Fig. 5 |
| P-29 | ad hoc (DFT model of an amorphous film). Benchmark: unverified judgement | Is the model composition (Co:Fe, Al content, disorder) the film's, and is the result robust to U and to initial magnetic configuration? | p. 2; SM S3; Fig. S5 |

## Part B: Reference triage

Record check: the paper's reference list in the PDF has no DOIs; the source archive's `References.bib` has DOIs for 48 of 50 entries (the other two are the SM entry and one without an identifier). The record lookup (`verify_citations.py`, identifiers only) on all 48 gave: 44 match; 3 mismatch (the author-name check on "Şaşıoğlu" [40], whose diacritic is not folded; the year of Cullity [41], 2011 in the paper and 2008 in the Crossref record; and a wrong DOI in the .bib for the entry key `hirohata2020review` [45], which carries the DOI of ref. [47]; the printed reference in the PDF is J. Magn. Magn. Mater. 509, 166711, which exists); 1 not found (DOI of [9] Zhao et al., ACS Nano 12, 7167 (2018); the printed reference has no DOI and was not looked up further). None of the records carries a notice that the lookup returned.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] A. Ahmad, S. K. Srivastava, A. K. Das, J. Phys.: Condens. Matter 32, 415606 (2020) (C-003) | one of three supports for "opposite to the behavior commonly reported in Heusler alloys" and for the "conventional picture" of strain and moment | p. 1 (twice) | matches | none | high |
| [25] P. Martinez Outomuro et al., Adv. Electron. Mater. 12, e70423 (2026) (C-004) | same | p. 1 | matches | none | high |
| [26] M. Oh, Y. Kim, M. Ha, npj Spintronics 4, 3 (2026) (C-005) | same | p. 1 | matches (Crossref lists authors Oh, Kim, Ha) | none | high |
| [47] M. Gueye et al., Appl. Phys. Lett. 105, 062409 (2014) (C-001) | support for "consistent with previous reports" for λ = 4.8 × 10^-6; source of E_f and ν in the SM | p. 3 | matches | none | high |
| [48] F. Mahfouzi, G. P. Carman, N. Kioussis, Phys. Rev. B 102, 094401 (2020) (C-002) | same | p. 3 | matches | none | high |
| [30] Z. Tang et al., Appl. Phys. Lett. 105, 103504 (2014) | basis of E_ME and of σ = Eε/(1−ν²) | p. 3 | matches | none | medium |
| [41] B. D. Cullity, C. D. Graham, Introduction to Magnetic Materials (2011) | basis of E_ME | p. 3 | mismatch (year 2011 vs 2008 in the record); printed entry has no title | none | medium |
| [37]–[40] Dudarev; Nawa & Miura; Capdevila-Cortada et al.; Şaşıoğlu et al. | basis of the DFT+U scheme and the U values | p. 2 | match / diacritic mismatch | none | medium |
| [28]–[31] bending-strain approaches | method justification | p. 2 | match | none | medium |

Medium-priority references were not opened in this run; their statements are marked unverified where used.

### Background, low priority

[1]–[23] (introduction and background on flexible spintronics, Heusler alloys, inverse-Heusler Fe2CoAl), [32]–[36] (VASP, PBE), [42]–[46] (strain and hybridisation in other systems, cited for a general statement on p. 3): records match, except [45] (the .bib DOI is wrong) and [9] (DOI not found); not opened.

### Incomplete or placeholder citations

- [27] "Supplemental material," has no content in the PDF; the SM is in the arXiv source files of v1.
- [41] prints "(2011), 10.1002/9780470386323" with no authors' title in the compiled list.
- The SM cites a review by Hirohata et al. for Ku = µ0 Hs Ms/2 and Ref. [45] is the same review in the main text.

### Relevant uncited work

None named. The paper cites Gueye et al. for the closest prior experiment (bending of a Co2FeAl film on Kapton).
