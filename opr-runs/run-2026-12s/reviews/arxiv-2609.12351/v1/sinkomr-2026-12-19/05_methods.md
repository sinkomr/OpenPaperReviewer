# Phase 5: Methods deep-dive

## Topic 1: Sample composition and phase characterization

**What the paper does.** Single crystals grown by self-flux (details in the SI), compositions x = 0 to 0.67 by EDX with an EPMA cross-check (p. 5); elemental maps for all x (Fig. 1e); powder XRD for x = 0 and 0.67 only (Fig. 1g); XPS for the pristine crystal only (Fig. 1f); the Fe site not determined (p. 5).

**What standard practice requires.** Composition with an uncertainty; phase purity shown for the compositions measured; a stated detection limit for impurity phases when the argument leans on their absence; number of crystals per composition (P-3, P-19).

**Assessment.** Sound for the main phase and for the chemical homogeneity at the scale of the maps; gap for uncertainty on x (relevant because x = 0.10 is 0.3 at% Fe), XRD of intermediate compositions, the detection limit, and the number of crystals per composition. The plain statement that the Fe site is not determined is a clear limitation.

**Claims affected.** A-01 to A-04, E-05.

**What would close it.** Uncertainties on x from EPMA, XRD for every composition with a stated detection limit, and the count of crystals and growth batches per composition.

## Topic 2: Hall effect and the carrier density

**What the paper does.** ρyx(H) at 10 K to 9 T, linear fits for R_H, n_e = 1/(e R_H) for every composition (Fig. 2b,c, p. 6); the n_e values feed m* (p. 8) and T_F (Fig. 2j).

**What standard practice requires.** One-band analysis only when one carrier type dominates and R_H is linear; otherwise a two-band fit with ρxx(H); an anomalous Hall term separated in magnetic samples (P-25, P-26).

**Assessment.** Gap. The paper itself reports a sign change of R_H in the pristine compound near 60 K (p. 3) and two bands crossing E_F (Fig. 1b); the Hall-derived n_e jumps by about 1.9 electrons per cell between x = 0.10 and 0.27 although the substitution removes about 0.5 electron per cell (C-03). Measurements at 10 K in samples with spin-glass or hysteretic magnetism (x ≥ 0.27) can carry an anomalous Hall term. The consequence is that every derived quantity that takes n_e (m*, T_F, the Uemura points) inherits an unquantified error.

**Claims affected.** C-03, D-03, D-08.

**What would close it.** A two-band fit of ρxx(H) and ρyx(H), a temperature-dependent R_H at several fields, and a check of electron count against the nominal valence change.

## Topic 3: Resistivity upturn and Kondo identification

**What the paper does.** ρ(T) 2-300 K with minima at 33 K and 35 K for x = 0.27 and 0.34 and a ln T-like rise over 10-35 K (Fig. 2e); MR at 10 K to 9 T (Fig. 2d); field suppression and the discussion of electron-electron and weak-localization corrections in the SI.

**What standard practice requires.** A ln T law tested over a sufficiently wide range against T^1/2 and other forms, with the field dependence and a control of the same disorder without magnetic moments (P-29, P-30).

**Assessment.** Gap in the comparison; sound in the data shown. The rise is 1.6 % of a resistivity of about 225 µΩ cm and extends over 0.54 decades. The earlier Rh17S15 substitution study [C-002] saw similar minima for non-magnetic substituents and a quantum-correction origin at ρ0 of about 260 µΩ cm. The paper's own argument excluding such corrections is in the SI.

**Claims affected.** C-04, C-06.

**What would close it.** The same measurement for a non-magnetic substituent at matched ρ0; the full set of SI fits; Hall or thermopower signatures of coherence.

## Topic 4: Specific heat and the extraction of gamma

**What the paper does.** C(T) 2-15 K fitted with γT + βT^3 + δT^5; Θ_D from β via eq. 2; λ_e-p from eq. 3 with μ* = 0.13; m* from γ and n_e; Fig. 2g,h,i.

**What standard practice requires.** A fit window that avoids magnetic transitions, uncertainties on the parameters, and a treatment of any magnetic term, with C/T plotted against T^2 to show the lattice region (P-8, P-9, P-10, P-23).

**Assessment.** Sound arithmetic: I reproduced Θ_D (a β of 0.59 mJ mol-1 K-4 gives 472 K, close to the 0.61 mJ mol-1 K-4 of [C-003]), λ_e-p (0.574) and T_F (89 K for x = 0). Gap: the fit window includes the spin-glass freezing of x = 0.67 (Tf = 7 K) and runs to the instrument's 2 K edge for the others; the x = 0.67 data lie below the fit at 2-6 K (Fig. 2g); an order-of-magnitude spin-glass term is as large as the γ increase (D-02); no fit uncertainties are given. The γ ranking against LiV2O4 compares per-formula-unit values of compounds with 32 and 7 atoms per formula unit (D-04).

**Claims affected.** D-02, D-03, D-04, D-05, B-03.

**What would close it.** C/T to 0.3 K with a field sweep, a magnetic-entropy analysis, a non-magnetic comparison, and a per-atom or per-metal-atom table.

## Topic 5: Magnetometry and the origin of the hysteresis

**What the paper does.** ZFC/FC at 10-100 Oe; ac χ at four frequencies (x = 0.67 only); M(H) at 2 K and at 300 K; MOKE at three temperatures (x = 0 only).

**What standard practice requires.** Absolute moments with sample mass and a documented background subtraction; frequency dependence plus a second spin-glass criterion; for ppm-level moments, controls for ferromagnetic contamination and a volume-sensitive probe (P-6, P-7, P-12, P-27, P-28).

**Assessment.** Sound for establishing a spin-glass-like state at x = 0.67 (ZFC/FC bifurcation, frequency-dependent peak with δTf/(Tf Δlog f) ≈ 0.03, large Hc at 2 K). Gap for x = 0.27-0.48 (no ac data, Tf near the base temperature), for the normalisation of Fig. 3f, and above all for the interpretation of a 10^-4 emu/g loop as intrinsic (E-05). Fe-metal equivalent about 0.3-2 ppm.

**Claims affected.** E-01 to E-05.

**What would close it.** Absolute loops for every composition; ac χ and a memory protocol for x = 0.27-0.48; multiple crystals and batches with a contamination control; µSR or NMR.

## Topic 6: DAC transport

**What the paper does.** Four-probe resistance in a DAC with a c-BN gasket and electrodes (Fig. 4a), 2-300 K, to 130.9 GPa for x = 0.27 and 0.67; fields to 6.5 T; I-V curves; Hall and MR at 10 K; synchrotron XRD in the SI (S17).

**What standard practice requires.** The pressure scale, medium and its hydrostaticity, electrode and gasket materials, sample size; a bulk probe for the superconductivity; diffraction on the same sample at the transport anomaly (P-5, P-31, P-32, P-33).

**Assessment.** Sound for the resistive behaviour: zero resistance, field dependence and critical-current steps are shown for x = 0.67, and consistent R(T) families are shown for two compositions. Gap in the main text for calibration and medium; no bulk probe; the factor-2 change in R(300 K) at the same pressure as the onset (Fig. 4c,k) is not discussed; the lowest temperature of 2 K equals the ambient Tc of x = 0.27, so the low-pressure suppression cannot be traced.

**Claims affected.** F-01 to F-07.

**What would close it.** Calibration and medium; DAC ac susceptibility; XRD of the sample at 80-130 GPa; transport to 0.3 K.

## Topic 7: DFT and DFT+U

**What the paper does.** Non-magnetic DFT bands, DOS, surface states, Z2 and EBR classification (Fig. 1b-d); DFT+U moments versus U in Figs. S17-S18.

**What standard practice requires.** Stated functional, code and k-mesh; for U an independent value for the element; comparison with the right observable (P-2, P-34).

**Assessment.** The DFT γ (35.2 mJ mol-1 K-2) and band picture are plausible and consistent with the earlier crystal work [C-003]. Gap: no calculation details in the main text; the topological classification is of the U = 0 non-magnetic bands while the paper argues the real system has large correlations; the U needed (5-6 eV) is tuned to a moment of a different kind (E-07).

**Claims affected.** B-01, B-02, B-03, E-07, G-04.

**What would close it.** Settings and files in the SI; an independently determined U; a calculation of an ordered moment in a stated configuration; ARPES.

## Topic 8: Consistency of derived quantities

**What the paper does.** m*, T_F, Θ_D, λ_e-p and the Uemura plot from eqs. 2-4.

**What standard practice requires.** Written-out formulas with inputs and uncertainties; derived quantities that are independent of the effects they are used to explain (P-4, P-16, P-35).

**Assessment.** Numerically the derived quantities follow from the inputs (m* within about 10-15 %, T_F matching the plot, λ matching Fig. 2i, Pauli limit 8.28 T). λ_e-p is a function of Tc and Θ_D, so its fall mirrors Tc by construction (D-07). The caption and text differ in details (85.57 vs 85.75 GPa; x = 0.09 vs 0.10; panel letters of Fig. 3; "Fig. S17" used twice).

**Claims affected.** D-03, D-07, D-08, F-07.

**What would close it.** Formulas written out in the main text; consistent labelling.

## Topic 9: Availability and replication

**What the paper does.** The Experimental Section is in the SI; no data or code availability statement; numbers of crystals per composition not stated; error bars appear in Fig. 2h,i but are not defined.

**What standard practice requires.** A data statement; the number of independent samples behind each result (P-1, P-2, P-19).

**Assessment.** Gap. The conclusions on the Fe series rest on one composition per x, with the exception of a statement in [C-001] about 4 crystals for the pristine compound.

**Claims affected.** All of groups C-F.

**What would close it.** A repository for the raw data and a table of crystals and batches.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 9 |
| P-2 | Analysis repeatable from the description | departs | Topics 4, 7; claim B-01 |
| P-3 | Uncertainty on headline quantities | departs | A-01; Topic 1 |
| P-4 | Uncertainty carried into derived quantities | departs | D-03, D-08; Topic 2 |
| P-5 | Calibration (thermometry, pressure) | not enough detail to tell | F-01, F-02; Topic 6 |
| P-6 | Control where the effect is absent | departs | E-05; Topic 5 |
| P-7 | Alternatives tested by measurement | departs | C-06, E-05, G-01 |
| P-8 | Processing steps described | departs | E-04; Topic 4 |
| P-9 | Raw and processed data together | departs | E-04, D-02 |
| P-10 | Features robust to processing choices | not enough detail to tell | C-04, D-02 |
| P-11 | Tier-3 claims backed by strong evidence | departs | B-03, C-06, E-05, G-01 |
| P-12 | Independent lines of evidence | departs | E-05, F-06 |
| P-13 | Conclusions matched to results | departs | B-03, G-02, G-03, G-04 |
| P-14 | Values beyond established limits flagged | complies | D-04, F-07 |
| P-15 | Same samples and values everywhere | departs | E-04 (x = 0.09/0.10); Topic 8 |
| P-16 | Numbers recomputable | complies | B-02, D-07, D-08, F-07; Topic 8 |
| P-17 | Figures show what the text says | departs | A-04, C-05, F-05 |
| P-18 | Separate measurements are separate data | complies | Figs. 2-4 (no duplicated panels seen) |
| P-19 | Number of independent samples stated | departs | A-01; Topic 9 |
| P-20 | Effect sizes with uncertainties | departs | F-07 |
| P-21 | Analysis choices disclosed | departs | C-01, F-07 |
| P-22 | Scatter fits the measurement | complies | Fig. 2g, Fig. 3 (no anomalies seen) |
| P-23 | Gamma from a window that excludes magnetic terms | departs | D-02; Topic 4 |
| P-24 | Gamma compared on a common basis | departs | D-04, D-05 |
| P-25 | One-band Hall analysis justified | departs | C-03, D-03 |
| P-26 | Carrier change consistent with electron count | departs | C-03 |
| P-27 | Spin glass: frequency shift plus a second criterion | departs | E-01, E-02 |
| P-28 | Ppm-scale ferromagnet compared with impurity levels | departs | E-05 |
| P-29 | ln T upturn against disorder corrections | departs | C-04 |
| P-30 | Coherence supported by more than one signature | departs | C-06 |
| P-31 | Pressure scale, medium, electrodes stated | not enough detail to tell | F-01, F-02 |
| P-32 | Bulk superconductivity shown in the DAC | departs | F-06 |
| P-33 | XRD at the anomalous pressure | not enough detail to tell | F-03 |
| P-34 | U in range; right moment compared | departs | E-06, E-07 |
| P-35 | McMillan lambda independent of its use | departs | D-07 |

## Effect on verdicts

No verdict changed.
