# Phase 1: Checklist and reference triage

## Part A: Checklist

Standard review: no user concerns, so there are no `user` items.

### Core-card items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement, p. 12 |
| P-2 | Is the analysis (XRD peak positions, Raman band fitting, b-value regression, EIS fitting) described well enough to repeat? | C-AVAILABILITY 2 | §2.2–2.3, §3.1–3.5 |
| P-3 | Does each reported quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Tables 1, 2, 4, 5, 6; b-values |
| P-4 | Are uncertainties propagated into derived quantities (a from 2θ; b from log–log fit; n, R from fit)? | C-UNCERTAINTY 2 | Table 1, Fig. 7, Table 6 |
| P-5 | Is instrument calibration described (XRD zero/height, Raman wavenumber, SCE reference, EDS standards)? | C-UNCERTAINTY 3 | §2.2–2.3 |
| P-6 | Is there a control comparison (bare Au/Cr/Si substrate CV and EIS; blank Raman/XRD of substrate)? | C-CONTROLS 1 | Fig. 1 (*) and (⋄) peaks; §3.4 substrate statement |
| P-7 | Were steps taken against expectation bias (choice of representative images, spectra, films)? | C-CONTROLS 2 | Figs. 1–4, 6, 8 |
| P-8 | Is each ordinary alternative to the headline interpretation tested by measurement (metal identity vs disorder; film thickness/area; ohmic drop; electrolyte not varied in transport)? | C-CONTROLS 3 | §3.4–3.7 |
| P-9 | Is each processing step between raw data and quoted values described (baselines, fitting, peak picking)? | C-PROCESSING 1 | Tables 1, 2, 6; Fig. 7 |
| P-10 | Are unprocessed data shown alongside processed values for the headline results? | C-PROCESSING 2 | Figs. 2, 6, 8 vs Tables 2, 6 and Fig. 7 |
| P-11 | Do the features survive reasonable changes in processing (fit model, number of Raman components, peak-current extraction)? | C-PROCESSING 3 | Tables 2, 6; Fig. 7 |
| P-12 | Is evidence for the tier-3 claim (defect-network organization and connectivity) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract; conclusions |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Structure–transport correlation |
| P-14 | Does each conclusion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; §3.6–3.7; §4 |
| P-15 | Does any value lie beyond an established limit without comment (e.g. a Raman FWHM wider than the band envelope; a CPE exponent that cannot produce the plotted phase angle)? | C-EVIDENCE 4 | Table 2, Table 6, Fig. 8 |
| P-16 | Are samples and values the same everywhere (abstract/listing, text, tables, figures, captions)? | C-CONSISTENCY 1 | Abstract vs listing; Table 5 vs Fig. 8; Table 2 vs Fig. 2; Methods vs Figs. 5–6 |
| P-17 | Can derived numbers be recomputed from the values given (orders of magnitude; lattice parameters from 2θ; b from currents; Z from fit parameters)? | C-CONSISTENCY 2 | §3.5; Tables 1, 5, 6; Fig. 7 |
| P-18 | Does each figure show what the text says, with readable axes and labels? | C-CONSISTENCY 3 | Figs. 1–8 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 1, 2, 3, 4 |
| P-20 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | All measurements; the 3-point correlation |
| P-21 | Are conclusions based on effect sizes with uncertainties, not thresholds? | C-STATISTICS 2 | "systematic", "strong correlation" |
| P-22 | Are analysis choices (which current enters Fig. 7, which scan rates kept, which Raman components tabulated) disclosed? | C-STATISTICS 3 | Fig. 7; Table 2 |
| P-23 | Does the scatter fit the measurement (e.g. Fig. 7 points about their lines)? | C-STATISTICS 4 | Fig. 7 |

No core-card item was dropped. Randomization and blinding (P-7) are rarely reported in thin-film materials work; the item is kept as a question about how representative images and spectra were chosen.

### Ad hoc items

Techniques the paper uses: XRD (lattice parameter, peak broadening), Raman (ν(CN) band position and width), SEM (morphology, cross-section thickness), EDS (atomic composition), CV (deposition CVs; scan-rate b-value analysis), EIS (equivalent-circuit fitting, CPE). Items were written for XRD, Raman, CV b-value analysis and EIS, the techniques the headline rests on. None for SEM and EDS, which carry no headline claim on their own; the core cards cover them.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-24 | XRD: is the lattice parameter refined from several reflections, with a sample-height/zero-shift correction or internal standard, and an uncertainty? | ad hoc; standard powder-diffraction practice (unverified judgement: no benchmark source reached in this run) | Table 1 |
| P-25 | XRD: is "microstrain" backed by a peak-width analysis that separates size, strain and instrumental broadening (e.g. Williamson–Hall), and are the reference positions correct for the wavelength used? | ad hoc; unverified judgement | §3.1; Fig. 1 |
| P-26 | Raman: are the band-fitting model (line shape, baseline, number of components) and the instrumental resolution stated, and does the fit reproduce the plotted spectrum? Are ν(CN) assignments made against the established interpretation of PBA cyanide spectra? | ad hoc; Kettle et al. 2011 [C-002] | Table 2; Fig. 2 |
| P-27 | CV b-value: is b fitted on true peak currents over a wide enough scan-rate range, with ohmic drop considered and an uncertainty quoted, and are b ≈ 0.5 / b ≈ 1 read as in the source method? | ad hoc; Augustyn, Simon, Dunn 2014 [C-003] (record only) | §3.4.1; Figs. 6–7 |
| P-28 | EIS: is the equivalent circuit justified, are parameter uncertainties and residuals shown, do the fitted lines match the data, and is the CPE interpreted with its known non-unique origins (distributions of film properties)? | ad hoc; Hirschorn et al. 2010 [C-001]; Brug et al. 1984 [C-004] (record only) | §3.5; Tables 5–6; Fig. 8 |

## Part B: Reference triage

Record checks were made by searching Crossref for each reference (the paper gives no DOIs) and running `verify_citations.py` on the best match. "Not found" means no record matching the cited work came back from that search; it does not prove the work does not exist. Four lookups failed with HTTP 429 (rate limiting): [14], [74], [75], [82].

### References a claim, a number, a method or the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [56] Kettle et al., J. Raman Spectrosc. 42 (2011) | Basis of the method: linewidth broadening read as a distribution of coordination environments | §3.2, p. 5 | matches (doi:10.1002/jrs.2944) | none found | high |
| [61] Córdoba-Torres et al., J. Phys. Chem. C 119 (2015) | Basis of the method: CPE exponent as descriptor | §3.2 p. 6; §3.5 p. 10 | matches (doi:10.1021/jp512063f) | none found | high |
| [62] Hirschorn et al., J. Electrochem. Soc. 157 (2010) | Basis of the method: CPE from distributed film properties | §3.2 p. 6; §3.5 p. 10 | matches (doi:10.1149/1.3499564) | none found | high |
| [78] Brug et al., J. Electroanal. Chem. 176 (1984) | Basis of the equivalent-circuit method | §3.5 p. 9 | matches | none found | medium |
| [76] Dunn, Kamath, Tarascon, Science 334 (2011) | Basis of b-value interpretation | §3.4.1 p. 9 | matches | none found | medium |
| [77] Augustyn, Simon, Dunn, Energy Environ. Sci. 7 (2014) | Basis of b-value interpretation | §3.4.1 p. 9 | matches | none found | medium |
| [79], [80] Bisquert 2000, 2002 | Warburg as distributed transport | §3.5 p. 10 | matches | none found | medium |
| [33] Marcus, Chem. Rev. 94 (1994), "Thermodynamics of ion hydration" | Theoretical basis of Eq. 2 and the desolvation argument | §1 p. 2; §3.7 p. 11 | not found (Crossref returns a different Chem. Rev. 1994 article) | n/a | high |
| [81] Nightingale 1959; [82] Okoshi 2013; [83] Woodford 2010 | Theoretical basis of Eq. 2 | §3.7 p. 11 | [81] matches; [82] lookup failed (429); [83] matches | [83]: correction on the record (doi:10.1149/1945-7111/acf346) | medium |
| [41] Garcia et al., Materials 18 (2025) 5547 | Own earlier work: KCl reference lattice parameters; K incorporation vs Fe²⁺/Fe³⁺ by XPS | §3.1 p. 4; §3.3 p. 7 | not found | n/a | medium |
| [43] Garcia et al., Micro and Nanostructures (2026) 208714 | Own earlier work: KCl reference lattice parameters | §3.1 p. 4 | matches | none found | medium |
| [19] Simonov et al., Nature 578 (2020) | Vacancies/water associated with Raman broadening and splitting | §3.2 p. 5 | matches (author list as printed differs from the record: "Michael C. Beard" not in the record's first authors; not checked further) | none found | medium |
| [57] "Boström and Goodwin, Structural complexity in Prussian blue analogues, Mater. Horiz. 9:1104–1114 (2022)" | As [19] | §3.2 p. 5; §3.4 p. 8 | mismatch: the title belongs to Cattermull, Pasta, Goodwin, Mater. Horiz. 8, 3178 (2021), which is also [18] | none found | medium |
| [60] "Song, …, Goodenough. Prussian blue analogs as battery materials. Joule 2(10):1950–1960 (2018)" | NH4+ hydrogen-bond stabilization | §3.2 p. 5; §3.4 p. 8 | mismatch: title, volume and pages are those of Hurlbutt, Wheeler, Capone, Pasta (Joule 2018), which is also [32]; the authors listed are not on that record | none found | medium |
| [73] "T. Kjeldahl et al.", J. Energy Chem. 35:56–63 (2019) | KCl gives the sharpest, fastest redox | §3.4 p. 8 | mismatch: record found has first author Phadke (with Mysyk, Anouti), dated 2020 | none found | medium |
| [74] "Y. Liu et al.", Nano-Micro Lett. 13:166 (2021) | As [73] | §3.4 p. 8 | mismatch: Crossref match has first author Xu (verify run failed with 429) | none found | low |
| [7] "Xiaoya Wu, …, Xiulei Ji. Prussian blue analogues in aqueous batteries and desalination batteries. Nano-Micro Lett. 13:155 (2021)" | Background (applications) | §1 p. 1 | mismatch: author list matches Wu et al., Nature Energy 2019 (Grotthuss proton batteries); the title is that of [74] | none found | low |
| [5] "Michele Pasta et al., Full open-framework batteries…, Nat. Commun. 3:1149 (2012)" | Lattice expansion improves kinetics (one side of the debate) | §1 p. 1–2 | mismatch: record is Nat. Commun. 5, 3007 (2014), first author Mauro Pasta | none found | low |
| [38] You, Wu, Yin, Guo, JACS 137:2615 (2015) | Zeolitic water as steric barrier | §1 p. 2 | not found | n/a | low |
| [39] Traducci et al., Chem. Mater. 32:4832 (2020) | Li+ insertion dominated by local defects and water | §1 p. 2 | not found | n/a | low |
| [50] Wang et al., Chem. Eng. Sci. 326 (2026) | Li+ hydration energy imposes desolvation barrier | §3.1 p. 4 | matches, but the work is a Li4[Fe(CN)6]-modified gel-polymer electrolyte membrane for solid-state Li batteries (title) | none found | low |
| [53] He, Powder Diffraction 18 (2003) | Weak higher-order XRD reflections from "fluorescence background arising from the use of Co Kα" | §3.1 p. 4 | matches; the title is an introduction to 2D XRD | none found | low |
| [68] Aniskevich et al., J. Power Sources 665 (2026) | Limited Li+ incorporation suppresses water co-insertion | §3.3 p. 6 | Crossref match is an SSRN preprint on hard-carbon anodes (first author Myung, 2025); journal record not confirmed | none found | low |

### Background references (low priority)

[1]–[4], [6], [8]–[18], [20]–[32], [34]–[37], [40], [42], [44]–[49], [51], [52], [54], [55], [58], [59], [63]–[67], [69]–[72], [75]. Records match except:
- [4] Feldman, Feldberg, Murray (1987): the script reported a match on doi:10.1021/j100310a027, but the Crossref title on that DOI is "An electrochemical time-of-flight experiment", not the cited title: treat as title mismatch.
- [20] Shen et al., Adv. Energy Mater. 11:2100186 (2021): not found (search returned an unrelated supporting-information record).
- [21] Rodríguez-Hernández et al. (2007): title mismatch ("An atypical coordination in hexacyanometallates…" on the record vs "An atypical magnetic behavior…" as cited).
- [25] Moritomo et al., Sci. Rep. 8:16897 (2018): not found.
- [28] Vorotyntsev, Electrochim. Acta 53 (2008): not found.
- [31] Ishizaki et al., New J. Chem. 37 (2013): not found.
- [34] Cheng et al., Adv. Funct. Mater. 27 (2017): not found.
- [42] Pohlitz and Mueller, Materials 15:7491 (2022): DOI found, but its title is "Study of Growth and Properties of Electrodeposited Sodium Iron Hexacyanoferrate…", not the cited title.
- [47] Cafun et al. (2013): Crossref title on the matched record differs from the cited title.
- [48] Takachi et al. (2013): record title "Cobalt Hexacyanoferrate as Cathode Material for Na+ Secondary Battery" vs cited "Structural and electrochemical properties of Na-rich cobalt hexacyanoferrate".
- [55] Nakamoto (book): Crossref returned a book review; book not checked.
- [75] Nakamoto et al., Nano Lett. 24 (2024): only a supporting-information record found; lookup failed (429).
- [14] lookup failed (429).

No retraction or expression of concern was found on any reference. One correction notice is on [83].

### Incomplete or placeholder citations

- No "[ref]" placeholders. All citation numbers [1]–[83] have entries.
- [18] and [57] give the same title with different authors and volumes; [32] and [60] give the same title, journal and pages with different authors.
- [20], [39], [73], [74], [75] use "et al." in place of the full author list given elsewhere.

### Relevant work not cited

None named. The checks below rest on calculation from the paper's own data rather than on outside sources, so no uncited source is put forward.
