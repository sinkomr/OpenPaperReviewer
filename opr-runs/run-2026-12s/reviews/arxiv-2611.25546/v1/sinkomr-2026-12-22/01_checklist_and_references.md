# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: resonant soft x-ray scattering with circular polarization; single-ion multiplet calculation (EDRIXS); symmetry analysis; micromagnetic simulation. Ad hoc items are written for the first two and the last. None of the core cards is dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Are measured values given with uncertainties and energy/Q calibration? | C-UNCERTAINTY | Figs. 2, 4 |
| P-3 | Are there controls or nulls for the dichroism (second sample, non-resonant energy, ±Q)? | C-CONTROLS | Figs. 2, 4 |
| P-4 | Are normalization and background processing described? | C-PROCESSING | Figs. 2, 4 |
| P-5 | Is the evidence proportionate to the attribution to the AMD? | C-EVIDENCE | Secs. IV-VII |
| P-6 | Do text, figures, appendices and supplement agree? | C-CONSISTENCY | whole paper |
| P-7 | Are repeats or sample numbers given? | C-STATISTICS | Figs. 2, 4, 5 |
| P-8 | Is the circular polarization degree and its handedness established? Benchmark: phase-plate calibration with a ferromagnet standard in Johnson et al. [C-004] | ad hoc (REXS) | Sec. III |
| P-9 | Is the polarization analysis or an equivalent used to separate scattering channels? Benchmark: full polarization analysis in Fabrizi et al. [C-003] (good practice, not a requirement) | ad hoc (REXS) | Sec. IV |
| P-10 | Is each calculated lineshape compared over both edges, and its sensitivity to adjustable parameters shown? (unverified judgement) | ad hoc (calculation) | Figs. 4, 6, S3 |
| P-11 | Is the contribution named (T_z) separated from spin and orbital dipoles of the same symmetry? (unverified judgement) | ad hoc (calculation) | Secs. V, VII |
| P-12 | Are simulation parameters physically matched to the material, with a length scale? (unverified judgement) | ad hoc (micromagnetics) | App. B |

## Part B: Reference triage
| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 43 | source of canting angle and moment; prior SANS | Sec. II, IV | matches | none found | high |
| 51 | sole support for strain selection under uniaxial strain (with 52, 53) | Sec. IV | matches | none found | high |
| 54, 55 | prior resonant circular dichroism from cycloids | Sec. IV | matches | none found | high |
| 42 | basis for DM canting | Sec. II | matches | none found | medium |
| 17, 16, 8 | oscillatory AMD spectra; AMD theory | Secs. I, V | 16 matches (DOI 10.1103/hchg-7bq9); 17 current arXiv title differs from the cited one; 8 matches | none found | medium |
| 57 | basis of Eq. (1) | Sec. IV | matches | none found | low (Eq. 1 re-derived in this review) |
| 60 | code | App. C | matches | none found | low |

Other references, background, low priority: 1-7, 9-15, 18-34, 36-38, 40, 41, 44-50, 53, 56, 58, 59 (not checked, except 22, 35, 39, 52: match).

- Incomplete citations: [56] has "[URL will be inserted by publisher]".
- Relevant uncited work: M. Ramazanoglu et al., Phys. Rev. Lett. 107, 067203 (2011), neutron diffraction under applied uniaxial pressure [C-005]; it is what the strain sentence describes.
