# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: THz time-domain magneto-spectroscopy (ad hoc items written), two-analyzer circular polarimetry (ad hoc items written), powder-pellet antiferromagnetic resonance with spin-wave modelling (ad hoc items written).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 6 |
| P-2 | Do the headline quantities carry uncertainties that include systematics? | C-UNCERTAINTY | §4.2, §5.3 |
| P-3 | Is the instrument calibration (frequency, field, temperature, polarization) described? | C-UNCERTAINTY | §3, S6 |
| P-4 | Is there a control where the effect should be absent, and is it absent? | C-CONTROLS | Fig. 1d, Fig. 2b |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | §4 |
| P-6 | Is every processing step described and robust to choices? | C-PROCESSING | S6 |
| P-7 | Is the evidence proportionate to each claim, and do conclusions match results? | C-EVIDENCE | abstract, §7 |
| P-8 | Are values consistent across text, figures, tables, supplement? | C-CONSISTENCY | all |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-10 | Are independent samples and repeats stated? | C-STATISTICS | §3 |
| P-11 | Are exclusions (centers, fields) rule-based and disclosed; does scatter match error bars? | C-STATISTICS | Fig. 2d, Fig. 3a |
| P-12 | Is the polarization-sensitive measurement calibrated for analyzer angle and extinction, with a stated accuracy? Benchmark: C. M. Morris et al., Opt. Express 20, 12303 (2012) [C-009] | ad hoc | §3, S6.2 |
| P-13 | Is the sense of circular dichroism verified, for example by field reversal (odd in B)? Unverified judgement: standard magneto-optical practice | ad hoc | §4.1 |
| P-14 | Is the selectivity compared with what an ordinary paramagnet would show in the same geometry? Benchmark: Nehrkorn et al., Phys. Rev. Lett. 114, 010801 (2015) [C-002] | ad hoc | §1, §6 |
| P-15 | Is the spin-wave model valid for every grain orientation it is applied to? Unverified judgement (checked numerically in this review) | ad hoc | §5, S5 |

No core card was dropped.

## Part B: Reference triage

Record check: all 65 references have DOIs or arXiv identifiers; verify_citations.py found records for all (refs 33/34 and 55/56 were re-run after a parsing split across pages; 27, 32, 44 after a rate limit). Titles that the script could not match automatically differ only in markup.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [46] Tanaka, Schotte, Schotte 1992 | theoretical basis; J, J′; anisotropy | §5.1, §5.3, S1 | matches | none found | high |
| [48] Palme et al. 1990 | key number (98.5 GHz gap) | §5.3, S1 | matches | none found | high |
| [37] Tanaka, Iio, Nagata 1985 | number (g tensor) | §5.1, §5.3 | matches | none found | high |
| [59]/S17 Kousaka et al. 2014 | basis for "both handednesses" | §1, S6.1 | matches | none found | high |
| [50] Schmidt et al. 1998 | support for single-crystal gap | §5.3, S1 | matches | none found | medium |
| [35] Adachi et al. 1980 | pitch 5.1°, TN | §5.1, S4 | matches | none found | medium |
| [65] Miyake et al. 2015 | polar phase field range | §6 | matches | none found | medium |
| [13], [39], [43], [44], [47], [49], [52]-[56], [62] | method or parameter support | various | matches | none found | low to medium |

Background, low priority, records match: [1]-[12], [14], [15], [17]-[34], [36], [38], [40]-[42], [45], [51], [57], [58], [60], [61], [63], [64]. Notice: [16] Kim et al., Nat. Mater. 19, 980 (2020) carries a published correction (doi:10.1038/s41563-020-00813-3); it is background only and no claim of this paper leans on it. Supplementary-only references without identifier (S2, S9, S14, S15, S21) were not checked.

Incomplete citations: none found. Reference [42] is listed as in press.

Uncited work a reader would expect: Nehrkorn, Schnegg, Holldack, Stoll, Phys. Rev. Lett. 114, 010801 (2015) [C-002], which gives the powder-averaged circular-polarization EPR intensities: in Faraday geometry an isotropic-g powder paramagnet absorbs only one handedness.
