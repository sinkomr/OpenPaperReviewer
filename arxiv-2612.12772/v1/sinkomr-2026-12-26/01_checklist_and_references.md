# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: blinding or randomisation within C-CONTROLS 2 is kept only as a note (not usual for thin-film deposition series); C-CONSISTENCY 4 is applied to Figs. 1–7 and found nothing to flag.

Techniques that matter to the headline: XPS, FTIR, spectroscopic ellipsometry, spectrophotometry, substrate-curvature stress, XRD, AFM. Ad hoc items are written for XPS, ellipsometry, stress and XRD.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail for the main results available? | C-AVAILABILITY | p. 12, supplement |
| P-2 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY 1 | XPS fractions, n, E04, L, stress |
| P-3 | Are calibrations and references described and usable? | C-UNCERTAINTY 3 | XPS sensitivity factors, QCM, stress |
| P-4 | Is there a comparison that isolates each claimed cause from co-varying ones? | C-CONTROLS 1, 3 | ion energy versus ion flux, Ar flow, pressure |
| P-5 | Is processing described and are results robust to it? | C-PROCESSING | XPS fits, FTIR baselines, XRD, ellipsometry |
| P-6 | Does the evidence match the size of each conclusion, with independent lines? | C-EVIDENCE 1–3 | abstract, §4 |
| P-7 | Do values agree with limits and literature values, and are differences discussed? | C-EVIDENCE 4 | Eg, n |
| P-8 | Do text, tables and figures agree, and can derived numbers be recomputed? | C-CONSISTENCY 1–3 | whole paper |
| P-9 | How many independent depositions stand behind each result? | C-STATISTICS 1, 2 | Table 1 |
| P-10 | XPS: are peak-fit constraints, component assignments and quantification references stated and self-consistent? Benchmark: Major et al., J. Vac. Sci. Technol. A 38, 061203 (2020), doi:10.1116/6.0000377 (abstract read) | ad hoc | §2.2, §3.1 |
| P-11 | Ellipsometry: is the model validated against independent intensity data, and are fixed parameters tested? Benchmark: Hilfiker et al., Thin Solid Films 516, 7979 (2008), doi:10.1016/j.tsf.2008.04.060 (not opened: unverified judgement) | ad hoc | §2.3, §3.6 |
| P-12 | Stress: is Stoney applied within its conditions, is thermal stress separated, and is transfer to the application substrate addressed? Benchmark: Janssen et al., Thin Solid Films 517, 1858 (2009), doi:10.1016/j.tsf.2008.07.014 (not opened: unverified judgement) | ad hoc | §2.4, §3.5 |
| P-13 | XRD: is the phase assignment made against a full reference pattern, with other phases excluded? Benchmark: Holder and Schaak, ACS Nano 13, 7359 (2019), doi:10.1021/acsnano.9b05157 (record only: unverified judgement) | ad hoc | §3.3 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on all references with a DOI: 58 match, 1 differs in year ([6], cited 2018, record 2017). One notice: [7] Granata et al. has a published correction (doi:10.1088/1361-6382/ae85a5); it is background here.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [57] Hirsch 1980 | sole support for water shifting stress to compression | §3.5 | matches | none | high |
| [27] Grave 2014 | monoclinic under energetic growth; stress and phase | §1, §3.3 | matches | none | high |
| [51] Grave 2012 | basis of the XRD indexing | §3.3 | matches | none | high |
| [56] Ennos 1966 | sole support for usual tensile stress | §3.5 | matches | none | high |
| [50] Di 2012 | sole support for Gd(OH)CO3 band positions | §3.2 | matches | none | high |
| [55] Fujiwara 2000 | source of dEMA = 1.5σ + 0.4 nm | §3.4 | matches | none | medium |
| [33] Barreca 2007 | O 1s positions and assignment | §3.1 | matches | none | medium |
| [35] Wandelt 1985 | hydroxide assignment, etching | §3.1 | matches | none | medium |
| [24] Sahoo 2003 | literature gap and n, microstructure | §1, §3.3 | matches | none | medium |
| [25] Senthilkumar 2005 | same | §1 | matches | none | medium |
| [26] Mishra 2015 | gap, n, bulk structure | §1 | matches | none | medium |
| [59] Davis 1993 | stress scaling with flux and energy | §3.5 | matches | none | medium |
| [62] Thielsch 2002 | SiO2 stress compressive | §3.5 | matches | none | medium |
| [63] Stenzel 2009 | same | §3.5 | matches | none | medium |
| [60] Stecura 1961 | Gd2O3 thermal expansion | §3.5 | not checked (report, no DOI) | — | medium |
| [61] Okada 1984 | Si thermal expansion | §3.5 | matches | none | low |
| [34] Ramana 2011 | carbonate on air-exposed La2O3 | §3.1 | matches | none | low |
| [20] Yuan 2026 | HfO2 UV absorption | §1 | matches | none | low |
| [14] Mero 2005 | oxide band gaps | §1 | matches | none | low |

Background, low priority, record matches: [1]–[5], [8]–[13], [15]–[19], [21]–[23], [29]–[31], [36]–[44], [46]–[49], [53], [54], [58], [64]. [6] year differs. [7] has a correction. Not checked (no DOI): [28], [32], [45], [52].

**Incomplete citations in the text:** none found. MSE is referred to Table 2, which has no MSE column.

**Uncited work:** none named.
