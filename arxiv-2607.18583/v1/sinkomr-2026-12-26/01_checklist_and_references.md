# Checklist and reference triage

## Part A: Checklist

Techniques the headline rests on: ultrafast pump-probe reflectivity (picosecond ultrasonics) and time-domain model fitting. Ad hoc items were written for both.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, analysis and sample description available in enough detail to repeat? | C-AVAILABILITY | Sec. II |
| P-2 | Do quantities carry uncertainties, propagated to derived values? | C-UNCERTAINTY, C-STATISTICS | Table I, vs |
| P-3 | Is there a control in which the effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | Sec. III |
| P-4 | Is each processing step described and are results robust to it? | C-PROCESSING | Fig. 1(a,b) |
| P-5 | Do values agree across text, table and figures, and can derived numbers be recomputed? | C-CONSISTENCY | whole |
| P-6 | Is scatter shown and compatible with the claimed precision; how many scans? | C-STATISTICS | Fig. 1 |
| P-7 | Is evidence proportionate to each claim, with more than one line for headline claims? | C-EVIDENCE | abstract |
| P-8 | Is amplitude (fluence) dependence shown for a claimed nonlinear transfer? | ad hoc (unverified judgement) | decay claim |
| P-9 | Are thickness resonances distinguished from Brillouin oscillations (probe wavelength, thickness, layered model)? | ad hoc (benchmark C-003) | mode assignment |
| P-10 | Are fit parameters identifiable, with covariance and comparison to simpler models? | ad hoc (unverified judgement) | Table I |
| P-11 | Are literature values compared like with like and as printed? | ad hoc (unverified judgement) | vs comparison |

No core card was dropped. Blinding and randomization within C-CONTROLS do not apply to a single trace.

## Part B: Reference triage

Record check by identifier lookup in this run; the lookup returned no notice for any of them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [3] Suzuki et al., PRResearch 3, 033222 (2021) | generation mechanism; one source of 3100-3400 m/s | Secs. I, III | matches | high |
| [4] Thomsen et al., PRL 53, 989 (1984) | detection; source of vs = 4d/TS | Secs. I, III | matches | high |
| [5] Cheng et al., Materials 16, 7031 (2023) | prior Ba-122 work; source of 3100-3400 m/s | Secs. I, III | matches | high |
| [6] Bartenev et al., MRS Adv. 8, 167 (2023) | basis of Eqs. (1)-(2) | Sec. III | matches (DOI 10.1557/s43580-023-00514-4 found through OpenAlex; authors and pages agree) | high |

Background, low priority: [1] and [2], both records match.

**Incomplete citations:** none.

**Uncited work a reader would expect:** Thomsen et al., Phys. Rev. B 34, 4129 (1986), the treatment of generation and optical detection of picosecond strain pulses [C-007].
