# Methods deep-dive

## Topic 1: Growth and structural characterization

**What the paper does.** Cold seed and anneal MBE of an 11 nm film; QCM fluxes calibrated by RBS; 2θ–ω scan, RHEED, RSM in the SI (Sec. II, V).

**What standard practice requires.** Film composition, in-plane orientation, and characterization of the released membrane.

**Assessment.** Sound for out-of-plane quality of the film (fringes give about 11.5 nm). Gap: composition of the grown film not reported, RSM not available, no membrane diffraction, no XRD settings.

**Claims affected.** A-01, A-06, A-07, A-08

**What would close it.** RBS on the film itself, φ scans, membrane XRD.

## Topic 2: Temperature-dependent magnetometry and its derivative

**What the paper does.** ZFC and FCW at 100 Oe out of plane; dM/dT of ZFC with a ×10 segment in (a), (b) (Fig. 2).

**What standard practice requires.** A stated protocol including magnet history, one derivative scale with units, and a description of how it was computed [C-012].

**Assessment.** Gap: no protocol; negative ZFC at positive field in both membranes; derivative units absent; the derivative of (c) is scaled differently from (a), (b) relative to their own M(T) curves. Showing both ZFC and FCW is good practice.

**Claims affected.** B-03, B-04, B-05, D-01, D-02

**What would close it.** Degaussed remeasurement; raw data; derivatives on one scale.

## Topic 3: Isothermal magnetization and backgrounds

**What the paper does.** M(H) to ±40 kOe at four or five temperatures (Fig. 3).

**What standard practice requires.** Subtraction of substrate, graphene and tape contributions described, with blanks [C-012].

**Assessment.** Gap: no subtraction described; a saturating moment at 270–300 K is not discussed (Mn–Ge phases, C-011, are one candidate); membrane Msat exceeds film Msat per area at 5 K.

**Claims affected.** B-01, B-05, E-02, E-03, E-04, E-05

**What would close it.** Blank measurements, raw loops, secondary-phase search.

## Topic 4: Time-resolved reflectivity

**What the paper does.** 1040 nm pump, 800 nm probe, 450 μJ/cm², 80 MHz; fit of Eq. (1); seven temperatures (Sec. II, V).

**What standard practice requires.** Fluence dependence, heating estimate, substrate reference, dense temperatures near the anomaly [C-005].

**Assessment.** Gap on all four. Error bars are shown on τ but their origin is not stated; which sample was probed is stated inconsistently (flake against supported film).

**Claims affected.** C-01, C-02, C-03, C-04, C-06

**What would close it.** Low-fluence series with substrate reference.

## Topic 5: Mechanical deformation

**What the paper does.** A rippled membrane made by transfer onto polymer under compression (Sec. II); procedure not in Methods.

**What standard practice requires.** Measured strain, replicates, reversibility [C-008].

**Assessment.** Gap on all; one piece, no strain value.

**Claims affected.** D-01, D-02, D-03

**What would close it.** Profilometry or strain mapping; several pieces and amplitudes.

## Topic 6: Uncertainty, replication and availability

**What the paper does.** Single samples; uncertainties only on τ; no data or code statement.

**What standard practice requires.** Sample counts, uncertainties and a data statement.

**Assessment.** Gap. Most consequential for D-01, where one flat and one rippled piece are compared.

**Claims affected.** B-04, D-01, E-02

**What would close it.** Replicates and deposited raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis reproducible | departs | Topic 2 |
| P-3 | uncertainties stated | departs | A-05, A-06; Topic 6 |
| P-4 | calibration described | not enough detail to tell | Topic 1: RBS only |
| P-5 | null controls | departs | C-03; Topic 4 |
| P-6 | alternatives tested | departs | C-06; D-01 |
| P-7 | processing described | departs | Topics 2, 3 |
| P-8 | evidence in proportion | departs | C-06, D-02, D-03 |
| P-9 | conclusions match results | departs | D-01, D-03 |
| P-10 | unexplained out-of-range values | departs | B-01; Topic 3 |
| P-11 | consistent samples and values | departs | C-02; F-02 |
| P-12 | figures comparable and labelled | departs | D-01; Topic 2 |
| P-13 | replication | departs | Topic 6 |
| P-14 | thin-film SQUID artefacts | not enough detail to tell | Topic 3 |
| P-15 | dense τ(T) and model | departs | C-01, C-06 |
| P-16 | pump heating, fluence | departs | C-01; Topic 4 |
| P-17 | substrate response | departs | C-02; Topic 4 |
| P-18 | ripple strain characterized | departs | D-02; Topic 5 |

## Effect on verdicts

No verdict changed.
