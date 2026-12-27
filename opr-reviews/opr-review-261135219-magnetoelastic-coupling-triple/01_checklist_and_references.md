# Phase 1: Checklist and reference triage

Run without sub-agents (no sub-agent tool was available in this session); the cards were selected and read in the main context.

## Part A: Checklist

### Cards selected

Core (all): C-AVAILABILITY, C-CONSISTENCY, C-CONTROLS, C-EVIDENCE, C-PROCESSING, C-STATISTICS, C-UNCERTAINTY (`references/checklists/core/*.md`).

Technique and claim cards:

| Card | Path | Why it applies |
|---|---|---|
| T-NEUTRON-SCATTERING | references/checklists/physics/condensed-matter/neutron-scattering.md | Powder and single-crystal neutron diffraction; magnetic structure and moments |
| T-XRD | references/checklists/physics/condensed-matter/xrd.md | Powder and single-crystal XRD; space group, lattice parameters, phase purity |
| CL-PHASE-TRANSITIONS | references/checklists/physics/condensed-matter/phase-transitions.md | Claims about T*, TC, order of transitions, crossover vs transition |
| CL-EXOTIC-GROUND-STATES | references/checklists/physics/condensed-matter/exotic-ground-states.md | Claimed magnetic order in two phases and magnetoelastic coupling |
| T-MAGNETOMETRY | references/checklists/physics/condensed-matter/magnetometry.md | SQUID M(T), M(H), easy axis, kink analysis |
| T-TRANSPORT | references/checklists/physics/condensed-matter/transport.md | ρab, ρc vs T, RRR |
| T-CRYSTAL-GROWTH | references/checklists/physics/condensed-matter/crystal-growth.md | Floating-zone growth, phase purity against other Ruddlesden-Popper phases |
| T-MODEL-FITTING | references/checklists/physics/methods/model-fitting.md | Rietveld and magnetic-model refinements; model comparison by Rwp |
| T-LARGE-FACILITIES | references/checklists/physics/methods/large-facilities.md | HRPT, Zebra, ThALES, IN12 data |
| T-REPRODUCIBILITY-ACROSS-SAMPLES | references/checklists/physics/methods/reproducibility-across-samples.md | Several crystals and instruments; comparison with other laboratories |

Techniques used in the paper with no card: Laue X-ray orientation (routine; covered by T-XRD in spirit), group-theoretical (representation) analysis of magnetic structures (covered by T-NEUTRON-SCATTERING item 2). No ad hoc items were needed.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Zenodo [109]; ILL DOIs [85], [86] |
| P-2 | Is the analysis code available or the analysis described well enough to redo? | C-AVAILABILITY 2 | Magnetic refinements (Sec. III.D), derivative curves (Fig. 6) |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Lattice parameters (text vs Table I vs Fig. 6); moments (Fig. 12 vs text) |
| P-4 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | ΔV/V; bond lengths from Table I; elongation |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 6, 7, 11 |
| P-6 | Are separate measurements shown as different data? | C-CONSISTENCY 4 | Figs. 8 and 14 (S1 [100] data appear in both) |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | 110 K reference for magnetic intensities; (0,0,l) reflections below T* |
| P-8 | Were steps taken against expectation bias? | C-CONTROLS 2 | Model selection at 60 K |
| P-9 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Extinction, structural changes, twinning as alternatives to magnetic intensity |
| P-10 | Is the evidence proportionate to the claim's tier? | C-EVIDENCE 1 | No tier-3 claims; applied to tier-2 magnetic-structure claim |
| P-11 | Does more than one independent kind of measurement support each headline? | C-EVIDENCE 2 | Magnetic structure (PND, SCN, magnetization); structure (SCX, PND) |
| P-12 | Do conclusions match specific results, no stronger? | C-EVIDENCE 3 | Abstract and Sec. IV |
| P-13 | Any value beyond established limits? | C-EVIDENCE 4 | Moments vs spin-only 2 µB; RRR |
| P-14 | Is each processing step described? | C-PROCESSING 1 | Difference-scan integration, structural correction, Fig. 6 derivatives |
| P-15 | Is unprocessed data shown or available? | C-PROCESSING 2 | Fig. 13 rocking scans; Fig. 3 patterns |
| P-16 | Do features survive changes to processing? | C-PROCESSING 3 | Magnetic refinement with and without structural correction |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | Crystals used for SCX, SCN, magnetization, resistivity |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Canting angle 16(5)°; Ru1–O1 splitting |
| P-19 | Are analysis choices disclosed? | C-STATISTICS 3 | Choice of models refined; sin θ/λ cut; temperatures shown |
| P-20 | Is the scatter consistent with stated uncertainties? | C-STATISTICS 4 | Fig. 7 bond lengths; Table I SCN angle uncertainties |
| P-21 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | ΔV/V, kink fields, T* |
| P-22 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | Rotation angles, elongation parameter, bond lengths |
| P-23 | Is calibration described? | C-UNCERTAINTY 3 | PXRD/PND zero point; temperature calibration |
| P-24 | How is the scattering attributed to magnetism shown to be magnetic? | T-NEUTRON-SCATTERING 1 | (1,1,1), (0,0,2) intensity gains |
| P-25 | Was the magnetic structure derived by symmetry analysis, and were other symmetry-allowed models refined against the same data? | T-NEUTRON-SCATTERING 2 | Table II; 60 K refinements |
| P-26 | How was the ordered moment obtained (normalisation, form factor, extinction)? | T-NEUTRON-SCATTERING 3 | Fig. 12; SCN moments |
| P-27 | Absorption and sample composition accounted for? | T-NEUTRON-SCATTERING 4 | Ru, Sr have modest absorption; low relevance |
| P-28 | Is spurious scattering (λ/2, Al, background) excluded? | T-NEUTRON-SCATTERING 5 | Velocity selector, Be/PG filters on ThALES/Zebra |
| P-29 | Is every peak assigned and the phase identified? | T-XRD 1 | Fig. 2a |
| P-30 | Is the detection limit for impurity phases stated? | T-XRD 2 | "about two percent" |
| P-31 | Peak positions: calibration, displacement, transparency? | T-XRD 4 | PND zero point fixed from 300/250 K; PXRD not described |
| P-32 | Structure refinement: fit shown and model plausible, not only indices? | T-XRD 6 | Figs. 2a, 3; Table I |
| P-33 | Is the order parameter/broken symmetry named and measured? | CL-PHASE-TRANSITIONS 1 | T* (B.e' vs Bb'e'm) |
| P-34 | Transition or crossover? | CL-PHASE-TRANSITIONS 2 | T* called a crossover; field-induced kinks |
| P-35 | Bulk thermodynamic signature? | CL-PHASE-TRANSITIONS 3 | Magnetization, thermal expansion at T* |
| P-36 | What fixes the order of the transition? | CL-PHASE-TRANSITIONS 4 | Claims that PM→intermediate and intermediate→low-T cannot be continuous; M jump at TC |
| P-37 | Is the width of the transition addressed (inhomogeneity)? | CL-PHASE-TRANSITIONS 7 | "T* whose precise value considerably varies" |
| P-38 | Is the order static, long-range and bulk? | CL-EXOTIC-GROUND-STATES 1 | In-plane canted component |
| P-39 | Does the signal belong to the main phase? | CL-EXOTIC-GROUND-STATES 2 | SrRuO3/Sr3Ru2O7 intergrowth |
| P-40 | Is structural disorder quantified? | CL-EXOTIC-GROUND-STATES 4 | Twinning, stacking faults |
| P-41 | Sample dimensions, mounting and moment extraction given? | T-MAGNETOMETRY 1 | Figs. 2, 8, 9, 14 |
| P-42 | Contamination excluded? | T-MAGNETOMETRY 3 | SrRuO3 at 165 K |
| P-43 | Normalisation per Ru stated? | T-MAGNETOMETRY 5 | µB/Ru |
| P-44 | Demagnetising correction where internal field matters? | T-MAGNETOMETRY 6 | Kink fields, H along c on a plate |
| P-45 | Terminal configuration and contacts stated? | T-TRANSPORT 1 | Fig. 2d,e |
| P-46 | Geometry and conversion to resistivity? | T-TRANSPORT 2 | ρc in Ω cm |
| P-47 | Growth conditions reported? | T-CRYSTAL-GROWTH 1 | Sec. II |
| P-48 | Competing phases along the growth path checked? | T-CRYSTAL-GROWTH 3 | Sr3Ru2O7, SrRuO3 intergrowth |
| P-49 | Composition measured, not assumed? | T-CRYSTAL-GROWTH 5 | EDX mentioned, no numbers; oxygen content |
| P-50 | Homogeneity within crystal and batch? | T-CRYSTAL-GROWTH 6 | Rod centre vs border |
| P-51 | Single grain without twins or intergrowths? | T-CRYSTAL-GROWTH 7 | Twin fractions in Table I |
| P-52 | Which specimen for each data set? | T-CRYSTAL-GROWTH 8 | S1, S2, ThALES/IN12/Zebra crystals |
| P-53 | Model form and number of free parameters matched to the data? | T-MODEL-FITTING 1 | 60 K magnetic refinements |
| P-54 | Correlations between parameters reported? | T-MODEL-FITTING 2 | Moment vs canting angle; PND magnetic vs structural parameters |
| P-55 | Residuals and goodness of fit beyond a single number? | T-MODEL-FITTING 4 | Rwp-only comparisons |
| P-56 | Which criterion or test compares models? | T-MODEL-FITTING 5 | Rwp 7.1 vs 7.8 vs 9.0% |
| P-57 | Fixed or constrained parameters disclosed? | T-MODEL-FITTING 6 | U11 = U22; instrument parameters fixed |
| P-58 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | SCN α, β uncertainties |
| P-59 | Part of sample illuminated, characterised independently? | T-LARGE-FACILITIES 2 | Different crystals at ThALES, IN12, Zebra |
| P-60 | Instrument resolution stated and compared with features? | T-LARGE-FACILITIES 3 | Orthorhombic splitting, monoclinic distortion limit |
| P-61 | Instrument configuration reported? | T-LARGE-FACILITIES 7 | Sec. II |
| P-62 | How many samples were made and measured; best vs typical? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | "Numerous growths only yielded multi-phase samples" |
| P-63 | Independent preparations vs pieces of one? | T-REPRODUCIBILITY-ACROSS-SAMPLES 2 | S1, S2 |
| P-64 | Comparison with other laboratories against their spread? | T-REPRODUCIBILITY-ACROSS-SAMPLES 6 | (1,1,1) intensity gain vs [61], [62]; phase diagram vs [64], [65] |

Dropped as not applicable: T-NEUTRON-SCATTERING 6–8 (inelastic, absolute normalisation, SANS); T-XRD 3, 5, 7, 8 (no preferred-orientation-dependent claim, no size/strain, no phase fractions beyond a detection limit, no thin films); CL-PHASE-TRANSITIONS 5–6 (no critical exponents or quantum criticality); CL-EXOTIC-GROUND-STATES 3, 5–8 (no spin liquid, ferroelectric, dielectric, density-wave or nematic claim); T-MAGNETOMETRY 2, 4, 7 (bulk crystals with large signals; no derived Curie-Weiss parameters); T-TRANSPORT 3–6 (no Hall data; ordinary resistivity); T-CRYSTAL-GROWTH 2, 4 (feed rod by standard route cited; no flux); T-MODEL-FITTING 3, 8; T-LARGE-FACILITIES 1, 4–6; T-REPRODUCIBILITY-ACROSS-SAMPLES 3–5, 7.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 31 references whose DOIs were looked up on Crossref (log in the run's scratch area): all 31 matched (first author, year, title where comparable). No correction, retraction or expression-of-concern notice was reported on any record. The paper's own arXiv record matches. The data DOI [109] (doi:10.5281/zenodo.24101086) is not a Crossref DOI; doi.org resolves it to zenodo.org (so it is registered), but zenodo.org was not reachable from this run.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [61] Zhu et al., Sci. Rep. 8, 3914 (2018) | Comparison: competing intermediate-phase model (tilted FM); prior (0,0,2)/(1,1,1) intensity data | pp. 2, 3, 11, 12, 13 | matches | none | high |
| [62] Capogna et al., JMMM 493, 165698 (2020) | Comparison: competing model (AFM outer layers) that the paper excludes | pp. 2, 3, 10, 11, 12, 13 | matches | none | high |
| [47] Crawford et al., PRB 65, 214412 (2002) | Source of the Pbam model the paper replaces; lattice parameters "agree well" | pp. 2, 5, 6, footnote [99] | matches | none | high |
| [52] Ye et al., PRB 108, L241109 (2023) | Support for B-centred structure (4% Ir) | pp. 2, 6, 8 | matches | none | medium |
| [55] Schottenhamel et al., PRB 94, 155154 (2016) | Dilatometry anomalies at TC and T*; comparison with Fig. 6 | pp. 2, 3, 6, 8 | matches | none | medium |
| [54] Granata et al., JPCM 25, 056004 (2013) | Prior neutron diffraction; no structural transition; c-axis anomalies | pp. 2, 3, 8 | matches | none | medium |
| [100] Chmaissem et al., PRB 57, 5067 (1998) | Source of ΔV/V ~20·10^-4 for Sr2RuO4 | p. 8 | matches | none | medium |
| [34] Shaked et al., PRB 62, 8725 (2000) | Source of ΔV/V ~21·10^-4 and rotation 7.2→8.0° for Sr3Ru2O7 | pp. 1, 6, 8, 9 | matches | none | medium |
| [56], [57] Forte et al.; Granata et al. | Moments ~1.1–1.3 µB; oxygen moment from polarized neutrons | p. 2, 11 | matches | none | low |
| [64], [65], [66] Carleschi; Weickert ×2 | Metamagnetic phase diagrams compared in Fig. 10(d) | pp. 2, 10, 11 | matches | none | low |
| [67] Benedičič et al., PRB 106, L241107 (2022) | Twinning as cause of metamagnetic splitting | pp. 2, 10 | matches | none | low |
| [92] Belitz et al., PRL 82, 4707 (1999) | First-order FM transitions in itinerant ferromagnets | p. 6 | matches | none | low |
| [8], [103]–[107] Khomskii; Kunkemöller; Braden; Gorelov; Zhang & Pavarini | Theoretical basis: octahedral distortion → orbital occupation → anisotropy | p. 9 | [103], [104] match; [8] book, not checked; [105]–[107] not checked | none found | medium (theoretical basis, background to the interpretation) |
| [81], [83], [84], [97] FULLPROF, Jana2020, Becker–Coppens, ISOTROPY | Basis of methods (software) | pp. 3, 4, 6, 11 | [83] matches; others not checked | none found | low |

Background, low priority (records checked where a DOI was found; all matched): [13], [14], [33], [37], [38], [39], [42], [46], [48], [50], [53], [75], [96]. Remaining background references ([1]–[12], [15]–[32], [35], [36], [40], [41], [43]–[45], [49], [51], [58]–[60], [63], [68]–[80], [82], [85]–[91], [93]–[95], [98], [99], [101], [102], [108]) were not checked individually; several are footnotes ([82], [98], [99], [101], [108]) or facility data DOIs ([85], [86]).

Citation-form issues noticed in the list: [33] title reads "Sr3RuO7" (record: Sr3Ru2O7); [42] and [46] give article numbers 47004 and 17202 (records: 047004, 017202); [75] gives no page (record: 138–152).

### Incomplete or placeholder citations

None of the "[ref]" type. Footnote [82] states that "80 and 250 K represent the extreme accessible temperatures" while the SCX data are given at 90 K (Q-11). The temperature-dependent PXRD data of Fig. 6 have no method description or reference (Q-14).

### Relevant work not cited

- W. Bao et al., "Magnetic transition and magnetic structure of Sr4Ru3O10", arXiv:cond-mat/0607428 (2006): a neutron study of the same compound whose abstract reports only one ferromagnetic phase and rules out previously proposed antiferromagnetic transitions. A reader would expect it in a paper that adjudicates between the intermediate-phase models of [61] and [62]. (Abstract read in this run.)
- H. Horner and C. M. Varma, "Nature of spin-reorientation transitions", PRL 20, 845 (1968): the standard phenomenological result that a reorientation of the easy axis can proceed through two second-order transitions. Relevant to the paper's statement that the intermediate-to-low-temperature change "cannot be realized by a continuous phase transition". (Abstract read in this run.)
- A formal test for comparing crystallographic models of different numbers of parameters, such as W. C. Hamilton, Acta Cryst. 18, 502 (1965), would be expected where a structure is chosen on a ΔRwp of 0.7%. (Record only; full text not reachable in this run, so this pointer is unverified.)
