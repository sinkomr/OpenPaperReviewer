# Phase 5: Methods deep-dive

## Topic 1: Strain application and calibration

**What the paper does.** Bends 25 µm PI substrates over concave and convex molds to give εxx = 0–0.25% (p. 2), and also deposits on pre-bent substrates then flattens (SM Fig. S1, not supplied). Fig. 4c gives stress values without a unit.

**What standard practice requires.** Strain from curvature and thickness, ε = t/2R (a standard bending relation, recalled), a stated substrate and film modulus for stress, and a check that the film strain equals the substrate surface strain.

**Assessment.** Gap. Radii, the film modulus and the strain-to-stress conversion are not given. The Fig. 4c stresses correspond to a modulus of about 21.7 GPa if in MPa, which is unexplained (C-04).

**Claims affected.** C-02, C-04, B-02.

**What would close it.** Radii, strain calibration (for example by a strain gauge or optical profilometry) and the modulus used for stress, with units on Fig. 4c.

## Topic 2: Magnetometry on bent films and normalisation of Ms

**What the paper does.** SQUID-VSM and MOKE under bending (p. 2). Ms in Fig. 4a in A/m, so a volume from nominal 25 nm thickness and measured area is implied but not stated.

**What standard practice requires.** The sample holder and bending protocol, field direction relative to the film, background subtraction (PI, Ta, Cu), thickness calibration, and repeats.

**Assessment.** Gap. The absolute Ms (1.02×10^6 A/m) corresponds to 2.6 µB per Co/Fe atom at Al ≈ 52 at.%, above what Fe–Co alloys reach (C-01), which points to a normalisation or composition issue; a 14–22% change at 0.25% strain is 35–200 times a magnetovolume estimate.

**Claims affected.** C-01, B-02, D-06, E-02.

**What would close it.** Moment, area and thickness measured independently, with repeats and cycling.

## Topic 3: Extraction of Ku and λ

**What the paper does.** Ku from the hard-axis saturation field; λ from a linear fit of Ku against stress with Ku = (3/2)λσ (p. 3, Fig. 4b,c).

**What standard practice requires.** The saturation field read from the hard-axis loop, Ku = Ms·Bk/2 with Bk the anisotropy field, stress with units, and a fit with the intercept and uncertainty [C-001, record only, unverified judgement].

**Assessment.** Gap, with an inconsistency: if Fig. 4b is the in-plane constant it implies Bk of 1.3–1.7 T where Fig. 2's hard-axis loops reach half of saturation at 30 mT (C-02); Ku is not stated to come from those loops and tracks μ0Ms²/2; Fig. 4c gives λ near 3×10^-3 for MPa stress and has a negative slope and large intercept (C-04).

**Claims affected.** C-02, C-03, C-04.

**What would close it.** The loops from which each Ku was read, and the fit with units.

## Topic 4: Composition and structure of the films

**What the paper does.** EDXS "over multiple regions" gives Al ≈ 52 at.% (p. 2); XRD/TEM-type evidence is in SM S4–S5 (not supplied); the film is called amorphous.

**What standard practice requires.** EDXS with stated accelerating voltage and standards, uncertainty, and an independent check, for a thin film under cap and seed layers; Co:Fe ratio.

**Assessment.** Gap: no uncertainty and no Co:Fe ratio in the main text; the evidence is not available to this review. "Inverse-Heusler-like local order" has no experimental probe (A-04).

**Claims affected.** A-01, A-02, A-04, D-06.

**What would close it.** The SM data, plus a local-structure measurement.

## Topic 5: DFT setup and strain protocol

**What the paper does.** VASP, PBE, DFT+U, relaxed a = 5.69 Å, strain 1–5% (pp. 2, 4). Al2CoFe built by hand with 50% Al.

**What standard practice requires.** Energies of competing magnetic solutions, a defined strain type, convergence in the denser k-mesh, and U checks (this item's source is the paper's own protocol: logic only).

**Assessment.** Sound in basic setup (a standard code and functional; the stoichiometric Co2FeAl reference gives the integer 5 µB expected for Co2FeAl by the Slater–Pauling rule, cf. [C-002], record only). Gap in the Al-rich part: the 0% point differs from the neighbouring points (Table I), Table I and Fig. 5b disagree at 0% by ≈ 0.8 µB, and U robustness is asserted (D-01, D-03, D-04).

**Claims affected.** D-01, D-03, D-04, D-05, D-06.

**What would close it.** Total energies of each magnetic solution and a U scan.

## Topic 6: Statistics, replication and uncertainty

**What the paper does.** Figures show single series with 3–5 points per branch, no error bars; no number of samples is stated.

**What standard practice requires.** Repeats, stated uncertainty on Ms, Ku and Mr/Ms, and the unit of replication (P-3, P-19).

**Assessment.** Gap. The curves are smooth, with no scatter, which is unusual for magnetometry on separate bent samples (P-22).

**Claims affected.** C-01, C-02, B-02, B-03.

**What would close it.** Repeat films and error bars.

## Topic 7: Controls and alternatives

**What the paper does.** No stoichiometric experimental film, no flat reference film re-measured, no bare PI or cap-only control, no cycling.

**What standard practice requires.** A same-batch control and a composition series for a compositional claim.

**Assessment.** Gap for the composition claim (E-02). Sound as regards the anisotropy switching, where the symmetric reversal itself is the internal control (B-01).

**Claims affected.** E-02, C-01, D-06.

**What would close it.** Films of Al 25–55 at.% on the same substrate with the same protocol.

## Topic 8: Availability

**What the paper does.** No data or code statement; the Supplemental Material is referred to throughout and was not available.

**Assessment.** Gap: 10 claims or more depend on or are partly supported by SM material.

**Claims affected.** A-01 to A-03, D-02, D-05.

**What would close it.** Deposit the SM, the raw loops and the DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 3, 5; D-04 |
| P-3 | Uncertainty stated | departs | Topic 6; C-01 |
| P-4 | Uncertainty carried through | departs | C-04 |
| P-5 | Calibration described | departs | Topics 1, 2; A-01 |
| P-6 | Control comparison | departs | Topic 7; E-02 |
| P-7 | Protection against expectation | not enough detail to tell | B-02; C-01 |
| P-8 | Alternatives tested | departs | C-01 |
| P-9 | Processing steps described | departs | C-02; Topic 3 |
| P-10 | Unprocessed data available | departs | Topic 8 |
| P-11 | Robustness of Ku to processing | departs | C-02 |
| P-12 | Evidence vs claim size | departs | E-02; E-03 |
| P-13 | Independent lines of evidence | departs | D-05; D-06 |
| P-14 | Conclusions match results | departs | D-06 |
| P-15 | Values within limits | departs | C-01; C-04 |
| P-16 | Same samples and values | departs | D-01; B-03; Topic 4 |
| P-17 | Numbers recomputable | departs | C-04 |
| P-18 | Figures show what text says | departs | C-04; B-03 |
| P-19 | Sample size, replication | departs | Topic 6 |
| P-20 | Effect sizes with uncertainty | departs | C-01 |
| P-21 | Analysis choices disclosed | departs | C-04 |
| P-22 | Scatter matches noise | departs | Topic 6; C-01 |
| P-23 | Ku(σ) consistent with λ | departs | C-03; C-04 |
| P-24 | Bk from Ku consistent with loops | departs | C-02 |
| P-25 | λ vs published values | departs | C-04 |
| P-26 | DFT vs Slater–Pauling and measured Ms | complies for Co2FeAl; departs for Al2CoFe | D-01; D-06 |
| P-27 | DFT strain range and reference branch | departs | D-03; D-06 |

## Effect on verdicts

No verdict changed.
