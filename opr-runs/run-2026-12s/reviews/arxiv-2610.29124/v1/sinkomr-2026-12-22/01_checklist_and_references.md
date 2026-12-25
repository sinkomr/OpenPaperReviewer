# Checklist and reference triage

## A. Checklist

Techniques: (T1) low-temperature vdW stacking and STEM; (T2) dc switching-current statistics and in-plane field interference; (T3) microwave Shapiro steps; (T4) RCSJ and LLG simulation. Ad hoc items are written for T2, T3 and T4; none for T1.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 17 |
| P-2 | Do quoted fields, efficiencies and voltages carry uncertainties and calibrations (field zero in particular)? | C-UNCERTAINTY | Figs. 2-3 |
| P-3 | Is there a control in which the effect should be absent (non-magnetic junction, warmed or demagnetized state, second device)? | C-CONTROLS | all headline claims |
| P-4 | Are ordinary alternatives (field offset, trapped flux, self-field, nonuniform Jc) tested by measurement? | C-CONTROLS | Figs. 2-4 |
| P-5 | Are filtering and bin-count processing described, and do the features survive other choices? | C-PROCESSING | Supp. Fig. 3, Figs. 3b, 4b |
| P-6 | Is the evidence for the tier-3 claims proportionate, with independent lines? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do text, figures, captions and supplement agree? | C-CONSISTENCY | all |
| P-8 | Are the numbers of devices, sweeps and cooldowns stated, and can scatter be judged? | C-STATISTICS | Fig. 2 |
| P-9 | Is the diode effect at zero field defined against the symmetry point of Ic(B), with both sweep histories? | ad hoc (T2); benchmark: Golod and Krasnov, Nat. Commun. 13, 3658 (2022), doi:10.1038/s41467-022-31256-w | Fig. 2 |
| P-10 | Are self-field from nonuniform bias and trapped vortices excluded? | ad hoc (T2); same benchmark | Fig. 2 |
| P-11 | Is a second harmonic inferred from half-integer steps separated from capacitance and from nonuniform current near a node? | ad hoc (T3); benchmark: Zhang et al., SciPost Phys. 16, 030 (2024), doi:10.21468/SciPostPhys.16.1.030 | Fig. 4 |
| P-12 | Does the model obey its own field-reversal symmetry, use one parameter set, and predict rather than take as input the fitted numbers? | ad hoc (T4); unverified judgement (logic of symmetry) | Supp. Notes 1, 3, 4, 6 |

Core-card items dropped: randomization and blinding (C-CONTROLS 2), not applicable to a single-device transport study; duplicated-panel check found nothing to test beyond Figs. 4/Supp. 7, which state they share data.

## B. Reference triage

Record checks by verify_citations.py against DOIs found through Crossref (the reference list prints no DOIs).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 19 Qiu et al. 2023 | surface magnetism; "similar hysteretic Fraunhofer patterns" | pp. 3, 10 | matches | none | high |
| 27 Buzdin 2008 | theoretical basis of Eq. (1) | p. 8 | matches | none | high |
| 18 Farhang et al. 2023 | surface magnetism of FTS | pp. 3, 8 | matches | none | medium |
| 39 Zhang et al. 2024 | benchmark I2/I1 < 0.4 | p. 12 | matches | none | high |
| 38 Hart et al. 2019 | same benchmark | p. 12 | matches | none | medium |
| 40 Stoutimore et al. 2018 | large I2 near 0-π | p. 12 | matches | none | medium |
| 29 Ai et al. 2021 | hysteretic Fraunhofer in SFS | p. 10 | matches | none | medium |
| 17 Zaki et al. 2021 | surface magnetism | pp. 3, 8 | matches | a correction is linked (doi:10.1073/pnas.2102165118); content not read | medium |
| 14 Willsch et al. 2024 | higher harmonics as a mechanism | p. 2 | matches | publisher correction (doi:10.1038/s41567-024-02491-3) | low |
| 33 Shukrinov et al. 2019 | magnetic resonance in φ0 junctions | p. 10 | matches | none | medium |
| 28 Volkov et al. 2024 | extended CPR for Shapiro analysis | pp. 8, 12 | matches | none | low |

Background, low priority: 1-13, 15, 16, 20-26, 30-32, 34-37, 41-47. Records match where checked; 11 (lookup failed), 41 (merged into entry 40 in text extraction, not looked up separately) and 43 (no DOI confirmed by the script) were not checked.

Incomplete citations: the supplement's Ref. 7 is "in preparation" and carries the derivation of part of the model.

Relevant work not cited: Golod and Krasnov (2022) above, a zero-field Josephson diode from self-field plus trapped vortex in non-magnetic Nb junctions; a reader would expect it because it is an ordinary alternative for exactly the measured effect. Qiu et al. (Ref. 19) is cited, but its field-free diode in stacked Fe(Te,Se) junctions is not mentioned.
