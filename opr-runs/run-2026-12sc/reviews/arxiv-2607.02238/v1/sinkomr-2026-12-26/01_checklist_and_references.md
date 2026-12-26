# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: GI-XRD line-shape (Williamson-Hall) strain analysis; microwave resonator loss measurement; cross-sectional TEM with Fourier filtering. Ad hoc items are written for all three. No user concerns. No core card dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available in a usable form? | C-AVAILABILITY | Data availability, p.12 |
| P-2 | Does each reported quantity carry an uncertainty obtained in a stated way and carried into derived values? | C-UNCERTAINTY | Fig. 3, 4, 6a; RRR; Qi |
| P-3 | Is there a comparison in which the claimed cause is absent, and are alternatives tested by measurement? | C-CONTROLS | seed comparison, thickness series |
| P-4 | Are processing steps (peak fits, instrument correction, circle fit, IFFT) described and robust? | C-PROCESSING | Sec. IV, SI 6-7 |
| P-5 | Is the evidence proportionate, with independent lines behind each headline claim and conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. III |
| P-6 | Are sample lists, values and units the same everywhere, and do figures show what the text says? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of independent chips, resonators, lamellae and fit points stated and adequate? | C-STATISTICS | Fig. 4, 6, S7 |
| P-8 | Williamson-Hall: is the intercept positive, the fit linear within uncertainties, and is anisotropy between reflections addressed? Benchmark: Khorsand Zak et al. 2011 (ref. [57]), unverified in this run; marked as judgement. | ad hoc (XRD) | Fig. 6a, S6c |
| P-9 | GI-XRD: is the probed depth at the chosen incidence angle stated relative to the film thickness? Benchmark: M. Birkholz, Thin Film Analysis by X-Ray Scattering (2006), not opened; marked as judgement. | ad hoc (XRD) | Fig. 2, 5, 6 |
| P-10 | Resonators: is TLS loss separated from other loss by a power (and temperature) dependence fit? Benchmark: the TLS power-law model as fitted by Urade et al. (arXiv:2306.15258), C-002. | ad hoc (resonators) | Fig. 4, 5 |
| P-11 | Resonators: are interface participation ratios or a geometry series used to locate the loss? Benchmark: Wenner et al. (arXiv:1107.4698), C-004; Bland et al. (arXiv:2503.14798), C-005. | ad hoc (resonators) | Sec. II.D |
| P-12 | TEM: is the structural comparison made on every stack compared, at matched imaging conditions, with a quantitative strain measure? Benchmark: none verified; marked as judgement. | ad hoc (TEM) | Fig. 6c-f, S7 |

## Part B: Reference triage

The reference list prints no DOIs or arXiv identifiers, so the record lookup was done only for references opened or looked up by title in this run.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [30] | Authors' earlier study of overlapping films; reproducibility support | p.2, SI 4 | matches (arXiv:2409.06041) | none seen | high |
| [31] Urade | Nb buffer precedent; amorphous interface as TLS source; Tc | p.2, 3, 5, 9 | matches | none seen | high |
| [12] Grabovskij | Strain-TLS-resonator precedent | p.1 | matches | none seen | medium |
| [29] Bland | Benchmark "15 million" | p.2 | matches (preprint title differs) | none seen | medium |
| [33] Alegria | Nucleated vs non-nucleated comparison | p.2 | matches | none seen | medium |
| [39] Idczak | Bulk alpha-Ta Tc | p.3 | matches | none seen | medium |
| [52] Ohya | TiN stress-Q analogy | p.8 | matches (preprint title differs) | none seen | medium |
| [53] Zaman | TaN forms intermixed layers | p.9 | matches | none seen | medium |
| [54] Zhang | TiN epitaxy on Si | p.9 | matches | none seen | medium |
| [55] Wang | TaN needs TiN buffer | p.9 | matches | none seen | medium |
| [56] Wenner | Substrate interface dominates surface loss | p.10 | matches | none seen | medium |

Background, low priority, not checked (no identifier printed): [1]-[11], [13]-[28], [32], [34]-[38], [40]-[51], [57]-[70].

"Notices: none seen" means no notice appeared in the records opened; no dedicated retraction-database search was run for references without a printed identifier.

**Placeholder or incomplete citations:** none found in the text. The main text refers to a 100 °C spectrum in Fig. S2 that is absent.

**Uncited work:** none that a finding rests on. The authors' own [30] already compares TaN, TiN and AlN seeds; its explanation of the TaN result is not carried into this paper (see claim F-05).
