# Phase 5: Methods deep-dive

## Topic 1: Structural characterization and strain

**What the paper does.** XRD θ-2θ and φ scans (p. 4, Fig. 1c, d); c from the (004) peak (method not stated); five thicknesses; no in-plane lattice constant, no rocking curves, no microscopy.

**What standard practice requires.** Strain and tetragonality established from both a and c, e.g. with asymmetric reflections, as in [C-003]; peak fits with background subtraction and uncertainties.

**Assessment.** Sound for orientation and epitaxy (A-02, A-07). Gap for strain: c alone cannot separate epitaxial strain from an intrinsically tetragonal phase (A-05), the trend from 3 to 10 nm is labelled strain accumulation without strain data (A-06), and the thinnest films' c values come from broad shoulders with no uncertainty (A-03). The abstract's "strongly strained" 3-nm regime is the reverse of what the c data show (A-13).

**Claims affected.** A-03, A-04, A-05, A-06, A-13, F-02, F-09, G-01

**What would close it.** Reciprocal-space maps around an asymmetric reflection for each thickness, with fitted a, c and uncertainties.

## Topic 2: Harmonic Hall measurement and analysis

**What the paper does.** Eq. (1) without the planar Hall term; linear fits of V2ω against Hx, Hy; HDL against J through the origin (pp. 6–7, Fig. 3). Raw V1ω and V2ω only for 20 nm. No frequency, current amplitude, RP/RA or thermoelectric analysis.

**What standard practice requires.** The PHE correction of [C-001]; separation of thermoelectric signals, which can mimic the damping-like term [C-002]; raw data for each sample.

**Assessment.** Sound in its field range (±2 kOe ≪ HK ≈ 26 kOe) and in showing the damping-like symmetry for ±Mz (C-01). Gap: magnitudes uncorrected for PHE and anomalous Nernst signals, so the thickness trend that supports the bulk claim is not secure (C-03, C-07). The sign change is robust (it is also seen in switching).

**Claims affected.** C-02, C-03, C-07

**What would close it.** RP/RA for each thickness and corrected HDL; a field-magnitude or angle-scan separation of thermoelectric contributions; V2ω data for every thickness.

## Topic 3: Current-density normalization and current distribution

**What the paper does.** J is "current density" (p. 7) with no definition; the stack is GaAs/MCG(3–40 nm)/Al(3 nm); no resistivities.

**What standard practice requires.** Resistivity of each layer and the current partition in the stack, so that J in the magnetic layer is known.

**Assessment.** Gap. If part of the Al cap is metallic it carries a thickness-dependent share of the current, largest for the 3-nm film; a speculative estimate gives a factor of ≈ 6 at 3 nm and ≈ 1.8 at 20 nm in χDL and Jc (C-03), with the factor ranging from 1 to several depending on cap oxidation. This affects every quantity normalized to J (Jc, χDL, ξDL) and their thickness trends, and the order-of-magnitude check of ξDL against σSH·ρ cannot be made (C-07).

**Claims affected.** B-04, C-03, C-04, C-07

**What would close it.** Sheet resistance of each stack and of an Al-only reference, the J definition used, and recomputed Jc and χDL.

## Topic 4: Current-induced switching

**What the paper does.** 50-µs pulses at Hx = 0, ±50, ±100, ±200 Oe (pp. 5–6, Fig. 2); one film per thickness implied; device count and orientation not stated.

**What standard practice requires.** Hx-odd switching with no switching at Hx = 0, AHE sign checked, devices replicated, current direction relative to crystal axes stated (Aoki et al. find a sign reversal of self-induced SOT between crystal axes in Co2MnGa [C-005]).

**Assessment.** Sound in its core: Hx-odd switching, none at zero field, and AHE of the same sign at every thickness (B-01). Gap: no replication of the 3-nm film, no intermediate thickness between 3 and 6 nm, orientation unstated, and the field used for Fig. 2(f) unstated (B-03, B-04). The 40-nm test stops below the 20-nm Jc (B-02, D-07).

**Claims affected.** B-01, B-03, B-04, D-07

**What would close it.** A second 3-nm film and a 4–5-nm film; bar orientation; 40-nm film tested to higher current or by harmonic Hall.

## Topic 5: First-principles SHC

**What the paper does.** FPLO and a Wannier-based linear-response SHC for Mn1.5Co1.5Ga with a = 5.77 Å fixed and four c values (pp. 8–10, Fig. 4); details in S6, not supplied.

**What standard practice requires.** The tensor component and magnetization direction matching the measurement geometry; SHC against energy near EF, since "Fermi level positioning is critical" [C-006]; convergence; how the substitution was modelled.

**Assessment.** Sound in giving a consistent set of Ms, KU and SHC for the model cell (E-02, E-05, E-07). Gap: component, EF dependence and strain state not given, so the sign robustness on which F-01 rests is not shown (E-08). The topological origin and the Weyl points are only in S7 (E-06, E-12).

**Claims affected.** E-05, E-06, E-08, E-13, F-01

**What would close it.** σ^y_zx with m ∥ z against energy for each c, with the cell's a set to the films' measured value.

## Topic 6: The phenomenological strain profile

**What the paper does.** Eq. (3) for c(z), Eq. (4) fitted to five average c values, Eq. (5) for the gradient (p. 11).

**What standard practice requires.** A profile measured or at least constrained by depth-resolved data; parameter uncertainties; an asymmetry measure tied to a torque calculation.

**Assessment.** Gap. Four parameters fitted to five points leave ts and tr weakly constrained (F-02). The model puts the undistorted layer at the substrate. By the model's own profile, the 6- and 10-nm films are more distorted in their top half, like the 3-nm film; only the slope at the top surface changes sign, and at 6 nm it is close to zero (F-03, F-04). No calculation links the profile to a torque sign (F-05).

**Claims affected.** F-02, F-03, F-04, F-05, F-06, F-07

**What would close it.** A measured depth profile; a drift-diffusion torque calculation from SHC(z) for each thickness, compared with χDL.

## Topic 7: Controls and alternative mechanisms

**What the paper does.** Argues against DMI, σz and composition gradients, with the evidence in S3–S5 (not supplied) and an argument from the thickness dependence (p. 8). Interface-generated torques, extrinsic SHE, thermoelectric signals and current partition are not discussed.

**What standard practice requires.** For each ordinary alternative, a measurement that would come out differently (P-8). For single layers, the top and bottom surfaces each carry a torque and only their difference survives [C-004], so the two interfaces must be controlled.

**Assessment.** Gap. The films have dissimilar interfaces (Al above, GaAs below) at every thickness; an interface term ∝ 1/t of opposite sign to the bulk term is a direct alternative to the structural mechanism and is not tested. The composition argument does not cover thickness-dependent intermixing (D-04).

**Claims affected.** C-07, D-02, D-03, D-04, D-05, F-01, F-06, F-08

**What would close it.** A thickness series with a different or symmetric top interface; composition depth profiles; supply of S3–S5.

## Topic 8: Uncertainty, replication and availability

**What the paper does.** Error bars only in Fig. 3(d), origin unstated; no uncertainties on c, Ms, KU, Jc, SR, SHC, ts, tr; one film per thickness; no data or code statement; Supporting Information not supplied with the preprint.

**What standard practice requires.** Uncertainties with their components, replication of the sample that carries the key result, and availability of data and supplementary material.

**Assessment.** Gap. The polarity reversal rests on one 3-nm film; the gradient sign at 6 nm depends on fit precision the paper does not report; seven Supporting Information sections cited for exclusions and calculations are unavailable.

**Claims affected.** A-03, B-03, C-03, F-02, F-03, D-02, D-03, D-05, E-06, E-09, E-12

**What would close it.** Uncertainties on all quoted quantities, a replicate 3-nm film, a data statement and the Supporting Information.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis and code detail | departs | E-01, E-05; Topics 5, 8 |
| P-3 | Uncertainty on each quantity | departs | A-03, A-11, F-02; Topic 8 |
| P-4 | Uncertainty propagated | departs | C-04, F-02, F-03; Topic 6 |
| P-5 | Calibration and J normalization | departs | B-04, C-03; Topic 3 |
| P-6 | Control where effect absent | departs | C-07; Topic 7 |
| P-7 | How shown devices were chosen | not enough detail to tell | B-01; Topic 4 |
| P-8 | Alternatives tested by measurement | departs | C-07, D-04, D-08, F-06; Topic 7 |
| P-9 | Processing steps described | departs | A-03, A-11; Topics 1, 2 |
| P-10 | Raw data for headline results | departs | C-01, C-03; Topic 2 |
| P-11 | Robustness to processing choices | departs | F-03; Topic 6 |
| P-12 | Tier-3 evidence strength | departs | F-05, F-06; Topic 7 |
| P-13 | Independent lines of evidence | complies for the polarity reversal; departs for the mechanism | B-03, F-06 |
| P-14 | Conclusions matched to results | departs | F-09, G-01, G-02 |
| P-15 | Values beyond established limits | not enough detail to tell | C-07 (ξDL vs σSH·ρ; resistivity not given) |
| P-16 | Same samples and values throughout | departs | A-13, C-04 |
| P-17 | Recomputable numbers | complies except ξDL(20 nm) | C-04, E-02, B-01; F-04 |
| P-18 | Figures show what text says | departs | A-02, D-07 |
| P-19 | Separate panels show different data | complies | Fig. 2(c)–(e) and Fig. 3(c) traces differ in noise and detail; no duplication seen |
| P-20 | Number of films and devices | departs | B-01, B-03; Topic 4 |
| P-21 | Effect sizes with uncertainties | departs | C-03, E-08; Topic 8 |
| P-22 | Analysis choices disclosed | departs | B-04 (Fig. 2f field); C-03 (fit through origin) |
| P-23 | Scatter consistent with error bars | not enough detail to tell | C-03 (error-bar origin unstated) |
| P-24 | PHE correction | departs | C-02, C-03; Topic 2 |
| P-25 | Field range ≪ HK | complies | C-01 |
| P-26 | Thermoelectric separation | departs | C-03, C-07; Topic 2 |
| P-27 | Surface torques considered | departs | C-07, F-06; Topic 7 |
| P-28 | Current direction vs crystal axes | not enough detail to tell | B-01; Topic 4 |
| P-29 | a and c both measured | departs | A-04, A-05, A-06; Topic 1 |
| P-30 | SHC component and EF dependence | departs | E-08, F-01; Topic 5 |

## Effect on verdicts

No verdict changed.
