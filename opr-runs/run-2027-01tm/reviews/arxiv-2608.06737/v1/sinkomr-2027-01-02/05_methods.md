# Phase 5: Methods deep-dive

## Topic 1: Magnetometry and the phase diagram

**What the paper does.** VSM M(T,H) on three axes; boundaries from dM/dH peaks, d2M/dH2 minima and linear-fit intersections (Figs. 1c-g).

**What standard practice requires.** Direct derivative criteria are usual; a spin structure needs a structure probe. Demagnetization correction and sample mass uncertainty are normally stated (unverified judgement).

**Assessment.** Sound for locating anomalies on three axes over many temperatures. Gap: no demagnetization statement, and the 2/3 assignment goes beyond the data.

**Claims affected.** A-05, A-06, A-08.

**What would close it.** Neutron or resonant x-ray diffraction; sample shape and demagnetization factor.

## Topic 2: Magneto-reflectivity

**What the paper does.** R_B/R_0 at ~6 K in two geometries; peak features assigned to T_alpha, T_beta, T_gamma; fits to M(H) (Fig. 2).

**What standard practice requires.** Ratio-spectrum features are related to transition energies through a dielectric-function model, with polarization and selection rules stated [C-008].

**Assessment.** The field dependence is clear, reproduced in two geometries and shown as raw ratio spectra. Gaps: no optical model; energy extraction not described; polarization not stated; a spin-flip arrow in the level scheme; Faraday panel labelled "H // E"; stated 600-800 cm^-1 feature does not fit the stated detector.

**Claims affected.** C-05, C-06, C-09, C-10, C-11.

**What would close it.** R(omega) modelling, circular polarization, and computed optical conductivity from the DFT bands.

## Topic 3: Transport, Hall subtraction and quantum oscillations

**What the paper does.** Six-wire rho_xx and rho_yx with I//c; polynomial background for SdH; fan diagrams; linear ordinary-Hall subtraction; sigma = rho_AHE/(rho_xx^2 + rho_yx^2).

**What standard practice requires.** Hall and SdH densities reconciled [C-001]; Berry phase from a full phase analysis [C-007]; the anisotropic tensor inverted with both resistivities (textbook tensor algebra).

**Assessment.** The oscillations, their angle series and n_e consistency with rho_xx(0) are sound. Gaps: densities disagree by 2.7-5.4; no effective mass or Lifshitz-Kosevich analysis in the main text (possibly in the SI); sigma_AHE not flat; rho_aa not given.

**Claims affected.** E-03, E-04, E-05, E-07, E-09.

**What would close it.** Multiband fit, higher-field SdH on all three axes, rho_aa, Hall fit window.

## Topic 4: DFT+U

**What the paper does.** PBE + U = 7 eV with SOC, Wannier interpolation (Sec. 5.4).

**What standard practice requires.** Topological classification in narrow-gap systems tested against U and functional [C-004 shows the sensitivity to strain].

**Assessment.** Parameters are stated. Gap: no U or functional test in the main text; no comparison with the measured optical energies.

**Claims affected.** B-01, B-02, B-03, C-09.

**What would close it.** U and hybrid-functional sweep.

## Topic 5: Consistency between techniques

**What the paper does.** Compares IR, M(H), transport and DFT.

**Assessment.** IR shifts and MR follow M(H): sound. Inconsistent or unconnected: Hall versus SdH density; optical energies of 0.5-1.2 eV versus calculated low-energy bands; IR above TN versus claims about transitions.

**Claims affected.** E-03, C-09, F-01.

**What would close it.** One band model reproducing F, n, m* and the optical energies at one E_F.

## Topic 6: Samples, uncertainty and availability

**What the paper does.** Flux growth with XRD, EDX, Raman (SI); data on request.

**Assessment.** Gap: number of crystals per technique unstated; n, mu and sigma_AHE without uncertainties; E(B) points without error bars; no data repository or code; supplementary material not with the preprint.

**Claims affected.** E-10, E-03 (a sample difference between transport and other data cannot be excluded).

**What would close it.** Sample table, uncertainties, deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplement available | departs | Topic 6 |
| P-2 | Uncertainties on derived numbers | departs | Topic 6; E-10 |
| P-3 | Controls and alternatives | departs | A-02, D-05 |
| P-4 | Processing described and robust | not enough detail to tell | Topics 2, 3 |
| P-5 | Evidence matches conclusions | departs | F-01, F-03 |
| P-6 | Internal consistency | departs | C-01, C-07, C-08 |
| P-7 | Sample count stated | departs | Topic 6 |
| P-8 | Fractional state shown | departs | A-05; Topic 1 |
| P-9 | Hall versus Luttinger density | departs | E-03; Topic 3 |
| P-10 | Berry phase analysis | not enough detail to tell | E-05 |
| P-11 | AHE saturation and extraction | departs | E-07, E-09 |
| P-12 | Optical modelling and selection rules | departs | C-05, C-06; Topic 2 |
| P-13 | DFT robustness | departs | B-02; Topic 4 |

## Effect on verdicts

No verdict changed.
