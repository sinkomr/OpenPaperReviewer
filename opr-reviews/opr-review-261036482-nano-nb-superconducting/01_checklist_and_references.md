# 01 Checklist and reference triage

Run as a single agent (the tool offered no sub-agent facility in this session); cards were selected and read by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): Tc, critical fields and critical currents from resistance and shielding.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): R(T,H,θ), I–V curves, Jc.
- `references/checklists/physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): SQUID M(T), M(H), ac susceptibility.
- `references/checklists/physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): item 3, interference oscillations and enclosed area.
- `references/checklists/physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): grain size and spacing from SEM.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Ic(H) fit to Eq. 45/54/55.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): field at the sample, remanent field, ZFC/FC history.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): two samples shown out of >50.

Considered and not selected: CL-PHASE-TRANSITIONS (the paper assigns transition temperatures but makes no claim about order or critical behaviour beyond a passing "second order" remark; covered by CL-SUPERCONDUCTIVITY item 4); T-IMAGE-ANALYSIS (no image is in the paper; covered by P-24); T-CRYSTAL-GROWTH (arc/RF melting is not one of the listed growth routes; homogeneity covered by P-25, P-26); T-ANALYTICAL-EM (EDS/EDX "will be showed elsewhere"; no claim rests on it here); T-LOW-NOISE-ELECTRONICS (folded into P-15).

Techniques without a card: granular superconductor / Josephson-array electrodynamics (critical-current interference in 3D random arrays; intergranular ac-susceptibility signatures). Ad hoc items P-31 to P-34 below.

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the raw data (M(T), M(H), χ(T), R(T), I–V, Ic(H)) available? | C-AVAILABILITY 1 | All results |
| P-2 | Is the analysis (Ic extraction, fit to Eq. 45/54/55, ξ, λ, E_J) described well enough to repeat? | C-AVAILABILITY 2 | Sec. II.II, III |
| P-3 | Does each headline quantity (Tc, TcJ, Hc1, Hc2, Hc1J, Hc2J, ΔH, Jc) carry an uncertainty and its basis? | C-UNCERTAINTY 1 | Abstract, Figs. 1–18 |
| P-4 | Are uncertainties carried into ξ, λ, κ, E_J, ⟨a⟩, ⟨d⟩? | C-UNCERTAINTY 2 | Eqs. 6–18, 31–37, 57–62 |
| P-5 | Is the field calibration (Hall sensor, residual field) described with its data? | C-UNCERTAINTY 3 | p. 19, p. 25 |
| P-6 | Is there a control where the claimed effect should be absent (e.g. a Nb reference, a sample without intergranular coupling, the Cu-10 vs Cu-20 comparison)? | C-CONTROLS 1 | H-1, H-3 |
| P-7 | Are ordinary alternatives to the interference interpretation of Ic(H) features tested by measurement (noise, field steps, flux trapping, self-field, heating, Fraunhofer-like single-junction pattern)? | C-CONTROLS 3 | H-3, H-4 |
| P-8 | Are processing steps (background subtraction, normalization of χ, Ic criterion, offset handling) stated? | C-PROCESSING 1 | Figs. 3–6, 16–18 |
| P-9 | Are unprocessed Ic(H) data shown alongside the fit? | C-PROCESSING 2 | Ic(H) figure |
| P-10 | Does the 24 Oe oscillation survive changes in the Ic criterion and fitting choices? | C-PROCESSING 3 | Eqs. 54–56 |
| P-11 | Is the evidence for the tier-3 claims (oscillations, interference, novelty) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H-3, H-4, H-9 |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | H-1, H-3, H-7 |
| P-13 | Does each conclusion correspond to a specific result in the body, no more strongly stated? | C-EVIDENCE 3 | Abstract, Sec. IV, V |
| P-14 | Does any value lie beyond established limits without comment (e.g. ρ ≈ 10⁻²⁴ Ω cm "found"; Hc2 of grains vs Nb)? | C-EVIDENCE 4 | Sec. II.III, IV |
| P-15 | Does each quantity have one value throughout (Tc, TcJ, Hc fields, grain size, sample identity)? | C-CONSISTENCY 1 | Throughout |
| P-16 | Can derived numbers (Eqs. 5, 8–14, 17–20, 26, 32–37, 59–62, Jc) be recomputed from the stated inputs? | C-CONSISTENCY 2 | Throughout |
| P-17 | Do figures show what the text says, with axes, units and labels? | C-CONSISTENCY 3 | Figs. 1–18 |
| P-18 | How many independent samples underlie each result? | C-STATISTICS 1 | Table 1 |
| P-19 | How were the shown samples and curves chosen from >50 samples? | C-STATISTICS 3 | Sec. II.I |
| P-20 | Is zero resistance shown with a stated resolution and terminal configuration? | CL-SUPERCONDUCTIVITY 1; T-TRANSPORT 1 | Figs. 14–15 |
| P-21 | Is the shielding fraction quantified with sample volume and demagnetization correction; are ZFC and FC compared? | CL-SUPERCONDUCTIVITY 2; T-MAGNETOMETRY 5, 6 | Figs. 1–6 |
| P-22 | Which criterion defines each Tc, TcJ, Hc1, Hc2, Hc1J, Hc2J, and do probes agree? | CL-SUPERCONDUCTIVITY 4, 5 | Figs. 1–15 |
| P-23 | Which phase superconducts: Nb grains, Nb-rich "cocoon" surface layer, or proximity-coupled Cu? | CL-SUPERCONDUCTIVITY 6 | H-1, H-7 |
| P-24 | Are grain size, spacing and their distribution from SEM shown, with how much of the sample was examined? | T-ELECTRON-MICROSCOPY 5 | Sec. II.I, Eq. 62 |
| P-25 | Is the geometry (contact spacing, cross-section) given for conversion to resistivity and Jc? | T-TRANSPORT 2 | Eqs. 19–20, Jc |
| P-26 | Is the current distribution homogeneous (e.g. Nb-rich surface layer, "cocoon effect")? | T-TRANSPORT 5 | Figs. 14–18 |
| P-27 | Are excitation current, frequency and heating at 0.1–0.2 A stated and checked? | T-TRANSPORT 6 | Figs. 14–18 |
| P-28 | Does the oscillation period agree with an enclosed area stated with its range, and are periodic and aperiodic features separated? | T-QUANTUM-TRANSPORT 3 | Eqs. 56–62 |
| P-29 | Is the field at the sample measured, the remanent field corrected under the same field history, and the cooling protocol stated for each curve? | T-SAMPLE-ENVIRONMENT 1, 2 | p. 19; Figs. 1–2, 9–13, Ic(H) |
| P-30 | Which fit parameters were fixed (H1, R/λ, exponent), on what basis; are residuals shown? | T-MODEL-FITTING 4, 6 | Eqs. 48–55 |
| P-31 | In granular superconductors, is the intergranular transition in ac susceptibility identified by a χ″ loss peak and its shift with ac amplitude, and is hac small compared with the intergranular penetration field? Benchmark: Gömöry, Supercond. Sci. Technol. 10, 523 (1997), doi:10.1088/0953-2048/10/8/001 (unverified judgement unless opened in Phase 7). | ad hoc | Figs. 3–6 |
| P-32 | Is the Ic(H) pattern compared with the expected envelope for random 3D arrays (central peak of width set by the mean junction area, with oscillations averaged out), and is the period related to a junction area consistent with the model used? Benchmark: Rosenblatt et al., AIP Conf. Proc. 58, 272 (1980), doi:10.1063/1.32153. | ad hoc | H-3, H-4, H-8 |
| P-33 | Is the field step in Ic(H) much smaller than the claimed period, and are up and down sweeps compared to exclude flux trapping? Benchmark: same as P-32 and T-SAMPLE-ENVIRONMENT 3. | ad hoc | H-3 |
| P-34 | Are prior observations of superconductivity and proximity coupling in Cu–Nb alloys discussed? Benchmark: Tsuei and Newkirk, J. Mater. Sci. 8, 1307 (1973), doi:10.1007/BF00549346; Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977), doi:10.1063/1.323725. | ad hoc | H-7, H-9, H-10 |

Dropped as plainly not applicable: T-TRANSPORT 3, 4 (no Hall effect on the sample); T-QUANTUM-TRANSPORT 1, 2, 4–7; T-MAGNETOMETRY 7 (no Curie–Weiss or blocking analysis); T-SAMPLE-ENVIRONMENT 4, 5; T-ELECTRON-MICROSCOPY 2, 4 (no diffraction, no TEM); T-MODEL-FITTING 8; CL-SUPERCONDUCTIVITY 3 (no heat capacity; noted as absent, not required for a known superconductor, Nb); C-CONTROLS 2 (blinding; noted as not stated); T-REPRODUCIBILITY-ACROSS-SAMPLES 6, 7.

## Part B: Reference triage

Records checked with `scripts/verify_citations.py` (28 matches, 1 mismatch caused by a misspelt first author, "Feyral", in the Crossref record of [23d]) and Crossref bibliographic search for items without an identifier in the paper.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Rosenblatt et al., AIP Conf. Proc. 58, 33 (1980) and (a)–(f) | Theoretical basis of Eqs. 38–46 and of the Ic(H) fit; source of the "central maximum, long tail" picture | Intro; Sec. III; Final remarks | (a), (b), (c), (f) match. (d) matches the paper's details; Crossref lists the first author as "Feyral" (record error). (e) record: authors Raboutou, Peyral, Rosenblatt (order differs from the paper's "Rosenblatt, Peyral, Raboutou"), pages 272–277 (paper: 273), doi:10.1063/1.32153. Main entry "AIP Conf. Proc. 58, 33" not checked. | none found | high |
| [16] de Almeida, Aguiar, Passos, "Cocoon effect", J. Electr. Electron. Eng. 3(2) (2024) | Sole source of SEM images, grain size and spacing statistics; basis of the ⟨d_m⟩ ≈ 1.2 µm comparison | Sec. II.I; Eq. 62 | DOI given is incomplete ("10.33140/JEEE."). A record with the same title and authors exists as an SSRN preprint, doi:10.2139/ssrn.4797006 (2024); the journal record was not found. | none found | high |
| [36] Deutscher and de Gennes, Proximity effects, in Parks (ed.), Superconductivity (1969) | Source for v_F, ξ formula, "two peaks – two falls" ac signature, Hc in proximity systems, resistivity bound | Sec. II.II, II.III, III | Book chapter; not checked (no identifier). | — | medium |
| [38] Lynton, Superconductivity (1962/1969) | Source of Nb λ0 = 470 Å (Table 2) and comparison values for Nb | Table 2, Eq. 18 | Book; year given as 1962 in Table 2 caption and 1969 in the list; not checked. | — | medium |
| [40] Schmidt, The Physics of Superconductors (1997) | With [36], source of "ρ ≈ 10⁻²⁴ Ω cm" | Sec. II.III | Book; not checked. | — | medium |
| [24] Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977) | Phase diagram/solubility; also prior work on superconductivity in Cu–Nb (title "Origin of superconductivity in copper niobium alloys") | Sec. II.I, II.II | matches (title in record: "Origin of superconductivity in copper niobium alloys") | none found | medium |
| [26] Tsuei and Newkirk, J. Mater. Sci. 8, 1307 (1973) | Solubility data; prior work on superconductivity in Cu–Nb | Sec. II.I | matches (cited as "Tsuei C. C., et.al., … Journ. of Mat. Sci., 1307 (1973)", volume missing) | none found | medium |
| [14] Fihey et al., J. Mater. Sci. 11, 2307 (1976) | Cooling-rate dependence of Nb precipitate size; phase diagram | Sec. II.I | matches | none found | low |
| [18] Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) | Cited six times as the source of sample photographs and SEM images ("Shown in Ref. [18]") and once for intrinsic granularity in layered perovskites | Sec. I, II.I | Record matches the reference list, but the paper is on fuel-cell anodes and cannot contain these samples' images; the citation is evidently wrong (Q-16). | none found | medium |
| [42] Larrimore, "Low Temperature Resistivity", web page | Source of ρ_Cu = 2.12 × 10⁻⁹ Ω cm | Eq. 26 | URL only (http://www.sccs.swarthmore.edu); not checked. | — | low |
| [41] Maxwell, Treatise (1873) | Mixture formula Eq. 21 | Eqs. 21–26 | Classic; not checked. | — | low |

Background, low priority: [1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13], [15], [17], [19], [20], [21], [22], [25], [27]–[35], [37], [39], [43]–[47]. Records with identifiers ([3]–[8], [17], [19]–[21], [25], [30], [32], [35], [39], [45]–[47]) match. Notes: [34] "H. H. Wen et al., Phys. Rev. Lett. 82, 410 (1999)" was not found by bibliographic search (not checked further; background). [47] is cited for "the Bean Model", but the record is Bean and Livingston's surface-barrier paper, not Bean's critical-state model (citation-form issue). [23] main entry "Inhomogeneous Superconductors–1979 … p. 33" not checked.

### Incomplete or placeholder citations

- "Ref. [XX]" four times (pp. 13, 28, 30, 32), including the Ic(H) diagram and the Cu20wt%Nb phase diagram.
- "graph 25", "graph 15", "figure 19", "figure 26", "graphic of the 5 and 6" refer to items not in the paper.
- "Shown in Ref. [18]" for this work's own photographs and SEM images (Ref. [18] is unrelated).
- [16] DOI incomplete; [26] volume missing; [42] URL only; [10], [12] are news items.
- "[36,39]" for E_J = Φ0 IJ/2π; "[44]" Lawrence–Doniach for the granular Hamiltonian (Eq. 27), which is the standard XY form and not the Lawrence–Doniach layered model.

### Relevant work not cited

- A. Raboutou, J. Rosenblatt, P. Peyral, "Coherence and Disorder in Arrays of Point Contacts", Phys. Rev. Lett. 45, 1035 (1980), doi:10.1103/PhysRevLett.45.1035. A reader would expect it because it is the refereed-journal account by the same group of the critical-current and coherence behaviour of 3D point-contact arrays on which the paper's model (Ref. [23]) rests, and therefore bears on the novelty claim H-9. To be read in Phase 4.
