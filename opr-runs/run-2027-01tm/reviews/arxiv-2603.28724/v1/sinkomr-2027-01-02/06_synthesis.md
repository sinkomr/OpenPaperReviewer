# Review of "Robust Floquet-induced gap in irradiated graphite"

| | |
|---|---|
| Paper | arXiv:2603.28724, v1 |
| Notices on the paper | none found (arXiv listing; Crossref record of the published DOI) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports time-resolved photoemission from graphite pumped at 415 meV and finds light-induced gaps in the valence and conduction bands, with replica bands, during the pump pulse. The existence of the splitting is supported: peaks in both bands separate while the pulses overlap, move to both sides of their reference positions, and their gap centres lie one photon apart. Three conclusions are narrower than written. The states measured are the monolayer-like cone near H, where interlayer splitting vanishes, so robustness against interlayer coupling is not tested. The explanation that the gap is seen before scattering sets in conflicts with published carrier-scattering times of tens of femtoseconds. Timing alone does not separate the Floquet origin from other pump-field effects. A smaller point: the quoted gap sizes are peak separations at momenta that the paper's own reference spectra place off resonance, by about 125 meV for the 220 meV value.

**In plain language.** A strong infrared laser pulse briefly changes the allowed energies of electrons in graphite, opening small gaps while the pulse is on. The data support that this happens. They do not show how large the gap is very precisely, or that the layered structure of graphite was really put to the test.

## 2. What the paper establishes

- A single linear cone, consistent with probing near H (A-04), with resonance momenta inside the measured window (A-01 to A-03).
- At time zero, intensity breaks and replicas appear (B-01, B-02); the replica trace follows the pulse overlap while the conduction-band population decays over hundreds of femtoseconds (B-03, B-05, E-02).
- Peaks split in both bands during overlap only (C-02, C-03, C-07, C-08, D-02), giving a light-induced gap (D-03) that is not caused by the long-lived photocarriers (D-04).
- Done well: raw energy curves and component peaks are shown alongside processed images; delays of ±200 fs serve as a null; differential images make the replicas visible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Interlayer coupling is not tested (E-01)

The measurement is near H, where the π bands of graphite are degenerate [C-002] and the dispersion resembles graphene, as the paper says. Its outlook leaves open whether the band splitting at other kz affects the gap. What stands: a resonant transient gap in the monolayer-like states of bulk graphite, with photocarriers present. Resolution: repeat at photon energies that reach K.

#### I-2: The timescale explanation (E-03, B-06)

Population relaxation over hundreds of femtoseconds is shown (E-02). It does not measure when scattering starts or how fast phase is lost. Carrier–carrier redistribution takes about 25 fs in graphene [C-003] and equilibration within 30 fs in graphite films (abstract only) [C-004]; one earlier study attributes the absence of graphene gaps to about 10 fs scattering, recoverable at high field [C-005]. A plausible alternative, which is a hypothesis, is that the coherent coupling is strong enough to survive fast scattering. Resolution: a dephasing estimate during the pulse.

#### I-3: Floquet origin from timing alone (D-01)

Gap and replicas coincide with pulse overlap, which any pump-field effect would. Replicas also arise from dressing of the outgoing electron, which opens no gap [C-007]. The splitting and its energy positions are the stronger evidence. A fluence series (gap ∝ field) and polarization dependence would close it; neither is given.

## 4. Minor and cosmetic points

- C-05: the 220 meV at k9 is a peak separation about 125 meV off resonance (reference bands 0.29 eV apart); the gap there is probably 0.18 eV or less. The 158 meV at k3 carries the paper's conclusions.
- C-06: "overall similar" to graphene holds as an order of magnitude only: 158 meV against 241 ± 18 meV at 4.1 mJ/cm² and a higher photon energy [C-001]. Scaling gives about 320–380 meV for graphite if pump geometry and surface transmission match, which is not stated.
- B-04: the few-picosecond relaxation time attributed to ref. 42 could not be checked beyond its abstract.
- B-08: the two-component split of the G4 trace rests on one fit whose constraints are not given.
- C-01: EDCs at k10 and k11 do change (ticks move by about 90 and 50 meV), contrary to the sentence saying curves away from resonance do not.
- C-04: state the detuning and the origin of ±15 meV; quote the conduction-band gap.
- C-09: at −200 fs only the valence band is occupied, so "gapless" is tested there only for it.
- C-10: the gap is still 95–105 meV at ±67 fs, so it outlasts a 114 fs width; it follows the root of the sideband envelope.
- E-04: ref. 42's abstract says monolayer graphene relaxes much faster, not slightly.
- E-07: ref. 22 reports WSe2 results and absent gaps in graphene; it does not fit "Floquet-Volkov interference".
- E-08: ref. 38 treats chirally stacked multilayer graphene, not graphite; ref. 35's abstract concerns harmonic generation, not band engineering.
- Wording: "(d)" for the 200 fs image should be Fig. 3(b); "Fig. 1(c)" for S2 should be Fig. 2(c); "scattering channels in graphene" (p. 2) appears to mean graphite; ref. 33 lacks volume and pages.

![Fig. 3(c),(d) energy curves with tick marks](figures/fig3cd.png)

*What to look at: compare the k10 and k11 tick marks between (c), 0 fs, and (d), 200 fs, and the CB–VB tick separation at k3 and k9 in (d). From Fig. 3 of Wang et al., arXiv:2603.28724v1; cropped to panels (c) and (d) and rescaled.*

## 6. References

Supported: refs. 27, 32, 34, 37, 39. Supported in part: 22, 33, 36, 38, and 42 (abstract only). Could not judge: 35 (abstract only). Ref. 20 supports its introductory use and, with Breusing et al. (not cited by the paper), runs against the paper's timescale argument.

## 7. Methods

Sound: delay nulls, raw curves beside processed images, visible component fits, differential images. Gaps: pump duration, angle, field and resolutions are not given; the gap is not defined at the crossing by a momentum scan; no fluence, polarization or kz dependence; fit parameters and second-derivative settings are absent; one sample with no stated repeats; no data statement.

## 8. What would settle the open questions

1. Splitting against momentum through both crossings (C-04, C-05).
2. Gap against fluence and pump polarization (I-3, C-06).
3. Photon-energy scan toward K (I-1).
4. Dephasing or linewidth analysis during the pulse (I-2).
5. Pump parameters, fit details and data deposit.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-03: gaps in both bands with sidebands | established |
| D-04: distinct timescales separate origins | established |
| E-01: robust despite interlayer coupling and photo-excitation | established in part |
| D-01: Floquet origin from the time domain | established in part |
| E-05: platform for light-engineered phases | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample | 1 | Supported |  | Medium |
| A-02 | Pump fluence | 1 | Supported |  | Medium |
| A-03 | Resonance condition | 1 | Supported |  | High |
| A-04 | Probing near H | 1 | Supported |  | Medium |
| B-01 | Suppression at resonance | 1 | Supported |  | High |
| B-02 | Replicas appear | 1 | Supported |  | High |
| B-03 | Conduction-band dynamics | 1 | Supported |  | High |
| B-04 | Picosecond relaxation near E_F | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | S3 confined to overlap | 1 | Supported |  | High |
| B-06 | Scattering versus Floquet formation | 2 | Partially Supported | Major | Medium |
| B-07 | Two-component fit of S2 | 1 | Supported |  | Medium |
| B-08 | Two components of G4 suppression | 2 | Partially Supported | Minor | Medium |
| C-01 | Off-resonance EDCs unchanged | 1 | Contradicted | Minor | High |
| C-02 | Multi-peak structure | 1 | Supported |  | High |
| C-03 | Splitting at k3 | 2 | Supported |  | Medium |
| C-04 | Gap at k3 | 2 | Partially Supported | Minor | Medium |
| C-05 | Gap at k9 | 2 | Unsupported | Minor | Medium |
| C-06 | Comparison with graphene | 2 | Partially Supported | Minor | Medium |
| C-07 | Gap and recovery in extracted bands | 2 | Supported |  | Medium |
| C-08 | Gap in VB and CB near zero | 2 | Supported |  | Medium |
| C-09 | Gapless away from overlap | 1 | Partially Supported | Minor | High |
| C-10 | 114 fs window | 1 | Partially Supported | Minor | Medium |
| D-01 | Floquet origin from the time domain | 2 | Partially Supported | Major | Medium |
| D-02 | Gap only with drive | 2 | Supported |  | Medium |
| D-03 | Gaps in both bands with sidebands | 2 | Supported |  | Medium |
| D-04 | Timescales separate origins | 2 | Supported |  | Medium |
| E-01 | Robust against interlayer coupling | 3 | Partially Supported | Major | Medium |
| E-02 | Relaxation much longer than window | 1 | Supported |  | Medium |
| E-03 | Gap seen before scattering | 2 | Contradicted | Major | Medium |
| E-04 | Slight increase to graphite | 1 | Partially Supported | Minor | Medium |
| E-05 | Platform for quantum phases | 2 | Supported |  | Medium |
| E-06 | Graphene precedent | 1 | Supported |  | Medium |
| E-07 | Reports of Floquet states in graphene | 1 | Partially Supported | Minor | Medium |
| E-08 | Graphite theory background | 1 | Partially Supported | Minor | Medium |
| E-09 | Dual role of the pump | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Wang et al., Observation of Floquet-induced gap in graphene, Nature Materials (2026) | full_text | confirmed |
| C-002 | S. Y. Zhou et al., First direct observation of Dirac fermions in graphite, Nature Physics 2, 595 (2006) | full_text | confirmed |
| C-003 | I. Gierz et al., Tracking primary thermalization events in graphene with photoemission at extreme time scales, Phys. Rev. Lett. 115, 086803 (2015) | full_text | confirmed |
| C-004 | M. Breusing, C. Ropers, T. Elsaesser, Ultrafast carrier dynamics in graphite, Phys. Rev. Lett. 102, 086809 (2009) | abstract | confirmed |
| C-005 | S. Aeschlimann et al., Survival of Floquet-Bloch states in the presence of scattering, Nano Letters 21, 5028 (2021) | full_text | confirmed |
| C-006 | H. Zhang et al., Spatial-temporal imaging electronic dynamics in few-layer graphene, 2D Materials 12, 011002 (2025) | abstract | confirmed |
| C-007 | F. Mahmood et al., Selective scattering between Floquet-Bloch and Volkov states in a topological insulator, Nature Physics 12, 306 (2016) | full_text | confirmed |
| C-008 | F. Wang et al., Light-field dressing of transient photoexcited states above the Fermi energy, Phys. Rev. Lett. 134, 146401 (2025) | full_text | confirmed |
| C-009 | A. K. Gupta, O. E. Alon, N. Moiseyev, Generation and control of high-order harmonics by the interaction of an infrared laser with a thin graphite layer, Phys. Rev. B 68, 205101 (2003) | abstract | confirmed |
| C-010 | T. Oka, H. Aoki, All optical measurement proposed for the photovoltaic Hall effect, J. Phys.: Conf. Ser. 334, 012060 (2011) | full_text | confirmed |
| C-011 | H. L. Calvo, J. E. B. Vargas, L. E. F. Foa Torres, Floquet boundary states in AB-stacked graphite, Phys. Rev. B 101, 075424 (2020) | full_text | confirmed |
| C-012 | S. Li, C.-C. Liu, Y. Yao, Floquet high Chern insulators in periodically driven chirally stacked multilayer graphene, New J. Phys. 20, 033025 (2018) | full_text | confirmed |
| C-013 | M. Merboldt et al., Observation of Floquet states in graphene, Nature Physics 21, 1093 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- The published version (Chinese Physics Letters) and its possible changes were not opened.
- Breusing et al. and refs. 35 and 42 were read as abstracts only. arXiv preprints stand in for the published versions of refs. 20, 22, 27, 32, 33, 34, 36–39.
- No raw data: peak positions are read from the paper's tick marks (about ±0.01 eV) and may differ from its fits. The detuning estimate uses a two-level model.
- The scaling estimate for the graphite gap assumes graphene-study geometry and optical constants.
- Refs. 30, 31 and 40 and background references were not opened.
