# Review of "Tunable first-order transitions and magnetic hysteresis in Bernal pentalayer graphene"

| | |
|---|---|
| Paper | arXiv:2611.31376v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports scanning single-electron-transistor compressibility of five-layer Bernal graphene, finds a staircase of negative-compressibility ridges where Landau levels of different sub-bands cross, and reports Hall-resistance hysteresis in a separate dual-gated device that changes with displacement field D. The compressibility observations stand well, including replication in a second device, and the Hall loops are plainly real features of the traces shown. What is not yet shown is that the two belong together: the data come from different devices, temperatures and displacement fields, with no overlay, and no test separates equilibrium first-order switching from long-lived non-equilibrium currents. The most important reason is that missing link; the abstract's statement that the D dependence follows from compressibility holds only for the D = 0 starting order, since the finite-D level diagrams were built from transport.

**In plain language.** The authors see that electrons in this material rearrange abruptly at certain magnetic fields. In a second sample they see that electrical resistance depends on whether the field is rising or falling, which could be useful for memory. The paper has not yet shown that the second effect is caused by the first.

## 2. What the paper establishes

- The five-layer band structure has one monolayer-like and two bilayer-like branches (A-01), and the zero-field compressibility shows three peaks and broad features (A-03, A-06).
- A rich Landau-level spectrum with interaction-split states and interruptions at level crossings is resolved (B-01, B-02, B-03).
- Extended negative compressibility forms a four-step staircase near 5.5 T (C-01, C-02), persists over a 10 um line (C-08) and recurs in a second, moire-aligned device (C-10), mostly on the electron side (F-07). Two devices and a spatial scan are a real strength.
- A dual-gated device shows Hall loops with sharp steps (D-01), with structured sign changes across density and field (D-02) that differ at D/eps0 = -105 mV/nm (E-01).
- The model reproduces the absence of diagonal ridges at 7 T (C-07); the background statements are supported (A-02, F-03, F-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The hysteresis is not tied to the thermodynamic transitions (D-03, D-07, F-02)

No overlay of the ridge positions (Fig. 2a) on the hysteresis map (Fig. 3b) is given. The compressibility devices have one gate, so D/eps0 = -en/(2 eps0), about +8, -17, -31 and -65 mV/nm at the four 5.5 T transitions (a calculation from the paper's formulae, ignoring residual doping), while Fig. 3b is at D = 0; temperatures are 300 and 10 mK. The largest loops in Fig. 3a lie at higher field than the ridges at the same filling, and the paper itself assigns that feature to filling of one manifold. Features between 5 and 6.5 T have slopes resembling the ridges, so a link is plausible. An overlay at matched D would decide it.

#### I-2: First-order character is consistent with the data but not confirmed (D-04)

Sharp steps and loops suggest switching. No sweep-rate, relaxation, temperature or repeat data are shown. Quantum Hall systems have hysteresis from induced currents that relax over minutes to days [C-010]. Negative compressibility supports a first-order tendency where I-1 is settled.

#### I-3: The mechanism and level assignments rest on a tuned model and a processed spectrum (C-03, B-05)

W, U/W, J and two valley splittings of the mean-field model were chosen for best agreement. The interaction term as printed, summed over all i,j with J = 0, equals U nu^2 and cannot redistribute electrons or make dmu/dn negative (p. 8); a sum over distinct flavours was presumably used (C-05). The simulation's colour scale starts at zero (C-04). Fig. 1f's labels are not tested against a calculated spectrum. Inter-sub-band redistribution remains the natural reading of ridges that move with field.

#### I-4: D dependence is narrower than stated, and not predicted from compressibility (E-04, E-05)

Hysteresis maps exist at two D values; magnitude and onset are not quantified and colour scales saturate. Page 5 states that SET measurements are impossible in the dual-gated device; the finite-D diagrams come from conductance maps at 61, -50 and -78 mV/nm (none at -105) and from the sign reversal being explained. What stands: the sign pattern differs between D = 0 and -105 mV/nm and can be made consistent with a shifted level diagram.

#### I-5: The generality of the sub-band-resource conclusion is not established (F-01)

The B5G demonstration may well be new, but it is one transport device with D-dependent hysteresis at one non-zero D and no repeatable switching. Hysteresis at gate-tuned crossings of levels from two sub-bands was already reported in a GaAs quantum well, the paper's reference [2] [C-002], which the framing does not mention.

## 4. Minor and cosmetic points

- A-05: no fit, uncertainty or Dirac-point values support "constrain" and "determine"; one parameter set matches the zero-field trace qualitatively.
- C-04: the model reproduces the staircase geometry, but replot Fig. 2b on the data's colour scale with line cuts.
- C-05: correct the printed interaction sum (and the dmu/dn prefactor, if G is per flux quantum) and release the code.
- D-08: flavour-by-flavour sign assignments are drawn on a schematic with no energy scale.
- F-04: say that [2] already had sub-band-crossing hysteresis [C-002].
- A-04: Hartree is closer than a linear potential but misses the neutrality peak's position and weight.
- A-07: hopping values differ from those of the cited work (gamma4 doubled).
- A-08: D/eps0 formula lacks 1/eps0.
- B-04: no d.c. data for the reconstructed chemical potential; the energy span looks about twice the integral of the zero-field curve (rough estimate).
- C-06: Fig. 2d marks two occupation jumps; four features are measured at 5.5 T.
- C-09: a common density offset does not identify which levels exchange charge.
- C-11: the source does not mention strain.
- D-05, D-06, E-02: hedged assignments resting on a schematic and an unstated sign rule; Fig. 3d splits (b,-1), which Fig. 2c treats as valley-degenerate.
- E-03, E-06: no Gxx map at the D used; the trilayer comparison names no feature.
- F-06: hysteresis in Bernal trilayer (Rxx) [C-003] and tetralayer (Rxy) [C-004] graphene should be distinguished.
- Fig. 3a offsets are not stated; Fig. 3b saturates at 0.3 kOhm while traces differ by kOhm.

## 6. References

[20], [21] and [22] support their use for crossings in thinner multilayers; [25] supports the analogy, not the mention of strain; [19] supports the model but not the parameter values as used; [2] is an earlier sub-band-crossing case that the framing does not mention; [14] reports hysteresis in a Bernal multilayer by a different mechanism. Background references [1], [3]-[13], [15]-[18], [23], [27], [28] were record-checked at most and not read ([8] not resolved; [10] has a published correction to author affiliations only [C-011]).

## 7. Methods

The SET maps are sharp and replicated (Topic 1). The transport loops are large, but rate, temperature and repeat information is missing (Topic 2). Spectrum reconstruction is disclosed but not quantitative (Topic 3). The model lists its parameters but has an equation error and no sensitivity study (Topic 4). The two experiments are not matched in conditions (Topic 5). Data and code are on request only (Topic 6).

## 8. What would settle the open questions

No Critical finding was made. In order of weight:

1. Ridge positions and hysteresis on one plot at matched D, preferably from one device.
2. Loops at several sweep rates and temperatures, with relaxation at fixed field.
3. Corrected model equations, code, a parameter scan and data-matched colour scale.
4. Calculated Landau spectrum at D = 0 and -105 mV/nm, used to predict hysteresis signs.
5. Loop size and onset at several D, on a second transport device.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: symmetry-broken spectrum resolved | established |
| C-01: negative compressibility near 5.5 T | established |
| C-02: four-step staircase | established |
| C-03: caused by sub-band redistribution | established in part |
| D-03: these transitions are hysteretic | established in part |
| D-04: first-order character confirmed | established in part |
| E-04: D tunes onset, magnitude, sign | established in part |
| E-05: as expected from compressibility ordering | established in part |
| F-01: sub-band as a resource | established in part |
| F-02: local probes linked to transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Three sub-bands | 1 | Supported |  | High |
| A-02 | Device layout | 1 | Supported |  | High |
| A-03 | Zero-field peaks | 1 | Supported |  | High |
| A-04 | Hartree versus linear potential | 2 | Partially Supported | Minor | Medium |
| A-05 | Parameters and Dirac-point energies | 2 | Unsupported | Minor | High |
| A-06 | Origin of the rightmost peak | 2 | Supported |  | Medium |
| A-07 | Source of hopping parameters | 1 | Partially Supported | Minor | High |
| A-08 | Displacement-field formula | 1 | Contradicted | Cosmetic | High |
| B-01 | Symmetry-broken spectrum | 2 | Supported |  | Medium |
| B-02 | Sample quality and interactions | 1 | Supported |  | Medium |
| B-03 | Peaks interrupted at crossings | 1 | Supported |  | High |
| B-04 | Reconstructed chemical potential | 2 | Unsupported | Minor | Medium |
| B-05 | Level assignment at crossings | 2 | Partially Supported | Major | Medium |
| C-01 | Negative compressibility near 5.5 T | 2 | Supported |  | Medium |
| C-02 | Four-step staircase | 2 | Supported |  | High |
| C-03 | Cause: sub-band redistribution | 2 | Partially Supported | Major | Medium |
| C-04 | Model reproduces the staircase | 2 | Partially Supported | Minor | High |
| C-05 | Interaction energy as written | 2 | Contradicted | Minor | High |
| C-06 | Occupation transfer at 5.5 T | 2 | Partially Supported | Minor | Medium |
| C-07 | Sequential filling at 7 T | 2 | Supported |  | Medium |
| C-08 | Spatial reproducibility | 1 | Supported |  | High |
| C-09 | Disorder offset and assignment | 2 | Partially Supported | Minor | Medium |
| C-10 | Second device with moire | 2 | Supported |  | High |
| C-11 | Comparison with twisted trilayer | 1 | Partially Supported | Cosmetic | High |
| D-01 | Rxy differs between sweeps | 2 | Supported |  | High |
| D-02 | Sign pattern in n-B plane | 2 | Supported |  | Medium |
| D-03 | Sub-band transitions are hysteretic | 2 | Partially Supported | Major | Medium |
| D-04 | First-order character confirmed | 2 | Partially Supported | Major | Medium |
| D-05 | Strongest feature: (b,-1) filling | 2 | Partially Supported | Minor | Medium |
| D-06 | Opposite orbital magnetisation | 2 | Partially Supported | Minor | Medium |
| D-07 | Delta Rxy tracks compressibility regions | 2 | Unsupported | Major | High |
| D-08 | Flavour-resolved transitions and sign | 2 | Unsupported | Minor | Medium |
| E-01 | Changes at D/eps0 = -105 mV/nm | 2 | Supported |  | High |
| E-02 | K and Kprime levels exchange | 2 | Partially Supported | Minor | Medium |
| E-03 | Finite-D diagram from conductance maps | 2 | Partially Supported | Minor | High |
| E-04 | D tunes onset, magnitude and sign | 2 | Partially Supported | Major | High |
| E-05 | As expected from compressibility ordering | 2 | Partially Supported | Major | High |
| E-06 | Consistent with trilayer D dependence | 2 | Partially Supported | Minor | Medium |
| F-01 | Sub-band as a resource | 3 | Partially Supported | Major | Medium |
| F-02 | Linking local and macroscopic probes | 2 | Partially Supported | Major | Medium |
| F-03 | Background: interactions and hysteresis | 1 | Supported |  | High |
| F-04 | Prior systems use a single band | 2 | Partially Supported | Minor | Medium |
| F-05 | Bernal multilayer crossings in transport | 1 | Supported |  | High |
| F-06 | No such hysteresis reported before | 2 | Partially Supported | Minor | Medium |
| F-07 | Selectivity to electron side | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Koshino and McCann, PRB 83, 165443 (2011) | full_text | confirmed |
| C-002 | Piazza et al., Nature 402, 638 (1999) | full_text | confirmed |
| C-003 | Datta et al., Nat. Commun. 8, 14518 (2017) | full_text | confirmed |
| C-004 | Chen et al., Nat. Commun. 14, 7925 (2023) | full_text | confirmed |
| C-005 | Stepanov et al., PRL 117, 076807 (2016) | full_text | confirmed |
| C-006 | Shi et al., PRL 120, 096802 (2018) | full_text | confirmed |
| C-007 | Pierce et al., Nat. Phys. 21, 1237 (2025); preprint read | full_text | confirmed |
| C-008 | Koshino and McCann, PRB 79, 125443 (2009) | full_text | confirmed |
| C-009 | Zondiner et al., Nature 582, 203 (2020); preprint read | full_text | confirmed |
| C-010 | Pioro-Ladriere et al., arXiv:cond-mat/0503438 | full_text | confirmed |
| C-011 | Zhou et al., Author Correction, Nature 601, E2 (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data or code; values were read from figures.
- Preprint versions of several sources were read, not the journal versions.
- "Full text" means the relevant passages of the downloaded text were searched and read, not every page.
- Background references were not read; the search for prior hysteresis work was limited.
- The sweep protocol is not reported, so artefact explanations could be neither confirmed nor excluded.
