# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) lock-in impedance measurement of L = Zim/(2πf) versus DC bias and temperature; (2) two-coil mutual-inductance measurement of Lk(T); (3) four-probe critical-current and resistance measurements; (4) 1D Usadel modelling of an S/N bilayer; (5) construction of I(q) by integrating Lk(I). Ad hoc items were written for techniques 1, 2 (via the Lg item) and 4, and for the comparison with earlier work that the headline rests on. Techniques 3 and 5 are covered by core cards.

Dropped from the core cards: C-CONTROLS item 2 (randomisation and blinding), which does not apply to a physical measurement on one device at a time.

### From the core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2, 3, 5, 6 available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (Lg subtraction, q(I) integration, Usadel code) described precisely enough to repeat, or the code available? | C-AVAILABILITY 2 | App. A to C |
| P-3 | Does each headline quantity (Lk,sq(0), peak Lk,sq, 50-fold ratio, I*, T*) carry an uncertainty with its origin? | C-UNCERTAINTY 1 | p. 3, Fig. 2, 3 |
| P-4 | Are the uncertainties of Lg, L(0) and L(peak) propagated into the 50-fold ratio and into q(I)? | C-UNCERTAINTY 2 | p. 2 to 3 |
| P-5 | Are the calibration of the lock-in, the current source and the thermometer described? | C-UNCERTAINTY 3 | App. A |
| P-6 | Is there a control (single NbN layer, or a strip that should not show the effect) measured alongside? | C-CONTROLS 1 | Abstract, p. 1 |
| P-7 | For the interpretation (proximity-induced I(q) plateau), is each ordinary alternative tested by measurement and not only argued? | C-CONTROLS 3 | pp. 2 to 3 |
| P-8 | Is every step from Zim to the plotted Lk,sq and q(I) described (Lg subtraction, normalisation, integration)? | C-PROCESSING 1 | p. 2, App. A, C |
| P-9 | Is unprocessed data (Zim, Zre vs I) shown or available alongside the processed Lk(I)? | C-PROCESSING 2 | Figs. 2, 3 |
| P-10 | Do the features that matter (peak height, I(q) plateau) survive reasonable changes in Lg and in the integration? | C-PROCESSING 3 | Figs. 2b, 3 |
| P-11 | Is the evidence for the tier-3 claim (50-fold, a wide margin over earlier results) stronger than for a routine result? | C-EVIDENCE 1 | Fig. 3 |
| P-12 | Does more than one independent measurement support each headline claim (device, method)? | C-EVIDENCE 2 | Figs. 2 to 6 |
| P-13 | Does each sentence of the abstract and conclusion correspond to a result of the same scope? | C-EVIDENCE 3 | Abstract, p. 4 |
| P-14 | Does any value lie beyond an established limit (e.g. Ic or I* vs theory, qmax vs qc)? | C-EVIDENCE 4 | pp. 2 to 3 |
| P-15 | Are the same samples and values given consistently (Lg ±0.1 vs ±0.2 nH; "50-fold"; Swide "about 40"; T* within 0.1 K)? | C-CONSISTENCY 1 | text, Table I |
| P-16 | Can the quoted derived numbers (ratios, qξc, Lk,sq, Λ, sensitivity 2 mK) be recomputed? | C-CONSISTENCY 2 | pp. 3 to 6 |
| P-17 | Do figures show what the text says (axes, units, labels)? | C-CONSISTENCY 3 | Figs. 1 to 6 |
| P-18 | Are separately labelled panels or curves different data? | C-CONSISTENCY 4 | Figs. 2 to 6 |
| P-19 | How many independent devices and fabrication runs stand behind each result? | C-STATISTICS 1 | Table I |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | p. 3 |
| P-21 | Are selection of the shown curves and temperatures, and the 3 K choice, disclosed? | C-STATISTICS 3 | Figs. 2, 3 |
| P-22 | Is the scatter in Fig. 3, 4 consistent with the stated noise (20 nV, 1 pH)? | C-STATISTICS 4 | Fig. 3, 4 |

### Ad hoc

| Item | Question | Source | Where |
|---|---|---|---|
| P-23 | For the lock-in method: is the ac excitation small compared with the scale on which Lk varies with I, and is the dissipative part of the impedance reported? Benchmark: the kinetic inductance is defined as the response to a *small* ac current at a given dc bias, and the full kinetic impedance has a resistive part near the depairing current [C-004]. | ad hoc (C-004) | pp. 3, 5 |
| P-24 | Is the size of the current-induced Lk change compared with earlier measured values, and with a single-layer control? Benchmarks: 28 to 31% in NbN and WSi nanowires [C-003]; 10% (NbN) and 70% (NbN/Mo) [C-002]; ≥2:1 in NbN/Al and Nb/Al bilayers [C-006, unverified]; single layers expected to reach only 1.27 Lk(0) near Ic in GL theory [C-005]. | ad hoc (C-002, C-003, C-005, C-006) | Abstract, p. 3 |
| P-25 | For the Usadel comparison: which model parameters were measured and which assumed, and how sensitive are T* and I* to them (barrier, DN/DS, NN/NS, TcN, dN, dS)? Benchmark: the plateau requires DN/DS ≳ 20 and dS above a minimal thickness, and T* shifts with dN and interface transparency [C-001]. | ad hoc (C-001) | App. B, pp. 2 to 3 |
| P-26 | Is Lg determined independently of the quantity it is subtracted from, with the two-coil and Pearl-length assumptions (film thickness ≪ λ, strip width vs Λ) satisfied? Benchmark not opened (cited [29 to 31] were not read): unverified judgement. | ad hoc (unverified judgement) | App. A, C |
| P-27 | For the application claims (detectors, TWPA, magnetometer, thermometer): is any device-level quantity (noise, loss/Q at the operating frequency, bias stability) measured? Benchmark: [C-001] discusses the gapless regime, low Q and temperature/current fluctuations as the practical limits of this concept. | ad hoc (C-001) | pp. 3 to 4 |

## Part B: Reference triage

The paper has 32 references. Only those a claim, number, method or argument leans on are listed here. Records were checked with `verify_citations.py` where an arXiv id or DOI was available (record matches for [12], [14], [18], [20], [3], [6], [31]; [1] gives a first-author mismatch that comes from how the registry splits the compound family name "Ho Eom", not an error in the paper's reference).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [20] Vodolazov, JETP Lett. 118, 769 (2023) | theoretical basis of the whole argument (plateau, I*, T*, gapless regime) | Abstract-level claim, pp. 1 to 4 | matches (arXiv:2312.08296 preprint; journal version not opened) | none found | high |
| [18] Korneeva et al., SUST 38, 075016 (2025) | comparison: earlier NbN/Mo nonlinearity | p. 1 | matches (arXiv:2504.18997) | none found | high |
| [19] Claassen, Adrian, Soulen, IEEE TAS 9, 4189 (1999) | comparison: earlier NbN/Al bilayer nonlinearity (same system) | p. 1 | metadata only, via a search-result summary of a secondary record; not opened | not checked | high (comparator for "record-breaking") |
| [21] Ustavshikov et al., J. Phys. D 53, 395301 (2020) | sole support for "Ic upturn predicted ... fingerprint" | p. 3 | not found in the arXiv listing; journal record not reached | not checked | medium (supports a tier-2 interpretive claim) |
| [15] Ustavschikov et al., SUST 34, 015004 (2021) | modifies I(q) and Lk nonlinearity in MoN/Cu | p. 1 | not found in the arXiv listing | not checked | medium |
| [12] Frasca et al., PRB 100, 054520 (2019) | supports "tens of percent" | p. 1 | matches (arXiv:1904.08596) | none found | medium |
| [14] Clem and Kogan, PRB 86, 174521 (2012) | theory of Lk divergence at depairing | p. 1 | matches (arXiv:1207.6421) | none found | medium |
| [29 to 31] Claassen 1997; Claassen 1991; Vodolazov 2018 | basis of the two-coil Lg determination | App. A | [31] matches (arXiv:1803.01169, arXiv title differs: "Peculiarities..."); [29], [30] not looked up (no identifier) | not checked | medium |
| [16] Aslamazov et al. (1986); [17] Maki (1963); [32] Kupriyanov-Lukichev (1988) | theoretical basis, standard results | pp. 1, 5 | no identifier; not checked | not checked | low |

Background (low priority): [1] to [11], [13], [22] to [28]. [1], [3], [6] checked by DOI as above; the rest have no DOI in the list and were not checked. No reference was found with a notice.

Incomplete citations in the text: none (all numbers resolve). The list holds 32 entries.

Relevant work not cited: A. Annunziata et al., Tunable superconducting nanoinductors, Nanotechnology 21, 445202 (2010) [C-005]: measured Lk(I) in single-layer NbN and Nb nanowires and compared with GL theory; a reader would expect it as the single-layer reference for current-induced Lk change. Not a deficiency in the paper's argument.
