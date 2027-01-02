# Methods deep-dive

## Topic 1: Structure of the measured crystals

**What the paper does.** XRD, STEM, elemental maps on unspecified pieces (Fig. 1).
**What standard practice requires.** Where a polytype with twofold symmetry is known [C-002], diffraction sensitive to stacking on the measured crystals; Wu et al. annealed to remove stacking faults [C-003].
**Assessment.** Gap. STEM images and EDS/EELS maps are informative about the imaged volume; they do not certify the transport and STM pieces.
**Claims affected.** A-03, B-09, D-04.
**What would close it.** (h0l)/(0kl) maps of each measured crystal; annealed crystals.

## Topic 2: Field-angle transport and alignment

**What the paper does.** Rotates H nominally in ab, averages ±H (Figs. 2, 3). Alignment is not described.
**What standard practice requires.** Bounding misalignment, for example with two-axis rotation, to about 1° [C-006].
**Assessment.** Gap. Averaging ±H removes Hall terms, not tilt. A tilt t of the rotation plane gives an out-of-plane component H sin t cos(φ − φ0), which enters with the larger out-of-plane pair-breaking strength and produces a cos 2φ signal. Calculation, assuming 3D anisotropic Ginzburg-Landau scaling h = H[(cos θ/Hab)² + (sin θ/Hc)²]^½: the in-plane data need an effective anisotropy of about 1.14 (ρ at 400 Oe minimum ≈ ρ at 350 Oe maximum, Fig. 2d). Then sin² t (Γ² − 1) ≈ 1.14² − 1 with Γ = Hab/Hc.

| Γ assumed | 2 | 5 | 10 | 20 |
|---|---|---|---|---|
| tilt needed (degrees) | 18 | 6.5 | 3.2 | 1.6 |

Γ is not known from the paper (no out-of-plane transport). The result is most sensitive to Γ, and fails if the superconductor is not described by an anisotropic mass (thin-film-like behaviour gives a cusp and needs different angles). For large Γ a few degrees suffice. Published data do not favour a large Γ: Xu et al. [C-001] find Fermi-surface pockets with small anisotropy and an out-of-plane Hc2 (about 0.14 T at 1.9 K) above the in-plane values here, though for other crystals. The paper's own 20 mT, if it held for the bulk, would point the other way. Tilt is therefore untested rather than a likely cause.
**Claims affected.** B-07, B-09.
**What would close it.** Polar sweeps at several φ to locate the ab plane.

## Topic 3: Controls, samples and statistics

**What the paper does.** Shows one data set per geometry and one vortex; no counts.
**What standard practice requires.** A normal-state null and replication. The modulation does vanish near the top of the transition (B-04); no sweep above Tc is shown.
**Assessment.** Gap. Field and temperature series are sound internal checks of a superconducting-regime effect.
**Claims affected.** B-04, B-09, D-01, D-04, D-05.
**What would close it.** Normal-state sweeps; numbers of crystals and vortices with their spread.

## Topic 4: Tunnelling spectroscopy

**What the paper does.** 0.4 K spectra, Dynes fit, temperature and field series (Fig. 4).
**What standard practice requires.** Fit parameters; temperature series consistent with the gap and Tc.
**Assessment.** The 0.4 K gap and uniform linecut are sound. Gap: the temperature series (C-04) and field scale (C-05) do not agree with the rest.
**Claims affected.** C-04, C-05.
**What would close it.** Thermometry and field calibration; spectra at 1-3 K.

## Topic 5: Vortex analysis

**What the paper does.** Zero-bias map, two linecuts, exponential fits (Fig. 5).
**What standard practice requires.** Fits reaching the asymptote, uncertainties, artefact checks, length scales consistent with Hc2.
**Assessment.** Gap: map ratio about 1.15 against 1.8; Hc2 implied by ξ below the imaging field; cut length against scale bar. The full linecut spectra are a useful disclosure.
**Claims affected.** D-01, D-02, D-05.
**What would close it.** Reconciled scales, stated fit range and g(∞), several vortices.

## Topic 6: Calculations and availability

**What the paper does.** DFT with U = 3 eV; data on request; no code.
**What standard practice requires.** SOC and projected orbitals stated; data deposited.
**Assessment.** Gap.
**Claims affected.** D-07 (A-02 agrees with published calculations).
**What would close it.** Methods statement and a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Scatter against noise | complies | Topic 3 |
| P-2 | Uncertainties and definitions | departs | B-03, B-07, D-02 |
| P-3 | Availability | departs | Topic 6 |
| P-4 | Processing stated | not enough detail to tell | D-02 |
| P-5 | Gap fit and junction | departs | C-02, C-04 |
| P-6 | Internal agreement | departs | C-05, D-02, A-05, B-03 |
| P-7 | Vortex artefact controls | departs | D-01 |
| P-8 | Majorana discrimination | departs | D-06, D-07 |
| P-9 | Structural origin excluded | departs | A-03 |
| P-10 | Field alignment bounded | departs | Topic 2 |
| P-11 | Normal-state null | departs | B-04 |
| P-12 | Topology calculation specified | departs | A-02, Topic 6 |
| P-13 | Sample and vortex numbers | departs | Topic 3 |
| P-14 | Evidence in proportion | departs | B-09, D-04, D-07 |

## Effect on verdicts

No verdict changed in Phase 5; Phase 7 changes are logged in `07_verification.md`.
