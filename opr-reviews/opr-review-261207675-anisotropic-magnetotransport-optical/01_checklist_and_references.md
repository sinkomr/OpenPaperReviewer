# Phase 1: Checklist and reference triage

This run had no tool for spawning sub-agents, so Part A was written by the main agent, which opened only the indexes and the cards listed below.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards (paths relative to `references/checklists/`):

| Card id | Path | Why it applies |
|---|---|---|
| T-TRANSPORT | physics/condensed-matter/transport.md | resistivity, MR, Hall, AMR, carrier densities and mobilities |
| T-OPTICAL-SPECTROSCOPY | physics/condensed-matter/optical-spectroscopy.md | reflectivity with Kramers-Kronig, Drude-Lorentz, plasma frequency |
| T-MAGNETOMETRY | physics/condensed-matter/magnetometry.md | χ(T), Curie-Weiss, M(B), demagnetization |
| T-SPECIFIC-HEAT | physics/condensed-matter/specific-heat.md | λ anomaly, Schottky hump, field dependence of T_N |
| CL-PHASE-TRANSITIONS | physics/condensed-matter/phase-transitions.md | AFM order at 2.2 K and its field suppression |
| CL-TOPOLOGICAL-SEMIMETALS | physics/condensed-matter/topological-semimetals.md | chiral anomaly and Dirac/Weyl arguments used to exclude topological semimetal behaviour |
| T-QUANTUM-TRANSPORT | physics/condensed-matter/quantum-transport.md | WAL attribution with HLN fit |
| CL-EXOTIC-GROUND-STATES | physics/condensed-matter/exotic-ground-states.md | item 8 only (symmetry-breaking anisotropy from geometry) for the two-fold AMR component |
| T-CRYSTAL-GROWTH | physics/condensed-matter/crystal-growth.md | Bi-flux growth, phase purity, which sample per measurement |
| T-ANALYTICAL-EM | physics/condensed-matter/analytical-electron-microscopy.md | EDS composition in the SEM |
| T-FIRST-PRINCIPLES-EVIDENCE | physics/methods/first-principles-evidence.md | GGA/MBJGGA(+U) band structures used to interpret transport and optics |
| T-MODEL-FITTING | physics/methods/model-fitting.md | multiband Hall fits, AMR harmonic fits, Drude-Lorentz, HLN |
| T-SAMPLE-ENVIRONMENT | physics/methods/sample-environment.md | magnetic field at the sample (demagnetization) |
| T-CRYOGENICS-THERMOMETRY | physics/methods/cryogenics-thermometry.md | data at 2 K just below T_N = 2.2 K |
| T-REPRODUCIBILITY-ACROSS-SAMPLES | physics/methods/reproducibility-across-samples.md | claims rest on unspecified crystals |

Techniques used in the paper with no card: Laue orientation (no card for Laue specifically; the XRD card covers phase identification, which the paper does not attempt — see P-24); angle-dependent magnetoresistance harmonic analysis (covered ad hoc below, P-29 to P-31).

Cards considered and dropped: T-VIBRATIONAL-SPECTROSCOPY (phonons mentioned only in passing, no claim rests on them); CL-TOPOLOGICAL-INSULATORS (band inversion appears only in calculations and the paper does not claim a topological insulator; the first-principles card covers it); T-XRD (no XRD claim is made; the absence of phase identification is recorded under P-24).

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is the analysis (fits, KK extrapolations, AMR fits) described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Secs. III.B-D, S3, S4 |
| P-3 | Is each quantity the same wherever it appears (C2/C4 sign change, Hall linearity temperature, AMR geometry, optical range)? | C-CONSISTENCY 1 | Abstract, III.C, V, Fig. 3 caption, Fig. S4, Fig. S6 |
| P-4 | Can derived numbers be recomputed (μ_eff vs free-ion value; σ_dc from ω_p and γ; n from ρ_xy slope; ρ from n and μ)? | C-CONSISTENCY 2 | III.A, III.D, S3 |
| P-5 | Do figures show what the text says (captions, panel letters, legends)? | C-CONSISTENCY 3 | Figs. 2, 3, 4, S4, S5, S6 |
| P-6 | Is there a control comparison for the AMR two-fold component and for the 4 T feature (e.g. a temperature above T_N, a second geometry)? | C-CONTROLS 1 | III.C, Fig. S5 |
| P-7 | Are ordinary alternatives tested by measurement and not only argued against (AHE in Hall; demagnetization/misalignment in AMR; classical MR vs WAL; CEF/paramagnetic polarization for the 4 T scale)? | C-CONTROLS 3 | III.B, III.C, S2, S3 |
| P-8 | Is more than one independent kind of measurement behind each headline (4 T scale; multiband; non-Dirac)? | C-EVIDENCE 2 | III-V |
| P-9 | Do the abstract and conclusions match the body in scope and strength? | C-EVIDENCE 3 | Abstract, V |
| P-10 | Does any value lie beyond an established limit (HLN α ~ 10⁶)? | C-EVIDENCE 4 | S2 |
| P-11 | Are processing steps (symmetrization, KK extrapolations, Drude-Lorentz) described, and do features survive reasonable changes? | C-PROCESSING 1, 3 | II.A, III.D |
| P-12 | Is the number of crystals stated, and which crystal was used for each measurement? | C-STATISTICS 1, T-CRYSTAL-GROWTH 8, T-REPRODUCIBILITY 1-2 | II.A; Figs. 2, S4, S5 |
| P-13 | Do reported quantities carry uncertainties (T_N, μ_eff, θ_P, n, μ, C2, C4, γ)? | C-UNCERTAINTY 1-2 | III.A-D, S3, S4 |
| P-14 | Contacts, geometry and conversion to resistivity: are sample dimensions and contact layout given? | T-TRANSPORT 1-2 | II.A |
| P-15 | How were Hall offsets removed, and is raw ρ_xy shown? | T-TRANSPORT 3 | II.A, Fig. 2(d) |
| P-16 | Which model converts Hall data to n and μ, and are its assumptions tested (multiband fit uniqueness, AHE)? | T-TRANSPORT 4, T-MODEL-FITTING 1-2, 5, 7 | III.B, S3 |
| P-17 | Is current homogeneity (current jetting) addressed for LMR? | T-TRANSPORT 5, CL-TOPOLOGICAL-SEMIMETALS 3 | III.B, Fig. 2(c) |
| P-18 | Excitation current and heating at 2 K? | T-TRANSPORT 6, T-CRYOGENICS-THERMOMETRY 2, 7 | II.A |
| P-19 | Absolute reflectance: how was the gold reference used, and what about surface quality? | T-OPTICAL-SPECTROSCOPY 3 | II.A |
| P-20 | KK extrapolations stated and varied? | T-OPTICAL-SPECTROSCOPY 4 | II.A, III.D |
| P-21 | Drude-Lorentz model: number of terms, frequency range, alternatives, parameter uncertainties, the Drude width relative to the 130 cm⁻¹ cut-off? | T-OPTICAL-SPECTROSCOPY 8, T-MODEL-FITTING 1, 6, 7 | III.D, Figs. 4-5 |
| P-22 | Magnetometry: sample shape, demagnetization, normalization; Curie-Weiss fit range and terms? | T-MAGNETOMETRY 1, 5, 6, 7 | III.A |
| P-23 | Heat capacity: addenda, Schottky analysis, entropy at T_N, the bulk nature of the transition? | T-SPECIFIC-HEAT 2, 7, 8; CL-PHASE-TRANSITIONS 3 | III.A, Fig. 1(d) |
| P-24 | Phase purity and composition: Bi-flux residues, Bi substitution, EDS accuracy, single grain? | T-CRYSTAL-GROWTH 4, 5, 7; T-ANALYTICAL-EM 2-3 | II.A, S1 |
| P-25 | Functional choice and its biases; U choice and sensitivity; magnetic configuration (NM/FM vs AFM); structural model (lattice parameter)? | T-FIRST-PRINCIPLES 1, 3, 4, 5 | II.B, IV |
| P-26 | Are calculated gaps and band orders compared with experiment accounting for functional errors? | T-FIRST-PRINCIPLES 6 | IV, S5 |
| P-27 | Does the calculation test the interpretation (e.g. predict AMR symmetry), or only illustrate it? | T-FIRST-PRINCIPLES 7 | IV |
| P-28 | WAL: is the HLN regime (2D, diffusive) shown to apply, and are classical alternatives considered? | T-QUANTUM-TRANSPORT 4 | III.B, S2 |
| P-29 | AMR: is the two-fold component allowed by the crystal symmetry in the stated geometry, or does it come from misalignment, sample shape or strain? | CL-EXOTIC-GROUND-STATES 8; ad hoc (benchmark: McGuire and Potter 1975, doi:10.1109/TMAG.1975.1058782) | III.C, Fig. 3, S4 |
| P-30 | AMR: is the internal field (applied field minus demagnetizing field) different for B normal to and in the plane of the sample, and is that corrected? | T-SAMPLE-ENVIRONMENT 1, T-MAGNETOMETRY 6; ad hoc (benchmark: Prozorov and Kogan 2018, doi:10.1103/PhysRevApplied.10.014030) | III.C |
| P-31 | AMR harmonic fits: were the phases fixed, so that a sign change of an amplitude is defined, and are residuals acceptable? | T-MODEL-FITTING 4, 6; ad hoc | III.C, S4 |
| P-32 | Is the AFM transition sharp and bulk, and how is the field at which it is suppressed fixed? | CL-PHASE-TRANSITIONS 2, 3 | III.A, Fig. 1(d) inset |
| P-33 | Is the 2 K sample temperature reliable relative to T_N = 2.2 K (thermometer location, stabilization)? | T-CRYOGENICS-THERMOMETRY 2, 7 | III.B-C |
| P-34 | Does the paper exclude other origins of negative MR and test Dirac/Weyl features at the Fermi level of the measured sample? | CL-TOPOLOGICAL-SEMIMETALS 1, 3 | III.B, III.D |

Items dropped as not applicable: T-TRANSPORT none; T-OPTICAL-SPECTROSCOPY 1, 2, 5, 6, 7 (no absorption-edge/Tauc analysis in the main text, no ellipsometry, cubic material, no THz) — item 2 is kept implicitly under P-26 for the Fig. S6 "E_gap" statement; T-MAGNETOMETRY 2-4 (large bulk moment, contamination irrelevant); T-SPECIFIC-HEAT 3-6; CL-PHASE-TRANSITIONS 4-6; CL-TOPOLOGICAL-SEMIMETALS 2, 4-7; T-QUANTUM-TRANSPORT 1-3, 5-7; CL-EXOTIC-GROUND-STATES 1-7; T-ANALYTICAL-EM 1, 4-8; T-SAMPLE-ENVIRONMENT 2-5; T-CRYOGENICS 1, 3-6; T-REPRODUCIBILITY 3-7; T-CRYSTAL-GROWTH 1-3, 6; C-CONTROLS 2 (not standard practice in this field); C-STATISTICS 2-4 (no hypothesis tests); C-CONSISTENCY 4 (no duplicated panels seen); C-UNCERTAINTY 3.

The ad hoc benchmark sources for P-29 and P-30 go through Phase 7 verification. P-30 uses a source also listed on the magnetometry card.

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` was run on 62 references whose DOI was resolved from the reference text through Crossref (all except [35] Supplementary Material and [55] the Fox textbook). Result: 61 matches, 1 mismatch ([45], an encoding artefact: "Popovi" for "Popović" in the extracted text; the record is the cited work). No correction, expression of concern or retraction was found on any record. Hand comparison of venue and article number found the further mismatches listed below.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [46] Hütt et al., PRL 121, 176601 (2018), GdPtBi | Comparison and benchmark: linear σ1 between 50 and 800 cm⁻¹ from triple points; ω_p^scr temperature trend "distinct"; ω_p of same order | III.D (pp. 6-7), IV (p. 9) | matches | none | high |
| [52] Xu et al., PRB 93, 121110(R) (2016), TaAs | Benchmark: W_D ∝ ω_p² ∝ T² "experimentally observed" for a Weyl semimetal | III.D (p. 8) | matches | none | high |
| [51] Chorsi et al., Adv. Opt. Mater. 8, 1901192 (2020), Cd3As2 | Benchmark: W_D ∝ T² "experimentally observed" for a Dirac semimetal | III.D (p. 8) | matches | none | high |
| [56] Liu et al., PRB 96, 235412 (2017), Na3Bi film | Theoretical basis: n(T) ∝ T³ near charge neutrality | III.D (p. 8) | matches | none | medium |
| [57]-[59] Ashby and Carbotte; Tabert and Carbotte; Tabert, Carbotte and Nicol | Theoretical basis for W_D ∝ T² | III.D (p. 8) | match | none | medium |
| [53] Joshi et al., Heliyon 5, e01155 (2019), MCoSb | Comparison: theoretical optical response "resembling" DyPtSb; cited in support of the conclusion that DyPtSb is semiconductor-like | III.D (pp. 6-8) | matches | none | high |
| [54] Mansur et al., RSC Adv. 15, 38562 (2025), LiSnAl/LiSiIn | Same as [53] | III.D (pp. 6-8) | matches | none | medium (read together with [53] only if time allows) |
| [16] Al-Sawai et al., PRB 82, 125208 (2010) | One of several supports: Sb-based HH near trivial/inverted boundary; "recent findings for LuPtSb"; functional dependence | I (p. 1), IV (p. 8) | matches | none | high (main outside support for the "close to the boundary" headline) |
| [62] Feng et al., PRB 82, 235121 (2010) | Supports functional dependence of HH band order (MBJ) | IV (p. 8) | matches | none | medium |
| [42] Tran and Blaha, PRL 102, 226401 (2009) | Basis of method (MBJ functional) | II.B | matches | none | medium |
| [6] Pavlosiuk et al., Sci. Rep. 6, 18797 (2016), HoPdBi | One of several supports: Schottky behaviour; "similar behavior" of σ_dc(T)/ρ(T); WAL in S2 | III.A, III.D (p. 7), S2 | matches | none | medium |
| [43] Dhital et al., PRB 107, 224414 (2023), NdAlGe; [44] Malick et al., PRB 110, 165149 (2024), EuAg4Sb2 | One of several supports: field-induced Fermi-surface modification in AFM state | III.B (p. 5) | match | none | medium |
| [36] Tanner, PRB 91, 035123 (2015) | Basis of method (KK extrapolation) | II.A | matches; printed article number "35123" lacks leading zero | none | medium |
| [37] Kuzmenko, RSI 76, 083108 (2005) | Basis of method (RefFIT) | II.A | matches | none | medium |
| [33] Ueda et al., PRB 111, 035140 (2025) | One of several supports: field-induced band changes affect transport | I, V | matches; printed "35140" | none | medium |
| [21] Chen et al., Adv. Funct. Mater. 32, 2107526 (2021), DyPtBi; [25] Zhang et al., PRB 102, 094424 (2020), DyPtBi | Background/comparison: canted AFM and AHE in DyPtBi | I, V | match; [25] printed "94424" | none | low |
| [26] Pavlosiuk et al., PRB 99, 125142 (2019), DyPdBi | Background: negative LMR, chiral anomaly in DyPdBi | I | matches | none | low |
| [55] M. Fox, Optical Properties of Solids (2001) | Source of Eq. (3) (textbook formula) | III.D | not checked (book, no identifier) | n/a | low |

### All other references (background, low priority)

[1]-[5], [7]-[15], [17]-[20], [22]-[24], [27]-[32], [34], [38]-[41], [45], [47]-[50], [60], [61], [63], [64]: background, low priority. Records whose details do not match the printed reference:

- [32] printed "J. Phys. Commun. 6, 346 (2023)"; the record (doi:10.1038/s42005-023-01469-6) is Communications Physics 6, 346 (2023). Venue mismatch.
- [11] printed "Phys.B: Condens.Matter. 80, 353 (1990)"; the record (doi:10.1007/BF01323516) is Z. Phys. B Condens. Matter 80, 353 (1990). Venue abbreviation incomplete.
- [1] "96404" (record 096404); [5] "35130" (035130); [13] "60903" (060903); [14] "63001" (063001); [25] "94424" (094424); [33] "35140" (035140); [34] "64407" (064407); [36] "35123" (035123); [48] "46602" (046602); [58] "85442" (085442); [59] "85426" (085426). Leading zeros of article numbers dropped (formatting).
- [45] first-author mismatch reported by the script is a text-extraction artefact (diacritic lost); the record matches.
- [35] is a placeholder ("Supplemental Material at [URL will be inserted by publisher]"); the material is appended to the PDF.

No reference was found not to exist.

### Incomplete or placeholder citations

- [35] "URL will be inserted by publisher" (placeholder; supplementary material is appended).
- The Fig. 2 caption does not cover panel (d), which the text cites as "Fig. 2(d)".

### Relevant work not cited

- For the two-fold/four-fold AMR decomposition in a cubic crystal, and the contribution of the demagnetizing field, a reader would expect the standard treatment of AMR symmetry in cubic crystals, e.g. T. McGuire and R. Potter, "Anisotropic magnetoresistance in ferromagnetic 3d alloys", IEEE Trans. Magn. 11, 1018 (1975), doi:10.1109/TMAG.1975.1058782 (to be verified in Phase 7).
- For the demagnetizing-field correction of a strongly magnetized sample: R. Prozorov and V. G. Kogan, Phys. Rev. Applied 10, 014030 (2018), doi:10.1103/PhysRevApplied.10.014030 (listed on the magnetometry card; verified in Phase 7).

## Reading list for Phase 4 (from priority)

High: [46], [52], [51], [53], [16]. Medium items are checked in Phase 3 where needed; see Phase 2 for the final list.
