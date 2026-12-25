# Checklist and reference triage

## A. Checklist

Techniques: low-temperature magnetotransport of antidot lattices (ad hoc items), Fourier analysis of magnetoresistance (ad hoc), Brown-Zak identification (ad hoc), tight-binding transport (ad hoc). Dropped core items: C-CONTROLS 2 (blinding/randomization, not applicable).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data available and located? | C-AVAILABILITY | whole paper |
| P-2 | Analysis (code or recipe) reproducible? | C-AVAILABILITY | FFT, fits |
| P-3 | Uncertainties stated? | C-UNCERTAINTY | ΔB, a, µ, n |
| P-4 | Uncertainties propagated and consistent? | C-UNCERTAINTY | Fig. 5 |
| P-5 | Calibration (density, field) described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | pristine regions |
| P-7 | Alternatives tested by measurement? | C-CONTROLS | §2.3 |
| P-8 | Every processing step described? | C-PROCESSING | FFT, background |
| P-9 | Raw data shown for headline features? | C-PROCESSING | Fig. 5b,c |
| P-10 | Features robust to processing choices? | C-PROCESSING | Fig. 5 |
| P-11 | Evidence in proportion to tier-3 claims? | C-EVIDENCE | §2.2, §2.3 |
| P-12 | More than one line of evidence? | C-EVIDENCE | headline claims |
| P-13 | Conclusions no stronger than results? | C-EVIDENCE | abstract, Summary |
| P-14 | Values beyond established limits? | C-EVIDENCE | λF criterion |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY | Θ list |
| P-16 | Numbers recomputable? | C-CONSISTENCY | a values, λF |
| P-17 | Figures show what the text says? | C-CONSISTENCY | Figs. 2, 3a, 6 |
| P-18 | Separate measurements show separate data? | C-CONSISTENCY | Fig. 3b |
| P-19 | Number of independent devices/regions stated? | C-STATISTICS | all |
| P-20 | Effect sizes above noise? | C-STATISTICS | higher FFT bands |
| P-21 | Analysis choices (windows, regions shown) disclosed? | C-STATISTICS | Fig. 5 |
| P-22 | Scatter in keeping with noise? | C-STATISTICS | Fig. 5a |
| P-23 | Are ripple maxima at density-independent positions (fixed φ/φ0), not only of fixed period? | ad hoc (Huber 2022; Krishna Kumar 2017) | Figs. 3c, 5 |
| P-24 | Are B-periodic periodic-orbit (Aharonov-Bohm-like) oscillations excluded? | ad hoc (Weiss 1993; Hackenbroich and von Oppen 1994) | §2.3 |
| P-25 | Are reproducible features symmetric under field reversal? | ad hoc (reciprocity practice; unverified judgement) | Figs. 2, 3c |
| P-26 | Is the FFT resolution 1/B_win adequate to separate the claimed periods? | ad hoc (unverified judgement) | Fig. 5 |
| P-27 | Is the classical-regime criterion applied as its source states it? | ad hoc (Sandner 2015) | §2.2 |

## B. Reference triage

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| 4 Sandner 2015 | basis of λF criterion; wrinkles | §2.2, 2.3 | matches | none seen | high |
| 25 Weiss 1993 | precedent for Brown-Zak in GaAs | §1, 2.3 | matches | none seen | high |
| 24 Weiss 1991 | same; identification | §1, 2.3, Summary | matches | none seen | high |
| 17 Krishna Kumar 2017 | Brown-Zak precedent | §2.3 | matches | none seen | high |
| 19 Huber 2022 | Brown-Zak with Weiss | §2.3 | not run by script; opened at publisher | none seen | high |
| 18 Barrier 2020 | identification | Summary | matches | none seen | medium |
| 41 Jessen 2019 | edge-roughness bottleneck | §2.2, Summary | matches | none seen | medium |
| 5 Power 2017 | orbit families, H1 condition | §2.2 | matches | none seen | medium |
| 36 Kac 1947 | theoretical basis of commensurability mechanism | §2.2, Summary | matches; content not read | none seen | medium |
| 29 Datseris 2019 | Kac's lemma, trapping | §1, 2.2 | matches | none seen | low |

Background, low priority (record check by script): 1–3, 6–16, 18, 20–22, 26–28, 30, 32, 34, 35, 37, 38, 40, 42–45 match (35: title differs only in wording, to be compared by hand); 23, 31, 39 not checked (DOI broken across lines in extraction); 33 lookup failed (rate limit).

Incomplete citations: none seen in the text. "Extended Data" is referred to but absent.

Uncited relevant work: D. Weiss and K. Richter's quantized-orbit interpretation is cited as [25] but not discussed as an alternative; G. Hackenbroich and F. von Oppen, "Semiclassical theory of transport in antidot lattices", arXiv:cond-mat/9410113, gives B- or 1/B-periodic periodic-orbit oscillations in antidot arrays.
