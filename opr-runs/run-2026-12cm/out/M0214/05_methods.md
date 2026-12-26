# Methods deep-dive

## Topic 1: Crystal quality and phase purity

**What the paper does.** Sn-flux growth, synchrotron powder XRD with Le Bail refinement from 100 to 300 K, EDS, TEM/SAED (§2-3, Fig. 1).

**What standard practice requires.** Phase fractions with units, and evidence on the specimens actually measured.

**Assessment.** Sound for identifying the B35 phase and its lattice constants; gap on β-Sn: 14-26 % in the powder, not mapped in the measured crystals.

**Claims affected.** A-06, A-07, C-03.

**What would close it.** Cross-section composition maps of the transport crystals and sputtered surfaces.

## Topic 2: Electrical and thermoelectric transport

**What the paper does.** Four-probe ρ and home-built Seebeck along c on separately prepared crystals (§2, p. 4); S maximum error about 0.5 µV/K (Fig. 2).

**What standard practice requires.** Stated geometry and uncertainty, repeated specimens, a parent control, and S and σ from the same or equivalent specimens [C-016, abstract only]. Benchmark ρ for CoSn along c is about 7 µΩ cm at 300 K [C-001].

**Assessment.** Gap. The Seebeck curves are smooth and independent of geometry. Resistivity has no geometry, uncertainty, repeat or control, and the x = 0.05 value is below that of pure CoSn.

**Claims affected.** B-01, B-03, B-04, B-08, B-09, F-01, F-02.

**What would close it.** Several crystals per x and x = 0, with dimensions, error budget, low-temperature residual resistivity, and κ.

## Topic 3: Core-level and valence-band photoemission

**What the paper does.** Ar+ sputtered surfaces, XPS with Tougaard background and Doniach-Sunjic fits, He I spectra with seven Gaussians (§2-3, Figs. 3-5).

**What standard practice requires.** Fit parameters with uncertainties, same-run parent control, and momentum resolution for band identity [C-002].

**Assessment.** Fits and the elemental reference spectra are shown, which is useful. No widths or uncertainties are tabulated; no CoSn control; angle-integrated data cannot identify flat bands or Dirac points.

**Claims affected.** C-01, C-02, C-03, D-01 to D-06.

**What would close it.** Parameter tables, a CoSn control, ARPES on cleaved crystals.

## Topic 4: Resonant photoemission and Auger analysis

**What the paper does.** 2p-3d and 3p-3d resonances, difference spectra, CIS curves, Cini-Sawatzky U (Figs. 6-9).

**What standard practice requires.** Flux normalization, noise assessment, a rule for choosing resonance energies, and Auger analysis against the self-convolution [C-005].

**Assessment.** The Co LVV data are clear at x = 0.01 and 0.05 and the quoted U values there reproduce. The x = 0.08 value does not. The 2+/3+ decomposition has no reference; Mn difference spectra are noise-limited.

**Claims affected.** D-08, D-09, E-01 to E-09, F-01.

**What would close it.** Raw normalized spectra, tabulated tick positions, reference compounds.

## Topic 5: X-ray absorption

**What the paper does.** TEY L-edge spectra with linear background (Fig. 11).

**What standard practice requires.** Stated surface preparation, reference spectra or multiplet calculations.

**Assessment.** Gap: neither is given, and the spectra look alike at all x.

**Claims affected.** E-05, C-05.

**What would close it.** Clean surfaces, fluorescence yield, references.

## Topic 6: Density functional theory

**What the paper does.** PBE with SOC, 1×1×10 supercell, 1-3 Mn (§2, Figs. 4, 5, 10).

**What standard practice requires.** Stated configuration, moments and energies; a test of the cell choice.

**Assessment.** Settings are reported in useful detail and the composition mismatch is acknowledged. Configuration results are not reported; no Hubbard correction; ordered one-third substitution of one layer.

**Claims affected.** D-07, D-08, E-10, E-11.

**What would close it.** Configuration table and a larger in-plane cell.

## Topic 7: Availability

**What the paper does.** No data or code statement; supplementary figures not supplied.

**What standard practice requires.** A repository or a statement.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit transport and spectral data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | uncertainties on headline quantities | departs | B-01, B-03, E-01 |
| P-2 | calibration and inputs reported | departs | Topics 1, 3 |
| P-3 | error propagation into S²σ | departs | B-03 |
| P-4 | numbers consistent | departs | B-04, B-10, D-04, E-02 |
| P-5 | parent control | departs | Topic 3; C-01, D-02 |
| P-6 | alternatives tested | departs | B-08, F-01 |
| P-7 | number of crystals | not enough detail to tell | B-01 |
| P-8 | processing and surfaces described | departs | E-05, D-06 |
| P-9 | data and code available | departs | Topic 7 |
| P-10 | DFT choices reported | departs | D-07 |
| P-11 | supplement available | departs | A-05 |
| P-12 | value below parent acknowledged | departs | B-01 |
| P-13 | same specimens for S and σ | departs | B-03 |
| P-14 | momentum or depth resolution | departs | D-01, D-09, E-09 |
| P-15 | fit constraints and uncertainty | departs | C-03, D-04 |
| P-16 | difference spectra above noise | departs | D-08, D-09 |
| P-17 | Auger analysis | departs | E-01, E-02 |
| P-18 | valence assignment references | departs | E-04, E-05 |
| P-19 | zT or application metric | departs | F-02 |

## Effect on verdicts

No verdict changed.
