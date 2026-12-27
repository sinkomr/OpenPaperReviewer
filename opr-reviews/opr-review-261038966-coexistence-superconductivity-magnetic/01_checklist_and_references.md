# Phase 1: Checklist and reference triage

No sub-agent tool was available in this session, so the card selection was done by the main agent (see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- CL-SUPERCONDUCTIVITY `physics/condensed-matter/superconductivity.md` (claims SC from a resistance drop)
- CL-PHASE-TRANSITIONS `physics/condensed-matter/phase-transitions.md` (structural transition, suppression of AFM order)
- CL-EXOTIC-GROUND-STATES `physics/condensed-matter/exotic-ground-states.md` (coupling/coexistence of magnetic order and SC)
- T-HIGH-PRESSURE `physics/condensed-matter/high-pressure.md` (DAC and Paris–Edinburgh data)
- T-NEUTRON-SCATTERING `physics/condensed-matter/neutron-scattering.md`
- T-TRANSPORT `physics/condensed-matter/transport.md`
- T-XRD `physics/condensed-matter/xrd.md`
- T-CRYSTAL-GROWTH `physics/condensed-matter/crystal-growth.md`
- T-LARGE-FACILITIES `physics/methods/large-facilities.md`
- T-MODEL-FITTING `physics/methods/model-fitting.md` (Fermi-liquid fits, magnetic refinement)
- T-REPRODUCIBILITY-ACROSS-SAMPLES `physics/methods/reproducibility-across-samples.md`

Techniques without a card: **Fe Kβ x-ray emission spectroscopy (IAD analysis)**. The nearest cards (T-X-RAY-ABSORPTION, T-INELASTIC-X-RAY) do not apply. Ad hoc items P-60 to P-63 are written for it.

### Items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind main results available? | C-AVAILABILITY 1 | XES, transport (on request); CIFs and neutron deposited |
| P-2 | Is the analysis described enough to redo? | C-AVAILABILITY 2 | IAD procedure; magnetic refinement |
| P-3 | Same quantity, same value throughout? | C-CONSISTENCY 1 | ordered moment (1.3–1.5, 1.4, 1.3); S/S0 normalisation; "8 GPa" |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | % suppression; SC-range midpoints; Table S1 volumes |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Fig. 3b, Fig. 4b |
| P-6 | Separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2 vs Fig. S2 |
| P-7 | Is there a control comparison? | C-CONTROLS 1 | FeS2 reference; field dependence of SC |
| P-8 | Protection against expectation stated? | C-CONTROLS 2 | all |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | decoupling (covalency, temperature); SC (filamentary/other origin) |
| P-10 | Tier-3 claims have evidence strong enough? | C-EVIDENCE 1 | coexistence |
| P-11 | Independent lines of evidence for headlines? | C-EVIDENCE 2 | coexistence, SC |
| P-12 | Conclusions matched to results? | C-EVIDENCE 3 | abstract "80%"; "revealing that the two coexist" |
| P-13 | Values beyond established limits addressed? | C-EVIDENCE 4 | ordered moment vs local-moment bound |
| P-14 | Every processing step described? | C-PROCESSING 1 | XES normalisation/IAD; neutron background subtraction |
| P-15 | Unprocessed data shown? | C-PROCESSING 2 | Fig. 2 background-subtracted; Fig. S2 raw fits |
| P-16 | Robust to processing choices? | C-PROCESSING 3 | IAD window; magnetic refinement range |
| P-17 | Number of independent samples stated? | C-STATISTICS 1 | one loading per technique |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | moments, S/S0, Tc |
| P-19 | Analysis choices disclosed? | C-STATISTICS 3 | which pressures/curves shown |
| P-20 | Scatter consistent with error bars? | C-STATISTICS 4 | S/S0 points |
| P-21 | Uncertainty on each quantity? | C-UNCERTAINTY 1 | Tc, transport pressures, S/S0 systematics |
| P-22 | Uncertainty carried through? | C-UNCERTAINTY 2 | SC range bounds; volumes |
| P-23 | Calibration described? | C-UNCERTAINTY 3 | pressure gauges in four cells |
| P-24 | Zero resistance, not only a drop? | CL-SUPERCONDUCTIVITY 1 | Fig. 4b |
| P-25 | Shielding fraction / flux expulsion? | CL-SUPERCONDUCTIVITY 2 | none measured |
| P-26 | Bulk thermodynamic signature? | CL-SUPERCONDUCTIVITY 3 | none |
| P-27 | Tc criterion and agreement between probes? | CL-SUPERCONDUCTIVITY 4 | "onset" arrows Fig. 4b |
| P-28 | Response to field and current? | CL-SUPERCONDUCTIVITY 5 | none shown |
| P-29 | Which phase superconducts? | CL-SUPERCONDUCTIVITY 6 | impurities (e.g. Fe-excess phases) |
| P-30 | Order parameter / broken symmetry measured? | CL-PHASE-TRANSITIONS 1 | Fig. 1 extinctions; magnetic peak |
| P-31 | Transition or crossover? | CL-PHASE-TRANSITIONS 2 | "abruptly suppressed" |
| P-32 | Bulk signature / volume fraction? | CL-PHASE-TRANSITIONS 3 | magnetic order at 7.7 GPa; SC volume |
| P-33 | Evidence for order of transition? | CL-PHASE-TRANSITIONS 4 | 1 GPa structural change |
| P-34 | Width of transition / inhomogeneity? | CL-PHASE-TRANSITIONS 7 | pressure gradients |
| P-35 | Static, long-range, bulk order? | CL-EXOTIC-GROUND-STATES 1 | neutron AFM |
| P-36 | Order belongs to main phase and most of the sample? | CL-EXOTIC-GROUND-STATES 2 | coexistence vs phase separation |
| P-37 | Pressure gauge and scale? | T-HIGH-PRESSURE 1 | ruby, Pb, Au |
| P-38 | Pressure at measurement temperature? | T-HIGH-PRESSURE 3 | transport (ruby at RT only) |
| P-39 | Medium within hydrostatic limit? | T-HIGH-PRESSURE 4 | Daphne 7373 at 7–12 GPa; ethanol–methanol at low T |
| P-40 | Pressure distribution across sample? | T-HIGH-PRESSURE 5 | all cells |
| P-41 | Leads/insulation in anvil cell? | T-HIGH-PRESSURE 6 | transport |
| P-42 | Magnetic origin of scattering shown? | T-NEUTRON-SCATTERING 1 | (½ ½ 1) peak |
| P-43 | Magnetic model and alternatives? | T-NEUTRON-SCATTERING 2 | stripe model fixed |
| P-44 | How is the ordered moment normalised? | T-NEUTRON-SCATTERING 3 | one peak, fixed nuclear model |
| P-45 | Spurious scattering / background? | T-NEUTRON-SCATTERING 5 | PE press background |
| P-46 | Terminal configuration and contacts? | T-TRANSPORT 1 | four-probe DC |
| P-47 | Geometry → resistivity? | T-TRANSPORT 2 | ρ values in Fig. 4 |
| P-48 | Excitation level/heating? | T-TRANSPORT 6 | current not stated |
| P-49 | Refinement fit and model plausibility? | T-XRD 6 | Table S1 |
| P-50 | Lattice-parameter accuracy? | T-XRD 4 | comparison XRD vs neutron volumes |
| P-51 | Measured vs nominal composition? | T-CRYSTAL-GROWTH 5 | Fe:S ratio, Fe excess |
| P-52 | Which sample for each measurement? | T-CRYSTAL-GROWTH 8 | "same synthesis batch" |
| P-53 | Beam damage and dose? | T-LARGE-FACILITIES 1 | XES, XRD |
| P-54 | Background measured and subtracted? | T-LARGE-FACILITIES 4 | neutron (Fig. 2 "background subtracted") |
| P-55 | Instrument configuration reported? | T-LARGE-FACILITIES 7 | counting times, beam size |
| P-56 | Residuals and goodness of fit? | T-MODEL-FITTING 4 | Fig. S3 FL fits; Fig. S2 |
| P-57 | Fixed parameters and constraints? | T-MODEL-FITTING 6 | atomic positions fixed in magnetic refinement |
| P-58 | How many samples/runs, independent? | T-REPRODUCIBILITY 1, 2 | SC at two pressures, one run |
| P-59 | Comparison with other laboratories? | T-REPRODUCIBILITY 6 | SC pressure vs refs. 9, 11; moment vs refs. 9, 24 |
| P-60 | Is the IAD reference and normalisation stated, and S0 defined, so S/S0 is quantitative? | ad hoc; benchmark Vankó et al. 2006 [C-007] | Fig. 3b |
| P-61 | Are covalency/hybridisation changes under pressure separated from spin changes (difference-spectrum line shape, Kβ1,3 first moment)? | ad hoc; benchmark Lafuerza et al. 2020 [C-008] | D-01–D-05, F-02 |
| P-62 | Is comparing a 300 K local moment with a 10 K ordered moment justified (temperature independence shown or cited)? | ad hoc; benchmark Zheng et al. 2022 [C-006] (states this assumption with a source) | F-02 |
| P-63 | Is S/S0 placed on an absolute scale and checked against the ordered moment (ordered ≤ local)? | ad hoc; benchmark Zheng et al. 2022 [C-006] (compares ordered moment with local moment and 4 µB) | F-02, F-03 |

Benchmarks for P-60 to P-63 were reached at abstract level (C-007, C-008) and full text (C-006); P-60 and P-61 rest on abstracts only and are partly unverified judgement.

### Dropped card items

CL-PHASE-TRANSITIONS 5 (no exponents) and 6 (no quantum-critical claim made); CL-EXOTIC-GROUND-STATES 3–8 (no spin liquid, ferroelectric, density-wave or nematic claim); T-HIGH-PRESSURE 2 (no diamond Raman gauge) and 7 (no magnetisation); T-NEUTRON-SCATTERING 4 (no strongly absorbing or hydrogenous sample; medium is outside sample volume), 6–8 (no inelastic or SANS); T-TRANSPORT 3–5 (no Hall/MR); T-XRD 1–3, 5, 7, 8 (single-crystal structure work, no phase-fraction or size claims); T-CRYSTAL-GROWTH 1–4, 6, 7 (route given; not central to claims); T-LARGE-FACILITIES 2, 3, 5, 6 (folded into P-45, P-55); T-MODEL-FITTING 1–3, 5, 7, 8 (fits are minor except as covered); T-REPRODUCIBILITY 3–5, 7.

## Part B: Reference triage

Records checked with `scripts/verify_citations.py` on DOIs found via Crossref (44 references), plus doi.org for ref. 18. Output: 43 matches, 1 not found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [9] Takahashi et al., Nat. Mater. 14, 1008 (2015) | Source of a number (Tc ≈ 24 K); prior SC pressure range; comparison | Intro p. 1; p. 2, 3; Methods; SI ref. [5] | matches (doi:10.1038/nmat4351) | none found | high |
| [11] Yamauchi et al., PRL 115, 246402 (2015) | Prior SC pressure and Tc; hydrostaticity | Intro; Methods | matches (title in reference lowercased) | none found | high |
| [16] Caron et al., PRB 85, 180405(R) (2012) | Source of numbers (TN ≈ 120 K, moment 1.3–1.5 µB for BaFe2S3); "previous studies"; synthesis | Intro p. 1; p. 2; Methods | **mismatch**: the record at PRB 85, 180405 is "Orbital-selective magnetism in the spin-ladder iron selenides Ba1−xKxFe2Se3"; no work titled "Magnetic order in the iron-based spin-ladder compound BaFe2S3" was found | none found | high |
| [18] Nambu et al., PRB 92, 054520 (2015), "Orbital-selective Mott transition in the iron-based ladder compound BaFe2S3" | One of several supports for OSMP theory | Intro p. 1 | **not found**: doi:10.1103/PhysRevB.92.054520 does not resolve (doi.org 404, Crossref 404); Crossref and OpenAlex title searches return no such work | n/a | medium |
| [22] Zheng et al., Commun. Phys. 5, … (2022) | Comparison/benchmark (selenide local vs ordered moment; 2.8 µB) | Intro p. 1–2; Discussion p. 5 | mismatch in pages: cited "5, 5–10", record is 5, 183 (doi:10.1038/s42005-022-00955-7) | none found | high |
| [24] Chi et al., PRL 117, 047003 (2016) | Source of TN anomaly and moment jump near 1 GPa; "previous studies" | p. 2; Discussion; SI ref. [4] | matches | none found | high |
| [28] Vankó et al., J. Phys. Chem. B 110, 11647 (2006) | Basis of the method (Kβ′/IAD scales with spin) | p. 3; Discussion | matches | none found | high |
| [29] Lafuerza et al., Inorg. Chem. 59, 12518 (2020) | Basis of method caveat (covalency) | p. 3; Discussion | matches | none found | medium |
| [27] Rueff et al., PRB 63, 132409 (2001) | Basis of method (IAD) | Methods | matches | none found | medium |
| [44] Klotz et al., J. Phys. D 42, 075413 (2009) | Justifies method choice (Daphne 7373 hydrostatic limit) | Methods | matches | none found | medium |
| [40] Strässle et al., PRB 90, 014101 (2014) | Basis of method (Pb EOS, "up to 8.9 GPa") | Methods | matches | none found | medium |
| [20] Craco & Leoni, PRB 98, 195107 (2018); [32] Craco & Leoni, PRB 101, 245133 (2020) | Theoretical basis | Intro; Discussion | match (ref. 32 cited without page/article number) | none found | medium |
| [21] Ootsuki et al., PRB 91, 014505 (2015) | Supporting spectroscopic evidence for OSMP | Intro | matches | none found | medium |
| [23] Oubaid et al., Front. Phys. 21, 055201 (2026) | Ambient Pb21m structure; sample characterisation | p. 2; Methods | matches (Crossref lists no authors) | none found | medium |
| [10] Ying et al., PRB 95, 241109 (2017) | Comparison (transport near SC in BaFe2Se3) | p. 3 | matches | **Publisher's Note** PRB 96, 159903 (2017) (doi:10.1103/PhysRevB.96.159903) | low |

Background, low priority (records match, no notices found): [1]–[8], [12]–[15], [17], [19], [25], [26], [30], [31], [33]–[39], [41]–[43]. Ref. [15] prints the author as "Herbrych, J. e. a." (cosmetic). Ref. [38] (Caron et al. 2011) is about BaFe2Se3 but is cited for the synthesis method of BaFe2S3 (plausible as a method source).

### Incomplete or placeholder citations

- Ref. [32] lacks volume page/article number (record: PRB 101, 245133).
- Ref. [22] page range "5–10" is not the article number (183).
- The 0 GPa ordered-moment point in Fig. 3b has no stated source.
- The main text refers to SI for XES details; no XES section exists in the SI.

### Relevant work not cited in the main text

- L. Zheng et al., "Gradual enhancement of stripe-type antiferromagnetism in the spin-ladder material BaFe2S3 under pressure", PRB 98, 180402 (2018), arXiv:1807.10703 [C-004]. Cited only in the SI (ref. [6]) as a source of the stripe model. A reader would expect it in the main text because it reports neutron and µSR to 2.6 GPa with no abrupt anomaly near 1 GPa and an ambient moment of 1.29 µB, bearing directly on claims B-04 and G-01.
