# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (T1) constant-final-state photoelectron yield spectroscopy (CFS-YS) and HS-UPS on a 100-nm SiO₂ film, including the conversion to an absolute DOS by stitching with MAES and differentiated PYS; (T2) electron injection into the film with an ion gauge and the subsequent change in the spectra; (T3) vacuum annealing; (T4) a self-consistent Poisson/Fermi–Dirac charging simulation compared with literature contact-charging data; (T5) drop-cast particle samples. Ad hoc items were written for T1, T2 and T4. T3 and T5 get no items of their own: they are handled by the core cards (controls, statistics).

No core card was dropped. The card C-PROCESSING applies because the DOS is converted and stitched after acquisition. Nothing in the paper concerns animals or subjects, so the randomisation and blinding item (P-7) is expected to be "not applicable" or to be answered by a statement that the measurement is instrumental.

### Core cards

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement, p. 6 |
| P-2 | Is the analysis code available, or is the analysis (DOS conversion, simulation) described well enough to repeat? | C-AVAILABILITY 2 | SM pp. 1–2 |
| P-3 | Does each reported quantity (DOS values, onset energies, ΔD integrals, depth, factor 7) carry an uncertainty? | C-UNCERTAINTY 1 | Figs. 3–5 |
| P-4 | Are uncertainties carried into derived quantities (absolute DOS, trapped-electron density, simulated charge)? | C-UNCERTAINTY 2 | SM p. 2; Figs. 4, 5 |
| P-5 | Is the calibration described (energy scale, vacuum reference, photon flux, absolute DOS scale)? | C-UNCERTAINTY 3 | SM pp. 1–2 |
| P-6 | Is there a control in which the effect should be absent (e.g. unirradiated or non-annealed repeats; irradiation without charging)? | C-CONTROLS 1 | Figs. 3, 4 |
| P-7 | Were expectation-protection steps (randomisation, blinding, pre-set analysis) taken or stated as not used? | C-CONTROLS 2 | whole paper |
| P-8 | For each headline interpretation, is every ordinary alternative tested by measurement? | C-CONTROLS 3 | pp. 4–5 |
| P-9 | Is each processing step between raw data and plotted DOS described well enough to repeat? | C-PROCESSING 1 | SM p. 2, Fig. S1 |
| P-10 | Are unprocessed (yield) spectra shown or available beside the DOS? | C-PROCESSING 2 | Figs. 3, 4, S1 |
| P-11 | Do the features that claims rest on survive reasonable changes in the processing (scaling window, spline smoothing, alignment)? | C-PROCESSING 3 | SM Figs. S1, S2 |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H1, H8, H9 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each conclusion in the abstract and the last paragraph correspond to a result in the body, no more strongly stated? | C-EVIDENCE 3 | Abstract, p. 5 |
| P-15 | Does any quoted or plotted value lie beyond established limits (e.g. DOS above material density, charge densities, trap depths) without comment? | C-EVIDENCE 4 | Figs. 3–5 |
| P-16 | Are samples and values the same everywhere (abstract, text, figures, SM)? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can quoted numbers (≈10⁷ orders, "two orders", ×7, 10 nm, integrals) be recomputed from the figures? | C-CONSISTENCY 2 | pp. 4–5; Figs. 3–5 |
| P-18 | Does each figure show what the text says it shows, with axes and units that allow checking? | C-CONSISTENCY 3 | Figs. 2–5, S1–S3 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3, 4(a), 4(b), S3 |
| P-20 | Is the number of independent samples/measurements stated, with the unit of replication? | C-STATISTICS 1 | pp. 3–5 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | p. 5 (two orders of magnitude; factor 7) |
| P-22 | Are analysis choices (integration window 2–5 eV, scaling windows, which DOS used in the simulation) disclosed and justified? | C-STATISTICS 3 | p. 5; SM p. 2 |
| P-23 | Does the scatter fit the measurement (noise at low DOS, smooth curves)? | C-STATISTICS 4 | Figs. 3, 4(b), S3 |

### Ad hoc items

| Id | Technique | Question | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | T1 | Is the energy axis (binding energy from the vacuum level) established independently of sample charging and the vacuum-level shifts of an insulating film, and is a rigid shift ruled out in the charged samples? | Ref 10 (Zhu et al., Laser Photonics Rev. 18, 2301069 (2024)): charging of an irradiated insulator produces a parallel shift of the whole UPS spectrum, abstract opened (C-001) | Figs. 2, 3; p. 4 |
| P-25 | T1 | For a 100-nm oxide on p⁺ Si, is photoemission from the Si substrate (or the interface) excluded as a contributor to the signal, for example by varying film thickness or photon energy? | Ref 9 (Ohta et al., Jpn. J. Appl. Phys. 60, SAAC02): varies photon energy to change the probing depth and to see electronic states near the interface, abstract opened (C-002); Ref 19 (Ozawa et al.): probing depth of low-energy photoelectrons, record only | Fig. 3 plateau at 5.5–7.5 eV |
| P-26 | T1 | Is the absolute DOS scale derived without relying on differentiated PYS, which the same group reports can misestimate in-gap DOS? | Ref 13 (Nakazawa et al., J. Phys. Chem. C 130, 3418 (2026)): derivative PYS can misestimate in-gap DOS; abstract read through Semantic Scholar (C-003) | SM Fig. S1, S2 |
| P-27 | T2 | Is an irradiation-induced change in the spectra shown to be trapped charge rather than damage, adsorbate removal or contamination, and is the injected charge or surface potential measured? | Unverified judgement (no source opened) | Figs. 3, 4, S3 |
| P-28 | T4 | Are the simulation's free parameters (CNL, ε, DOS choice, scale factor) disclosed, and is the comparison with data tested over the range where the model is asymmetric or discriminating? | Unverified judgement (no source opened) | Fig. 5 |
| P-29 | T4 | Is the DOS input matched to the state of the surface in the experiments being reproduced (hydration, annealing, ambient exposure)? | Ref 21 (Zhuravlev, 2000): physisorbed water and silanol condensation depend on the thermal history; record only, unverified | p. 5 |

## Part B: Reference triage

Record check: the paper's reference list (27 main-text entries and 7 in the SM) was matched by Crossref. `verify_citations.py` found 28 matches among the 28 entries with a DOI (first author and year agree; the script cannot compare titles because the paper gives none). Titles of the matches were read by hand: all fit the use made of them. Ref 15 (and SM Ref 3), the TechRxiv preprint of Hoshikawa et al.: the DOI as the paper gives it (ending "/v1") has a Crossref record that matches (first author, year; Phase 7); the unversioned DOI returned not found. SM Ref 1 (Nakazawa et al., J. Appl. Phys. 135, 085301 (2024)) was rate-limited by Crossref (HTTP 429) and is recorded as `not checked`. No notice was found on any record found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 11 (Ohta 2017, Microelectron. Eng. 178, 85) | Basis of the DOS conversion (DPYS bridge); comparison/benchmark for the detection limit | p. 2, p. 4; SM p. 2, Figs. S1, S2 | matches | none found | high |
| 18 (Ishii, Masuda, Harada 1990, Surf. Sci. 239, 222) | Source of the MAES spectrum, VBM (10.3 eV) and the absolute scale | pp. 3–4; Fig. 2; SM p. 2 | matches | none found | high |
| 26 (Labadz & Lowell 1991, J. Electrostat. 26, 251) | Sole experimental benchmark for the simulation (Fig. 5a) and the 30-nm penetration limit | p. 5; Fig. 5 | matches | none found | high |
| 25 (Robertson & Falabretti 2006, J. Appl. Phys. 100, 014111) | Source of the key number CNL = 5.5 eV | p. 5 | matches | none found | high |
| 15 / SM 3 (Hoshikawa et al., TechRxiv 2026) | Theoretical basis of the simulation (CNL framework) | pp. 2–3; Fig. 1; SM p. 1 | matches (DOI with /v1) | none found | high (abstract only) |
| 13 (Nakazawa et al. 2026, J. Phys. Chem. C 130, 3418) | Supports "higher signal-to-noise" of CFS-YS and "discrepancies with UPS" | pp. 2 | matches | none found | high (bears on P-26) |
| 3 (Giordano et al. 2007, PRL 99, 136801) | Source of Si⁻ and SiO⁻ energies used to assign the 200 V increase | p. 4; Fig. 3 | matches | none found | medium |
| 21 (Zhuravlev 2000, Colloids Surf. A 173, 1) | Basis of the water-removal reading of annealing | p. 4–5 | matches | none found | medium |
| 22, 23, 24 (Thomas & Feigl 1972; Afanas'ev & Stesmans 1997; El-Sayed et al. 2013) | Reported trap energies used as comparison (Fig. 3 markers) | p. 4 | match | none found | medium |
| 20 (Fujimura et al. 2016) | CBM and VBM values | p. 4; Fig. 2 | matches | none found | medium |
| S6 (Kunikiyo et al. 2003) | Theoretical DOS of α-quartz, used as the absolute scale | SM p. 2 | matches | none found | medium |
| SM 2 (Oehzelt et al. 2014) | Basis of the simulation model | SM p. 1 | matches | none found | medium |
| 4 (Lowell & Rose-Innes 1980) | Basis of surface-states electron-transfer model | p. 2 | matches | none found | low |
| 9, 10, 12, 14, 16, 17, 19 | Methods background and literature on UPS/PYS of insulators | pp. 2–3 | match | none found | low |
| 1, 2, 5, 6, 7, 8, 27, SM 4 | Background (breakdown, CE models, Au work function, particle deposition solvent) | pp. 1–2, 5; SM p. 2 | match | none found | low |

Priority is set by how far the paper's argument leans on each source and by the state of its record. Ref 26 is high because it is the only independent data against which the simulation is tested.

### Incomplete or placeholder citations

None found. All reference numbers in the text have entries. The SM cites its own list (SM Refs 1–7); SM Ref 3 is the same preprint as Ref 15 of the main text, SM Ref 5 is Ref 18, SM Ref 7 is Ref 11.

### Relevant work not cited

None named. No specific source was identified that a reader would clearly expect and that could be opened in this run.
