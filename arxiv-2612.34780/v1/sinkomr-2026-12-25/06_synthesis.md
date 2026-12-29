# Review of "Thermomagnetic Flux Avalanches Triggered by External Perturbations in Metastable Critical States of Nb Films"

| | |
|---|---|
| Paper | arXiv:2612.34780v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper applies field sweeps, current pulses and temperature ramps to 200 nm Nb films and images the flux with magneto-optics, with magnetometry on one sample. The main observations hold: a bounded dendritic-avalanche region under field sweeps, pulse-triggered dendrites on the edge where transport and shielding currents add, smooth asymmetric flux motion at 7 K, a width-dependent onset field, and avalanches during warming. The unifying conclusion, that avalanches occur for states in the metastable region and not for states in the stable region, is not shown as written. The paper's own current-pulse data give dendrites at fields below the lower boundary of its field-sweep diagram. The approximately linear fall of the threshold with current and the avalanches on warming are supported, though repeats and an isothermal hold would strengthen them.

**In plain language.** Thin superconducting films can suddenly let in magnetic field in branching bursts. The study shows that changing the field, pushing a current or warming the film can set these off. It also says a single "stable or unstable" map predicts which happens, but its own measurements show that a current pulse can set off bursts where the map says the film is stable.

## 2. What the paper establishes

- Field sweeps: dendrites at 2.5 K and smooth penetration at 7.0 K (B-01, B-05), in a bounded region consistent with magnetometry and prior work (B-02, B-03, B-07).
- Pulses: a new edge dendrite on the co-flowing side for each polarity (C-02); smooth, polarity-reversing redistribution at 7 K (C-04, C-05, C-06).
- Pulses trigger dendrites in a state where the pulsed sample already avalanched on the field ramp (C-01).
- Onset field falls monotonically (D-01), approximately linearly (D-02), with pulse amplitude and rises as isolated samples narrow (D-03); self-field superposition is of the right order (D-04).
- Warming at fixed field is accompanied by avalanches below about 4.9 K and smooth evolution above (E-01, E-02, E-03, E-05, E-07).
- Done well: isolated and connected structures from one film across five widths, both pulse polarities, a fresh zero-field-cooled state for each pulse amplitude, and two probes for field and temperature effects (A-01, C-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The field-sweep stability map does not predict the pulse response (F-01, F-02)

Fig. 2h puts the lower boundary of Nb-I2.0 at 27 Oe at 2.5 K and labels the region below it "Stable"; Fig. 4 gives 22.6 Oe by imaging. In Fig. 4 every point under current is below that sample's zero-current value (for example 16 Oe at 1.5 A for w = 2.0 mm), and each is defined by a dendritic avalanche. The connected sample used for pulses has dendrites at its channels at 20 Oe before any pulse (Fig. 3a, c), so it does not share the isolated sample's boundary; the pulse result at 20 Oe stands (C-01), but the map does not classify it. The paper notes that current lets nucleation be reached at a lower field (p. 8), yet the conclusion still sorts responses into "metastable" and "stable" regions. Smooth redistribution is shown above Tth (at 7.0 K), not throughout the region the map calls stable. In MgB2, pulses also trigger avalanches above the field-sweep threshold temperature [C-001]. Resolution: give boundaries for each sample type and perturbation, and restate the conclusion accordingly.

## 4. Minor and cosmetic points

- Each threshold in Fig. 4 is a single determination, the error bars have no stated origin and the zero-current points come from other samples; the fall is approximately linear as claimed, but the slopes are uncertain (D-02).
- No isothermal hold is reported for the warming runs (E-03).
- No m(T) run below the lower boundary is shown; the 25 Oe run sits on it (E-05).
- The Fig. 1a profile axis says µm; the image scale shows it should evidently be mm (A-02).
- The "one-to-one correspondence" taken from [26] could not be judged from its abstract (B-04).
- No data are shown between 4.9 and 7.0 K for the merging of the thresholds, and Tth is not given as a number (B-06).
- The corner avalanches are mostly present before the pulse (C-03).
- The heating criterion comes with no data (D-05).
- The J/Jc lag argument is not quantified (E-04).
- Agreement of imaging and magnetometry ranges under warming is shown for one imaged field (E-06).
- Geometry means width only, and warming used one sample (F-03); "small fluctuations" is unquantified (F-04).
- The arXiv listing abstract is a reworded, shorter version of the PDF abstract.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[19] supports its use (full preprint read) [C-001]. [35] supports the width dependence (full preprint read) [C-002]. [18] supports the instability region (abstract) [C-004]. [26]: the abstract reports good correspondence and does not settle "one-to-one"; the full text was not available [C-003]. [37] could not be reached and nothing here relies on it. No retraction or correction was reported for the references with identifiers.

## 7. Methods

Imaging is sound for morphology. Magnetometry and imaging agree qualitatively. The weaker points are single-trial thresholds, no uncertainties of stated origin on the stability map, a zero-current reference from different samples, missing controls for warming, and data available only on request.

## 8. What would settle the open questions

1. Field-sweep thresholds of the connected samples, repeated, then pulse thresholds against them. This and a restated conclusion would resolve I-1; there are no Critical findings.
2. Isothermal holds and a warming run well below the lower boundary (E-03, E-05).
3. Pulse waveform and temperature traces.
4. m(H) isotherms between 4.9 and 5.5 K.
5. Deposited image series and magnetometry files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: bounded instability region under field sweeps | established |
| C-01: pulses trigger avalanches in a metastable state | established |
| C-02: preferential edge | established |
| C-04: smooth asymmetric response in the stable regime | established |
| D-02: approximately linear fall with current | established |
| D-03: zero-current value rises as width falls | established |
| E-01: warming produces avalanches below Tth | established |
| E-02: smooth once the stable regime is reached | established |
| E-03: warming alone destabilizes the state | established |
| F-01: stability of the prepared state governs response | established in part |
| F-02: avalanches inside the region, smooth outside | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Five matched sample pairs | 1 | Supported |  | High |
| A-02 | Edge-peaked MO profile | 1 | Supported |  | High |
| A-03 | Edge ridge undulations | 1 | Supported |  | Medium |
| B-01 | Dendrites at 2.5 K, smooth at 7 K | 1 | Supported |  | High |
| B-02 | Bounded field-sweep instability region | 1 | Supported |  | Medium |
| B-03 | First jump comparable to first dendrite | 1 | Supported |  | High |
| B-04 | One-to-one jump correspondence established | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | Smooth m(H) at 7 K | 1 | Supported |  | High |
| B-06 | Thresholds merge at Tth | 2 | Partially Supported | Minor | Medium |
| B-07 | Instability region previously reported | 1 | Supported |  | Medium |
| C-01 | Pulses trigger avalanches in metastable state | 2 | Supported |  | Medium |
| C-02 | Edge where currents add | 2 | Supported |  | Medium |
| C-03 | Corner avalanches | 1 | Partially Supported | Minor | High |
| C-04 | Smooth asymmetric response at 7 K | 1 | Supported |  | High |
| C-05 | Flux front displaced | 1 | Supported |  | High |
| C-06 | Superposition explains asymmetry | 1 | Supported |  | Medium |
| C-07 | MgB2 pulse result | 1 | Supported |  | High |
| D-01 | Threshold falls with current | 2 | Supported |  | High |
| D-02 | Fall approximately linear | 2 | Supported |  | Medium |
| D-03 | Threshold rises as width falls | 1 | Supported |  | High |
| D-04 | Self-field explanation | 1 | Supported |  | Medium |
| D-05 | No heating criterion | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Avalanches during warming | 2 | Supported |  | High |
| E-02 | Smooth above Tth | 1 | Supported |  | Medium |
| E-03 | Warming as sole cause | 2 | Supported |  | Medium |
| E-04 | J/Jc mechanism | 2 | Unsupported | Minor | Medium |
| E-05 | Steps only inside region | 2 | Supported |  | Medium |
| E-06 | MOI and m(T) ranges agree | 2 | Partially Supported | Minor | Medium |
| E-07 | Fewer thermal avalanches | 1 | Supported |  | Medium |
| F-01 | Stability of state governs response | 2 | Partially Supported | Major | Medium |
| F-02 | Avalanches inside, smooth outside | 2 | Partially Supported | Major | Medium |
| F-03 | Joint control of stability | 1 | Partially Supported | Minor | High |
| F-04 | Small fluctuations matter | 2 | Partially Supported | Minor | Medium |
| F-05 | Relevance to devices | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bobyl et al. 2002, Appl. Phys. Lett. 80, 4588 | full_text | confirmed |
| C-002 | Denisov et al. 2006, Phys. Rev. Lett. 97, 077002 | full_text | confirmed |
| C-003 | Colauto et al. 2007, Supercond. Sci. Technol. 20, L48 | abstract | confirmed |
| C-004 | Colauto et al. 2008, Supercond. Sci. Technol. 21, 045018 | abstract | confirmed |
| C-005 | Colauto, Motta, Ortiz 2021, Supercond. Sci. Technol. 34, 013002 | abstract | confirmed |
| C-006 | Park et al. 1992, Phys. Rev. Lett. 68, 1920 | abstract | confirmed |
| C-007 | Hortensius et al. 2012, Appl. Phys. Lett. 100, 182602 | abstract | confirmed |
| C-008 | Colauto et al. 2013, Appl. Phys. Lett. 103, 032604 | abstract | confirmed |
| C-009 | Shantsev et al. 1999, Phys. Rev. B 60, 13112 | full_text | confirmed |
| C-010 | Zeldov et al. 1994, Phys. Rev. B 49, 9802 | abstract | confirmed |

Statuses were checked in Phase 7.

## Appendix C: Limits of this review

No supplementary material exists or is referred to. Data were not available. Several cited works were read only as abstracts; [37] was not reached, and publisher sites for [17], [18], [23], [24] and [33] did not give full text. Values from figures were read by eye from rendered pages. The threshold fits use those readings.
