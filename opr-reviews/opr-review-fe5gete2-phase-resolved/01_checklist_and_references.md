# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

| Card id | Path | Why it applies |
|---|---|---|
| T-ARPES | `references/checklists/physics/condensed-matter/arpes.md` | Micro-ARPES Fermi surfaces, cuts and temperature dependence carry the phase identification and the reconstruction claim. |
| T-PHOTOELECTRON-SPECTROSCOPY | `references/checklists/physics/condensed-matter/photoelectron-spectroscopy.md` | Ge 3d core-level spectra and maps identify the two domains. |
| T-STM-STS | `references/checklists/physics/condensed-matter/stm-sts.md` | STM topography and FFTs carry the structural assignment. |
| T-CRYSTAL-GROWTH | `references/checklists/physics/condensed-matter/crystal-growth.md` | Claims rest on the crystal's (non-)stoichiometry and homogeneity. |
| CL-PHASE-TRANSITIONS | `references/checklists/physics/condensed-matter/phase-transitions.md` | A transition near 100–125 K is assigned and linked to Fe(1) ordering. |
| T-LARGE-FACILITIES | `references/checklists/physics/methods/large-facilities.md` | Synchrotron micro-spot XPS/ARPES (MAX IV Bloch). |
| T-VACUUM-SURFACES | `references/checklists/physics/methods/vacuum-surfaces.md` | Results depend on UHV-cleaved surfaces. |
| T-REPRODUCIBILITY-ACROSS-SAMPLES | `references/checklists/physics/methods/reproducibility-across-samples.md` | All data from one crystal; representative regions chosen. |
| T-IMAGE-ANALYSIS | `references/checklists/physics/methods/image-analysis.md` | Height histogram and FFTs extracted from STM images. |

Not selected: T-COMPOSITION-ANALYSIS (no composition measurement is reported, so its "applies when" does not match; the absence is covered by T-CRYSTAL-GROWTH item 5); T-NEUTRON-SCATTERING, T-MAGNETOMETRY, T-TRANSPORT (only cited, not measured); T-CRYOGENICS-THERMOMETRY (no claim rests on data below 4 K). Techniques used without a card: none of headline importance.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | All figures |
| P-2 | Is the analysis described in enough detail to repeat? | C-AVAILABILITY 2 | Maps, MDCs, histogram |
| P-3 | Does each quantity have one value throughout (e.g. transition temperature, T_C)? | C-CONSISTENCY 1 | Abstract, p.4, Fig. 3 caption |
| P-4 | Can derived numbers be recomputed (Δc, height difference)? | C-CONSISTENCY 2 | p.2 |
| P-5 | Do figures and captions show what the text says (panel labels, temperatures)? | C-CONSISTENCY 3 | Figs. 2, 3 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2, 3 |
| P-7 | Is there a control comparison where the effect should be absent? | C-CONTROLS 1 | Fe4GeTe2 domain and bulk reference (Figs. 2h–j, 3e,f) |
| P-8 | Were steps taken against expectation bias (e.g. choice of "purest" regions)? | C-CONTROLS 2 | p.3 "after searching the sample for the purest examples" |
| P-9 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Phase assignment; mechanism of reconstruction |
| P-10 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | STM + XPS + ARPES |
| P-11 | Does each concluding statement match a result in scope? | C-EVIDENCE 3 | Abstract, conclusions (SOT, DMI, design pathway) |
| P-12 | Any value beyond established limits? | C-EVIDENCE 4 | Lattice parameters, T_C |
| P-13 | Is each processing step described? | C-PROCESSING 1 | Map contrast, MDC extraction, FFT, histogram |
| P-14 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | Figs. 2, 3 |
| P-15 | Do features survive reasonable processing changes? | C-PROCESSING 3 | Map integration windows |
| P-16 | Is the number of independent samples/positions/cleaves stated? | C-STATISTICS 1 | Whole paper |
| P-17 | Are effects quantified with uncertainties? | C-STATISTICS 2 | Band disappearance, height difference |
| P-18 | Are choices of representative data disclosed? | C-STATISTICS 3 | "representative" spectra, "purest examples" |
| P-19 | Does scatter fit the measurement? | C-STATISTICS 4 | MDCs, maps |
| P-20 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | 0.5 Å, 100–125 K |
| P-21 | Is calibration described (energy scale, sample temperature, STM height)? | C-UNCERTAINTY 3 | Methods |
| P-22 | How was E_F determined and how do resolutions compare with the features? | T-ARPES 1 | Figs. 2, 3 |
| P-23 | Is each band shown to be surface or bulk, and the surface representative? | T-ARPES 2 | Domain identification |
| P-24 | Is k_z considered when comparing spectra? | T-ARPES 3 | Comparison with bulk Fe4GeTe2 at same hν |
| P-25 | Where a claim rests on a band vanishing, was it checked with other hν, polarizations or geometries? | T-ARPES 4 | Fig. 3 |
| P-26 | How was the BE scale calibrated and referenced? | T-PES 2 | Fig. 2a,h |
| P-27 | Is any peak fitting physically constrained and shown? | T-PES 3 | Fig. 2h (no fits shown) |
| P-28 | On what basis are components assigned (reference compounds)? | T-PES 4 | Fe4GeTe2 reference |
| P-29 | Is information depth related to the claim of bulk domains? | T-PES 6 | Domain claims |
| P-30 | Sample history, contamination and beam damage? | T-PES 7 | XPS/ARPES |
| P-31 | Is it justified to read STM height as geometry? | T-STM 1 | ≈0.5 Å height difference at −40 mV |
| P-32 | Tip and junction independence? | T-STM 2 | Fig. 1 |
| P-33 | Surface vs bulk for STM conclusions? | T-STM 3 | Phase assignment |
| P-34 | Setpoint effects on contrast? | T-STM 4 | Light/dark contrast |
| P-35 | Scanner calibration and processing (FFT, filtering)? | T-STM 8 | Fig. 1d–h |
| P-36 | Growth route and conditions reported (commercial crystal)? | T-CRYSTAL-GROWTH 1 | p.2 |
| P-37 | Was composition measured, not assumed? | T-CRYSTAL-GROWTH 5 | "nominal Fe5GeTe2" |
| P-38 | Homogeneity within the crystal? | T-CRYSTAL-GROWTH 6 | Central claim; measured only at surface |
| P-39 | Which specimen/cleave each data set came from? | T-CRYSTAL-GROWTH 8 | Figs. 1–3; Fe4GeTe2 reference |
| P-40 | Does a measurement couple to the claimed order parameter? | CL-PHASE 1 | Link to Fe(1) magnetic order |
| P-41 | Sharp transition or crossover? | CL-PHASE 2 | "abruptly" |
| P-42 | Bulk thermodynamic signature on the same sample? | CL-PHASE 3 | No magnetization of this crystal |
| P-43 | Is the width intrinsic or from inhomogeneity? | CL-PHASE 7 | 100–125 K |
| P-44 | Beam damage/dose? | T-LARGE-FACILITIES 1 | XPS/ARPES |
| P-45 | What region does the beam see, and was it characterised independently? | T-LARGE-FACILITIES 2 | 10 × 15 µm spot vs nm-scale STM domains |
| P-46 | Is resolution stated and compared with features? | T-LARGE-FACILITIES 3 | Fig. 2, 3 captions |
| P-47 | Instrument configuration reported? | T-LARGE-FACILITIES 7 | Methods |
| P-48 | Pressure during measurement? | T-VACUUM 1 | UHV not quantified |
| P-49 | Cleaving conditions and cleanliness check? | T-VACUUM 4 | "not influenced by oxidation or contamination" |
| P-50 | Ageing of the surface in vacuum during temperature ramps? | T-VACUUM 6 | Fig. 3 |
| P-51 | How many samples/regions measured and showing the effect; best vs typical? | T-REPRO 1 | Whole paper |
| P-52 | Independent preparations or pieces of one? | T-REPRO 2 | One crystal |
| P-53 | Thermal cycling / sample history? | T-REPRO 5 | Two ramps; Fe5GeTe2 thermal-history sensitivity |
| P-54 | Processing that could create or change features (FFT, filtering)? | T-IMAGE 5 | Fig. 1e |
| P-55 | Choice of fields of view? | T-IMAGE 7 | Fig. 1 |
| P-56 | Height calibration and histogram method? | T-IMAGE 3/4 | ≈0.5 Å |

Dropped card items (plainly inapplicable): C-EVIDENCE 1 (no tier-3 claims); C-UNCERTAINTY 2 (no derived quantities with propagated errors); T-ARPES 5 (charging; metallic sample), 6 (no curvature/second-derivative images), 7 (no gaps or self-energies extracted); T-PES 1 (charging), 5 (no quantification), 8 (no work function); T-STM 5–7 (no spectroscopy or gaps); T-CRYSTAL-GROWTH 2–4, 7; CL-PHASE 4–6; T-LARGE-FACILITIES 4–6; T-VACUUM 2, 3, 5, 7, 8; T-REPRO 3, 4, 6, 7; T-IMAGE 1, 2, 6, 8.

No user concerns (standard review). No ad hoc items.

## Part B: Reference triage

Record check: `scripts/verify_citations.py` was run on all 46 references with DOIs found via Crossref bibliographic search (six DOIs added by hand after rate limiting). Result: 46 matches, no correction, expression of concern or retraction reported.

| Ref | Short citation | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|---|
| [23] | Gao et al., Sci. Adv. 12, eaeg5930 (2026) | Background (cited among device/physics examples) – but reports micro-ARPES of distinct Fe5GeTe2 phases | p.1 [14–23] | matches | none | high (bears on "first time" claims) |
| [24] | May et al., ACS Nano 13, 4436 (2019) | Source of Fe(1) ordering near 120 K (neutron, Mössbauer) and of 300 K ferromagnetism | p.1, p.4 | matches | none | high |
| [29] | Ni et al., Adv. Mater. 38, e15150 (2026) | Cited for off-stoichiometry; reports phase separation in Fe-deficient Fe5GeTe2 | p.2 | matches | none | high (novelty) |
| [31] | Ly et al., Adv. Funct. Mater. 31, 2009758 (2021) | Comparison: two phases on Fe5GeTe2 surface | p.2 | matches | none | high |
| [35] | Seo et al., Sci. Adv. 6, eaay8912 (2020) | Fe4GeTe2 lattice parameter, its transition at similar T, N>5 instability | p.2, p.4 | matches | none | medium |
| [36] | May, Bridges, McGuire, PRMaterials 3, 104401 (2019) | Lattice parameter; transition in resistivity, magnetization, Seebeck; resistivity T² to T | p.2, p.4, p.5 | matches | none | high |
| [37] | Luo et al., Nat. Commun. 16, 5080 (2025) | Comparison: "clean" and "mottled" phases | p.2 | matches | none | high |
| [41] | Wu et al., PRB 104, 165101 (2021) | Cited for magnetization; reports temperature-dependent ARPES of Fe5−xGeTe2 | p.4 | matches | none | medium |
| [44] | Xu et al., PRB 101, 201104 (2020) | Comparison: Fe3GeTe2 ARPES without abrupt change | p.5 | matches | none | medium |
| [14] | Zhao et al., J. Phys. D 56, 094001 (2023) | Cited for Fe5GeTe2 ferromagnetism up to 300 K and for SOT | p.1 | matches | none | medium (content mismatch suspected from title) |
| [39], [43] | Tian et al. APL 2020; May et al. PRMaterials 2020 | Transition absent with Co substitution | p.4 | matches | none | medium |

Background, low priority: [1]–[13], [15]–[22], [25]–[28], [30], [32]–[34], [38], [40], [42], [45], [46]. All records match; none carries a notice.

Incomplete or placeholder citations: none. The Curie temperature of 310 K (p.4) carries no citation in its sentence.

Relevant work not cited for the point at issue: [23] and [41] are in the reference list but are not cited for the ARPES results they contain (micro-ARPES of distinct Fe5GeTe2 phases; temperature-dependent ARPES with exchange splitting and a Lifshitz transition). They are discussed under claims E-01 and D-06.
