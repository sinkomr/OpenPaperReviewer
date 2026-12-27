# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: availability, uncertainty, controls, processing, evidence, consistency, statistics. Dropped as not applicable: blinding/randomization (part of controls item 2), image-duplication screening beyond comparing panels.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do Keff, Kint, Hp shifts, ξ carry uncertainties, carried through? | C-UNCERTAINTY | Sec. 2.2-2.3 |
| P-3 | Is there a control where the gate effect should be absent (thick Fe, no field in STO, reversal test)? | C-CONTROLS | Sec. 2.3-2.4 |
| P-4 | Are alternatives (strain, charge trapping, electro-optic, leakage, drift) tested? | C-CONTROLS | Sec. 2.3-2.4 |
| P-5 | Are processing steps for MFM variance, MOKE images and Kerr traces described and robust? | C-PROCESSING | Fig. 3d, 5 |
| P-6 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, Sec. 3 |
| P-7 | Does more than one independent technique support each headline claim? | C-EVIDENCE | headline claims |
| P-8 | Are values and conditions the same everywhere? | C-CONSISTENCY | whole paper |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | Eq. 4, Fig. 2a, 10b |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Fig. 3-5, 10 |
| P-11 | Are numbers of devices, repeats and sweep order stated? | C-STATISTICS | transport, MOKE |
| P-12 | Is the gate field in SrTiO3 established by the dielectric stack (capacitance, series layers)? | ad hoc (VCMA); benchmark: Nozaki 2019 [C-005], VCMA defined per electric field in the dielectric; the series-capacitor step is textbook electrostatics | Eq. 4, Fig. 3c |
| P-13 | Is a VCMA coefficient obtained from a measured anisotropy change? | ad hoc (VCMA); benchmark: Nozaki 2019 [C-005] | Sec. 2.3 |
| P-14 | Is an electro-optic contribution to voltage-dependent Kerr signals separated? | ad hoc (MOKE); benchmark: Miller et al. [C-006] | Fig. 5 |
| P-15 | Are anisotropy energies compared like with like (shape term included)? | ad hoc (magnetometry/DFT); benchmark: Johnson et al. 1996 [C-010] | Fig. 2a |
| P-16 | Are simulation parameters and perturbations tied to measured values? | ad hoc (micromagnetics); unverified judgement | Fig. 4 |
| P-17 | Is current shunting considered when reading AHE and MR of a bilayer? | ad hoc (transport); unverified judgement | Fig. 11b |

Techniques: MBE, RHEED, TEM/EDX, AFM, SQUID-VSM, FMR, DFT, magnetotransport, MFM, MOKE, MuMax3. Ad hoc items written for VCMA quantification, MOKE, magnetometry/DFT, micromagnetics, transport.

## Part B: Reference triage

Record checks were made with the method's lookup script on DOIs found through Crossref (arXiv id for [68]).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [57] Peng 2017 | magnitude of ξ, theory basis | Sec. 2.3, 1 | matches | none | high |
| [29] Nozaki 2019 | state-of-art benchmark | Sec. 1, 3 | matches | none | high |
| [68] Khalil 2026 | high-permittivity regime | Sec. 2.3 | matches by hand (arXiv 2602.17152; lookup timed out; title of reference line absent) | none seen on arXiv | high |
| [54] Ulrich 2025 | ferroelectric instability | Sec. 1 | matches | none | high |
| [56] Wei 2019 | predicted interfacial PMA | Sec. 1, 2.2 | matches | none | high |
| [60] Cochran 1988, [67] Qiu 1993 | Ks(Fe/Ag) 0.64-0.8 mJ/m² | Sec. 2.2 | matches | none | high |
| [65] Heinrich 1993, [66] Miura 2013 | ordering of Fe/metal anisotropy | Sec. 2.2 | matches | none | medium |
| [45] Vermeulen 2020 | prior thin-film VCMA | Sec. 1 | matches | none | medium |
| [69]-[73] | scattering mechanism | Sec. 2.3 | matches | none | medium |
| [74], [85], [86] | domain-wall pinning | Sec. 2.4, S4 | matches | none | medium |
| [75] McCord 2015 | MOKE protocol | Sec. 2.4.2 | matches | none | medium |
| [49] Catrou 2018 | interface properties | Sec. 1 | matches | none | low |
| [38] Li 2017 | ionic gating, background | Sec. 1 | matches | publisher correction, doi:10.1038/s41467-018-02960-3 (error-bar sizes in two figures) [C-011] | low |

Background, low priority: [1]-[28], [30]-[37], [39]-[44], [46]-[48], [50]-[53], [55], [58], [59], [61]-[64], [76]-[84]. Mismatches among them: [13] year (2012 cited, record 2013); [21] first author string (record "Martín Rio"; a diacritic/spacing difference). [24] and [26] are the same paper listed twice.

Incomplete or placeholder citations: none found. [68] has no title-free journal record beyond the arXiv URL.

Relevant work not cited: Miller et al., arXiv:2308.06099, on removing the Pockels contribution from voltage-dependent MOKE [C-006]; a reader would expect this point to be addressed for a gated SrTiO3 stack.
