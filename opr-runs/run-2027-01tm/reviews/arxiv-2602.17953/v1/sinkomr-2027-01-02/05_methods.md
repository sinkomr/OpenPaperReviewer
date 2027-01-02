# Methods deep-dive

## Topic 1: Photocatalytic testing and product bookkeeping

**What the paper does.** 100 mg catalyst in MeCN/water with TEOA under a Xe lamp, hourly GC; controls in Fig. S7a (Ar, no light, no TEOA, no water, no catalyst); 3 replicates stated.

**What standard practice requires.** A stated reactor volume, CO2 inventory, donor, product table and efficiency definitions [C-009].

**Assessment.** Gap. Ar, light, TEOA, water and catalyst controls are shown, which is sound. CH4 and CO differ between figures, H2 is not reported for the alloys, CO2 conversion cannot be reconciled with the CO2 inventory [C-008], and the AQE example does not follow its equation.

**Claims affected.** C-01, C-02, C-03, C-10, C-12

**What would close it.** One raw table of moles of every product (including H2 and oxidation products of TEOA and water) per replicate, with headspace and catalyst mass.

## Topic 2: Carbon source and isotope test

**What the paper does.** 13CO2 run with GC-MS stick diagrams.

**What standard practice requires.** Measured spectra, unlabelled comparison and 13C fraction, since carbon residues and solvents can supply products [C-007].

**Assessment.** Gap. The test was done and labelled ions are drawn, which is a strength; it is not quantitative. The Ar control giving only H2 supports CO2 as the carbon source.

**Claims affected.** C-04, C-01

**What would close it.** 13C fraction of each product matched to its GC yield, with measured spectra and a 12CO2 run.

## Topic 3: Catalyst identity: composition, form and surface

**What the paper does.** Nominal compositions; PXRD, STEM, EDS, XAS, BET, XPS.

**What standard practice requires.** Measured composition, a description of the physical form of the charge, and surface analysis before and after reaction.

**Assessment.** Gap. Bulk structure is reasonably documented. The BET areas do not fit bulk crystals, surface Sn is fitted mainly as Sn4+, no post-reaction XPS is shown and composition is not measured.

**Claims affected.** A-01, A-02, C-06, C-08, E-02

**What would close it.** ICP, SEM of the charge, krypton BET, XPS after cycling, and a deliberately oxidised or etched comparison.

## Topic 4: Hall transport

**What the paper does.** Hall resistance at 300 K, n and μ in Table S2.

**What standard practice requires.** Dimensions, contact geometry, antisymmetrised traces and resistivity; the PtSn4 literature gives a benchmark [C-006].

**Assessment.** Gap. End-member numbers agree with their own traces and PtSn4 with the literature; the alloy rows do not agree with Fig. 1e, and the implied alloy resistivity is implausible.

**Claims affected.** B-05, B-06, E-01

**What would close it.** Raw ρxx and ρxy data and remeasurement of the alloys.

## Topic 5: X-ray spectroscopy

**What the paper does.** XANES and EXAFS at three edges, fits in Fig. S4; in-situ XPS.

**What standard practice requires.** Fit tables and an energy reference.

**Assessment.** Gap. Pt is metal-like and Pd, Pt are Sn-coordinated, which is reasonable. No fit parameters; amplitudes differ between fit and data figures; the Sn edge and Sn 3d statements are opposite to the figures.

**Claims affected.** A-04, A-05, B-08, B-09, D-08

**What would close it.** Fit tables, calibrated edge positions, referenced XPS.

## Topic 6: Optical and radical probes (PL, TRPL, EPR, DRIFTS)

**What the paper does.** PL/TRPL at 320 nm, DMPO trapping, DRIFTS, NAP-XPS.

**What standard practice requires.** Blanks, isotopes and spectral simulation; spin-adduct constants [C-010].

**Assessment.** Gap. Dark spectra are shown, which is sound. Emission from a metal-like solid is not checked against oxide; the CO2 adduct pattern does not match the published constants; DRIFTS assignments lack isotope tests.

**Claims affected.** B-04, D-01, D-02, D-03

**What would close it.** Simulated EPR with constants and frequency; 13CO2 DRIFTS.

## Topic 7: DFT

**What the paper does.** VASP revised PBE; (010) slabs; free energies and charge maps.

**What standard practice requires.** The compared pathways computed for each composition on the exposed face, with model details and barriers [unverified judgement].

**Assessment.** Gap. The alloy pathway is tabulated clearly; end members lack C2 energies, no barriers, model details are thin, and the text misreads its own values.

**Claims affected.** D-04, D-05, D-06, D-07, D-09

**What would close it.** Same pathways on all slabs with barriers, and structures deposited.

## Topic 8: Consistency, statistics and availability

**What the paper does.** Error bars are 1 s.d. of 3 samples; data on request.

**What standard practice requires.** One value per quantity and data in a repository.

**Assessment.** Gap. Many statements differ between text, figures and equations; transport, DFT and spectroscopy values carry no uncertainties; no data deposit.

**Claims affected.** C-02, C-09, C-12, B-02, B-03, B-07

**What would close it.** Deposit raw data and correct the text.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Detail to repeat | departs | Topics 1, 5, 7 |
| P-3 | Uncertainties stated | departs | B-05; Topic 8 |
| P-4 | Uncertainty propagation | departs | C-10; Topic 8 |
| P-5 | Calibration described | not enough detail to tell | Topic 1 |
| P-6 | Null comparisons | departs | C-05 complies; C-04, D-01 depart |
| P-7 | Alternatives measured | departs | E-02, B-04 |
| P-8 | Processing described | departs | A-04, B-05 |
| P-9 | Raw data shown | departs | C-04, B-05 |
| P-10 | Robustness to processing | not enough detail to tell | A-03, D-03 |
| P-11 | Evidence for tier 3 | departs | C-01, E-02 |
| P-12 | Independent methods | departs | D-05, E-02 |
| P-13 | Conclusions match results | departs | B-06, D-08 |
| P-14 | Values beyond limits | departs | B-05, C-08, C-03 |
| P-15 | Same values everywhere | departs | C-02, C-09, C-12 |
| P-16 | Numbers recompute | departs | C-02, C-10, D-06, B-07 |
| P-17 | Figures match text | departs | A-05, B-09, D-07 |
| P-18 | Separate data distinct | not enough detail to tell | B-01 (spectra share shape; noise not resolvable) |
| P-19 | Replication unit | departs | Rates: 3 samples; other results unstated |
| P-20 | Effect sizes | departs | C-11, E-01 |
| P-21 | Selection disclosed | not enough detail to tell | Topic 8 |
| P-22 | Scatter fits noise | not enough detail to tell | C-06 |
| P-23 | Carbon source traced | departs | C-04; Topic 2 |
| P-24 | Comparable efficiency reporting | departs | C-10, C-11 |
| P-25 | Hall values consistent | departs | B-05; Topic 4 |
| P-26 | Area compatible with form | departs | C-08 |
| P-27 | Spin-adduct constants | departs | D-01 |
| P-28 | DFT comparison complete | departs | D-04, D-05, D-09 |

## Effect on verdicts

Phase 5 changed no verdict. Phase 7 later changed some verdict and severity ratings (see 07_verification.md).
