# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Dropped from them: C-CONTROLS blinding/randomization (not meaningful for this kind of film study), and the "what counts as a biological replicate" sense of C-STATISTICS. There are no user concerns.

Techniques the headline rests on: XRD, Raman spectroscopy, SEM/EDS, cyclic voltammetry with scan-rate analysis, electrochemical impedance spectroscopy. Ad hoc items were written for XRD, Raman, EDS, scan-rate analysis and EIS.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or code available in a way that lets the fits be checked? | C-AVAILABILITY | Data statement |
| P-2 | Does each measured or fitted quantity carry an uncertainty, propagated into comparisons? | C-UNCERTAINTY | Tables 1–6, b values |
| P-3 | Are instrument calibrations or internal standards described (2θ zero and height, Raman shift)? | C-UNCERTAINTY | Sec. 2 |
| P-4 | Are there blanks or controls (bare Au/Cr/Si in each electrolyte; repeat films)? | C-CONTROLS | 3.4, 3.5 |
| P-5 | Are ordinary alternatives (film amount, morphology, iR drop, metal identity, beam damage) tested? | C-CONTROLS | 3.3–3.7 |
| P-6 | Is each processing step (peak fitting, circuit fitting, b-value extraction) described and shown? | C-PROCESSING | Tables 2, 6; Fig. 7 |
| P-7 | Is each conclusion backed by more than one independent measurement on the same films? | C-EVIDENCE | Abstract, Sec. 4 |
| P-8 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | Abstract, Sec. 4 |
| P-9 | Do samples, windows and values agree between text, tables, figures and captions? | C-CONSISTENCY | whole paper |
| P-10 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY | Tables 1, 5, 6; Fig. 7 |
| P-11 | Are panels presented as separate measurements different data? | C-CONSISTENCY | Figs. 1, 2, 5, 6 |
| P-12 | Are the number of independent samples and measurements stated? | C-STATISTICS | Sec. 2 |
| P-13 | XRD: are reflections indexed consistently with one cell through Bragg's law, and is the reference card drawn at one set of positions? | ad hoc (Bragg's law; logic) | Fig. 1 |
| P-14 | XRD: are statements on microstrain or crystallinity backed by fitted widths that separate size, strain and instrument? | ad hoc (unverified judgement) | 3.1 |
| P-15 | Raman: are band widths from a stated line-shape fit, with component number fixed by a rule, and consistent with the plotted envelope? | ad hoc (unverified judgement) | Table 2 |
| P-16 | EDS: do the compositions obey the stoichiometry expected of a hexacyanometallate, with light-element limits stated? | ad hoc (unverified judgement) | Table 4 |
| P-17 | Scan-rate analysis: are b values taken from resolved peaks over the stated rates, with fit quality shown? | ad hoc (definition of b in Eq. 1) | Figs. 6, 7 |
| P-18 | EIS: do the quoted circuit parameters, with their units and topology, reproduce the plotted spectra, and is a 45° guide drawn at slope 1? | ad hoc [C-013] | Table 6, Fig. 8 |
| P-19 | EIS: is a CPE exponent read with its known ambiguity (several physical origins)? | ad hoc [C-007, C-008] | 3.5 |

## Part B: Reference triage

Record checks were made against Crossref and OpenAlex (2026-12-23), by title, and by journal, volume and page where the title search failed. 83 entries.

### Entries that do not match a record as cited

| Ref | As cited | What the lookup found | Record check |
|---|---|---|---|
| [4] | Feldman et al., "An electrochemical and esr investigation of charge transport in prussian blue films", J. Phys. Chem. 91, 6558 | That volume and page: "An electrochemical time-of-flight experiment", same authors | mismatch (title) |
| [5] | Pasta et al., "Full open-framework batteries…", Nat. Commun. 3, 1149 (2012) | 3, 1149 is "A high-rate and long cycle life aqueous electrolyte battery…"; the cited title is Nat. Commun. 5, 3007 (2014) | mismatch (title or volume) |
| [7] | Wu, Hong, Shin … Ji, "Prussian blue analogues in aqueous batteries and desalination batteries", Nano-Micro Lett. 13, 155 | That title is by Xu et al., Nano-Micro Lett. 13, 166 (doi:10.1007/s40820-021-00700-9, correction issued) | mismatch (authors, article number) |
| [20] | Shen et al., "Coordinated water in prussian blue analogue cathodes…", Adv. Energy Mater. 11, 2100186 | That article number is a zinc-anode paper by Yan et al.; title not found | not found |
| [21] | Rodríguez-Hernández et al., "An atypical magnetic behavior…", J. Phys. Chem. Solids 68, 1630 | Same pages: "An atypical coordination in hexacyanometallates…" | mismatch (title) |
| [25] | Moritomo et al., "Jahn–teller effect in cobalt prussian blue analogue", Sci. Rep. 8, 16897 | Article 16897 is on stallion spermatozoa; title not found | not found |
| [28] | Vorotyntsev, "Electrochemical kinetics of insertion reactions", Electrochim. Acta 53, 5282 | Page lies inside Low and Walsh, 53, 5280–5286; title not found | not found |
| [31] | Ishizaki et al., New J. Chem. 37, 2453 | Page lies inside Najafpour et al., 37, 2448–2459; title not found | not found |
| [33] | Marcus, "Thermodynamics of ion hydration", Chem. Rev. 94, 1445 | Page lies inside Dillon, "Phosphoranides", 94, 1441–1456 | not found |
| [34] | Cheng et al., Adv. Funct. Mater. 27, 1604461 | No record at that article number; title not found | not found |
| [38] | You et al., "Insights into the roles of local structures…", J. Am. Chem. Soc. 137, 2615 | Page lies inside a protein–ligand binding paper, 137, 2608–2621; title not found | not found |
| [39] | Traducci et al., "The role of vacancies in the lithium storage mechanisms…", Chem. Mater. 32, 4832 | 32, 4832 is a negative-thermal-expansion oxide paper; title not found | not found |
| [41] | Garcia et al., "Electrodeposition and electrochemical behavior of prussian blue analogues…", Materials 18, 5547 | 18, 5547 is "Electrodeposited Co and Ni Hexacyanoferrates: Insights into Structure and Morphology" | mismatch (title) |
| [42] | Pohlitz and Müller, "Influence of electrolyte composition…", Materials 15, 7491 | 15, 7491 is "Study of Growth and Properties of Electrodeposited Sodium Iron Hexacyanoferrate Films" | mismatch (title) |
| [48] | Takachi et al., "Structural and electrochemical properties of na-rich cobalt hexacyanoferrate", Appl. Phys. Express 6, 025802 | Same article number: "Cobalt Hexacyanoferrate as Cathode Material for Na+ Secondary Battery" | mismatch (title) |
| [57] | Boström and Goodwin, "Structural complexity in Prussian blue analogues", Mater. Horiz. 9, 1104 (2022) | The title is Cattermull, Pasta and Goodwin, Mater. Horiz. 8, 3178 (2021), which is [18]; 9, 1104 is within a contents list | not found |
| [60] | Song, Wang, Lu … Goodenough, "Prussian blue analogs as battery materials", Joule 2, 1950 | That article is by Hurlbutt, Wheeler, Capone and Pasta, which is [32] | mismatch (authors) |
| [73] | Kjeldahl et al., J. Energy Chem. 35, 56 (2019) | The title is by Phadke, Mysyk and Anouti, J. Energy Chem. 40, 31 (2020) | mismatch (authors, volume, pages, year) |
| [74] | Y. Liu et al., Nano-Micro Lett. 13, 166 | Xu et al. (as under [7]) | mismatch (authors) |
| [75] | K. Nakamoto et al., Nano Lett. 24, 8290 | The title is by Wi et al., Nano Lett. 24, 7783 | mismatch (authors, pages) |

Notices: a correction is attached to the article behind [7] and [74], and to [83] (doi:10.1149/1945-7111/acf346); neither carries a claim. No retraction was found on the records looked up. Records without a lookup hit beyond those above were not checked further. Entries [17] and [59] were flagged by the lookup script for an author-name form and an online/issue year; both match on inspection.

### References that claims lean on

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [41] | basis of method; comparison for lattice values; K/XPS statement; Ni-film stress | 2.1, 3.1, 3.3 | mismatch (title) | high |
| [19] | with [57], support for Raman broadening and vacancies | 3.2 | matches | high |
| [57] | with [19], same | 3.2 | not found | high |
| [18] | disorder and vacancies hinder transport | 1 | matches | high |
| [37] | same | 1 | matches | medium |
| [35] | larger cations induce more lattice strain | 1 | matches | high |
| [38] | zeolitic water as steric barrier (sole) | 1 | not found | high |
| [39] | Li+ insertion barrier (sole) | 1 | not found | high |
| [53] | fluorescence background from Co Kα (sole) | 3.1 | matches | high |
| [61], [62] | several origins of CPE behaviour | 3.2, 3.5 | match | medium |
| [76], [77] | reading of b = 0.5 and 1 | 3.4.1 | match | medium |
| [73], [74], [71] | KCl voltammetry and coherent framework | 3.4 | [73], [74] mismatch | medium |
| [60], [36] | hydrogen bonding of NH4+ | 3.2, 3.4 | [60] mismatch | medium |
| [14] | resistive switching in PB-based films | 1 | matches | medium |
| [68], [69] | Li+ suppresses water co-insertion | 3.3 | match | medium |
| [42] | electrolyte influence on defects | 1 | mismatch (title) | medium |
| [50] | Li+ hydration and contraction | 3.1 | matches | low |
| [51], [52] | hydrogen-bond stabilization | 3.1 | match | low |

Background, low priority: all other entries; those with a mismatch are listed above.

### Other points

- No "[ref]" placeholders were found. [32] and [60] are the same article under two author lists; [18] and [57] share a title.
- Uncited work a reader would expect: none is named here.
