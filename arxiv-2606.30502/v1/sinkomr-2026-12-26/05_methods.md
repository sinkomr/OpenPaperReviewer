# Methods deep-dive

## Topic 1: Samples

**What the paper does.** Nominal 1% and 2% Se crystals by CVT (p. 1); Fig. 1 characterises a 1% crystal.

**What standard practice requires.** Measured composition and polytype purity for the crystals measured, and more than one crystal for a composition dependence.

**Assessment.** Gap. The bulk transition is well shown; Se content, crystal number and inclusions are not. Bulk 2H-TaS2 superconducts below 1 K [C-009], so inclusions of a related polytype are an ordinary candidate to exclude (speculation; nothing shows they are present).

**Claims affected.** C-02, D-05, D-09.

**What would close it.** EDX or ICP composition, XRD or TEM on the measured crystals, a second crystal of each composition.

## Topic 2: Attenuation measurement and its size

**What the paper does.** Δα = −20 log(A/A4K)/l, offsets added in the plots; no path length, bonding or background test.

**What standard practice requires.** A reference state to separate the superconducting part, and a size or frequency check of the proposed mechanism [C-018, unverified].

**Assessment.** Gap, with a sound part: Δα is correctly declared relative, and high-field data were recorded that can serve as the reference.

*Calculation (this review).* Differencing the digitised 0 T and high-field curves (figure `figures/attenuation_difference.png`), with offsets set to zero over 4-4.9 K; reading uncertainty about ±0.4 dB/cm. For 1% C66 the difference is flat to about 1.1 K and then drops 3.5 (B∥c) and 2 dB/cm (B∥a). For 2% C44 it falls from about Tc.

*Order-of-magnitude estimate (assumptions: free-electron, ql ≪ 1; v_F ≈ 2e5 m/s assumed; ρ0 = 22.8 µΩ cm [C-008]; density 6845 kg/m³ and vT = 2380 m/s from p. 2; formula recalled [C-018]).* Electronic viscosity η = n m v_F l/5 = v_F² m²/(5 e² ρ0) = (4e10 × 8.3e-61)/(5 × 2.57e-38 × 2.28e-7) ≈ 1.1e-6 Pa s. Amplitude attenuation α = η ω²/(2 ρ v³), with ω = 2π × 39 MHz = 2.45e8 s⁻¹: (1.1e-6 × 6.0e16)/(2 × 6845 × 1.35e10) ≈ 3.6e-4 Np/m ≈ 3e-5 dB/cm. The observed changes are 1-10 dB/cm. α scales as v_F²/ρ0: a tenfold error in v_F moves it by 100, still far short. The estimate would be wrong if the electron-strain coupling were orders of magnitude stronger than free-electron. The changes below Tc in 2% C44 (about 2 dB/cm, removed by field) also exceed it, as do the 2-3.5 dB/cm field-removable changes of 1% C66 below T*, so either the estimate misses a coupling or the absorber is not simple quasiparticle viscosity. Treat it as a flag, not a proof.

**Claims affected.** B-05, B-07, D-01, D-03, E-06.

**What would close it.** Absolute or multi-frequency attenuation; path lengths; a background run.

## Topic 3: Velocity and elastic constants

**What the paper does.** Δv/v per mode and field; moduli for the 2% crystal.

**What standard practice requires.** Stated geometry, polarisation and uncertainties.

**Assessment.** Sound for the moduli (recomputed, A-04) and for the velocity kinks and the T* maximum. Gaps: C44 is not described in the methods; propagation is called b and [100]; the size of the T* anomaly is not quantified.

**Claims affected.** B-03, B-04.

**What would close it.** A geometry sketch and ΔCij/Cij values.

## Topic 4: Thermodynamic and magnetic probes

**What the paper does.** C and ac χ′ on a linear scale (Fig. 1).

**What standard practice requires.** A C/T residual with a bound, and a probe able to see the excluded alternative.

**Assessment.** Sound for establishing bulk superconductivity; gap for bounding a second transition and for excluding magnetism, since χ′ is at full screening and hidden magnetism is reported in this compound [C-006]. A companion specific-heat preprint (shared authors) reports no anomaly near 1 K [C-007].

**Claims affected.** D-04, D-06, D-07.

**What would close it.** C/T analysis; zero-field muSR or scanning SQUID through T*.

## Topic 5: Extraction of the phase diagram and replication

**What the paper does.** Fig. 4 plots Tc and T* with error bars; criteria not stated; shaded regions extend beyond the points.

**What standard practice requires.** Stated criteria and repeatability.

**Assessment.** Gap of presentation. The field trend is visible in the raw curves, so it does not change C-01. No data or code statement.

**Claims affected.** C-01, C-05, D-09.

**What would close it.** Criteria, raw data deposit, a repeat.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Like-with-like sample comparisons | departs | C-02, C-03 |
| P-2 | Numbers agree across sections | complies | A-02; B-03 notes T* markers |
| P-3 | Uncertainties and relative quantities | departs | A-03, E-06 |
| P-4 | Figures match text | departs | B-05 |
| P-5 | Extraction steps described | departs | Topic 5 |
| P-6 | Effect-absent comparison used | not enough detail to tell | high-field curves shown, not subtracted |
| P-7 | Crystals and repeats | departs | Topic 1 |
| P-8 | Field-suppressed reference | departs | Topic 2 |
| P-9 | Bound on thermodynamic anomaly | departs | D-04, D-07 |
| P-10 | Magnetic probe sensitivity | departs | D-06 |
| P-11 | Inclusions excluded | not enough detail to tell | Topic 1 |
| P-12 | Attenuation mechanism identified | departs | Topic 2 |
| P-13 | Data and code available | departs | Topic 5 |
| P-14 | Evidence matches tier-3 claims | departs | D-01, D-03, D-08 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are logged in `07_verification.md`.
