# Checklist and reference triage

## Part A: Checklist

Techniques: digital image correlation (DIC) and dielectric elastomer actuator testing; ad hoc items written for both. The plane-stress theory is checked directly.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available, or the analysis described well enough to repeat? | C-AVAILABILITY | Sec. 3-4 |
| P-2 | Do headline quantities carry uncertainties, propagated into derived values? | C-UNCERTAINTY | Table 1, Fig. 7 |
| P-3 | Is calibration (pixel scale, voltage, thickness, prestretch) described? | C-UNCERTAINTY | Sec. 3 |
| P-4 | Is there a zero-effect comparison (0 V pair, voltage off again)? | C-CONTROLS | Sec. 3.2 |
| P-5 | Are ordinary alternatives to the interpretation tested? | C-CONTROLS | Sec. 4 |
| P-6 | Is each processing step described, with robustness to choices? | C-PROCESSING | Sec. 3.2, 4 |
| P-7 | Are samples, values and statements consistent everywhere? | C-CONSISTENCY | whole |
| P-8 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. 9, 14; Table 1 |
| P-9 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, Sec. 5 |
| P-10 | Is the number of independent specimens stated? | C-STATISTICS | Sec. 4 |
| P-11 | DIC: is a noise floor from a static image pair reported? | ad hoc (unverified judgement) | Sec. 3.2 |
| P-12 | DIC: are pixel size, subset and step reported? | ad hoc (unverified judgement) | Sec. 3.2 |
| P-13 | DEA: are loading protocol and hold time reported for a viscoelastic film? | ad hoc, benchmark Carpi et al. 2015 [C-007], abstract only, so the specific requirement is unverified judgement | Sec. 3.2 |
| P-14 | DEA: is electrode and lead stiffness shown to be negligible? | ad hoc (unverified judgement) | Sec. 3.1 |

Core-card items on randomisation, blinding and significance tests were dropped as not applicable.

## Part B: Reference triage

Record checks by DOI lookup (scripts/verify_citations.py); no notice was reported for any record checked.

| Reference | Role | Record | Priority |
|---|---|---|---|
| Friedberg and deBotton 2024 | theoretical basis of Eq. (6) and the λo statements | matches | high |
| Koenigsdorff et al. 2024 | comparison for optimal coverage | matches | high |
| Friedberg 2021 (MSc thesis) | basis of the analysis | not checked | low (the needed results are re-derivable) |
| Bortot et al. 2016 | source for εr range and modulus comparison | matches | medium |
| McKay et al. 2009; Kofod et al. 2003; Di Lillo et al. 2012 | εr range, parameter dependence | match | medium |
| Plante and Dubowsky 2006; Hu et al. 2019 | modulus comparison | match; Hu not checked | medium |
| 3M Technical Data Sheet 2022 | εr range and modulus comparison | not checked | medium |
| Wissler and Mazza 2007; Koh et al. 2011 | modulus comparison, background | match | low |
| Cohen et al. 2017; Cooley et al. 2026; Cohen and deBotton 2016 | εr range, parameter dependence | match | low |
| Dorfmann and Ogden 2014 | constitutive framework | not checked | low |
| Peng et al. 2018 | electrode recipe | matches | low |
| Turner 2015 | DIC software | not checked | low |
| Pelrine 2000; Suo 2010; Madsen 2016; Hong 2026; Narayanan 2025; Cooley and Lowe 2022 | background | match | low |

No placeholder citations. No uncited work is named as missing, except that the DEA testing standard [C-007] would be a natural reference for the protocol.
