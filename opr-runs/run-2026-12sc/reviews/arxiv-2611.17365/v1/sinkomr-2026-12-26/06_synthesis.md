# Review of "Observation of Non-Equilibrium Phonon Loss Across a Solid-Superfluid Interface"

| | |
|---|---|
| Paper | arXiv:2611.17365v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a TES-based silicon phonon calorimeter loses more than 99 % of its signal when coated or immersed in superfluid helium, and draws consequences for dark matter detectors and superconducting qubits. The central measurement holds, given the stated and physically reasonable assumption that helium does not change how many laser photons reach the chip. Loss into the helium is the best explanation offered. Two kinds of statement go materially further than the evidence: the claim to be the first probe above the superfluid's stable energies, and the unqualified conclusion that submerged sensors will not benefit the dark matter target, drawn from one low-coverage device. Smaller points concern the 99 % figure for qubit chips, parasitic power as the possible whole cause of the bias-power rise, and the Poisson-calibration appendix.

**In plain language.** A very sensitive thermometer-like sensor on a silicon chip was flashed with light, with and without liquid helium around it. With helium, almost all of the vibration energy that normally reaches the sensor disappears. That is clearly shown. The claims that this is a first, and that it predicts how much other devices will gain, are not.

## 2. What the paper establishes

- The dry detector resolves single 3.06 eV photons (A-01) and collects 19.2 % of the energy (A-02).
- Bias power rises by 12 fW with a film and 4 fW more in bulk, in steps tied to the fills (B-01, B-02, B-07). The unchanged fitted Tc favours a change in thermal coupling (B-04).
- Wet collection efficiencies of about 0.16 %, a drop of over 99 % (C-01, C-02), with wet resolutions near 70-76 eV (C-03).
- Phonon energy reaches the sensor much sooner when wet while the sensor's own response barely changes (C-04), which with the signal drop points to a surface sink due to helium (D-01, D-03).
- The observed loss far exceeds what acoustic-mismatch-type transmission gives, and the toy-model arithmetic reproduces (D-04, D-05, D-06).
- A sensor like this one cannot detect 16 eV photons when wet (F-04).

The separation of statistical from correlated systematic errors in Table I, the dry-film-bulk sequence and the open reporting of the disagreeing Poisson calibration are methods done well.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Priority over earlier transmission work (E-01, E-02)

The abstract calls this "the first probe" of solid-to-superfluid transmission above 1.49 meV, and Sec. IV B says no study has probed such energies. Heat-pulse experiments reported transmission of high-frequency phonons from silicon into superfluid helium with a maximum near a 5 K heater temperature [C-001], and transmission of diffusely scattered phonons from sapphire [C-002]. A 5 K Planck spectrum carries about half its energy above 1.49 meV (estimate). The calorimeter of the paper's ref. [4] also lost signal under a helium film [C-003]. Only abstracts of the two heat-pulse papers were read, so what remains new should be checked by an expert. What survives: this is a calorimetric measurement with a photon-generated athermal population. A discussion of that literature would resolve it.

#### I-2: Carrying the result to other sensors (F-01)

One device with 1.5 % aluminium coverage was measured. In the paper's own toy picture the collected fraction depends strongly on coverage (roughly 0.34 f/(0.34 f + p), an illustrative estimate with p ≈ 0.6 chosen to reproduce the observed loss). "Submerged sensors will not benefit" is therefore shown for this design only. Sec. IV C 1 mentions less leaky sensors as an option, but the abstract drops that qualification. A high-coverage device in the same cell would decide it.

## 4. Minor and cosmetic points

- B-03: parasitic power as the whole cause of the bias-power rise. For a temperature-independent extra load Q, Eq. A1 keeps its form but the fitted Tc drops: Tc' = Tc (1 − Q/P0)^(1/β). With Table I, a load removed by helium would put the dry Tc at about 53.1 mK (from the film fit) or 52.5 mK (from bulk); it is 53.7 ± 0.1 mK. A constant load can be at most part of the effect; a temperature-dependent one is not excluded. Appendix A already says the question is open, so no conclusion changes.
- F-03: the "as much as a 99% reduction" for qubit chips carries over a sensor's signal drop. With 50-90 % metal coverage the same toy estimate gives roughly 3-5 fold.
- G-02, G-04: the Poisson and photon-transfer calibrations differ by factors of 10 and 21. Position dependence, offered as the cause, was not measured, and "unambiguous" is stronger than one unmonitored photon number and mismatched noise levels allow.
- A-03: no earlier collection-efficiency value found in the cited work.
- A-04: a stable χ² shows unchanged pulse shape, not amplitude linearity.
- B-05: "larger than would be expected" from conduction has no estimate behind it.
- D-02: the quasiparticle-diffusion thesis could not be read.
- D-08: ref. [36] measures the thermal phonon density of states, not the athermal population.
- G-03: δ uncertainties are statistical only; converted laser-off variances (4.7, 5.9 nA²) exceed the Fig. 8 intercepts (3.32, 3.70 nA²).
- G-05: the qubit advantage from position dependence is not analysed.
- Note on G-01 (verdict Supported): the eV axes of Fig. 8 imply about 9 % more eV per nA than 3.06 eV divided by the printed slopes.
- No data or code availability statement; trace counts, cuts and film thickness are not given.

## 6. References

Refs. [33] and [45] support their use. [4] supports its use but its film-induced signal loss is not discussed. [7], [8], [32] and [41] support in part. [36] does not support the sentence it is attached to. [31] could not be read.

## 7. Methods

Dry calibration on resolved photon peaks and the electrothermal characterization are sound. The wet calibration is a transfer without a flux monitor. The mean-variance analysis has an unexplained noise mismatch. One device and one cooldown; no return to the dry state. No data statement.

## 8. What would settle the open questions

1. Compare with the heat-pulse transmission literature (I-1).
2. Measure a high-coverage device wet and dry (I-2).
3. Monitor the photon flux at the chip (or use an X-ray line or witness sensor) in all three states.
4. Record laser-off traces alongside the mean-variance data and process them identically.
5. Fit Table I jointly with a shared Tc and a parasitic-load term.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: bias power rises when wet | established |
| B-07: more conduction or less parasitic power | established |
| C-01: wet ECEs 0.164 % and 0.158 % | established |
| C-02: suppression over 99 % | established |
| D-01: loss is transmission into helium | established |
| E-01: first probe above 1.49 meV | established in part |
| F-01: submerged sensors will not benefit | established in part |
| F-02: helium may help qubits as a phonon sink | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dry resolution and photon calibration | 2 | Supported | none | High |
| A-02 | Dry collection efficiency | 2 | Supported | none | High |
| A-03 | Agreement with earlier devices | 1 | Unsupported | Minor | Medium |
| A-04 | Linearity check | 1 | Partially Supported | Minor | Medium |
| A-05 | Earlier resolutions | 1 | Supported | none | High |
| B-01 | Bias power rises when wet | 1 | Supported | none | High |
| B-02 | Change tied to the fills | 1 | Supported | none | High |
| B-03 | Parasitic power as the whole explanation | 2 | Contradicted | Minor | Medium |
| B-04 | Unchanged Tc points to conduction | 2 | Supported | none | Medium |
| B-05 | Size expected from conduction | 2 | Unsupported | Minor | High |
| B-06 | Dry heater fit | 1 | Supported | none | High |
| B-07 | Conclusion on bias power | 1 | Supported | none | High |
| C-01 | Wet collection efficiencies | 2 | Supported | none | Medium |
| C-02 | Suppression by over 99 % | 2 | Supported | none | Medium |
| C-03 | Wet resolutions | 1 | Supported | none | High |
| C-04 | Faster energy arrival | 2 | Supported | none | High |
| D-01 | Loss is transmission into helium | 2 | Supported | none | Medium |
| D-02 | Quasiparticle diffusion unaffected | 2 | Cannot Evaluate | Minor | Low |
| D-03 | Pulse shape and early collection | 2 | Supported | none | Medium |
| D-04 | Losses exceed the standard estimate | 2 | Supported | none | High |
| D-05 | Toy-model bound | 2 | Supported | none | High |
| D-06 | Transmission well above 1 % if ballistic | 2 | Supported | none | Medium |
| D-07 | Loss mainly above 1.49 meV | 2 | Supported | none | Low |
| D-08 | Source for the phonon population | 2 | Unsupported | Minor | High |
| E-01 | First probe above 1.49 meV | 2 | Partially Supported | Major | Medium |
| E-02 | No earlier studies above 1.49 meV | 2 | Contradicted | Major | Medium |
| F-01 | No benefit from submerged sensors | 2 | Partially Supported | Major | Medium |
| F-02 | Helium as a phonon sink for qubits | 2 | Supported | none | Medium |
| F-03 | 99 % reduction on qubit chips | 2 | Unsupported | Minor | Medium |
| F-04 | Design options for submerged arrays | 2 | Supported | none | High |
| G-01 | Poisson-based resolutions | 1 | Supported | none | High |
| G-02 | Tension from position dependence | 2 | Partially Supported | Minor | Medium |
| G-03 | Values of δ | 2 | Partially Supported | Minor | Medium |
| G-04 | Unambiguous demonstration | 2 | Partially Supported | Minor | Medium |
| G-05 | Position dependence as a qubit advantage | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Swanenburg and Wolter 1974 | abstract | confirmed |
| C-002 | Taborek and Goodstein 1980 | abstract | confirmed |
| C-003 | HeRALD 2024 (arXiv) | full_text | confirmed |
| C-004 | Matava and Williams 2026 (arXiv) | full_text | confirmed |
| C-005 | Martinez et al. 2019 (arXiv) | full_text | confirmed |
| C-006 | Kim et al. 2015 (OSTI) | full_text | confirmed |
| C-007 | Tanatarov et al. 2010 (arXiv) | full_text | confirmed |
| C-008 | Bui et al. 2025 (arXiv) | full_text | confirmed |
| C-009 | Armatol et al. 2026 (arXiv) | full_text | confirmed |
| C-010 | Li et al. 2025 | abstract | confirmed |
| C-011 | Msall and Wolfe 1997 | abstract | confirmed |
| C-012 | Wichert et al. 1995 | abstract | confirmed |
| C-013 | Adamenko and Nemchenko 2014 (arXiv) | full_text | confirmed |
| C-014 | Wyatt and Page 1978 (dropped in verification) | abstract | removed |
| C-016 | Swartz and Pohl 1989 | abstract | confirmed |
| C-017 | Osterman 2023 thesis | none | unverified |

## Appendix C: Limits of this review

- The Osterman thesis [31] was not read, so D-02 cannot be judged.
- The two heat-pulse papers behind I-1 and several others were read as abstracts only; publisher and some repository hosts were refused by this session's network settings.
- Preprints or repository copies were read for [4], [8], [32], [33], [36], [45]; published versions were not opened.
- Moore's thesis (the 70 % pair-breaking input), Ramiere et al. [16] and the other background references were not opened.
- No raw data are available. Values read or digitized from Figs. 4, 6 and 8 carry reading uncertainties of a few per cent.
- The coverage-scaling and Planck-spectrum estimates are the review's own, illustrative calculations.
