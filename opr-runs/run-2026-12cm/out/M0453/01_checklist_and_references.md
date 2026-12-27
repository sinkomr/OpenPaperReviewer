# Checklist and reference triage

## Part A: Checklist

Techniques used: e-beam/glancing deposition, FIB-SEM cross-section, bright-field microscopy, normal-incidence R/T spectroscopy, fluorescence microscopy, evanescent-wave resonance imaging (RIM). Ad hoc items were written for FIB-SEM, R/T spectroscopy, fluorescence/HMM identification and RIM. No concerns from a user. No core card was dropped; in C-CONTROLS, blinding (P-6) is of little weight here.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available, with a statement? | C-AVAILABILITY | whole |
| P-2 | Is the analysis (profiles, hotspot intensity) described well enough to repeat? | C-AVAILABILITY | Figs. 4, 5 |
| P-3 | Do quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | Figs. 2-5 |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | 51 +/- 13 % |
| P-5 | Are instrument calibrations described? | C-UNCERTAINTY | Fig. 3D, H; RIM |
| P-6 | Is there a control where the effect should be absent; any protection against expectation? | C-CONTROLS | Ag-AgJP |
| P-7 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | Sec. 3 |
| P-8 | Is every processing step described and raw data shown; are results robust? | C-PROCESSING | Fig. 4C, 5G |
| P-9 | Is the evidence strong enough for each tier-3 claim, with independent lines? | C-EVIDENCE | hyperbolic identification |
| P-10 | Do conclusions match results; any value beyond physical limits? | C-EVIDENCE | Concl.; Fig. 3H |
| P-11 | Same samples and values everywhere; numbers recomputable; figures match text; panels distinct? | C-CONSISTENCY | whole |
| P-12 | Sample size, unit of replication, selection, scatter | C-STATISTICS | Figs. 2, 4, 5 |
| P-13 | Does a FIB-SEM thickness/structure statement rest on a tilt-corrected, position-resolved measurement over the region claimed (benchmark: Rashidi et al. 2018, doi:10.1021/acsami.8b11011)? | ad hoc | Fig. 2 |
| P-14 | Are spectra physically consistent (R + T <= 1) and referenced to a calibrated standard? (benchmark: energy conservation; unverified judgement) | ad hoc | Fig. 3D, H |
| P-15 | Is hyperbolic coupling shown by a signature specific to it, such as emitter lifetime against a metal control with similar losses (benchmark: Krishnamoorthy et al., arXiv:1109.5637)? | ad hoc | Figs. 4, 5 |
| P-16 | Is high-k emission shown to be outcoupled, and by what (benchmark: Galfsky et al. 2015, doi:10.1364/OPTICA.2.000062)? | ad hoc | Sec. 3 |
| P-17 | Are evanescent-wave intensities compared at equal illumination at the particle, i.e. with the same substrate coating (benchmark: unverified judgement, waveguide optics)? | ad hoc | Fig. 5 |

## Part B: Reference triage

Record check: all 64 references with a DOI match their records (`verify_citations.py`); [15] carries a correction notice (doi:10.1038/s44310-025-00079-0), no retraction reported. [55] and [57] have no DOI and were not checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [52] | sole support for the HMM character and 128 nm thickness of the planar stack | Abstract, Methods, Sec. 3 | matches | high |
| [54] | basis of the curvature/tilt analysis | Sec. 3 | matches | medium |
| [58] | comparison for R/T trends | Sec. 3 | matches | medium |
| [61] | support for speckle interpretation | Sec. 3 | matches | medium |
| [62] | support for roughness-scattering interpretation | Sec. 3 | matches | medium |
| [63], [64] | basis of the particle-scattering picture | Sec. 3 | matches | medium |
| [29] | example of prior HMM-type colloidal shape | Introduction | matches | medium |
| [33], [34] | nearest prior dispersible candidates | Introduction | matches | medium |
| [65] | future-work method | Conclusions | matches | low |

Background, low priority (record matches where a DOI is given): [1]-[28], [30]-[32], [35]-[51], [53], [55]-[57], [59], [60], [66].

**Incomplete citations:** none seen.

**Relevant work not cited:** Krishnamoorthy et al., "Topological transitions in metamaterials" (arXiv:1109.5637) is the usual lifetime-based demonstration of hyperbolic behaviour with a lossy-metal control; a reader would expect it where an HMM identification is claimed. (The paper's ref. [52] does cite that work.)
