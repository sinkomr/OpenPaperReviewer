# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: XRD, Raman, SEM/EDS, scan-rate voltammetry, EIS. Ad hoc items were written for XRD, voltammetry and EIS.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available in a form that allows the fits to be checked? | C-AVAILABILITY | p. 21 |
| P-2 | Is the analysis (fits, baselines, peak picking) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | §2, §3 |
| P-3 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | Tables 1, 2, 5, 6; Fig. 7 |
| P-4 | Are controls present (bare substrate, repeat films)? | C-CONTROLS | §2.3, §3.4 |
| P-5 | Are alternatives to "structural disorder" (metal identity, thickness, cracking) tested? | C-CONTROLS | §3.4–3.7 |
| P-6 | Do the data support tier-3 or exceptional claims? (none is tier 3) | C-EVIDENCE | — |
| P-7 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | abstract |
| P-8 | Do abstract and conclusions match results in scope? | C-EVIDENCE | abstract, §4 |
| P-9 | Are samples and values the same everywhere? | C-CONSISTENCY | text, tables, figures |
| P-10 | Can quoted numbers be recomputed from the paper? | C-CONSISTENCY | Tables 5, 6; Figs. 7, 8 |
| P-11 | Do figures show what the text says, readably? | C-CONSISTENCY | Figs. 1–8 |
| P-12 | Do separate measurements show separate data? | C-CONSISTENCY | Table 4 vs [41]; Fig. 1a vs [41] |
| P-13 | Is the number of independent films stated? | C-STATISTICS | all |
| P-14 | Is the scatter in keeping with the method (fit residuals)? | C-STATISTICS | Figs. 7, 8 |
| P-15 | Are lattice parameters refined from several reflections, and microstrain separated from size broadening (Williamson–Hall)? Benchmark: Williamson & Hall 1953, doi:10.1016/0001-6160(53)90006-6 | ad hoc (XRD) | Table 1, §3.1 |
| P-16 | Are EIS data checked for Kramers–Kronig consistency and fits shown with residuals? Benchmark: Boukamp 1995, doi:10.1149/1.2044210 | ad hoc (EIS) | §3.5 |
| P-17 | Is CPE behaviour separated from film-property distributions before being read as disorder? Benchmark: Hirschorn et al. 2010, doi:10.1149/1.3499564 | ad hoc (EIS) | Table 6 |
| P-18 | Is a b-value taken from resolved peaks, at constant film loading, with the capacitive/diffusive analysis stated? Benchmark: Wang et al. 2007, doi:10.1021/jp074464w | ad hoc (CV) | Figs. 6, 7 |

C-PROCESSING items on raw data and parameter robustness are folded into P-2.

## Part B: Reference triage

Records were checked against Crossref and OpenAlex (title query plus identifier lookup with `verify_citations.py`).

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [41] | basis of KCl comparison, lattice agreement, prior XPS result | §2.1, §3.1, §3.3 | mismatch: title differs (actual "Electrodeposited Co and Ni Hexacyanoferrates: Insights into Structure and Morphology", doi:10.3390/ma18245547) | none found | high |
| [43] | co-support of lattice agreement | §3.1 | matches (abstract read) | none found | medium |
| [42] | electrolyte affects synthesis | §1 | mismatch: title (actual "Study of Growth and Properties of Electrodeposited Sodium Iron Hexacyanoferrate Films") | none | low |
| [38] | sole support for a specific statement on zeolitic water | §1 | not found (no record at JACS 137:2615) | — | medium |
| [39] | sole support for a specific statement on Li+ barriers | §1 | not found; Chem. Mater. 32:4832 is an unrelated work | — | medium |
| [61], [62] | caveat on CPE exponent | §3.2, §3.5 | match | none | medium |
| [78] | equivalent circuit | §3.5 | matches | none | medium |
| [19], [57] | interpretation of Raman splitting and broadening | §3.2 | [19] matches; [57] mismatch (title and journal volume/page do not match; the title belongs to [18]) | none | medium |
| [60] | NH4+ hydrogen bonding, splitting | §3.2, §3.4 | mismatch: authors (the Joule 2:1950 article is Hurlbutt et al., cited again as [32]) | none | medium |
| [73] | KCl gives best kinetics | §3.4 | mismatch: authors, volume, pages, year (Phadke et al., J. Energy Chem. 40:31) | none | medium |
| [75] | LiCl kinetics | §3.4 | mismatch: authors, pages (Wi et al., Nano Lett. 24:7783) | none | medium |
| [50] | Li+ limited incorporation | §3.1 | matches (a solid polymer electrolyte study) | none | low |

Background, low priority. Records that do not match or were not found: [5] (volume/year: Nat. Commun. 3:1149 is a different Pasta et al. paper), [7] (title of Xu et al. with authors of Wu et al., Nat. Energy 4:123; NML 13:155 is an unrelated paper, C-021), [20] (not found), [21] (title differs: the record at that page is on hexagonal zinc phases; C-016), [25] (not found; Sci. Rep. 8:16897 is a study of stallion sperm), [28], [31], [33], [34] (not found as cited), [47] (no record found at the volume and page listed), [48] (title differs), [74] (authors: Xu et al., not Y. Liu; the record carries a correction, doi:10.1007/s40820-021-00715-2). All other references matched by title and first author (metadata only).

Incomplete citations: none with placeholders; several use "et al." with no full author list.

Relevant uncited work: none named.
