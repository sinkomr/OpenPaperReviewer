# Review of "Probing crystal-field modulations with magnetic adatoms on the incipient charge-density-wave superconductor 2H-NbS2"

| | |
|---|---|
| Paper | arXiv:2608.09753, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper moves individual Fe atoms over equivalent sites on 2H-NbS2 and finds that the energy of the strongest Yu-Shiba-Rusinov (YSR) state changes from site to site, from 0.10 to 0.49 meV, while the superconducting gap looks uniform. That observation holds. The paper then attributes the changes mainly to crystal-field variations, caused by lattice distortions. That attribution is established only in a weaker form: something in the adatom's local coupling to the substrate, other than the gap, varies. The conductance maps offered against a density-of-states origin cannot test it; the constant-current topograph, which the paper does not quantify, suggests that such an origin is small. Nothing shown turns a change of coupling into a change of crystal field or of atomic positions.

**In plain language.** A single magnetic atom on a superconductor gives an energy signal that is very sensitive to its surroundings. The authors show that this signal differs from place to place. They narrow down the reason but do not show it.

## 2. What the paper establishes

- The gap shows no visible change near the defects probed (A-04, D-01); two hollow-site Fe species exist (B-01).
- Deconvolved YSR energies are reproducible against tip position to 3 µeV on one atom (B-04, B-05).
- ε_γ spans 0.10-0.49 meV across the mapped sites, with significant differences far from the vacancy (C-02, C-03), comparable in size to Fe on NbSe2 (C-04).
- The S-vacancy assignment and the two-gap fit are reasonable (A-01, A-03).

The densely sampled manipulation map is a useful data set, and the measured spread is far larger than the stated tip-position noise.

## 3. Main problems

### 3.1 Critical

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The dI/dV maps cannot test a density-of-states origin (D-02, D-03)

Fig. 3d, Fig. S7 and all ten images of Fig. S8 are dI/dV signals recorded in constant-current mode with the stabilization bias equal to the lock-in bias. The feedback then fixes the integral of the LDOS from zero to that bias, and the signal is approximately I_set ρ(r,V) / ∫₀^{eV} ρ(r,E) dE. A local change of ρ that is flat over a few meV cancels, so the lack of correlation with ε_γ in Fig. 4b and S8 is expected either way [C-003], [C-004]. Ref. [45] instead used a constant-height zero-bias map above Tc [C-002].

The authors can answer part of this from their Fig. 3a: a topograph at 5 mV follows the integrated LDOS [C-004] and looks featureless. A reading made for this review (methods Topic 2) puts neighboring-site height differences at about 1.6 pm, about 3% in integrated LDOS or 0.012 meV in ε through Eq. (1), against 0.06 meV observed. That makes a density-of-states cause unlikely to dominate, but it rests on a figure, assumes no compensating height change, and is not in the paper. D-02 (the ±5% figure) is therefore not established by its maps, and D-03 holds only in this weaker form.

Resolution: report site heights against ε_γ; better, constant-height E_F maps above Tc or in field.

#### I-2: Crystal field, exchange coupling and potential scattering are not separated (D-04, D-06, E-01, F-02)

The attribution is by elimination. Δ is excluded. The LDOS is addressed only indirectly (I-1), and Eq. (1) contains J only in the product ρ0J. The potential-scattering argument rests on the YSR intensity asymmetry, which also depends on the wave-function phase at the tip, and on a line width that in fact falls clearly with increasing energy (from about 0.09 to 0.065 meV). Neither is calibrated against the adatom's K. No step links a change of coupling to a change of crystal field, as opposed to adatom height, hybridization or charge environment. What stands: the sensor responds to local changes in adatom-substrate coupling that are not gap changes. Resolution: a model for asymmetry and energy against K and J, and calculations of Fe on distorted NbS2.

#### I-3: Lattice reconstruction is inferred, and the map does not look like a smooth relaxation (E-02, E-03)

No atomic displacement is measured or calculated. Only one vacancy lies in the mapped array (two more defects are visible just outside it in Fig. 3a). Its strong effect is confined to about 1 nm. A digitisation of Fig. 3c made for this review (methods Topic 3) finds that farther out, neighboring sites are uncorrelated (r ≈ -0.1), sites two spacings apart are correlated (r ≈ +0.5), and a weak short-period component stands above random shufflings. A relaxation smooth over nanometers would give positively correlated neighbors. The short-period structure may be physical or may follow the measurement order; the authors' numbers and acquisition order can decide. What stands: something not evident in topography modulates the adatom's energy, and one vacancy perturbs it strongly nearby.

## 4. Minor and cosmetic points

- A-02: the patterns are read as Friedel oscillations from a dispersive ring at ±200 mV. Ref. [35], cited in that sentence, reports an impurity-pinned incommensurate CDW in 2H-NbS2, seen at low tunneling current [C-001]; a dispersive ring does not exclude it. The paper should say so and test it with low-current, multi-bias topography.
- B-03: the dz2 assignment rests on compactness alone; the Nb-displacement suggestion leans on it.
- A-05: Josephson uniformity is shown around one defect only, without a quantified scatter.
- B-02: the d-level origin is carried over from Mn on Pb [C-007].
- C-01: the 1 nm scale bars of Fig. 3a and 3d differ; the 3d bar is about 18% off the 0.333 nm lattice constant [C-009] and matches the quoted 8 nm width.
- C-05: γ varies most (range about 0.39 meV) but β also varies strongly (about 0.24 meV).
- E-04: the Nb-displacement idea is a stated speculation. E-05: neither cited test can see subsurface defects or strain.
- E-06: the predicted 3×3 reconstruction is for the monolayer [C-010].
- F-01: local and faint CDW reports exist [C-001], [C-011].
- Text: site labels 1-5 differ by one site between Fig. 3a and 3c; eight energies (±20 mV) in the text, ten (±25 mV) in S4; "-200 mV" twice in the Fig. S2 caption; "Section S2 A" should be S4; no Zenodo identifier.

## 6. References

Refs. [45], [30] and [29] support their use. Refs. [46], [47], [57] and [34] support it in part (theory of disorder, another adatom system, monolayer prediction). Ref. [35] reports the opposite of the Friedel-only reading. References [36], [38], [52], [56] were not looked up; most background references were checked only as records.

## 7. Methods

YSR spectroscopy and deconvolution are sound, with a good tip-position test. Gaps: the LDOS measurement mode and the unquantified topograph; no spatial statistics; no return-to-site repeat, second defect or defect-free area; inconsistent scale bars; no per-site uncertainties; no data identifier.

## 8. What would settle the open questions

1. Site heights from Fig. 3a data, and constant-height zero-bias dI/dV above Tc (or in field), correlated with ε_γ. (Smallest set, with 2.)
2. Release of ε(r), raw spectra and acquisition order; spatial autocorrelation; repeats of selected sites after moving the atom.
3. A second area without a vacancy and a second vacancy.
4. Low-current multi-bias topography to test for the pinned CDW.
5. Calculations of Fe on NbS2 with displaced Nb and with changed local ρ0 and K.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: gap unchanged near defects | established |
| C-02: ε_γ spans 0.10-0.49 meV | established |
| C-03: variation far from the defect | established |
| D-06: exchange coupling is the dominant origin | established in part |
| E-01: crystal-field variations are the main contribution | established in part |
| E-02: hidden lattice reconstructions | established in part |
| E-03: defects reshape the lattice over nanometers | established in part |
| F-02: new approach to crystal-field modulations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | S-vacancy assignment of defect types I and II | 1 | Supported | none | Medium |
| A-02 | wave patterns are Friedel oscillations, not a CDW | 2 | Partially Supported | Minor | Medium |
| A-03 | two-gap fit values | 1 | Supported | none | Medium |
| A-04 | gap unchanged near defects | 2 | Supported | none | High |
| A-05 | Josephson conductance shows uniform pairing | 2 | Partially Supported | Minor | Medium |
| B-01 | two hollow adsorption sites | 1 | Supported | none | High |
| B-02 | four YSR states from split d levels | 2 | Partially Supported | Minor | Medium |
| B-03 | γ state has dz2 character | 2 | Unsupported | Minor | Medium |
| B-04 | tip position does not affect ε_γ | 1 | Supported | none | High |
| B-05 | deconvolution validated by reconvolution | 1 | Supported | none | High |
| C-01 | size of the probed area | 1 | Partially Supported | Minor | Medium |
| C-02 | range of ε_γ | 2 | Supported | none | High |
| C-03 | variation far from the defect | 2 | Supported | none | Medium |
| C-04 | comparable to NbSe2 | 1 | Supported | none | Medium |
| C-05 | γ varies much more than the other states | 1 | Partially Supported | Minor | High |
| D-01 | Δ is constant | 2 | Supported | none | High |
| D-02 | LDOS varies by about ±5% | 2 | Unsupported | Major | High |
| D-03 | Friedel oscillations ruled out | 2 | Partially Supported | Major | Medium |
| D-04 | potential scattering is not the main mechanism | 2 | Unsupported | Major | Medium |
| D-05 | width trend | 1 | Supported | none | High |
| D-06 | exchange coupling is the dominant origin | 3 | Partially Supported | Major | Medium |
| E-01 | crystal-field variations are the main contribution | 3 | Partially Supported | Major | Medium |
| E-02 | hidden lattice reconstructions | 3 | Partially Supported | Major | Medium |
| E-03 | defects reshape the lattice over nanometers | 3 | Partially Supported | Major | Medium |
| E-04 | Nb displacements | 3 | Unsupported | Minor | High |
| E-05 | subsurface defects or strain less likely | 2 | Unsupported | Minor | Medium |
| E-06 | predicted NbS2 CDW involves Nb displacements | 1 | Partially Supported | Minor | Medium |
| F-01 | no long-range CDW in 2H-NbS2 | 1 | Partially Supported | Minor | Medium |
| F-02 | a new approach to crystal-field modulations | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wen et al. 2020, ref. [35] | full_text | confirmed |
| C-002 | Liebhaber et al. 2020, ref. [45] | full_text | confirmed |
| C-003 | Scarfato et al., arXiv:2406.03294 | full_text | confirmed |
| C-004 | Hanaguri, ref. [53] | full_text | confirmed |
| C-005 | Kiendl et al. 2017, ref. [46] | full_text | confirmed |
| C-006 | Babkin et al. 2022, ref. [47] | full_text | confirmed |
| C-007 | Ruby et al. 2016, ref. [57] | full_text | confirmed |
| C-008 | Guillamón et al. 2008, ref. [30] | full_text | confirmed |
| C-009 | Leroux et al. 2012, ref. [29] | full_text | confirmed |
| C-010 | Bianco et al. 2019, ref. [34] | full_text | confirmed |
| C-011 | Leroux et al. 2018, ref. [62] | full_text | confirmed |
| C-012 to C-065 | the paper's other references (see citations.json) | metadata or none | unverified |

## Appendix C: Limits of this review

- Cited sources were read as arXiv copies; published versions were not opened.
- The benchmark sources of the core checklist cards were not opened; no finding rests on them.
- The spatial statistics and site heights come from readings of Fig. 3c and Fig. 3a, not from the authors' data.
- No raw data were available. The number of crystals, atoms and tips is unknown.
- The paper's other references (C-012 onward) were checked only by record lookup or not at all; no finding rests on them.
