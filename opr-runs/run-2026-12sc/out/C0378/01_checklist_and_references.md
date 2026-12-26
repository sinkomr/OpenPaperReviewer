# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) continuous-wave EPR used for non-resonant (low-field) microwave absorption; (ii) resonant cw-EPR and g-factor assignment; (iii) extraction of Hc1 from a penetration field. Ad hoc items were written for all three. No user concerns.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, processing and raw spectra available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported values (resonance fields, g, Hc1) carry uncertainties and calibration? | C-UNCERTAINTY | pp. 6-8 |
| P-3 | Is the magnetic field calibrated, including the remanent field at nominal zero? | C-UNCERTAINTY | Figs. 3, 4 |
| P-4 | Are there empty-cavity, holder and above-Tc controls? | C-CONTROLS | p. 2 |
| P-5 | Are ordinary alternatives to the headline interpretations tested by measurement? | C-CONTROLS | pp. 5-8 |
| P-6 | Are smoothing, offsets and baseline steps described? | C-PROCESSING | Figs. 2-4, 6 |
| P-7 | Does each conclusion correspond to a result, no stronger? | C-EVIDENCE | abstract, conclusions |
| P-8 | Is there an independent line of evidence for each headline? | C-EVIDENCE | whole paper |
| P-9 | Do values agree between text, figures and abstract (Tc, width, fields)? | C-CONSISTENCY | whole paper |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. (1), (2) |
| P-11 | How many samples, sweeps and repeats? | C-STATISTICS | p. 2 |
| P-12 | Is the modulation amplitude small compared with the field structure analysed? | ad hoc; benchmark: the structure scale in Fig. 3 itself; general lock-in practice (unverified judgement) | p. 2, Fig. 3 |
| P-13 | Is the low-field signal compared with the known phenomenology of non-resonant microwave absorption (sign, hysteresis, field history, weak links)? | ad hoc; Joshi et al., arXiv:cond-mat/0103369 | pp. 5-7 |
| P-14 | Is g assignment checked against known signals of common Fe valences and impurities? | ad hoc; Horner et al., arXiv:1412.3293; Misra et al., J. Magn. Reson. 205, 14 (2010) | p. 7 |
| P-15 | Is Hc1 obtained with a stated geometry, orientation and temperature, and compared at the same temperature? | ad hoc; Abdel-Hafiez et al., Phys. Rev. B 88, 174512; Brandt, arXiv:cond-mat/0003417 | p. 7 |

Dropped card items: blinding and randomisation (C-CONTROLS 2), significance thresholds (C-STATISTICS 2), duplicated-image checks beyond Figs. 2 and 6 (not separate measurements).

## Part B: Reference triage

Record checks by `verify_citations.py` in this run: [3], [4], [5], [7], [8], [10], [11], [12] match; no notices reported. [1], [2], [6], [9], [13], [14] have no identifier and were not checked. [5] is cited as "Appl.Mag.Res., 70, № 1"; the volume number was not confirmed.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [1] Altshuler & Kozyrev 1961 | sole support for the g values and Fe3+ exclusion | pp. 2, 6, 7 | not checked | high (not reachable) |
| [3], [4], [5] | support that EPR determines ion charge states in cuprates | p. 2 | matches | medium |
| [6] Aliev et al. 1989 | EPR determination of Hc1(T) | p. 2 | not checked (no identifier) | medium |
| [11] Abdel-Hafiez et al. 2013 | Hc1 benchmark; resistive-transition range | pp. 5, 7 | matches | high |
| [12] Zeldov et al. 1994 | basis of Eq. (1) | p. 7 | matches | high |

Background, low priority: [2], [7], [8], [9], [13], [14].

Incomplete or uncited entries: [10] is in the list but not cited in the text. [1] and [9] are cited for the derivative nature of the signal.

Relevant work not cited: the literature on non-resonant (low-field) microwave absorption in superconductors, for example Joshi et al., arXiv:cond-mat/0103369, which describes the derivative signal centred on zero field, its phase relative to EPR, and earlier observations of phase reversal. A reader would expect it because it is the subject of the paper's main result.
