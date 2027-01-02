# Phase 1: Checklist and reference triage

## A. Checklist

Core items (card id in brackets). Dropped: the "protection against expectation" controls item (no subject allocation) .

| P | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis repeatable from the description? | C-AVAILABILITY | Secs. II–IV |
| P-3 | Same sample and values everywhere? | C-CONSISTENCY | abstract, text, figures |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY | pp. 4–9 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 2, 3, 8, 9 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | ZF |
| P-8 | Are alternatives tested by measurement? | C-CONTROLS | ZF, gap, pairing |
| P-9 | Evidence in proportion for tier-3 claims? | C-EVIDENCE | headlines 5, 7, 8, 10, 11 |
| P-10 | More than one independent line of evidence? | C-EVIDENCE | headlines |
| P-11 | Conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. V |
| P-12 | Values beyond established limits? | C-EVIDENCE | Fig. 4, Table I |
| P-13 | Every processing step described? | C-PROCESSING | fits, PCA |
| P-14 | Unprocessed data shown? | C-PROCESSING | Figs. 2, 3 |
| P-15 | Robust to processing choices? | C-PROCESSING | Brandt fit, gap fit |
| P-16 | Number of independent samples stated? | C-STATISTICS | µSR |
| P-17 | Effect sizes with uncertainties? | C-STATISTICS | Δλ_ZF, χ² |
| P-18 | Analysis choices disclosed? | C-STATISTICS | µ*, H_c2, models |
| P-19 | Scatter consistent with errors? | C-STATISTICS | Figs. 2, 3 |
| P-20 | Uncertainty stated? | C-UNCERTAINTY | derived values |
| P-21 | Uncertainty carried through? | C-UNCERTAINTY | λ, n_s, T_F, H_TRSB |
| P-22 | Calibration described? | C-UNCERTAINTY | field zero, thermometry |

Ad hoc items. Techniques: ZF/LF-µSR, TF-µSR, Migdal-Eliashberg calculation, symmetry analysis of pairing; items written for all four.

| P | Question | Benchmark | Applies to |
|---|---|---|---|
| P-23 | Does the LF control separate static intrinsic from static extrinsic fields, and is the ZF rise large against its errors? | Ghosh et al. review, J. Phys.: Condens. Matter 33, 033001 | Fig. 2 |
| P-24 | Is the vortex-lattice formula used in its range with H_c2(T) appropriate to each temperature? | Brandt, Phys. Rev. B 68, 054506 | Eq. 4 |
| P-25 | Can the superfluid density data distinguish the competing gap structures? | Prozorov and Giannetta, Supercond. Sci. Technol. 19, R41 | Fig. 3c |
| P-26 | Is the Eliashberg solution converged and its settings given? | Margine and Giustino, Phys. Rev. B 87, 024505 | Fig. 4 |
| P-27 | Is the proposed gap computed on the material's Fermi surface and compared with the data? | unverified judgement | Sec. IV |
| P-28 | Is the proposed unconventional state compatible with the sample's disorder level? | Ghosh et al. review | Sec. IV |

## B. Reference triage

Record check: the 76 references with a DOI link in the PDF were looked up with `verify_citations.py`. All match (ten first showed a year mismatch only because the reference string had been truncated; all ten match with the full string). Refs. [32–35, 37, 51, 75, 80–82] carry no DOI link and were not checked in this pass ([51] was opened in Phase 4). Notice: [28] (background) has a correction, doi:10.1038/s41567-022-01528-9.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 30 | H_c2, κ, α, ΔC/γT, m*, single-crystal λ and T_c | Secs. I, III, IV, App. | matches | high |
| 7 | comparison field value | III B | matches | medium |
| 73 | loop-current exclusion | IV | matches | medium |
| 20 | comparison values, TRSB in Ca analogue | III, IV | matches | medium |
| 21 | comparison values | III, IV | matches | medium |
| 39 | earlier electronic structure | III A | matches | medium |
| 51 | PCA method | III B | not checked (no DOI link) | medium |
| 56 | Brandt relation | III C | matches | medium |
| 72 | anisotropic Eliashberg method | IV | matches | medium |
| 3 | GL framework | IV | matches | medium |
| 29 | α of CaPd2Ge2 | IV | matches | low |
| 77 | topological superconductivity in doped TIs | IV | matches | medium |

Background, low priority, no record problem: all other references (28 has the correction noted above).

**Citation form.** [3] and [75] are the same article, listed with years 2021 and 2020. "See SM for details" (p. 6) points to no supplied material.

**Uncited relevant work.** Fu and Berg, Phys. Rev. Lett. 105, 097001 (2010): the criterion for topological odd-parity superconductivity, which is stated for time-reversal-invariant pairing.
