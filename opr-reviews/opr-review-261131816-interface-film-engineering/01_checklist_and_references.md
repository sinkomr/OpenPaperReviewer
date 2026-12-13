# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): sputtered films, interface claims.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): texture/domain orientation from XRD.
- `references/checklists/physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): STEM of interfaces.
- `references/checklists/physics/condensed-matter/analytical-electron-microscopy.md` (T-ANALYTICAL-EM): EDX maps, absence of Co/Fe in GeTe.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): Hall, resistivity, transverse resistance.
- `references/checklists/physics/condensed-matter/vibrational-spectroscopy.md` (T-VIBRATIONAL-SPECTROSCOPY): Raman phase identification.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): few devices, best vs typical, comparison with another lab.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): lock-in detection of mΩ signals.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): FEM extraction of spin Hall angle with fixed λ.
- `references/checklists/physics/methods/vacuum-surfaces.md` (T-VACUUM-SURFACES): ex situ interface preparation by Ar+ sputtering after air exposure.

Considered and not selected: `condensed-matter/spin-resonance.md` (applies to spin pumping/FMR; this paper uses electrical spin injection), `condensed-matter/exotic-ground-states.md` (ferroelectricity of GeTe is assumed from literature, not claimed as new).

Techniques without a card: electrical spin-injection / spin-charge interconversion readout in ferromagnet/spin-orbit T-shaped nanodevices (the headline technique). Ad hoc items P-31 to P-35 below cover it.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data behind Fig. 4/Table 2 available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the FEM analysis (S4) described well enough to repeat? | C-AVAILABILITY 2 | S4 |
| P-3 | Same quantity, same value (3/13/24 mΩ vs Table 2 means)? | C-CONSISTENCY 1 | Abstract, p. 8, Table 2 |
| P-4 | Can derived numbers be recomputed (Table 1, Table 2)? | C-CONSISTENCY 2 | Tables 1, 2 |
| P-5 | Do figures show what the text says (Fig. 4d sizes, S1)? | C-CONSISTENCY 3 | Fig. 4d, S1 |
| P-6 | Are separate panels separate data? | C-CONSISTENCY 4 | Fig. 4a–c, S2 |
| P-7 | Control comparison in which the effect should be absent (no-GeTe device)? | C-CONTROLS 1 | Fig. 4 |
| P-8 | Protection against expectation (selection of representative devices)? | C-CONTROLS 2 | Fig. 4a–c |
| P-9 | Alternatives (AHE, PHE, ordinary Hall, Ti/TiN/Sb2Te3 contributions, resistivity changes) tested by measurement? | C-CONTROLS 3 | pp. 6–8, S2, S4 |
| P-10 | Evidence matched to claim size | C-EVIDENCE 1 | headline claims |
| P-11 | Independent lines of evidence for the origin of the signal? | C-EVIDENCE 2 | Fig. 4, S2, S4 |
| P-12 | Conclusions matched to results (abstract "viable platform", "key levers")? | C-EVIDENCE 3 | Abstract, Conclusions |
| P-13 | Values beyond established benchmarks (Pt comparison)? | C-EVIDENCE 4 | p. 8, [38] |
| P-14 | Processing steps described (Fourier filtering of STEM, 2ΔR extraction windows)? | C-PROCESSING 1 | Fig. 1a, Fig. 4, S2 |
| P-15 | Raw data available? | C-PROCESSING 2 | Fig. 4 |
| P-16 | Robustness to processing choices (averaging windows for 2ΔR)? | C-PROCESSING 3 | Fig. 4 |
| P-17 | Unit of replication and sample size stated? | C-STATISTICS 1 | Table 2 |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | Table 2 |
| P-19 | Analysis choices disclosed (which devices shown, exclusions, yield)? | C-STATISTICS 3 | Fig. 4, p. 6 |
| P-20 | Scatter consistent with measurement? | C-STATISTICS 4 | Fig. 4d |
| P-21 | Uncertainty on each quantity (θSHE, 2ΔR of single devices)? | C-UNCERTAINTY 1 | Fig. 4a–c, S4 |
| P-22 | Uncertainty carried through to derived θSHE? | C-UNCERTAINTY 2 | S4 |
| P-23 | Calibration of measurement chain? | C-UNCERTAINTY 3 | Electrical measurements |
| P-24 | Growth conditions given to repeat? | T-THIN-FILM-GROWTH 1 | p. 3 |
| P-25 | Composition measured on the films? | T-THIN-FILM-GROWTH 4 | GeTe1 vs GeTe2 |
| P-26 | Interface intermixing measured (with and without Ti)? | T-THIN-FILM-GROWTH 6 | Fig. 3, S3 |
| P-27 | Signal from the film rather than buffer/substrate (TiN)? | T-THIN-FILM-GROWTH 7 | Fig. 4 |
| P-28 | XRD: thin-film texture claim supported by more than a symmetric scan; were the measured films the device films? | T-XRD 8, T-XRD 1 | Fig. 1d |
| P-29 | STEM/EDX: how much of the sample examined; detection limit for absence of Co/Fe; signal origin? | T-ELECTRON-MICROSCOPY 5, T-ANALYTICAL-EM 3, 5 | Fig. 3, S3 |
| P-30 | Transport: geometry and current distribution (TiN shunting, sidewall paths); offsets and drift in transverse signal; excitation dependence | T-TRANSPORT 2, 3, 5, 6 | Table 1, Fig. 4, S8 |
| P-31 | Spurious Hall contributions (AHE, PHE) quantified and separated, e.g. by geometry dependence and FEM (ad hoc; benchmark Groen et al. 2021 [35], C-004) | ad hoc | S4, p. 6 |
| P-32 | Control device or thickness series showing the signal originates in the spin-orbit layer (ad hoc; benchmark Pham et al. 2020 [38], C-001: signal scales with geometric factor G built from resistivities and dimensions) | ad hoc | Fig. 4 |
| P-33 | Comparison with Pt made at matched geometry and with the cited numbers stated (ad hoc; benchmark [38], C-001) | ad hoc | p. 8 |
| P-34 | Resistivity and geometry of the actual device layers measured and fed into the model used to extract θ or λeff (ad hoc; benchmark [38], C-001) | ad hoc | S4 |
| P-35 | Signal shown as hysteresis (trace/retrace) with switching consistent with the ferromagnet's coercive field (ad hoc; benchmark [38], C-001) | ad hoc | Fig. 4a–c |
| P-36 | Raman: band assignment against reference, laser power stated | T-VIBRATIONAL-SPECTROSCOPY 1, 4 | Fig. 1b |
| P-37 | Best vs typical device; independent fabrication rounds; variation related to measured sample properties | T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2, 3 | Fig. 4, Table 2 |
| P-38 | Comparison with other labs (Pt) uses combined uncertainties and matched conditions | T-REPRODUCIBILITY-ACROSS-SAMPLES 6 | p. 8 |
| P-39 | Lock-in: phase/quadrature reported; noise floor | T-LOW-NOISE-ELECTRONICS 4, 5 | Electrical measurements |
| P-40 | FEM: fixed parameters (λ = 9 nm) and their effect on extracted θ | T-MODEL-FITTING 6 | S4 |
| P-41 | Interface preparation recipe (Ar+ energy/dose) and air exposure stated; cleanliness checked | T-VACUUM-SURFACES 4, 5 | p. 5, S5 |

Card items dropped as not applicable: T-THIN-FILM-GROWTH 2, 3, 5, 8 (no thickness-calibration, RHEED, strain or ALD claims beyond STEM thickness); T-XRD 2–7 (no phase-purity, lattice-parameter, size or refinement claims); T-ELECTRON-MICROSCOPY 2–4, 6; T-ANALYTICAL-EM 1, 2, 6–8; T-TRANSPORT 1, 4 (single-carrier Hall model is routine here); T-VIBRATIONAL-SPECTROSCOPY 2, 3, 5–8; T-REPRODUCIBILITY 4, 5, 7; T-LOW-NOISE 1–3, 6–8; T-MODEL-FITTING 1–5, 7, 8; T-VACUUM-SURFACES 1–3, 6–8.

Ad hoc benchmarks: [35] Groen et al., Phys. Rev. Applied 15, 044010 (2021) and [38] Pham et al., Nat. Electron. 3, 309 (2020). Both were opened in this run (arXiv full texts; C-004, C-001).

## Part B: Reference triage

`scripts/verify_citations.py` was run on all 49 references that have a DOI (refs 1, 2, 4, 6–50, S2): 48 match, 1 mismatch, no correction or retraction notices reported. Refs 3, 5 have no identifier (not checked). S1 is the same work as [31].

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [38] Pham et al., Nat. Electron. 3, 309 (2020) | comparison or benchmark (Pt at comparable size; sole support); basis of scaling | Abstract (implied), p. 8, Conclusions; p. 6 (baseline) | matches | none found | high |
| [30] Lagrave et al., Adv. Sci. (2026) e75711 | source of comparison values (resistivity); reference film | p. 3 | matches | none found | medium |
| [31] Teresi et al., Adv. Funct. Mater. 33, 2303878 (2023) | basis of method; support for Ti preventing intermixing | pp. 6, 7, S3 | matches | none found | high (main outside support for the Ti/intermixing interpretation) |
| [32] Pham et al., Phys. Rev. B 103, L201403 (2021) | theoretical basis (Ti favouring spin injection, spin impedance mismatch) | pp. 6, 7 | matches | none found | high (sole support for the spin-injection mechanism) |
| [33] Pham et al., Nano Lett. 16, 6755 (2016) | basis of method (2ΔRxy definition) | p. 6 | matches | none found | medium |
| [34], [35], [36] | basis of method (spurious Hall contributions) | p. 6 | matches | none found | medium ([35] read as ad hoc benchmark) |
| [S2] Yang et al., Phys. Rev. Lett. 131, 186703 (2023) | source of a number (λ = 9 nm) | S4 | matches | none found | medium |
| [24] Varotto et al., Nat. Electron. 4, 740 (2021); [25] Rinaldi et al., Nano Lett. 18, 2751 (2018) | one of several supports (ferroelectric control of SCC in GeTe) | pp. 3, 8 | matches | none found | medium |
| [15] Manipatruni et al., Nature 565, 35 (2019) | background / source of the 100 mV target | pp. 1, 3 | matches | none found | low |
| [43], [44] | one of several supports ("gap is common") | Conclusions | matches | none found | low |

Background, low priority: [1], [2], [4], [6]–[14], [16]–[23], [26]–[29], [37], [39]–[42], [45]–[50]. Exceptions: [14] mismatch in year (cited 2023; record gives 2024, Adv. Mater.). [3] and [5] have no identifier: not checked.

### Incomplete or placeholder citations

None found. Reference [16] (Backus 1978) is cited for "the potential to overcome the von Neumann bottleneck" of MESO, which it predates; it is background for the term only (low priority, not judged).

### Relevant work not cited

None identified with confidence beyond the cited set; the paper cites the spurious-Hall literature ([34]–[36]) and the Pt benchmark [38].
