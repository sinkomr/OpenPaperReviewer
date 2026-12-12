# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

- Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.
- `references/checklists/physics/condensed-matter/optical-spectroscopy.md` (T-OPTICAL-SPECTROSCOPY): THz transmission, extraction of ε′ and σ, spectral weight.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): PLD buffer and sputtered YBCO films; properties attributed to films.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Eq. 1 fits, BCS fit, resonance-parameter extraction, λL(0) extrapolation.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one device; comparison with a device from a separate study.

Considered and not selected: CL-SUPERCONDUCTIVITY (the paper does not claim a new superconductor), T-TRANSPORT (dc data on a control sample are a side statement), T-XRD (used only for thickness), T-CRYOGENICS-THERMOMETRY (no data below 4 K for YBCO), T-INTEGRATED-PHOTONICS and T-MICRORESONATOR-COMBS (optical-frequency resonators; do not match a free-space THz etalon).

Technique without a card: characterization of free-space THz Fabry–Pérot resonators (Q, finesse, peak transmittance). Two ad hoc items below.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | Table I, Figs. 2–7 |
| P-2 | Is the analysis code available or described well enough to rewrite? | C-AVAILABILITY 2 | Sec. II.B extraction software |
| P-3 | Does each quantity have the same value everywhere? | C-CONSISTENCY 1 | Abstract, Table I, text, Fig. 7 |
| P-4 | Can derived numbers be recomputed from given values? | C-CONSISTENCY 2 | Q, F, ratios, λL |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 3, 5, 7 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 4 TDS/BWO, Fig. 7 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | normal-state (90 K) spectra; bare substrate |
| P-8 | Steps against expectation bias? | C-CONTROLS 2 | whole paper |
| P-9 | Are ordinary alternatives to headline interpretations tested? | C-CONTROLS 3 | nodal vs extrinsic absorption; substrate effects in MoRe comparison |
| P-10 | Tier-3 evidence strength | C-EVIDENCE 1 | no tier-3 claims expected |
| P-11 | Independent lines of evidence for headline claims | C-EVIDENCE 2 | TDS vs BWO; film parameters vs resonator parameters |
| P-12 | Conclusions matched to results | C-EVIDENCE 3 | Abstract, Conclusion |
| P-13 | Values beyond established limits | C-EVIDENCE 4 | λL(0), Q values |
| P-14 | Every processing step described | C-PROCESSING 1 | resonance parameter extraction; Fresnel inversion |
| P-15 | Unprocessed data shown | C-PROCESSING 2 | Fig. 4 spectra |
| P-16 | Robustness to processing choices | C-PROCESSING 3 | λL(0) extrapolation; linear fit of [νpl]^2 |
| P-17 | Sample size and unit of replication | C-STATISTICS 1 | one device |
| P-18 | Effect sizes with uncertainties | C-STATISTICS 2 | MoRe vs YBCO ratios |
| P-19 | Analysis choices disclosed (selected resonances) | C-STATISTICS 3 | "selected resonances" in Table I |
| P-20 | Scatter consistent with measurement | C-STATISTICS 4 | Fig. 2a scatter, Fig. 4b peak heights |
| P-21 | Uncertainty stated for each quantity | C-UNCERTAINTY 1 | Table I, λL(0), Tc |
| P-22 | Uncertainty propagated | C-UNCERTAINTY 2 | ε′, σ from inversion; λL |
| P-23 | Calibration described | C-UNCERTAINTY 3 | BWO absolute transmittance, thermometry |
| P-24 | Polarisation and anisotropy (r-cut sapphire, YBCO ab-plane) | T-OPTICAL-SPECTROSCOPY 6 | Sec. II.B; App. B n2 = 3.1 |
| P-25 | THz transmission extraction: reference, thicknesses, echoes, formula, usable range | T-OPTICAL-SPECTROSCOPY 7 | Sec. II.B |
| P-26 | Conductivity model, fit range, spectral weight | T-OPTICAL-SPECTROSCOPY 8 | Eq. 1 fits, Fig. 3d |
| P-27 | Growth conditions repeatable | T-THIN-FILM-GROWTH 1 | Sec. II.A |
| P-28 | Thickness measured on the films reported | T-THIN-FILM-GROWTH 2 | XRD on control sample only |
| P-29 | Composition/oxygen content measured on the film | T-THIN-FILM-GROWTH 4 | δ not stated |
| P-30 | Signal from film, not substrate/buffer | T-THIN-FILM-GROWTH 7 | bare substrate measured; CeO2 contribution |
| P-31 | Model form and number of parameters justified | T-MODEL-FITTING 1 | Eq. 1; resonance lineshape |
| P-32 | Residuals shown | T-MODEL-FITTING 4 | Fig. 2b, 6 fits |
| P-33 | How fitted uncertainties were obtained | T-MODEL-FITTING 7 | νpl, λL(0) |
| P-34 | Instrument resolution vs fitted widths | T-MODEL-FITTING 8 | TDS vs BWO linewidths |
| P-35 | Yield; best vs typical specimen | T-REPRODUCIBILITY 1 | one resonator |
| P-36 | Sources of variation related to sample properties (two films) | T-REPRODUCIBILITY 3 | first vs second YBCO film |
| P-37 | Ageing and sample history | T-REPRODUCIBILITY 5 | thermal cycling, storage |
| P-38 | Comparison with other results: conditions and samples stated | T-REPRODUCIBILITY 6 | MoRe device from [11,12]; Pechen [13] |
| P-39 | Are the two resonators compared like for like (substrate material, thickness and mode order; same reduced temperature), or are differences accounted for? | ad hoc; benchmark [C-004] Braakman & Blake (unverified judgement unless the source supports it) | Table I, Fig. 5, 7 |
| P-40 | Is the absolute scale of the measured power transmittance (BWO reference/normalization, standing waves in the optical path) described, since Trpeak is a headline number? | ad hoc; benchmark [C-004] (unverified judgement unless the source supports it) | Table I, Fig. 4b |

Dropped as not applicable: T-OPTICAL-SPECTROSCOPY 1–5 (no absorption-edge, band-gap, absolute reflectance, KK or ellipsometry analysis); T-THIN-FILM-GROWTH 3, 5, 6, 8 (no RHEED, strain, interface-width or ALD claims); T-MODEL-FITTING 2, 3, 5, 6 (no claim rests on parameter correlations, weighting, model selection or fixed parameters beyond those covered by P-31/P-33); T-REPRODUCIBILITY 2, 4, 7 (no replicates, preparation covered by P-27, no round-robin).

## Part B: Reference triage

Record check run with `scripts/verify_citations.py` on 24 references with DOIs found via Crossref (summary: 24 matches; no correction or retraction reported). Ref. [17] was not found on Crossref (no identifier; not checked). Refs. [10], [23], [24] are textbooks (not checked).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Terentiev et al., IEEE TTST 16, 393 (2026), doi:10.1109/tthz.2025.3648678 | source of every MoRe number in Table I and Figs. 3, 5–7; comparison benchmark for headline claims | Intro; Sec. III.B; Table I; Figs. 3,5,6,7 | matches | none | high |
| [11] Zhukova et al., Mesoscience & Nanotechnology 1, 01002 (2023), doi:10.64214/jmsn.01.01002 | MoRe film data (with [12]) | Figs. 3, 5–7 | matches | none | high |
| [13] Pechen et al., Z. Phys. B 94, 13 (1994), doi:10.1007/bf01307648 | prior single-plate YBCO etalon; benchmark for novelty and Q comparison | Intro; Sec. III.B; Conclusion | matches | none | high |
| [26] de Vaulchier et al., Europhys. Lett. 33, 153 (1996), doi:10.1209/epl/i1996-00314-9 | source of λ(0) values for thin films used to justify λL(0) ≈ 0.30 µm | Sec. III.A | matches | none | medium (key number) → high |
| [25] Hardy et al., PRL 70, 3999 (1993), doi:10.1103/physrevlett.70.3999 | source of single-crystal λab(0) range 0.14–0.18 µm | Sec. III.A | matches | none | medium |
| [16] Pechen et al., APL 61, 1980 (1992), doi:10.1063/1.108336 | prior two-plate resonator; parameters for App. A | Intro; App. A | matches | none | medium |
| [15] Renk et al., APL 57, 2148 (1990), doi:10.1063/1.103922 | prior two-plate resonator | Intro | matches | none | low |
| [14] Basov & Timusk, RMP 77, 721 (2005), doi:10.1103/revmodphys.77.721 | nodal quasiparticle residual absorption; energy scale | Intro; Sec. III.A; Fig. 3 caption | matches | none | medium |
| [27] Zimmermann et al., Physica C 183, 99 (1991) | BCS fit for MoRe | Fig. 6 | matches | none | low (method) |
| [22] Gorshunov et al., Phys. Solid State 50, 2001 (2008) | BWO method | Sec. II.B | matches | none | medium (method) |
| [19], [20], [21] | justification that first film is restored after second deposition | Sec. II.A | match | none | medium |

Background, low priority (records match, no notices): [1]–[9], [18], [28]. Not checked: [10], [23], [24] (textbooks), [17] (no identifier found).

Incomplete or placeholder citations: none found.

Relevant work not cited: none named with confidence. (The paper does cite de Vaulchier [26] for thin-film λ(T); that source's own conclusion that T^2 behaviour in lower-quality films is extrinsic bears on the linear-in-T statement and is taken up in Phase 3.)
