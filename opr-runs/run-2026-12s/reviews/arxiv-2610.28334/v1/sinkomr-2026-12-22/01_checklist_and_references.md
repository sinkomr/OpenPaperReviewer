# 01 Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) propagating spin-wave spectroscopy with a VNA, with frequency-to-time conversion; (ii) MuMax3 micromagnetic simulation. Ad hoc items were written for both. A core item of the statistics card on protection of human or animal allocation (controls card, randomization and blinding) does not apply to a single-device microwave measurement and is dropped.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis described well enough to redo? | C-AVAILABILITY | whole paper, supplement |
| P-2 | Do derived quantities (kM, delays, Latt, z) carry uncertainties and calibrations? | C-UNCERTAINTY | Figs. 1-3, p.3 |
| P-3 | Is there a control in which transmission should be absent, and is it shown? | C-CONTROLS | Figs. 2b, 3b |
| P-4 | Is every ordinary alternative to "looping along a circular path" tested? | C-CONTROLS | p.3-4 |
| P-5 | Is each processing step (subtraction, windowing, FFT, gating) described? | C-PROCESSING | Figs. 2d, 3d |
| P-6 | Do the features carrying the headline stand above the noise and survive processing choices? | C-PROCESSING | Figs. 2d, 3d |
| P-7 | Is the evidence for tier-3 claims proportionate, with more than one independent line? | C-EVIDENCE | loops, priority claim |
| P-8 | Does each conclusion match a result in the body, no more strongly? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do numbers, ranges and trends agree between text, figures and captions, and can they be recomputed? | C-CONSISTENCY | whole paper |
| P-10 | Are devices, repeats and replication stated? | C-STATISTICS | two devices |
| P-11 | Do peak delays agree with a path length over group velocity computed for each geometry? | ad hoc, VNA time-of-flight; benchmark Devolder et al., PRB 103, 214431 (2021) | Figs. 2d, 3d |
| P-12 | Are the parasitic (non spin-wave) signals, frequency sampling and time window handled and stated? | ad hoc, VNA time-of-flight; same benchmark | p.3 |
| P-13 | Are late arrivals consistent with the decay expected from damping? | ad hoc, VNA time-of-flight; benchmark: the paper's own attenuation estimate and first-order physics (unverified judgement beyond that) | Figs. 2d, 3d |
| P-14 | Are cell size (against exchange length), damping, domain size and absorbing boundaries stated for the simulation? | ad hoc, micromagnetics; benchmark Vansteenkiste et al., AIP Advances 4, 107133 (2014) | Fig. 4 |
| P-15 | Does the simulated geometry match the measured devices? | ad hoc, micromagnetics; logic | p.4 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Weber et al. 2026 | chirality rule; example of circulator proof of principle | p.1, p.3 | matches (arXiv:2606.13540); now also PRApplied 26, 054057 | none found | high |
| [29] Klima et al. 2024 | prior 90° steering; sole support for its complexity | p.1 | matches | none found | medium |
| [41] Devolder et al. 2021 | basis of the time-domain method | p.3 | matches | none found | high |
| [37] Supplemental Material | GMR data, simulation parameters, frequency dependence, wavefront rotation | p.2, 4 | not found: URL is the placeholder "http://..." | n/a | high (missing) |
| [38] Gurevich and Melkov | DE dispersion (theoretical basis) | p.2 | book found by title in Crossref | not checked | low (textbook) |
| [39] Kostylev 2013 | chirality rule, one of several | p.3 | matches by title (doi:10.1063/1.4789962) | none found | low |
| [35] Magnequench data sheet | Mr, Hc of particle | p.1 | not checked: host blocked by this session's network | not checked | medium, unverified |
| [36] Moulin et al. 2019 | GMR sensor | p.2 | matches | none found | low |

Background, low priority (records checked by script where a DOI was printed: [6], [11], [12], [13], [17], [19], [22], [23], [24], [26], [33], [42] all match, no notices reported): [1]-[5], [7]-[10], [15], [16], [18], [20], [21], [25], [27], [28], [30]-[32], [34], [40] not checked (no identifier printed).

### Incomplete or placeholder citations

- [37]: "http://..." placeholder.
- [14]: no venue or identifier given.
- [10], [11]: no volume or page ([11] gives a DOI).

### Relevant work not cited

- Schultheiss et al., PRL 122, 097202 (2019): spin-wave modes with azimuthal wave numbers in a rotationally symmetric magnetization texture (vortex disk). Relevant to the claim of a first in circulating waves.
- Vilsmeier et al., arXiv:2504.17920 (2025): spin waves measured in a ring-shaped YIG resonator.
- Ring resonators in photonics (Bogaerts et al., 2012) and the acoustic ring-cavity circulator (Fleury et al., Science 343, 516, 2014) bear on the "first in wave physics" sentence.
