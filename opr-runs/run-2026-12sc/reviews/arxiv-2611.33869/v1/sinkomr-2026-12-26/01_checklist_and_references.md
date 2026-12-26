# Checklist and reference triage

## Part A: Checklist

Techniques that matter: SC-XRD, FIB cross-section imaging, infrared/visible reflectivity with KK analysis, DFT band-structure calculation. Ad hoc items written for SC-XRD, FIB, KK and DFT.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, carried into derived quantities, with calibration described? | C-UNCERTAINTY | Table I, Fig. 1 |
| P-3 | Is there a control in which the effect should be absent (sham deposition, repeat crystal)? | C-CONTROLS | §3.3, §3.4 |
| P-4 | Are ordinary alternatives to the headline interpretation tested? | C-CONTROLS | §3.3, §3.4 |
| P-5 | Is every processing step described and are features robust to it? | C-PROCESSING | Fig. 1, 4, 5 |
| P-6 | Is the evidence in proportion to each claim, with independent lines? | C-EVIDENCE | abstract, §4 |
| P-7 | Do values, samples and axis conventions agree throughout? | C-CONSISTENCY | whole paper |
| P-8 | Do figures show what the text says? | C-CONSISTENCY | Fig. 1, 2 |
| P-9 | Is the number of independent samples stated? | C-STATISTICS | Table I, Fig. 2 |
| P-10 | Are refinement quality indicators (R factors, completeness) and the CIFs given, so the structures can be validated? Benchmark: Spek 2009 [C-009]. | ad hoc (SC-XRD) | Table I |
| P-11 | Is the layer in the cross section identified by composition (EDS or similar), not by contrast alone? Unverified judgement (no benchmark source opened). | ad hoc (FIB) | Fig. 2 |
| P-12 | Is the optical analysis of a film on a substrate done with a layered-medium model rather than a half-space KK transform? Benchmark: Kuzmenko 2005 [C-004]. | ad hoc (KK) | Fig. 1 |
| P-13 | Is the DOS converged with respect to k mesh and broadening? Unverified judgement (no benchmark source opened). | ad hoc (DFT) | Fig. 5 |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [4] | background (TI/SC platform) | §1 | mismatch: authors. As cited "E. Wang, H. Ding, A. V. Fedorov, P. Yudin, Z. Wang, Z. Qiao, J. Gao, P. Dai, Z. Fang, and H. H. Wen"; record and arXiv:1309.6676 list E. Wang, H. Ding, A. V. Fedorov, W. Yao, Z. Li and 15 others, ending S. Zhou | none seen | medium |
| [7] | sole support for proximity superconductivity on conventional superconductors | §1 | matches (title of record: strain tuning of Dirac states) | none seen | medium |
| [8], [9] | support for λ-Ga gap and FFLO | §1 | matches | none seen | medium |
| [10] | support for stacking geometry and for a "dimer charge excitation" | §1, §3.1 | matches | none seen | high |
| [11] | sole support for thickness, deposition conditions, composition | §1, §2.1, §3.2 | not found (submitted manuscript) | not checked | high |
| [12], [13] | basis of KK extrapolations | §2.1 | matches | none seen | medium |

Background, low priority: [1] (record matches; DOI 10.1038/s41535-024-00672-0), [2], [3], [5], [6], [14], [15], [16]: all records match. Notices: none seen in the record lookups.

Incomplete citations: [11] has no title and no retrievable record.

Relevant work not cited: for Ref. [7]'s sentence, M.-X. Wang et al., Science 336, 52 (2012) [C-003], which reports the superconducting gap at the surface of Bi2Se3 films on NbSe2. For the axis convention and conducting plane, C. Mielke et al., arXiv:cond-mat/0103501 [C-001].
