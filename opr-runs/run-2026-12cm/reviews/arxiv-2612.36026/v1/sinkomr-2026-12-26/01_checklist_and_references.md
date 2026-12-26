# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped within them: protection against expectation (blinding/randomization; no subjective selection in counting data), and unit of replication is applied to samples and temperature points rather than subjects.

Techniques: implanted-ion β-NMR (spin-lattice relaxation and resonance/comb), multi-exponential and inverse-Laplace analysis of relaxation, X-ray diffraction of glass. Ad hoc items written for the first two; none for XRD, which carries no headline.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (global fit, constraint, lineshapes, ILT) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | §2, §3 |
| P-3 | Is there a comparison in which the effect should be absent (crystal, second glass)? | C-CONTROLS | §3 |
| P-4 | Is each ordinary alternative to a headline interpretation tested? | C-CONTROLS | §4 |
| P-5 | Do fitted features survive other reasonable fit choices? | C-PROCESSING | Figs 4, 6 |
| P-6 | Do abstract and summary match results in strength and scope? | C-EVIDENCE | abstract, §5 |
| P-7 | Is there more than one independent line of evidence for each headline claim? | C-EVIDENCE | whole paper |
| P-8 | Are values beyond established limits flagged? | C-EVIDENCE | Fig 4, Table 1 |
| P-9 | Are samples and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-10 | Do quoted numbers follow from the figures and tables? | C-CONSISTENCY | §3, §4 |
| P-11 | Do figures and captions show what the text says? | C-CONSISTENCY | Figs 1–7 |
| P-12 | Do separate panels show separate data? | C-CONSISTENCY | Figs 1–4, 7 |
| P-13 | Are sample size and replication stated? | C-STATISTICS | §2 |
| P-14 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS, C-UNCERTAINTY | Table 1, Figs 4, 6 |
| P-15 | Is the scatter consistent with the error bars? | C-STATISTICS | Figs 3, 4, 6 |
| P-16 | Are calibrations and corrections described and propagated? | C-UNCERTAINTY | shift, field, amplitude |
| P-17 | Is a relaxation peak attributed to motion actually observed, with its position located? | ad hoc (β-NMR SLR); benchmark: Ref. [1] of the paper, which locates peaks by fits about each maximum and uses two fields | Fig 4 |
| P-18 | Is correlation between amplitude, fraction and slow rate (T1 far longer than the 8Li lifetime) examined? | ad hoc (β-NMR SLR); unverified judgement | §3 |
| P-19 | Is the inverse-Laplace result shown to be stable to regularization and free of window-edge features? | ad hoc (ILT); unverified judgement | Fig 3 inset |

## Part B: Reference triage

Record check by `verify_citations.py` (DOI lookup). No correction or retraction notice was reported for any reference with a DOI.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [1] | Crystal data for every comparison; method | throughout | matches | high |
| [39] | Dilute-limit single-exponential conductivity relaxation | §4 | matches | medium |
| [30] | Higher mobility in glass; low-T local motion | §4 | matches | high |
| [29] | Higher mobility in glass | §4 | matches | medium |
| [33] | νQ larger in lithium silicate; 7Li–29Si coupling | §4 | matches | medium |
| [38] | Stretched relaxation in lithium silicate glass | §4 | matches | medium |
| [40] | Intrinsic I = 2 biexponential relaxation | §4 | matches | medium |
| [45] | Non-bridging oxygen with interstitial alkalis | §4 | matches | medium |
| [27] | ILT method | §3 | matches | medium |
| [11] | SRIM implantation depth | §2 | matches | low |
| [32] | Initial state of optically pumped 8Li | §4 | not checked (no DOI) | low |
| [18], [19] | Susceptibility; demagnetizing factor | §3 | matches | low |

Background, low priority: [2]–[10], [12]–[17], [20]–[26], [28], [31], [34]–[37], [41]–[44], [46]–[50]. All with a DOI match, except: [36] the registry record spells the first author "Stöcmann" (registry typo; the reference is fine). [26] and [32] have no DOI and were not checked; the DOIs of [15], [17] and [25], broken across lines in the PDF, resolve (checked in Phase 7). The printed DOI of [2] reads "…81969-8-6"; the record is found as "…81969-8_6". [17] is printed as Nucl. Instrum. Methods "Sect. B 389"; its DOI record is Section A.

Incomplete citations: none seen. Uncited work a reader would expect: none named.
