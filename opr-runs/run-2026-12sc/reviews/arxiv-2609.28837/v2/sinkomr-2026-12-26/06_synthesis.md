# Review of "Imaging how fluctuations destroy superconductivity in two dimensions"

| | |
|---|---|
| Paper | arXiv:2609.28837v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps the superfluid stiffness of six gate-tunable InAs/Al island arrays with a scanning SQUID. The measurements hold up well: the critical temperature scales sublinearly with stiffness (reproduced here from the released raw data), and reproducible stripe-like inhomogeneity appears at low density together with anomalous-metal transport. The exclusion of a classical description holds for the one junction model tested, a short junction. The step from there to quantum fluctuations, both as the cause of the suppression and as the amplifier of inhomogeneity, is not established. The main reason is that it rests on excluding one model; no measurement isolates quantum fluctuations, and with the paper's own charging energy the standard array model gives only a small effect at high density. The body of the paper calls this a hypothesis; the abstract states it more firmly.

**In plain language.** The authors made pictures of how strongly superconductivity holds together across tiny patterned devices. The pictures and temperature curves are solid. The explanation offered, that quantum jitter destroys the superconductivity, has not been tested. Other explanations remain open.

## 2. What the paper establishes

- Device description, calibration and capacitance estimates (A-01, A-02, A-04, A-05). The conversion to stiffness checks against an analytic formula.
- The shape of the stiffness curves and the absence of a visible BKT jump (B-01, B-02).
- A sublinear law Tc,φ ∝ ρs0^0.3 (B-05, B-06). Reanalysis of the released traces gives a pooled exponent of 0.24–0.33 under onset thresholds from 0.02 to 0.3 K or 1–10% of ρs0.
- Tc,φ follows stiffness, not normal-state conductance (B-07), confirmed here by comparing the two gate branches at equal conductance. The non-single-valued stiffness–conductance relation (B-08).
- Independence of the classical-model result from the interface parameter γB, within the short-junction family (C-03).
- Uniform response at high density, reproducible large-scale inhomogeneity at low density, and its co-occurrence with anomalous-metal transport in all three arrays with transport (E-01, E-02, E-03, E-05, E-06, E-10; F-03). F-01 also stands.

The release of raw data and analysis code, the raw-data view of the background subtraction and the plain statement that electron temperature was not measured are strengths of the work as presented.

## 3. Main problems

### 3.1 Critical

#### I-1: Quantum fluctuations are inferred, not shown (D-01)

The attribution rests on the failure of a classical XY model with an assumed junction energy. No model with charging or dissipation is computed and no parameter isolates quantum effects. With the paper's EC ≈ 0.20 K (E0 = 8EC = 1.60 K), a harmonic estimate made in this review gives a stiffness reduction exp(−0.24 √(E0/EJ)): 7% at EJ/kB = 18.6 K and 26% at 1 K, while the data at peak density sit about a factor of two below the classical curve at 1.2 K. At the low-stiffness end, where EJ approaches EC, the same theory expects large quantum fluctuations; the measurements do not isolate them there either. The estimate is for the standard self-charging array; a proximity-specific quantum mechanism (Feigel'man and Larkin, C-011; invoked by Han et al., C-006) is not excluded, but it is not calculated or tested here. The body says "We hypothesize" (p. 9) and "may suppress" (p. 13); the rating applies to the abstract's statement. What would resolve it: arrays differing only in charging energy or shunting, or a model with measured parameters that reproduces ρs(T).

#### I-2: Fluctuations amplifying inhomogeneity into an anomalous metal is not shown (E-09)

The data show co-occurrence. On a logarithmic scale the released ρs0(Vg) of b = 200 nm is about ten times steeper near depletion (29 per volt at −1.48 V) than at −1.22 V, where the maps are still uniform (about 3 per volt), and below 1 per volt between −0.9 and 0 V. Fixed variations in local density would be magnified accordingly, with no separate amplification mechanism, although the measured slope could itself contain fluctuation effects. The paper's own reading of the maps is density inhomogeneity (pp. 11–12); that quantum fluctuations amplify it is stated as "may" in the text and without it in the abstract. What would resolve it: a contrast larger than this slope and an independent disorder estimate predict, together with a signature specific to quantum fluctuations.

### 3.2 Major

#### I-3: The exclusion of classical behaviour holds for one junction model (C-02, C-04)

EJ(T) comes from short-junction theory with a model induced gap and is not measured; the paper says its conclusion assumes these forms (p. 9), but the abstract's statement on thermal fluctuations does not. Diffusive junction theory gives a different EJ(T) once the Thouless energy is no longer above the gap (Dubos et al., C-001). Short junctions are likely at peak density for small spacings, so the objection weighs most at low density and for b = 400–500 nm, where transport is missing or partial. The narrower statement that is established: thermal XY fluctuations acting on the short-junction EJ(T) cannot produce the observed Tc,φ. What would resolve it: critical current against temperature of single junctions from the same wafer.

#### I-4: Quantum phase slips are not identified (E-08)

No phase-slip temperature law, current dependence or other specific signature is shown. Heating remains a documented competing source of saturation (C-003, C-004), and the paper states it cannot exclude it. What would resolve it: electron thermometry and Rs(T, I).

## 4. Minor and cosmetic points

- A-03: linearity of the magnetic response is shown for b = 200 nm at peak density and one b = 150 nm gate value only.
- A-06: the second-subband explanation is plausible from prior work (C-009), but the Supplementary Information the text points to has no such data.
- B-03: Tc,φ is defined with 0.1 K, but the released b = 400 nm analysis uses 0.2 K; the exponent barely changes.
- B-04: with a threshold proportional to ρs0, T* falls with ρs0 for b = 150–250 nm but not consistently for 300–500 nm.
- C-01: "ρs(T) ≫ Tc,Al over nearly all of the parameter space" conflicts with the data; 47% of measured (Vg,T) points below 1.9 K (ρs0 > 0.2 K) exceed 1.9 K.
- D-02: the role of dissipation is not isolated.
- E-04: independence of scan direction and drive frequency is asserted; the stripes run along the fast scan axis, though they repeat over 10 days.
- E-07: all stripes are transverse to the Hall bar; a common directional cause (growth cross-hatch, C-005, or lithography) is an untested alternative to random impurities.
- E-11: the insensitivity of transport to current is stated but the transport data at different currents are not shown.
- F-02: "existing models" should read classical models; cited sources offer their own models (C-006, C-008).
- Internal: Vg,peak for b = 300 nm is −0.700 V in Fig. 3a and −0.775 V in the Fig. S23 caption.
- Reference [22] carries a publisher correction about the corresponding author (C-012); no claim rests on it. Reference [74] has no identifier.

## 6. References

[45] and the data release [80] support their use. [21] and [24] support the Tc statement only against classical models (C-006, C-008). [23] supports the three-regime statement; a comparison of Tc with theory was not found in the passages searched. [29] supports the heating concern, including the 150 mK figure. Dubos et al., not cited by the paper, is the outside benchmark for junction length.

## 7. Methods

Conversion to stiffness and background subtraction are documented and sound at the level the conclusions need (topics 1, 2), with absolute onset thresholds and one undisclosed per-array difference. The Monte Carlo is well cross-checked; its input EJ(T) is the weak point (topic 3). No control isolates the proposed fluctuation mechanisms (topic 4). Heating is partly addressed (topic 5). Data and code are public; all six arrays share one die (topic 6).

## 8. What would settle the open questions

1. **(Critical)** Arrays or gate geometries that change charging energy or shunting at fixed EJ (D-01).
2. **(Critical)** Stripe contrast compared with the measured ρs0(Vg) slope and an independent disorder estimate; an array rotated 90° or post-measurement imaging of stripe positions (E-09, E-07).
3. Single-junction IcRN(T) against spacing and gate (C-02, C-04).
4. Rs(T, I) and electron thermometry in the anomalous-metal regime (E-08, E-11).
5. A current series inside and outside a stripe, and one rotated-scan map (A-03, E-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: Tc,φ ∝ ρs0^0.3 | established |
| C-02: suppression beyond thermal fluctuations | established in part |
| C-04: inconsistent with standard junction models | established in part |
| D-01: quantum fluctuations suppress superconductivity | not established |
| E-02: uniform at high density | established |
| E-03: inhomogeneity at low density | established |
| E-05: anomalous metal appears with inhomogeneity | established |
| E-09: fluctuations amplify inhomogeneity and produce the metal | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | six arrays on one die | 1 | Supported | — | High |
| A-02 | conversion uncertainty −10%/+20% | 1 | Supported | — | High |
| A-03 | linear response | 1 | Partially Supported | Minor | High |
| A-04 | charging energies | 1 | Supported | — | High |
| A-05 | short and ballistic junctions at peak density | 1 | Supported | — | Medium |
| A-06 | cause of the density peak | 1 | Partially Supported | Minor | Medium |
| B-01 | shape of ρs(T) | 1 | Supported | — | High |
| B-02 | no clear BKT jump | 1 | Supported | — | High |
| B-03 | definition of Tc,φ | 1 | Partially Supported | Minor | High |
| B-04 | T* falls with ρs0 | 2 | Partially Supported | Minor | Medium |
| B-05 | sublinear scaling Tc,φ ∝ ρs0^0.3 | 2 | Supported | — | High |
| B-06 | per-array fit summary | 1 | Supported | — | High |
| B-07 | Tc,φ follows ρs0, not σN | 2 | Supported | — | High |
| B-08 | σN changes something besides EJ | 1 | Supported | — | High |
| C-01 | EJ ≥ ρs ≫ Tc,Al over nearly all parameter space | 1 | Contradicted | Minor | High |
| C-02 | suppression beyond thermal phase fluctuations | 2 | Partially Supported | Major | Medium |
| C-03 | independent of γB | 1 | Supported | — | Medium |
| C-04 | inconsistent with standard junction models | 2 | Partially Supported | Major | Medium |
| D-01 | quantum fluctuations suppress superconductivity everywhere | 3 | Unsupported | Critical | Medium |
| D-02 | depletion reduces dissipation and destroys order | 2 | Unsupported | Minor | Medium |
| E-01 | superconductor to anomalous metal to insulator | 1 | Supported | — | High |
| E-02 | uniform at high density | 1 | Supported | — | High |
| E-03 | large-scale inhomogeneity at low density | 2 | Supported | — | High |
| E-04 | stability and independence of measurement settings | 1 | Partially Supported | Minor | High |
| E-05 | anomalous metal appears with inhomogeneity | 2 | Supported | — | Medium |
| E-06 | quenched origin | 1 | Supported | — | High |
| E-07 | charged-impurity puddles | 2 | Partially Supported | Minor | Medium |
| E-08 | quantum phase slips drive the anomalous metal | 3 | Unsupported | Major | High |
| E-09 | quantum fluctuations amplify inhomogeneity and produce the metal | 3 | Unsupported | Critical | Medium |
| E-10 | ρs vanishes near RN ≈ RQ | 1 | Supported | — | High |
| E-11 | transport insensitive to source-drain current | 2 | Unsupported | Minor | High |
| F-01 | anomalous metals are widely observed | 1 | Supported | — | High |
| F-02 | Tc falls faster than existing models predict | 2 | Partially Supported | Minor | Medium |
| F-03 | value of real-space imaging | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dubos et al. / doi:10.1103/PhysRevB.63.064502 | full_text | confirmed |
| C-002 | Fazio and van der Zant / arXiv:cond-mat/0011152 | full_text | corrected |
| C-003 | Léonard et al. / arXiv:2409.09835 | full_text | confirmed |
| C-004 | Kapitulnik et al. / doi:10.1103/RevModPhys.91.011002 | full_text | confirmed |
| C-005 | Lei et al. / arXiv:2603.07303 | full_text | confirmed |
| C-006 | Han et al. / doi:10.1038/nphys2929 | full_text | confirmed |
| C-007 | Bøttcher et al. / doi:10.1038/s41567-018-0259-9 | full_text | confirmed |
| C-008 | Bøttcher et al. / arXiv:2210.00318 | full_text | confirmed |
| C-009 | Zhang et al. / doi:10.1103/PhysRevMaterials.7.056201 | full_text | confirmed |
| C-010 | Bishop-Van Horn et al. / doi:10.5281/zenodo.22698999 | full_text | confirmed |
| C-011 | Feigel'man and Larkin / doi:10.1016/S0301-0104(98)00075-5 | full_text | confirmed |
| C-012 | Chen et al., publisher correction / doi:10.1038/s41467-018-06960-1 | full_text | confirmed |

## Appendix C: Limits of this review

- Outside sources were read as arXiv preprints, mostly in the passages relevant to the point; published versions were not opened.
- The dissipative-transition references [9]–[12], [18] and the puddle references [59]–[66] were checked as records at most, not read. Emery–Kivelson [35] and Lobb et al. [43] were not opened.
- The reanalysis re-implements the released processing for the cooling sweeps; it did not run the authors' code, and did not analyse the imaging scans.
- The quantum-fluctuation estimate is a harmonic, self-capacitance approximation made in this review, without dissipation or disorder.
- No Monte Carlo or long-junction simulation was run.
