# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped whole; C-CONTROLS item 2, blinding and randomization, is dropped as not applicable to a temperature sweep):

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available, and where? | C-AVAILABILITY 1 | all figures |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Sec. II, fits |
| P-3 | Same samples, values and units everywhere? | C-CONSISTENCY 1 | text, Figs. 2–4 |
| P-4 | Do derived numbers follow from the data given? | C-CONSISTENCY 2 | T*, trends |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 2, 3 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | c axis, Fe1.07Te, Ni-overdoped-like control |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | broadening interpretation |
| P-9 | Is evidence in proportion and are conclusions matched to results? | C-EVIDENCE 1, 3 | abstract, conclusion |
| P-10 | More than one independent line of evidence? | C-EVIDENCE 2 | headline claims |
| P-11 | Any value beyond established limits or literature? | C-EVIDENCE 4 | T*, Ts |
| P-12 | Is every processing step described, raw data shown, and result robust to choices? | C-PROCESSING 1–3 | width extraction, fits |
| P-13 | Number of samples and unit of replication? | C-STATISTICS 1 | all |
| P-14 | Effect sizes with uncertainties? | C-STATISTICS 2 | T*, amplitudes |
| P-15 | Are analysis choices (fit range, points included) disclosed? | C-STATISTICS 3 | fits |
| P-16 | Is scatter consistent with error bars? | C-STATISTICS 4 | Figs. 2–4 |
| P-17 | Uncertainty stated, carried through, calibration described? | C-UNCERTAINTY 1–3 | widths, T* |

Ad hoc items. Techniques used: neutron Larmor diffraction; Curie–Weiss analysis of a nematic/elastic response. Items were written for both.

| Id | Question | Benchmark source | Applies to |
|---|---|---|---|
| P-18 | Is the instrumental and T-independent width separated from the sample width, and how? | Lu et al., PRB 93, 134519 (arXiv:1507.04191), the FWHM analysis; verified in Phase 7 | Figs. 2–4 |
| P-19 | Is unresolved orthorhombic splitting separated from broadening near Ts? | Wang et al., Nat. Commun. 9, 3128 (arXiv:1807.05315), which states the difficulty | Figs. 2, 4 |
| P-20 | Does the fitted pole match the scale the free energy predicts (Ts^CW against T0)? | Böhmer et al., PRL 112, 047001 (arXiv:1305.3515) | T*, Fig. 3f |
| P-21 | Is the elastic channel used the right symmetry channel for each compound? | S. Li et al., PRB 79, 054503 (arXiv:0811.0195), for Fe1.07Te | Eqs. (1)–(7) |
| P-22 | Are Curie–Weiss parameters quoted with a fit-range and background test? | unverified judgement | fits |

## Part B: Reference triage

Record check: identifiers found through Crossref and checked with verify_citations.py (first author, year, identifier); volume and page matched in the lookup except [45], checked by hand. The script reports one year difference, [26] (online 2015, volume year 2016), which is not an error. No notices were reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [7] Chu 2012 (also listed as [5]) | comparison benchmark for T* | abstract-level claim, Fig. 3f | matches | none | high |
| [31] Lu 2016 | method and prior Larmor results; two-component model | Secs. I–IV | matches | none | high |
| [25] Böhmer 2014 | theoretical basis (C66 model) | Sec. IV | matches | none | high |
| [45] Liu 2025 | sole support: FeSe transport scale | Sec. III | volume and article number match the record titled "Evolution of pairing symmetry in FeSe1−xSx…" | none | high |
| [32] Wang 2018 | prior result; SC competition; fit form | Secs. I, II, III | matches | none | medium |
| [46] Li 2009 | first-order transition of Fe1.07Te | Sec. III | matches | none | medium |
| [26] Böhmer & Meingast 2016 | theory (one of several) | Sec. IV | matches (year note above) | none | low |

Background, record matched, low priority: [1]–[3], [6], [8]–[24], [27]–[30], [33]–[44]; [4] is arXiv:2607.11355, opened. [38] is cited for the growth of Ba0.83K0.17Fe2As2 crystals; its record is titled as a study of overdoped Ba0.4K0.6Fe2As2.

Placeholders: none. Refs. [5] and [7] are the same work.

Possibly expected but not cited: none that the review can name with confidence.
