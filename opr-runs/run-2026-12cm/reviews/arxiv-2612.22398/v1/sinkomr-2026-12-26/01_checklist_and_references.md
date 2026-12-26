# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: high-field ESR/FMR, coupled-macrospin modelling, DFT+U exchange mapping. Ad hoc items are written for ESR/FMR and the two-layer mode model, and one for DFT+U.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Are measured and derived quantities given with uncertainties that are carried through? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is the field and frequency calibration stated? | C-UNCERTAINTY | Sec. II |
| P-4 | Is there a control in which the second line should be absent? | C-CONTROLS | Hr2 |
| P-5 | Is every ordinary alternative for Hr2 tested by measurement? | C-CONTROLS | Sec. III |
| P-6 | Are the fitting and line-selection steps described, with raw data shown? | C-PROCESSING | Figs. 1–3 |
| P-7 | Is each conclusion matched by a result, at the same strength? | C-EVIDENCE | Abstract, Conclusion |
| P-8 | Is there a second, independent line of evidence for the AFM field? | C-EVIDENCE | headline |
| P-9 | Do quoted values lie against established measurements, and is that addressed? | C-EVIDENCE | HE, J values |
| P-10 | Do the same quantities agree between figures, text and captions, and can they be recomputed? | C-CONSISTENCY | Figs. 2–4 |
| P-11 | Is the number of samples stated? | C-STATISTICS | Sec. III |
| P-12 | Does the mode assigned to an out-of-phase precession have non-zero coupling to the microwave field in the stated geometry and symmetry? Benchmark: parity selection rule of MacNeill et al. (C-003). | ad hoc | Eqs. 1–5 |
| P-13 | Is the sample orientation verified, for instance by angular dependence, given that the resonance field of an anisotropic ferromagnet depends on orientation? Benchmark: Kittel (C-011); Zeisner et al. (C-012). | ad hoc | Fig. 3 |
| P-14 | Does the fitted branch imply a stable ground state consistent with magnetometry? Benchmark: MacNeill et al. (C-003); Liu et al. (C-006). | ad hoc | Fig. 3, Eq. 5 |
| P-15 | Is the interlayer exchange from resonance compared with inelastic neutron scattering? Benchmark: Williams et al. (C-001); Zhu et al. (C-002). | ad hoc | HE |
| P-16 | Are DFT exchange constants given with coordination numbers and compared with measured ones? Benchmark: Williams et al. (C-001). | ad hoc | Sec. III, DFT |

No core card was dropped. Items on randomization and blinding do not apply.

## Part B: Reference triage

Record check by `verify_citations.py` in this run.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [8] Zhang 2019 | comparison for DFT J; background | Intro, DFT | matches | none found | medium |
| [15] Casto 2015 | structure for DFT; no field-induced canting | Intro, p. 5–6 | matches | none found | high |
| [16] Ron 2019 | crossover temperatures; background | Intro | matches | none found | medium |
| [19] Sivadas 2015 | sole support: AFM tendency with U | Intro | matches | none found | high |
| [20] Williams 2015 | quasi-2D ferromagnet; FM ground state | Intro, p. 5 | matches | none found | high |
| [23] Zhu 2021 | topological magnons; background | Intro | matches | none found | high (measures interlayer exchange) |
| [29] Khodadadi 2017 | sign of interlayer coupling | p. 5 | matches | none found | medium |
| [30] Zivieri 2000 | in-phase/out-of-phase splitting | Intro | matches | none found | medium |
| [33] Kittel 1948 | cited for uniaxial anisotropy of CrSiTe3 | p. 3 | matches | none found | low |
| [43] Kapoor 2021 | standing spin waves need thin samples | p. 3 | matches | none found | medium |
| [47] Liu 2016 | FM ground state | p. 5 | matches | none found | medium |

Background, low priority: [1]–[7], [9]–[14], [17], [18], [21], [22], [24]–[28], [31], [32], [34]–[38], [40]–[42], [44]–[46], [48]. Of those checked by identifier: [18] carries a correction notice on its record (no claim of this review depends on it); [21] differs only in how the first author's name is written. The others were not checked.

**Incomplete or placeholder citations.** [39] reads "Include Refs[? ? ? ? ? ? ? ]". [2] and [10] are the same Advanced Materials article listed twice. [33] is a paper on ferromagnetic-resonance theory, cited for a property of CrSiTe3.

**Relevant work not cited.** MacNeill et al. is cited ([24]) but its selection rule for the two modes is not discussed. No further uncited source is proposed.
