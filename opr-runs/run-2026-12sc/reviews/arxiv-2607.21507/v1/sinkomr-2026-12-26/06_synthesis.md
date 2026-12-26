# Review of "Supercurrent effect in a charge density wave intertwined superconductor"

| | |
|---|---|
| Paper | arXiv:2607.21507v1 |
| Notices on the paper | none found (arXiv page, Crossref record; publisher page not reachable) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that an in-plane magnetic field makes the sub-gap conductance modulations of 2H-NbSe2 anisotropic along the field, and attributes this to the Doppler shift of Meissner screening currents acting on the charge-density wave (CDW). The deposited Fourier arrays support a field-linked anisotropy: by integrated peak weight the favoured direction follows the field in every map checked. The main reason the stronger reading is not established is that the lattice Bragg peaks become anisotropic in the same directions and by a comparable amount (more in some maps, less in others), so no consistent CDW-specific effect has been separated out, and tip-related or other lattice-wide causes are not excluded. The simulation gives the right sign but an anisotropy of 11–19% against a measured factor of about 2. No finding is rated Critical; the headline claims survive in narrower form.

**In plain language.** The authors put a superconducting crystal in a sideways magnetic field and saw its electronic ripples become stronger in one direction, following the field. That direction effect appears real in their data. But the ordinary atomic lattice pattern changes in the same way, so it is not yet shown to be about the charge wave, and the computer model explains only a small part of its size.

## 2. What the paper establishes

- The usual 3×3 CDW at zero field and no modulation signal inside the hard gap (A-01, A-03).
- The in-plane field fills the gap and moves the coherence peaks outward, while the wide-range spectrum is unchanged (B-01, B-03, B-04).
- Under field, the sub-gap Fourier weight is strongest along a direction linked to the field, at 0.2–0.6 mV at 100 mT and, by integrated weight, in six orientations at 400 mT (C-03, C-07; the narrow forms of C-01, C-05, C-06).
- The model is threefold symmetric without field and its anisotropy changes sign between the two field directions (A-04, E-04).
- Methods done well: a dilution-temperature vector-field experiment, a full energy series of maps at 0 and 100 mT, a topographic comparison, a vortex image at 100 mT, an explicit statement that vortices are present above Hc1, and an open deposit of the main figure data (F-05) that made the checks here possible.

![CDW and Bragg peak weights for nine maps](figures/cdw_vs_bragg.png)

*What to look at. Under field (all panels but the first) the orange Bragg bars mostly rise and fall with the blue CDW bars. Redrawn by this review from the data of Zhu et al., doi:10.5281/zenodo.20091865, CC BY 4.0; peak weights are this review's 5×5-pixel sums.*

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The anisotropy is not shown to be specific to the CDW (C-01, D-03, D-04)

At 100 mT and 0.6 mV the three Bragg pairs carry 1.71, 0.66 and 0.62 of their mean; the CDW pairs carry 1.41, 0.77 and 0.82 (Methods topic 2). CDW weight divided by Bragg weight is lowest along the field at 0.5 and 0.6 mV, neutral at 0.2 mV, and at 400 mT favours the field direction in two maps, disfavours it in two and is near neutral in two. At 100 mT the Bragg pairs also stay anisotropic at 0.8–3.0 mV, outside the gap. The paper reads the Bragg behaviour as supporting a Doppler origin (D-04), but its one-orbital-per-site model has no Bragg intensity to predict. A spatially anisotropic tip can break symmetry in conductance maps in an energy-dependent way [C-003], and confinement of the CDW anisotropy to low energies (D-03) does not exclude it. Resolving this needs a CDW-specific measure that follows the field, repeats and reversed fields.

#### I-2: The controls do not locate the origin (D-02, C-06)

The CDW anisotropy is confined to low energies and absent from topography at 5 mV, but a symmetric topograph does not rule out tip effects in conductance maps [C-003]. Fig. 3 has one map per field direction, no zero-field map of that area, no repeat, no field reversal and no vortex map at 400 mT. The rotation of the axis over six directions is good evidence against a fixed tip artefact and supports the narrow claim that the axis follows the field.

#### I-3: The model matches the sign, not the size (E-05, E-06, F-02)

Simulated parallel-to-perpendicular peak ratio: 1.11 (inverse direction 0.84). Measured at 100 mT: 1.8–2.1 in integrated weight, 2.8–3.2 in brightest-pixel height. The simulation is at B = 0.8Bc with an unstated gap that the deposited bands put near 18–20 meV, about 15 times the measured 1.28 meV (inference). "Reproduce" and "confirming" should become "gives the same sign".

#### I-4: The mechanism and its significance are stated beyond the evidence (F-01, F-03, F-04)

The paper states on p. 10 that the applied fields exceed Hc1 and that the current may not be the Meissner profile, yet the abstract names the Meissner current and the conclusion says Doppler shifts govern the interplay. What is shown to be controlled is a spectroscopic pattern of low-energy quasiparticles; no change of the CDW or another phase is demonstrated.

## 4. Minor and cosmetic points

- A-02, C-04: "equal" peak intensities hold to about ±20% in integrated weight, not in peak height; state the measure.
- C-02: the "suppressed" peaks grow 8–10× in absolute weight from zero field (the enhanced pair 19×); suppression is only relative.
- C-05: four enhanced peaks are weak in Fig. 3e, and there is no zero-field map of that area.
- B-02, D-01: vortex currents are not separated from Meissner currents; the vortex map covers 100 mT only.
- E-01: the Doppler shift is not "exclusively" perpendicular to the field; the deposited bands have gaps of 0.55Δ and 0.69Δ along the field-parallel paths (Contradicted).
- E-03: an 11% simulated anisotropy is hardly a visible stripe pattern.
- E-07: the zone-half decomposition is not computed.
- F-06: the source of the hopping parameters could not be opened.
- Supp. Eq. S21 has Peierls phases inconsistent with Eq. (6) (Methods topic 5).
- The deposited Fig. 4h line cut is 10–14% above its FFT array (Methods topic 5).

## 6. References

[2] [C-001] and [23] [C-002] support their use (read as arXiv versions). [30] [C-005] could not be read: publisher host blocked, no open copy found. Two sources brought in: tip-induced symmetry breaking [C-003] and strain-induced unidirectional CDW in NbSe2 [C-004]. The other references were not checked. Figure data: [C-006].

## 7. Methods

Sound: the field-rotation series as a test against fixed artefacts; topography against strain; open figure data. Gaps: no peak-intensity definition or uncertainty; no lattice-independent CDW measure; no tip, repeat or ±B control; incomplete simulation parameters; no sample, tip or repeat count.

## 8. What would settle the open questions

1. On one area and tip: zero field, +B, −B and a repeated direction, with drift-corrected CDW and Bragg weights and their scatter. (Resolves I-1 and I-2; there is no Critical finding.)
2. The same series with a second tip.
3. A CDW-specific quantity (for example CDW weight normalized to Bragg weight, or CDW phase-resolved amplitude) against field direction.
4. Simulation at the measured Δ and an estimated Doppler energy, with intra-cell orbitals so that Bragg peaks can be computed; parameter table and code.
5. Vortex maps of the Fig. 3 area at 400 mT.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: Meissner current tailors excitations at CDW vectors | established in part |
| C-01: field-driven C3v-to-Cs of CDW modulations | established in part |
| F-02: model suggests Doppler origin | established in part |
| C-06: field direction tunes the anisotropy | established in part |
| F-04: novel control mechanism | established in part |
| F-03: Doppler shifts govern the interplay | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 3×3 CDW keeps C3v at zero field | 1 | Supported | none | High |
| A-02 | Equal CDW peaks in zero-field maps | 1 | Partially Supported | Minor | Medium |
| A-03 | No CDW signal below 0.5 mV | 1 | Supported | none | High |
| A-04 | Zero-field simulation threefold | 1 | Supported | none | Medium |
| B-01 | Coherence peaks move outward | 1 | Supported | none | High |
| B-02 | Screening currents give Doppler shift | 1 | Partially Supported | Minor | Medium |
| B-03 | Wide-range spectra unchanged | 1 | Supported | none | High |
| B-04 | 100 mT spectrum values | 1 | Supported | none | High |
| C-01 | Field-driven C3v-to-Cs of CDW | 2 | Partially Supported | Major | Medium |
| C-02 | Two enhanced, four suppressed | 2 | Partially Supported | Minor | High |
| C-03 | Enhancement over 0.2–0.6 mV | 2 | Supported | none | Medium |
| C-04 | Equal above 0.6 mV | 1 | Partially Supported | Minor | Medium |
| C-05 | Four peaks enhanced, Γ-K | 2 | Partially Supported | Minor | Medium |
| C-06 | Field direction tunes anisotropy | 2 | Partially Supported | Major | Medium |
| C-07 | Bragg peaks behave alike | 1 | Supported | none | High |
| D-01 | Vortices unlikely the cause | 2 | Partially Supported | Minor | Medium |
| D-02 | Topography places origin in quasiparticles | 2 | Partially Supported | Major | Medium |
| D-03 | Direct consequence of CDW interplay | 2 | Unsupported | Major | Medium |
| D-04 | Bragg anisotropy evidences Doppler | 2 | Unsupported | Major | Medium |
| E-01 | Shift only perpendicular to field | 1 | Contradicted | Minor | High |
| E-02 | Two mirrors give Cs | 1 | Supported | none | High |
| E-03 | Strip pattern in simulated map | 2 | Partially Supported | Minor | Medium |
| E-04 | Simulated sign reverses | 2 | Supported | none | High |
| E-05 | Simulation reproduces data | 2 | Partially Supported | Major | High |
| E-06 | Agreement confirms supercurrent | 2 | Unsupported | Major | Medium |
| E-07 | d1, d2 dominate zone halves | 2 | Unsupported | Minor | Medium |
| F-01 | Meissner current tailors excitations | 2 | Partially Supported | Major | Medium |
| F-02 | Model suggests Doppler origin | 2 | Partially Supported | Major | Medium |
| F-03 | Doppler shifts govern interplay | 2 | Partially Supported | Major | Medium |
| F-04 | Novel control mechanism | 2 | Partially Supported | Major | Medium |
| F-05 | Figure data deposited | 1 | Supported | none | High |
| F-06 | Hopping parameters | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhu et al. 2021 | full_text | corrected |
| C-002 | Liu et al. 2021 | full_text | confirmed |
| C-003 | da Silva Neto et al. 2013 | full_text | confirmed |
| C-004 | Soumyanarayanan et al. 2013 | full_text | confirmed |
| C-005 | Zhou et al. 2020 | metadata | unverified |
| C-006 | Zenodo record 20091865 | full_text | confirmed |

## Appendix C: Limits of this review

- Published version (Nature Communications) not read.
- Peak weights come from the deposited, cropped FFT arrays, not from raw maps; windowing, drift correction and normalization are unknown, and the choice of window changes individual numbers. Bragg peaks are sharp and their weights are sensitive to window size.
- Field directions were matched to array angles from the printed arrows; the Fig. 2 arrays match the rendered panels when plotted with the row index upward, while the Fig. 3 arrays also appear offset by about 17°.
- Topographic FFTs (Supp. Fig. 12) and supplementary map series were judged by eye.
- Reference [30] and background references not read.
- No human has checked this review.
