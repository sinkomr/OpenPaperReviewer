# Phase 1: Checklist and references

## Part A: Checklist

Techniques: cavity flux-expulsion cooldowns, RF Q0 measurement, Lorentz detuning, four-point RRR, ToF-SIMS, Vickers, EBSD, XRD, DC magnetometry with pinning analysis. Ad hoc items are written for flux expulsion, pinning analysis, XRD strain and ToF-SIMS/RRR.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are raw data available? | C-AVAILABILITY | p. 14 |
| P-2 | Is the analysis (fits) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | pp. 9–11 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Table I, Figs. 2–14 |
| P-4 | Are calibrations and references described (a0, demagnetization)? | C-UNCERTAINTY | pp. 8–9 |
| P-5 | Is the same cavity compared before and after? | C-CONTROLS | Figs. 2–6 |
| P-6 | Are alternative explanations of the expulsion gain tested? | C-CONTROLS | Sec. IV |
| P-7 | Are processed curves shown with raw data and robust to choices? | C-PROCESSING | Sec. III.E |
| P-8 | Is each exceptional claim supported by independent evidence? | C-EVIDENCE | abstract, V |
| P-9 | Do text, figures and tables agree? | C-CONSISTENCY | throughout |
| P-10 | How many independent units lie behind each correlation? | C-STATISTICS | Table I |
| P-11 | Is expulsion reported against thermal gradient with the geometric full-expulsion limit, comparing like cooldowns? | ad hoc (C-003) | Fig. 2 |
| P-12 | Is pinning-mechanism assignment from Fp(h) checked for temperature scaling? | ad hoc (C-005) | Figs. 13, 21 |
| P-13 | Are pinning measurements made near the temperature relevant to the claim? | ad hoc (C-001, measured Fp at 8 K) | Fig. 13 |
| P-14 | Are XRD strains from the same scan geometry and referenced to a standard? | ad hoc (unverified judgement) | Figs. 12, 17 |
| P-15 | Are impurity contributions to RRR based on absolute concentrations? | ad hoc (unverified judgement) | App. A |

No core card dropped.

## Part B: Reference triage

Record checks were run with verify_citations.py on the references that have a DOI.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] | comparison; RRR dependence | pp. 1–3, 12 | matches | none found | high |
| [11] | full-expulsion value 1.7 | p. 3 | matches | none found | medium |
| [12] | method | p. 3 | matches | none found | medium |
| [17] | comparison | p. 3 | matches | none found | medium |
| [19] | comparison, pinning interpretation | pp. 3, 7, 10–13 | matches | none found | high |
| [23] | theoretical basis of pinning and interstitial strain | pp. 1, 10–13 | matches | none found | high |
| [34] | oxygen in low RRR | p. 4 | not found (JACoW DOI not in registry) | not checked | high |
| [54] | pinning temperature dependence | pp. 10, 16 | matches | none found | medium |
| [56] | basis of the pinning decomposition | pp. 10–11 | matches | none found | high |
| [37] | accelerator adequacy | p. 4 | matches | none found | medium |

Other references are background, low priority. Mismatches reported: [3], [7] (year field), [42] (first-author spelling "Bennet" against the record's "Bennett"), [46] (standard cited without a personal author). JACoW DOIs [8], [18], [20], [22], [34], [39], [52], [55], [57] were not found in the registry, which is not evidence that the works do not exist. [28], [29], [35], [43], [49] have no DOI and were not checked.

Incomplete citations: none seen.

Relevant work not cited: S. Posen et al., arXiv:1804.07207 (C-008), which reports large-grain cavities with near-complete flux trapping; it bears on how far grain size and boundaries explain expulsion.

## Citations table

| Id | Source | Identifier | Access | Used for | Supporting quotation |
|---|---|---|---|---|---|
| C-001 | B. D. Khanal et al., Role of microstructure on flux expulsion of superconducting radio frequency cavities (ref. [19]; preprint v1 read) | arXiv:2410.02397 | full_text | D-02, D-05, E-04, checklist | "there is no significant change in the pinning force behavior as seen from the location of the peak." |
| C-002 | P. Dhakal, G. Ciovati, A. Gurevich, Flux expulsion in niobium SRF cavities of different purity (ref. [9]) | arXiv:1906.04163 | full_text | A-05, E-06 | "fraction of magnetic field trapped during cool-down with ∆T > 4 K increases with decreasing bulk RRR of the cavity" |
| C-003 | S. Posen et al., Efficient expulsion of magnetic flux in SRF cavities for high Q0 applications (ref. [12]) | arXiv:1509.03957 | full_text | A-02, A-03, checklist | "the flux expulsion is nearly the same for cavities with similar bulk history regardless of surface conditions." |
| C-004 | C. Z. Antoine, Influence of crystalline structure on RF dissipation in niobium (ref. [23]; preprint read) | arXiv:1802.07241 | full_text | B-08, C-09 | "Large quantities of interstitial atoms are known to compress elastically the crystal lattice" |
| C-005 | A. S. Dhavale et al., Flux pinning characteristics in cylindrical ingot niobium (ref. [54]) | arXiv:1201.3857 | full_text | D-04, checklist | "Fp/Fp(max) as a function of b follows the same curve at all temperatures" |
| C-006 | G. R. Myneni et al., Medium grain niobium SRF cavity production technology (ref. [17]; 2022 preprint read) | arXiv:2203.07371 | full_text | A-05 | "comparable to cavities made from FG Nb subjected to 800 ºC heat treatments" |
| C-007 | B. Aune et al., The superconducting TESLA cavities (ref. [37]) | arXiv:physics/0003011 | full_text | B-07, B-08 | "The deformation in this region can only be reduced by increasing the wall thickness." |
| C-008 | S. Posen et al., The effect of mechanical cold work on the magnetic flux expulsion of niobium | arXiv:1804.07207 | full_text | E-01, references | "Use of large grain material is not sufficient to ensure flux expulsion" |
| C-009 | S. Danilkin et al., X-ray and neutron scattering study of the Nb-O solid solutions, J. Alloys Compd. 266, 230 (1998) | doi:10.1016/S0925-8388(97)00485-4 | metadata | C-09 | (unverified: Phase 7 could not retrieve the abstract) |
| C-010 | D. Dew-Hughes, Flux pinning mechanisms in type II superconductors (ref. [56]) | doi:10.1080/14786439808206556 | metadata | D-03, D-04 | none; not opened |
| C-011 | K. Howard et al., IPAC 2024, WEPS59 (ref. [34]) | doi:10.18429/JACoW-IPAC2024-WEPS59 | none | E-06 | none; host not reachable |
