# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: low-temperature specific heat, SQUID magnetometry (dc and ac), magneto-optical Kerr effect, electrical transport (resistivity, Hall, magnetoresistance), diamond-anvil-cell transport, powder and synchrotron XRD, XPS, EDX, DFT and DFT+U with Wannier-based topology. Ad hoc items are written for specific heat, magnetometry, high-pressure transport, calculations and Kondo-type transport analysis. None are written for XRD, XPS or EDX, on which no headline claim turns.

Core item dropped: C-CONTROLS 2 (randomisation and blinding), which does not apply to these materials measurements.

| No. | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY | whole paper |
| P-2 | Are the fits, the effective-mass formula and other analysis steps described well enough to repeat? | C-AVAILABILITY | Eqs. 1–4, Fig. 2 |
| P-3 | Do γ, x, n_e, m*, Tc and pressure carry uncertainties? | C-UNCERTAINTY | Figs. 2, 4 |
| P-4 | Are uncertainties and model assumptions carried into m*, λ_e-p and T_F? | C-UNCERTAINTY | Fig. 2h–j |
| P-5 | Are composition, pressure and Kerr signals calibrated and referenced? | C-UNCERTAINTY | Figs. 1, 3g, 4 |
| P-6 | Is there a comparison where the claimed effect should be absent (blank, non-magnetic reference, holder)? | C-CONTROLS | Fig. 3 |
| P-7 | Is each ordinary alternative to a headline interpretation tested by a measurement? | C-CONTROLS | abstract claims |
| P-8 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE | abstract claims |
| P-9 | Is each headline claim supported by more than one independent kind of measurement? | C-EVIDENCE | abstract claims |
| P-10 | Does each abstract and discussion conclusion follow from a specific result, no more strongly stated? | C-EVIDENCE | abstract, Discussion |
| P-11 | Does any value exceed an established limit or the best reported values, and is that accounted for? | C-EVIDENCE | γ, Hc2, Z2 |
| P-12 | Are samples and values the same everywhere (text, figures, supplement)? | C-CONSISTENCY | whole paper |
| P-13 | Can quoted numbers be recomputed from the paper's own inputs? | C-CONSISTENCY | γ, Θ_D, λ, m*, Hc2 |
| P-14 | Does each figure show what the text says? | C-CONSISTENCY | Figs. 1–4, SI |
| P-15 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | all figures |
| P-16 | Is each processing step (background subtraction, normalisation, fitting) described? | C-PROCESSING | Figs. 2g, 3f, 3g |
| P-17 | Are unprocessed data shown for headline results? | C-PROCESSING | Figs. 2–4 |
| P-18 | Do the results survive reasonable changes of fitting window, normalisation and model? | C-PROCESSING | γ fits, Fig. 3f, Fig. 4g |
| P-19 | How many crystals or runs stand behind each result? | C-STATISTICS | whole paper |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | trends with x |
| P-21 | Are choices of data shown, excluded and fitted disclosed? | C-STATISTICS | fit windows, compositions |
| P-22 | Is the scatter consistent with the measurement? | C-STATISTICS | all data |
| P-23 | Is γ taken from data that follow the fitted form to low temperature, with the spin-glass magnetic specific heat separated? Benchmark: B-1 | ad hoc | Fig. 2g, SI S14g |
| P-24 | Is γ compared between compounds on a common basis (per magnetic or transition-metal atom)? Benchmark: B-2, B-3 | ad hoc | p. 8 |
| P-25 | Are ferromagnetic impurity and handling contributions excluded at the parts-per-million level? Benchmark: B-4 | ad hoc | p. 9, SI S4–S5 |
| P-26 | Is the spin glass established at each composition claimed (frequency-shift parameter, absence of long-range order)? Benchmark: B-5 | ad hoc | Fig. 3a, b |
| P-27 | Is bulk superconductivity under pressure established by a diamagnetic or thermodynamic probe? Unverified judgement, no benchmark opened | ad hoc | Fig. 4 |
| P-28 | Is Hc2(0) extrapolated from data reaching low enough temperature, and compared with the orbital (WHH) estimate? Benchmark: B-6 | ad hoc | Fig. 4g |
| P-29 | Are pressure medium, hydrostaticity and number of pressure runs stated? Unverified judgement, no benchmark opened | ad hoc | Fig. 4, SI 1.4 |
| P-30 | Are the topological indices consistent with the crystal symmetry and with the semimetal assignment? Benchmark: B-7 | ad hoc | p. 5 |
| P-31 | Is the value of U justified, and is the DFT+U moment compared with the matching experimental quantity? Benchmark: B-8 | ad hoc | p. 12, SI S18 |
| P-32 | Is a resistivity maximum in a dilute magnetic alloy told apart from Kondo-lattice coherence? Benchmark: B-9, B-1 | ad hoc | p. 7, Fig. 2e |

### Benchmarks for the ad hoc items

| Id | Reference | Identifier |
|---|---|---|
| B-1 | N. Tahriri, V. Mahdikhah, J. Abouie, D. Vashaee, Spin Glasses: Disorder, Frustration, and Nonequilibrium Complexity (2025) | arXiv:2512.19818 |
| B-2 | D. C. Johnston, C. A. Swenson, S. Kondo, Specific heat (1.2–108 K) and thermal expansion (4.4–297 K) measurements of the 3d-electron heavy fermion compound LiV2O4, Phys. Rev. B 59, 2627 (1999) | doi:10.1103/PhysRevB.59.2627 |
| B-3 | O. Friedt et al., Strongly Enhanced Magnetic Fluctuations in a Large-Mass Layered Ruthenate, Phys. Rev. Lett. 93, 147404 (2004) | doi:10.1103/PhysRevLett.93.147404 |
| B-4 | D. W. Abraham, M. M. Frank, S. Guha, Absence of magnetism in hafnium oxide films, Appl. Phys. Lett. 87, 252502 (2005) | doi:10.1063/1.2146057 |
| B-5 | J. A. Mydosh, Spin glasses: redux: an updated experimental/materials survey, Rep. Prog. Phys. 78, 052501 (2015) | doi:10.1088/0034-4885/78/5/052501 |
| B-6 | N. R. Werthamer, E. Helfand, P. C. Hohenberg, Temperature and Purity Dependence of the Superconducting Critical Field, Hc2. III, Phys. Rev. 147, 295 (1966) | doi:10.1103/PhysRev.147.295 |
| B-7 | L. Fu, C. L. Kane, Topological insulators with inversion symmetry, Phys. Rev. B 76, 045302 (2007) | arXiv:cond-mat/0611341 |
| B-8 | E. Şaşıoğlu, C. Friedrich, S. Blügel, Effective Coulomb interaction in transition metals from constrained random-phase approximation, Phys. Rev. B 83, 121101 (2011) | arXiv:1103.5593 |
| B-9 | B. Gorshunov et al., Charge Localization due to RKKY Interaction in the Spin Glass AuFe (2006) | arXiv:cond-mat/0609547 |

## Part B: Reference triage

The reference list has 64 entries. Records of the 61 with a DOI were looked up on Crossref; 59 match. Refs. 6, 32 and 60 are books with no identifier (not checked). No record carried a correction or retraction notice.

| Ref. | Role in the paper | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 19 (Xu et al. 2025) | Sole support for prior weak ferromagnetism, the pristine pressure-induced superconducting dome and Kondo/T* in the parent; source of the m* method | pp. 3–4, 7–11 | matches | none found | high |
| 46 (Kondo et al. 1997) | Source of the LiV2O4 γ = 420 comparison | p. 8, p. 12 | matches | none found | high |
| 9 (Nakatsuji et al. 2003) | One of the d-electron heavy-fermion comparisons | pp. 3, 7 | matches | none found | high |
| 45 (Nie et al. 2025) | Source for γ and m*; also the most direct evidence on the pairing state | pp. 7–8 | matches | none found | high |
| 17 (Kim et al. 2024) | Support for miassite's Tc and unconventional character | p. 3 | matches | none found | high |
| 18, 22 (Naren et al.) | Prior γ, ΔC/γTc, Hc2 | pp. 3–4, 7 | matches | none found | medium |
| 24 (Koyama et al. 2010) | Prior γ and m*; NMR | pp. 4, 7 | matches | none found | medium |
| 7, 8 | d-electron heavy fermions | pp. 3, 7 | matches | none found | medium |
| 42–44 | Heavy-fermion resistivity analogy and γ comparison | p. 7, SI S3 | ref. 43: first author cited as "Xiao-Wen, J.", record has "Jia" | none found | medium |
| 47, 48, 49 | McMillan formula, T_F, Uemura plot | pp. 8–9 | match | none found | medium |
| 50 (Binder and Young) | Frequency shift as spin-glass hallmark | p. 9 | matches | none found | medium |
| 30–38 | Kondo scattering and its field dependence | p. 6 | match | none found | medium |
| 61–63 | DFT+U method and comparison U values | p. 12, SI | match | none found | low |
| 64 (Crispino et al.) | Hund-metal scenario | p. 12 | matches | none found | low |

Background, low priority: refs. 1–6, 10–16, 20, 21, 23, 25–29, 39–41, 51–55, 57–60. Ref. 56: the first author is garbled in the list ("I., A. V."; the record has Anisimov).

**Incomplete or placeholder citations.** None as placeholders. Several DOIs are printed doubled ("https://doi.org/https://doi.org/…").

**Relevant work not cited.** None identified that a claim depends on.
