# Phase 5: Methods deep-dive

## Topic 1: Josephson interferometry as the probe of 0-π physics

**What the paper does.** Measures zero-bias differential resistance versus n and out-of-plane field as a proxy for Ic(B) (p.4), with full dV/dI(IDC, B) maps at selected densities (Figs. 2d-f, 4b, S3, S4, S6). Two-terminal, symmetric current bias, 400 pA ac excitation (SI III). The π state is inferred from the shape of single-junction Ic(B) patterns compared with a model (Fig. 2b).

**What standard practice requires.** A π-junction claim normally needs a phase-sensitive measurement or a temperature-driven 0-π cusp (Ryazanov et al., C-006), with the pair momentum set or estimated independently (Hart et al., C-003, where Q is fixed by a known in-plane field).

**Assessment.** Gap. The interferometry is of good quality: maps are dense in n and B, patterns across many D values (Fig. S5) show the features are systematic, and raw as well as processed data are shown. But a single junction's Ic(B) measures |Ic|, so it cannot distinguish 0 from π in a uniform junction, and several non-uniform current configurations also remove the central lobe. No temperature dependence, no SQUID or CPR, and no Q estimate are given. The 400 pA excitation (amplitude convention not stated) is a sizeable fraction of Ic (1-4 nA), which broadens zero-bias features but should not create field-dependent lobes.

**Claims affected.** C-03, C-04, C-07, D-01, D-03, G-01, G-03.

**What would close it.** An asymmetric SQUID with a conventional reference junction (or CPR measurement) across n = -3.9 to -3.5 × 10¹¹ cm⁻² at D = -1.2 V/nm; Ic(T) across the transition; QW estimated from measured Fermi-surface sizes.

## Topic 2: Device and phase identification

**What the paper does.** One dual-gated BLG device with MoRe edge contacts (SI I, Fig. S1). Phases assigned by comparing the two-terminal RN map (Fig. 1f) with published phase diagrams [45, 46].

**What standard practice requires.** Identification of correlated phases in the measured device by a phase-resolving probe (quantum oscillations, capacitance), as in [45] (C-001); more than one device for platform claims (P-41).

**Assessment.** Gap. The RN map's resemblance to [45] is good evidence that isospin phases are present, but the exact (n, D) of PIP1's boundaries, and the identity of the phase on the low-density side at D = -1.2 V/nm (C-06), are not fixed. One device is reported, with yield not stated.

**Claims affected.** A-02, B-01, B-04, C-06, D-02.

**What would close it.** Quantum oscillations at the same (n, D) in this device; a second device.

## Topic 3: Ambegaokar-Halperin extraction and electron temperature

**What the paper does.** Fits IV curves to AH theory to obtain Ic, RN and an effective temperature (SI III, Fig. S2); SET thermometry on another device gives 15 mK.

**What standard practice requires.** Fit residuals, parameter uncertainties and correlations (model-fitting card §2, §4); electron temperature measured in the same setup (cryogenics card §3).

**Assessment.** Partly sound. Thermometry and filtering are described in useful detail (SI III), and EJ ≈ kBT at Ic ≈ 1 nA (24 mK) makes the AH description appropriate. Gaps: four example fits only; no residuals or uncertainties; Teff range 10-50 mK reaches below the SET bound the SI calls an underestimate; main text 20-30 mK differs from SI 10-50 mK; the Fig. S7 caption says AH "underestimates Ic by ∼ 1.6" without saying relative to what. Since Ic maps are used only for where supercurrent exists and DF uses Ic shapes, these gaps do not change any verdict beyond A-06 and A-07.

**Claims affected.** A-06, A-07, B-02, E-06.

**What would close it.** Fit residuals and Ic-T correlation across the map; one reconciled temperature estimate.

## Topic 4: Data processing (background subtraction, masks, Dynes-Fulton)

**What the paper does.** Fig. 4a: median over field subtracted at each density, normalized to its peak. Fig. S6f: |µ0Hmin| extracted per (n, D) with a grey mask over "resistive regions". DF inversion (SI VI): AH-extracted Ic(B), sign alternated at each minimum, inverse Fourier transform under the assumptions of real, symmetric J(y) and sinusoidal CPR.

**What standard practice requires.** Every step described with its parameters; robustness to choices; stated flux calibration (Dynes and Fulton, C-009, record only); awareness that edge-channel junctions can carry h/e components (Baxevanis et al., C-004).

**Assessment.** Partly sound. The Fig. 4a normalization is described and the raw map (Fig. 4d) is shown alongside, which is good practice. The S6f mask criterion is not given. The DF inversion is described clearly, and the S7 caption itself flags sign-placement ambiguity for n ≥ -2.60. But the field-to-flux conversion (effective area, flux focusing) is not stated, and the h/2e kernel is used on a pattern that the paper attributes to edge channels, for which [64] gives an h/e component. The reconstruction at n = -2.90 places current about 0.45 µm inside each lead end (Fig. 4c), which the text describes as edge transport.

**Claims affected.** C-05, E-04, E-05, E-06, F-01.

**What would close it.** Effective area stated; forward-model check of the reconstruction including an h/e term; mask criterion for S6f.

## Topic 5: Theory and modelling

**What the paper does.** Quasiclassical (Eilenberger) model with isospin self-energy and a valley-conserving singlet boundary condition (SI VII); Fig. 2b computed with ∆0/ET = 2, L/W = 2.5, T/ET = 0.1, first harmonic only; symmetry-restricted SCHF for Fermi surfaces (SI VIII, Fig. S8).

**What standard practice requires.** A reproducible calculation with device parameters; the model's Fermi surfaces consistent with the candidate phase; for HF, energies of competing orders.

**Assessment.** Gap. The time-reversal argument (F-04) and the two-flavor requirement (F-03) are correct and clearly shown, which is a real strength. But the full theory is deferred to an unpublished paper with a placeholder identifier; L/W = 2.5 does not match the device; the model uses concentric surfaces with one Q while the paper's own SCHF gives six minority pockets; and the SCHF shows Fermi surfaces for one seeded order without an energy comparison.

**Claims affected.** C-01, C-03, C-04, D-01, F-04, F-05.

**What would close it.** Publication of Ref. 7; Fig. 2b recomputed with device geometry and the Fig. S8 Fermi surfaces; QW estimated across PIP1; SCHF energies of competing orders.

## Topic 6: Calibration of n, D and field

**What the paper does.** Parallel-plate model, capacitances from hBN thickness, ratio from Dirac-point tracking; overall-scale uncertainty acknowledged but not quantified (SI II). Field calibration and remanent offset of the vector magnet are not discussed.

**What standard practice requires.** A quantified uncertainty on n and D; field zero and flux calibration (uncertainty card §3).

**Assessment.** Partly sound for the paper's purposes (relative positions of features are robust, A-05); a gap for quantitative comparisons with [45] and for converting field to flux in DF. The patterns are symmetric about zero field in Figs. 2d-f and S3, suggesting a small remanent offset.

**Claims affected.** A-05, B-01, E-06.

**What would close it.** Stated capacitance uncertainty; flux-per-mT conversion used in Fig. 2b and DF.

## Topic 7: Replication, sweep direction and statistics

**What the paper does.** One device; no repeated or reversed gate sweeps shown; no uncertainties on any extracted quantity.

**What standard practice requires.** Device count and yield (reproducibility card §1); forward and backward sweeps where sharp transitions are interpreted (field-effect card §3).

**Assessment.** Gap. Dense maps over many D values (Fig. S5) provide internal replication of the 0-π-like features across parameter space, which is a strength. But sharp transitions (E-01) and possible first-order phase coexistence (C-03 alternatives) need sweep-direction data, and the platform claims need more than one device.

**Claims affected.** A-02, C-03, E-01, G-01.

**What would close it.** Forward and reverse density sweeps across PIP1; a second device.

## Topic 8: Availability

**What the paper does.** "The data supporting the findings of this study are available upon request." No code statement. Theory details in an unpublished paper.

**What standard practice requires.** Data deposited in a repository; analysis code or enough detail to rewrite it (availability card).

**Assessment.** Gap. Data on request only; AH, DF, quasiclassical and SCHF codes not available.

**Claims affected.** all quantitative claims; specifically C-01, E-06, F-05.

**What would close it.** Deposit the maps and code; release Ref. 7.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Evidence strength for π/TRSB | departs | C-03, D-01; Topic 1 |
| P-2 | Independent lines of evidence | departs | C-03, D-01; Topic 1 |
| P-3 | Abstract matches results | departs | G-01, G-03, G-04 |
| P-4 | Control comparison | complies | symmetric phase gives conventional pattern (Fig. 2d, S3); C-02 |
| P-5 | Alternatives tested by measurement | departs | C-03, E-01, F-02 |
| P-6 | One value per quantity | departs | A-07; C-01 (L/W); Q-9 figure references |
| P-7 | Recomputable numbers | complies | A-06 (EJ), E-06 (1.1 µm); Phase 7 |
| P-8 | Figures show what text says | departs | E-05 |
| P-9 | Separate panels, separate data | complies | C-02 |
| P-10 | Processing steps described | not enough detail to tell | Topic 4 (S6f mask, AH fits) |
| P-11 | Unprocessed data shown | complies | Fig. 4d alongside 4a; C-05 |
| P-12 | Robustness to processing | departs | E-06; Topic 4 |
| P-13 | Number of samples stated | departs | A-02; Topic 7 |
| P-14 | Representative data disclosed | complies | Figs. S3, S4, S5 extend main-text examples |
| P-15 | Scatter fits measurement | not enough detail to tell | no noise levels stated; maps look smooth |
| P-16 | Uncertainties stated | departs | A-06, E-06 |
| P-17 | Uncertainty carried through | departs | A-05; Topic 6 |
| P-18 | Calibration described | departs | E-05, E-06; Topic 6 |
| P-19 | Data available | departs | Topic 8 |
| P-20 | Code available | departs | F-05; Topic 8 |
| P-21 | Order belongs to main phase | departs | B-04, D-02 |
| P-22 | Disorder/domains excluded | departs | C-03, E-01 |
| P-23 | Residual zero-bias resistance explained | complies | A-06, A-07 |
| P-24 | Ic criterion stated | complies | AH fit (A-06) |
| P-25 | Which phase carries supercurrent | departs | B-04 |
| P-26 | Period vs device area | not enough detail to tell | A-01 (roughly consistent); E-04; area not stated |
| P-27 | Terminal configuration stated | complies | SI III (two-terminal, symmetric bias) |
| P-28 | Current distribution uniform | departs | B-04, E-04, F-02 |
| P-29 | Excitation level effect | not enough detail to tell | Topic 1 |
| P-30 | Stack homogeneity shown | not enough detail to tell | Fig. S1 only (optical) |
| P-31 | Contacts described | complies | A-04; SI I |
| P-32 | Same environment for comparisons | complies | hBN/graphite-gated, as in [45]; B-01 |
| P-33 | Gate sweep hysteresis | departs | E-01; Topic 7 |
| P-34 | Density from capacitance | complies | A-05 (method stated; scale uncertainty unquantified) |
| P-35 | Electron temperature measured | complies | A-06, A-07 (SET in same setup; AH fits) |
| P-36 | Filtering and RF heating | complies | SI III |
| P-37 | Fit parameter correlations | departs | A-06 |
| P-38 | Fit residuals | departs | A-06 |
| P-39 | Fixed model parameters justified | departs | C-01 |
| P-40 | Lock-in settings | departs | SI III (time constant, frequency not stated) |
| P-41 | Device yield | departs | A-02 |
| P-42 | Phase-sensitive π test | departs | C-03, C-04 |
| P-43 | Q estimate vs node condition | departs | C-03, C-04, C-06 |
| P-44 | Ballistic transport shown | departs | G-02 |
| P-45 | Temperature dependence | departs | C-03 |
| P-46 | DF assumptions and flux periodicity | departs | E-05, E-06 |

## Effect on verdicts

No verdict changed.
