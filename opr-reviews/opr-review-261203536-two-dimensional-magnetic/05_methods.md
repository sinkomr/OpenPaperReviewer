# Phase 5: Methods deep-dive

## Topic 1: Single-crystal neutron diffraction (D23)

**What the paper does.** Nuclear structure from 293 reflections at λ = 1.283 Å, 1.5 K (Fig. 1f, Table S2). Magnetic scans at λ = 2.380 Å along (H,H,0) at L = 0 and along (1/3,1/3,L) for L = −0.3 to 0.3, at 1.5 K, with 20 K as background (Fig. 5a,b; Methods p. 8). Raw scans shown as insets.

**What standard practice requires.** The instrumental resolution in each scan direction, compared with fitted widths and with features said to be absent; counting time or monitor; an L range wide enough to cover the positions where interlayer correlations would show (T-LARGE-FACILITIES 3, 7; T-MODEL-FITTING 8; T-NEUTRON-SCATTERING 5).

**Assessment.** Gap. Showing the raw 1.5 K and 20 K data is good practice, and the difference method removes instrument background. But (i) the resolution is not given, so the 0.077 r.l.u. width (0.175 Å⁻¹) cannot be interpreted and appears inconsistent with the resolution-limited width that fits the powder data (D-02); (ii) the L window of 0.6 r.l.u. covers a fifth of the 3 r.l.u. period of nearest-layer correlations, so it rules out a coherent 3D peak at L = 0 but bounds the interlayer correlation length only loosely (D-04, E-01); (iii) only one magnetic reflection and two temperatures were measured, so no order-parameter curve is available from neutrons.

**Claims affected.** D-02, D-12, E-01.

**What would close it.** Resolution at the scan positions (measured on a nuclear peak or calculated), an L scan over at least L = −2 to 3, and a temperature scan of the (1/3,1/3,0) intensity and width.

## Topic 2: Powder line-shape analysis and model comparison

**What the paper does.** Symmetry analysis for k = (1/3,1/3,0) (Table S3); refinements of the Γ2 and iΓ1 + Γ2 3D structures (Fig. S2); an analytical random-layer model (Eqs. 3–4, S1–S12) convolved with a Gaussian fixed to the (0,0,3) width, with M the only free magnetic parameter (Fig. 5c).

**What standard practice requires.** Competing models fitted to the same data with a stated criterion, including intermediate cases; residuals shown; the normalisation of the moment described (T-NEUTRON-SCATTERING 2, 3; T-MODEL-FITTING 4, 5). Warren's random-layer analysis [C-005] is the classical framework for such line shapes.

**Assessment.** Sound in its core, gap in its comparisons. The derivation is correct (D-08) and the asymmetric profile is a distinctive signature that coherent 3D models cannot produce (D-06, D-07). Using fixed peak shapes is a strength: the profile is not tuned. Gaps: only the fully coherent and fully uncorrelated limits are compared; no partial stacking correlation, no out-of-plane spin component and no collinear layer-disordered alternative was fitted; no agreement factors or residuals for the magnetic region; the moment normalisation is described in one phrase; the background treatment is not described (D-09, D-10, D-11).

**Claims affected.** D-09, D-10, D-11, E-01.

**What would close it.** Fits with a nearest-layer correlation parameter and with alternative spin orientations, compared by Rwp or χ² over 0.70–0.95 and 1.45–1.65 Å⁻¹, with residuals.

## Topic 3: µSR analysis and temperature scales across instruments

**What the paper does.** wTF (30 G) and ZF spectra on ground crystals in Al foil at GPS (closed-cycle refrigerator), fitted with Eqs. 1–2 in musrfit; Vmag = 1 − α1; Fermi-function fit of Vmag(T) (Fig. 4).

**What standard practice requires.** LF measurements to separate static from dynamic relaxation where a precursor state is claimed; how the background fraction was determined; thermometry cross-checked when transition temperatures from different instruments are compared (T-NMR-MUSR 5, 6; T-CRYOGENICS-THERMOMETRY 1, 2).

**Assessment.** Sound for the ordered state: coherent ZF oscillations with two fields are clear evidence of static order (C-05, C-06), and the fit functions are stated. Gap for the precursor regime: no LF data, no BTF error bars at 6.5–7 K, no statement of the background fraction, and no cross-calibration between the µSR cryostat and the PPMS used for Cp. The claimed separation of temperature scales (0.9 K) is comparable to the precursor width that a TN spread could produce, and the concurrent study's TN is 0.4 K higher [C-003] (C-03, C-08).

**Claims affected.** C-02, C-03, C-08, B-14, E-03.

**What would close it.** LF decoupling at 6.25–6.5 K; a finer temperature scan from 6.0 to 7.5 K; Cp on the same powder or a common thermometer calibration.

## Topic 4: Specific heat and lattice subtraction

**What the paper does.** PPMS on a single crystal, 1.8–20 K at 0–7 T and to 300 K at zero field; two-Debye lattice model fitted 70–170 K with c1 + c2 = 11; Cmag, Smag and a power-law fit below TN (Fig. 2).

**What standard practice requires.** Sample mass, addenda, the lattice model's fit range and the sensitivity of Cmag and Smag to it, preferably a nonmagnetic analogue; uncertainties on TN (T-SPECIFIC-HEAT 1, 2, 7, 8).

**Assessment.** Gap. The fit range lies at T ≈ |ΘCW|, where magnetic heat capacity is not negligible, so the entropy total and the 28 K maximum depend on the choice; no sensitivity test or nonmagnetic analogue is reported (B-05, B-06). Sample mass and addenda are not given. The low-temperature power law and the λ peak are little affected by the lattice term (B-07, B-01).

**Claims affected.** B-05, B-06.

**What would close it.** Repeat the fit over several ranges extending well above 200 K, or use a nonmagnetic analogue; report mass and addenda.

## Topic 5: Magnetometry normalisation and anisotropy

**What the paper does.** χ(T) and M(H) for two field directions on two crystals (Sample A for Curie–Weiss, Sample B for low-temperature χ and M), MPMS, ZFC (Fig. 3).

**What standard practice requires.** Sample masses, orientation accuracy and holder background; both directions on the same crystal when the anisotropy sign matters (T-MAGNETOMETRY 2, 5, 7).

**Assessment.** Gap. Curie–Weiss fits are well described (range, χ0). But the absolute susceptibility of Samples A and B differs by 11–22% at the same field and temperature (Fig. 3a vs 3e; 3b vs 3f), larger than the χab/χc difference used to call the anisotropy easy-plane, and the concurrent study finds the opposite sign [C-003] (B-11). Masses and mounting are not stated. The 0.1 T and 1 T χ curves differ by several percent in the paramagnetic range (Fig. 3e,f); this is not discussed.

**Claims affected.** B-11, D-11 (motivation of in-plane moments).

**What would close it.** Masses and orientation errors; both directions on one crystal; ESR g-factors.

## Topic 6: Samples, composition and disorder

**What the paper does.** Crystals from a reaction of Rb2CO3, NiO and SeO2 (with excess Rb2CO3 and SeO2) in an evacuated quartz tube, washed in water; powder by grinding crystals; XRD, Laue, rocking curve, single-crystal and powder neutron refinements with full occupancies (Methods; Fig. 1; Tables S1–S2).

**What standard practice requires.** Measured composition; refined occupancies or antisite fractions; a stacking-fault check where 2D behaviour is claimed; which crystal and batch was used for each measurement, and how many (T-CRYSTAL-GROWTH 5, 6, 8; CL-EXOTIC-GROUND-STATES 4; T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2).

**Assessment.** Partly sound: growth conditions are given in usable detail and the refinements are of good quality. Gaps: no composition measurement, no refined occupancies, no stacking-fault test, and the number of crystals and batches is not stated beyond "Sample A" and "Sample B" (E-02). The powder for neutrons and µSR is ground crystals, so it is representative of the crystals, which is good.

**Claims affected.** E-02, E-01 (alternative (iii)).

**What would close it.** EDX or ICP composition, refined antisite occupancy, an (h0L) reciprocal-space map, and a statement of the samples used.

## Topic 7: Consistency between techniques

**What the paper does.** Compares TN from Cp (6.2 K), χ (about 6 K), wTF (Ts = 6.07 K) and ZF (onset between 6.0 and 6.1 K), and Th,1 from Cp (7.1 K), χ (7–8 K) and µSR (below 7 K).

**What standard practice requires.** Quantities obtained in different ways should agree within stated uncertainties (C-CONSISTENCY 1).

**Assessment.** Sound for TN, which agrees across techniques within 0.2 K. The "7 K" scale agrees less well: the Cp hump is at 7.1 K, the χ maximum is field-dependent (7–9 K), and µSR shows nothing at 7 K (C-08). No uncertainties are given for TN or Th,1. Internal numbers checked in this review (lattice expansion, Ni–Ni distances, frustration ratios, wTF frequency, Q positions) all agree with the values the paper states.

**Claims affected.** B-14, C-08.

**What would close it.** Uncertainties on all characteristic temperatures and one common thermometry reference.

## Topic 8: Availability of data and analysis

**What the paper does.** Data "available from the corresponding author upon reasonable request"; the powder-line-shape derivation is given in full in SM Note 4; software named.

**What standard practice requires.** Data deposited or available, analysis reproducible (C-AVAILABILITY 1, 2).

**Assessment.** Gap for data (on request only); sound for the analytical model, which can be re-derived from the SM. Fit files and µSR fitting parameters at each temperature are not provided.

**Claims affected.** none directly.

**What would close it.** Deposit the reduced neutron, µSR and thermodynamic data and the fit files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis reproducible | complies | Topic 8; D-08 |
| P-3 | Same value everywhere | complies | Topic 7 |
| P-4 | Derived numbers recomputable | complies | A-02, A-05, B-10, C-01, D-05 |
| P-5 | Figures match text | complies | B-03, B-12, C-02 |
| P-6 | Separate panels separate data | complies | Fig. 3 Samples A/B differ (Topic 5); Fig. 4 spectra distinct |
| P-7 | Control where effect absent | complies | 20 K neutron backgrounds; µSR above 7 K (D-03, C-02) |
| P-8 | Protection against expectation | not enough detail to tell | Topic 2 |
| P-9 | Alternatives tested by measurement | departs | B-02, B-06, C-03, D-11, E-01, E-05 |
| P-10 | Tier-3 evidence strength | departs | E-01 |
| P-11 | Independent lines of evidence | complies | E-01 (neutron SC + powder + µSR) |
| P-12 | Conclusions match results | departs | E-01, E-04, E-05, E-07 |
| P-13 | Values against established limits | departs | D-10; E-01 (Mermin–Wagner [C-006] not discussed) |
| P-14 | Processing steps described | complies | Topics 2–4 |
| P-15 | Unprocessed data shown | complies | Fig. 5 insets, Fig. 4 spectra |
| P-16 | Robustness to processing | departs | B-05, Topic 4 |
| P-17 | Number of samples | departs | Topic 6 |
| P-18 | Effect sizes with uncertainties | departs | C-02 (BTF error bars) |
| P-19 | Analysis choices disclosed | complies | fit ranges given (B-05, B-07) |
| P-20 | Scatter vs uncertainties | complies | Fig. 5(a,b) error bars consistent with scatter |
| P-21 | Uncertainties stated | departs | TN, Th,1 without uncertainty (B-01, C-04) |
| P-22 | Uncertainties propagated | departs | B-05, B-10 |
| P-23 | Calibration described | departs | Topics 3, 5 |
| P-24 | Growth route reported | complies | Topic 6 |
| P-25 | Composition measured | departs | Topic 6, E-02 |
| P-26 | Homogeneity; which sample | departs | Topic 6 |
| P-27 | Phase identification and purity | complies | A-01 |
| P-28 | Refinement shown and plausible | complies | A-01, A-04 |
| P-29 | Cp mass and addenda | not enough detail to tell | Topic 4 |
| P-30 | Lattice background and sensitivity | departs | B-05, B-06 |
| P-31 | Anomaly size, entropy balance | complies | B-05 (given, model-dependent) |
| P-32 | Curie–Weiss definitions | complies | B-09 |
| P-33 | Magnetometry normalisation | departs | B-11, Topic 5 |
| P-34 | LF / static vs dynamic | departs | C-03, C-07 |
| P-35 | Vmag and background | not enough detail to tell | C-03, Topic 3 |
| P-36 | Muon site | not applicable | C-06 (no moment derived from fields) |
| P-37 | Magnetic origin of scattering | complies | D-01 |
| P-38 | Symmetry analysis and alternatives | complies | D-06 (for k = (1/3,1/3,0)); D-11 for 2D alternatives |
| P-39 | Moment normalisation | not enough detail to tell | D-10 |
| P-40 | Spurious scattering, background | complies | D-03 |
| P-41 | Static long-range bulk order | complies | C-05, D-09 |
| P-42 | Disorder quantified | departs | E-02 |
| P-43 | Transition: order parameter, bulk, width | complies | B-01, C-04, C-05 |
| P-44 | Model fitting practice | departs | D-06, D-09, D-11 (no agreement factors for magnetic region) |
| P-45 | Partial stacking correlation tested | departs | D-04, D-11, E-01 |
| P-46 | In-plane width vs resolution | departs | D-02 |
| P-47 | 2D order at finite T reconciled | departs | B-08, E-01 |
| P-48 | Resolution stated | departs | Topic 1 |
| P-49 | Background and normalisation | complies | Fig. 5 differences (monitor not stated) |
| P-50 | Instrument configuration | complies | Methods (wavelengths, banks, instruments) |
| P-51 | Number and independence of samples | departs | Topic 6 |
| P-52 | Comparison with other laboratories | departs | B-11 (opposite anisotropy and different TN in [C-003] not discussed); E-04 |
| P-53 | Thermometry across instruments | departs | C-03, Topic 3 |

## Effect on verdicts

No verdict changed.
