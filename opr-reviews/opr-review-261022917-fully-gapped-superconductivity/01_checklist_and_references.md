# Phase 1: Checklist and reference triage

Run note: the whole method was run in one agent (no sub-agent tool was available in this session); Part A was therefore written by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards (paths relative to `references/checklists/`):

- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper reports Tc, critical fields, shielding and a heat-capacity anomaly.
- `physics/condensed-matter/specific-heat.md` (T-SPECIFIC-HEAT): relaxation calorimetry, γ, θD, gap from Cel.
- `physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): MPMS M(T), M(H), Hc1 with demagnetization correction.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): four-probe ρ(T, H), RRR, Hc2.
- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): melt growth, phase purity, air sensitivity.
- `physics/condensed-matter/xrd.md` (T-XRD): phase identification from powder XRD.
- `physics/methods/model-fitting.md` (M-FITTING): every gap value is a fitted parameter; claims rest on one model fitting better than another.
- `physics/methods/reproducibility-across-samples.md` (M-REPRO): all results rest on one preparation; sample ageing in air is mentioned.

Techniques used in the paper with no card: tunnel-diode-oscillator (TDO) penetration-depth measurement and the extraction of gap symmetry from Δλ(T) and ρs(T). Ad hoc items P-31 to P-34 cover them.

Cards considered and not selected: `cryogenics-thermometry.md` (data stop at 1.6-1.8 K; nothing turns on thermometry beyond the fit range, covered by P-31); `sample-environment.md` (FC/ZFC is covered by CL-SUPERCONDUCTIVITY item 2); topological-insulator and topological-semimetal cards (the paper makes no topology claim of its own; it cites [24]).

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is the analysis (fit ranges, fixed parameters, λ(0) used) described well enough to repeat? | C-AVAILABILITY 2 | Sec. III.C-E |
| P-3 | Does each quantity have one value throughout (ρ0, θD, λe-ph, Tc, sample form)? | C-CONSISTENCY 1 | Sec. II, III.B, III.E, abstract |
| P-4 | Can derived numbers be recomputed (ξ, λ, κ, θD, N(EF), λe-ph, Pauli limit, demag correction)? | C-CONSISTENCY 2 | Eqs. 5, 7, 14; p. 4, 8 |
| P-5 | Do figures show what the text says (WHH curve, figure numbering, captions)? | C-CONSISTENCY 3 | Fig. 2(d), 5, 6(b), 7 |
| P-6 | Is there a comparison where the claimed effect should be absent (e.g., a known s-wave reference sample in the TDO; normal-state Cp at 3000 Oe)? | C-CONTROLS 1 | Sec. III.D, III.E |
| P-7 | Are ordinary alternatives to "single isotropic gap" (two gaps, anisotropic gap, pair-breaking power law) tested by an analysis whose outcome differs? | C-CONTROLS 3 | Sec. III.D-E, IV |
| P-8 | Does more than one independent probe support the full-gap headline, and do they agree? | C-EVIDENCE 2 | Table I |
| P-9 | Are abstract and conclusion statements traceable to results with the same scope (dirty limit, strong coupling, "no power law")? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-10 | Are processing steps (phonon subtraction, demag correction, frequency-to-Δλ conversion) described with parameters? | C-PROCESSING 1 | Sec. III.C-E |
| P-11 | Do the gap values survive reasonable changes in fit range, λ(0) and normal-state subtraction? | C-PROCESSING 3 | Fig. 5, 7 |
| P-12 | How many samples were measured, and were all probes on the same piece? | C-STATISTICS 1 | Sec. II |
| P-13 | Do fitted quantities carry uncertainties, and are they propagated (ξ, λ, κ, gap ratios, λe-ph)? | C-UNCERTAINTY 1-2 | abstract, Table I |
| P-14 | Is the TDO calibration (G) and the Hc1 demagnetization correction described? | C-UNCERTAINTY 3 | p. 4-6 |
| P-15 | Does ρ reach zero with a stated floor, four-terminal? | CL-SUPERCONDUCTIVITY 1 | Fig. 2(a) |
| P-16 | Is ZFC shielding given as a volume fraction with demag correction, FC interpreted with pinning in mind? | CL-SUPERCONDUCTIVITY 2 | Fig. 3(a) |
| P-17 | Is there a bulk heat-capacity anomaly of the size expected for bulk superconductivity? | CL-SUPERCONDUCTIVITY 3 | Fig. 6, 7 |
| P-18 | Are Tc criteria stated per probe and do probes agree? | CL-SUPERCONDUCTIVITY 4 | Sec. IV |
| P-19 | Are critical-field criteria stated and compared between resistive and thermodynamic probes? | CL-SUPERCONDUCTIVITY 5 | Fig. 2(d), 3(c) |
| P-20 | Is the superconducting phase shown to be In2Bi and not In, In5Bi3 (Tc ≈ 4.2 K) or InBi? | CL-SUPERCONDUCTIVITY 6; T-CRYSTAL-GROWTH 3-4 | Sec. II, III.A, III.C |
| P-21 | Sample mass, sample share of signal, addenda: stated? | T-SPECIFIC-HEAT 1-2 | Sec. II, III.E |
| P-22 | How was the lattice term determined and over what range; how sensitive are γ and the gap to that choice? | T-SPECIFIC-HEAT 7 | Fig. 6(a), 7 |
| P-23 | Is the jump compared with the claimed state and checked by an entropy balance? | T-SPECIFIC-HEAT 8 | Fig. 7 |
| P-24 | Sample dimensions, orientation and demag factor stated for M(H) and Hc1? | T-MAGNETOMETRY 1, 6 | p. 4 |
| P-25 | Normalisation (emu/g, mass, density) stated? | T-MAGNETOMETRY 5 | Fig. 3, 4 |
| P-26 | Geometry, contacts, excitation (10 mA heating?) stated for resistivity? | T-TRANSPORT 1-2, 6 | Sec. III.B |
| P-27 | Growth route complete; composition measured; homogeneity; which specimen for each measurement; single crystal vs polycrystal? | T-CRYSTAL-GROWTH 1, 5, 6, 7, 8 | Sec. II |
| P-28 | Every XRD peak assigned to the reference pattern; detection limit for impurities stated? | T-XRD 1-2 | Fig. 1 |
| P-29 | Fit models, free/fixed parameters, residuals and goodness of fit reported; models compared by a stated criterion? | M-FITTING 1, 4, 5, 6 | Fig. 4(c), 5, 7 |
| P-30 | One preparation or several; ageing and air exposure tracked? | M-REPRO 1, 2, 5 | Sec. II, III.C |
| P-31 | Is the exponential (BCS) Δλ fit restricted to the low-temperature limit (≲ Tc/3), and does the data reach well below it? | ad hoc; benchmark: Prozorov and Kogan, Rep. Prog. Phys. 74, 124505 (2011) | Fig. 5(a), Eq. 10 |
| P-32 | Is a power law with free exponent n fitted and compared with the exponential, as is standard, since fully gapped states with pair breaking and large-n power laws are hard to separate? | ad hoc; benchmark: Prozorov and Kogan (2011); Prozorov and Giannetta, Supercond. Sci. Technol. 19, R41 (2006) | Eq. 11, Fig. 5(a) |
| P-33 | How is λ(0) obtained and how does its uncertainty propagate into ρs(T) and the fitted gap? Absolute λ from resonator methods is difficult. | ad hoc; benchmark: Prozorov and Giannetta (2006) Sec. 5 | Eq. 12, Fig. 5(b) |
| P-34 | Within the α-model, is the fitted α consistent with the measured jump (ΔCe/γnTc ≈ 1.426 (α/1.764)²) and with Ce → 0 as T → 0? | ad hoc; benchmark: D. C. Johnston, Supercond. Sci. Technol. 26, 115011 (2013) | Fig. 7 |
| P-35 | Is "dirty limit" supported by a mean free path ℓ compared with ξ0? | ad hoc; benchmark: none needed beyond the definition (ℓ ≪ ξ0); logic | abstract, Sec. I, III.D |

Card items dropped as not applicable: CL-SUPERCONDUCTIVITY none; T-SPECIFIC-HEAT 4 (no first-order transition), 5 (no ac calorimetry), 6 (no DSC); T-MAGNETOMETRY 2-4 (no weak-moment claims), 7 (no Curie-Weiss fits); T-TRANSPORT 3-5 (no Hall data); T-CRYSTAL-GROWTH 2 (melt, not solid-state reaction); T-XRD 3-8 (no refinement, sizes or films); M-FITTING 8 (no instrument response); M-REPRO 6-7 (no inter-lab comparison); C-CONTROLS 2 (blinding is not standard practice here; noted only); C-STATISTICS 2-4 partly (no statistical tests; scatter checked by eye only).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 35 references with identifiers (DOIs reconstructed from the printed volume and page where none was printed). Summary: 32 matches, 1 mismatch (an encoding artefact), 2 not found under the reconstructed DOI.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] W. Kuang et al., Adv. Mater. 33, 2103257 (2021), doi:10.1002/adma.202103257 | Main prior work on In2Bi: structure (P63/mmc), TSS, multiband superconductivity, XRD comparison; target of the "rather than multiband" claim; "previous report" for critical parameters | Sec. I p. 2; III.A; IV pp. 9-10 | matches | none found | high |
| [29] Z. Lei et al., Mater. Today Phys. 46, 101505 (2024), doi:10.1016/j.mtphys.2024.101505 | Source of comparison values θD and λe-ph = 0.67; second prior In2Bi (BiIn2) report; describes it as "conventional superconductor" | Sec. III.E p. 8 | matches | none found | high |
| [32] H. Padamsee, J. Neighbor, C. Shiffman, doi:10.1007/BF00654872 | Basis of α-model fit (Eqs. 15-16) | Sec. III.E p. 8-9 | mismatch in venue: printed "Zeitschrift für Physik 12"; record is J. Low Temp. Phys. 12 (1973) | none | medium |
| [27] A. Aharoni, J. Appl. Phys. 83, 3432 (1998), doi:10.1063/1.367113 | Demagnetization factor NL ≈ 0.062 | p. 5 | matches | none | medium |
| [28] M. Tinkham, Introduction to Superconductivity, 2nd ed. (1996) | Basis of Eqs. 8-10 | p. 5-6 | not checked (book, no identifier) | n/a | medium |
| [33] B. Mühlschlegel, Z. Phys. 155 (1959), doi:10.1007/BF01332932 | Tabulated BCS gap | p. 9 | matches (script flagged first author only because of the umlaut encoding; author, year, journal agree by hand) | none | low |
| [31] T. Takayama et al., PRL 108, 237001 (2012) | ΔC/T construction | p. 8 | matches | none | low |
| [25] K. Iwaya et al., Nat. Commun. 8 (2017), doi:10.1038/s41467-017-01209-9 | Background (β-PdBi2 analogy) | p. 2 | mismatch in title: printed title ends "...topological semimetal in β-PdBi2Se3/NbSe2 hybrid structures"; record title "...topological semimetal β-PdBi2" | correction on record: doi:10.1038/s41467-017-02137-4 (author correction; no claim leans on it beyond background) | low |
| [26] L. Powell et al., Nat. Commun. 16 (2025), doi:10.1038/s41467-024-54867-x | Background | p. 2 | mismatch in title and page: printed "Multiphase superconductivity in β-PdBi2Se3/NbSe2 hybrid structures ... 16, 1"; record "Multiphase superconductivity in PdBi2", article 291 | none | low |

Background, low priority (records checked, no notices found): [1]-[8], [10]-[16], [18]-[23], [34]-[37] match. Not found under reconstructed DOI: [9] (PRL 137, 136002 (2026); a Physics synopsis "A Type-I Superconductor Breaks Time-Reversal Symmetry", doi:10.1103/physics.19.s115, exists, so the article probably exists under another identifier) and [17] (PRL 135, 236002 (2025)). [30] Kittel textbook not checked.

Citation-use observations (for Phase 3/5, not deep-dived): [13] (Carbotte, boson-exchange review) is cited for topological surface states and TSCs; [12] (PdTe point-nodal paper) is cited for Dulong-Petit and Debye analysis; [34] (β-PdBi2) and [35] (TlBi2) are called "Pd/Pb-Bi base alloys". These look like misplaced citations; they bear on no conclusion.

### Incomplete or placeholder citations

- "LaXSi3 (X=Ir,Rh,Pd,Pt)" (p. 1) has no citation.
- "Magnetization and AC susceptibility measurements on In2Bi single crystals have revealed anomalous electromagnetic responses" (p. 2) has no citation (presumably [24]).
- "The close agreement with the values reported for single-crystalline In2Bi" (p. 3) names no source or values.
- "consistent with the previous report(s)" for Hc2(0), ξ, λ, κ (pp. 4-5) names no source.
- "fig.(2) of supplementary" (p. 4): supplementary not supplied.

### Relevant work not cited

- Prozorov and Kogan, Rep. Prog. Phys. 74, 124505 (2011) and Prozorov and Giannetta, Supercond. Sci. Technol. 19, R41 (2006): standard references for TDO Δλ analysis (fit range ≈ Tc/3; free-exponent power law; difficulty of absolute λ(0)). A reader would expect the TDO analysis to follow them.
- D. C. Johnston, Supercond. Sci. Technol. 26, 115011 (2013): relation between α and the heat-capacity jump within the α-model, used here to test internal consistency of Fig. 7.

## Reading list for Phase 4

[24] (high) and [29] (high). [32] (medium) is checked in Phase 5 only for the α-model form via Johnston (2013), since the claim is about internal consistency.
