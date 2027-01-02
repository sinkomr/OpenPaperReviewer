# Phase 5: Methods deep-dive

## Topic 1: Complex impedance measurement
**What the paper does.** 1f in-phase and out-of-phase voltage at about 17 Hz, j = 1.1e8 A/m^2, four probe; a phase rotation is subtracted so that Im V = 0 in the aligned state (p. 20).
**What standard practice requires.** Since a finite Re Z with Im Z proportional to -omega can come from stray capacitance, frequency dependence and equivalent-circuit analysis are needed [C-003]; heating must be tested [C-004].
**Assessment.** Sound in part: the 8 K trace and the high-field region give nulls (|Im| within 0.004 uOhm cm s.d.). Gap: the signal corresponds to a phase of atan(0.168/31.45) = 0.31 degrees, and the removed extrinsic rotation is quoted only as "below 0.1 degrees", up to a third of it. A field-independent rotation changes little with B (it scales with Re, which changes by about 5 %), so it cannot make the bell shape, but a field-dependent parasitic phase is not bounded. Frequency and current dependence are cited (ED Fig. 4) but were not seen.
**Claims affected.** B-03, B-04, B-07, B-08.
**What would close it.** Im Z(f, j) of the transport device, a dummy/reference device with the same contacts, 3f voltage.

## Topic 2: Magnetic state and imaging
**What the paper does.** MFM at 2 K on 6 um devices; magnetisation at 3 K; transport at an estimated 3.7 K on a 0.8 um device.
**What standard practice requires.** Image and transport in the same magnetic phase. Bulk NdAlSi is commensurate ferrimagnetic only below 3.3 K and amplitude-modulated incommensurate (period 145 nm at 3.5 K) between 3.3 and 7.2 K [C-001].
**Assessment.** MFM wall-length extraction is clear and shown. Gap: temperature, thickness and possibly phase differ between imaging and transport.
**Claims affected.** A-01, A-05, B-04.
**What would close it.** Transport at T < 3.3 K, or MFM and neutron-like characterisation at 3.7 K; T of the device under current with uncertainty.

## Topic 3: Data processing
**What the paper does.** B^2 background subtraction for DW resistivity; phase subtraction; demagnetisation correction.
**What standard practice requires.** Every step stated (P-5).
**Assessment.** Gap: in the source data [C-012] the 3.7 K "down" and "up" curves of Re and Im obey down(B) = up(-B) to numerical precision, so they have been symmetrised between sweeps; the paper does not say so. The B^2 fit window and uncertainty are not given.
**Claims affected.** B-02, E-03 (no verdict change).
**What would close it.** State the symmetrisation and show raw sweeps.

## Topic 4: Model and its parameters
**What the paper does.** Collective coordinates, numerics with alpha = 0.1, beta = 0.05, Omega_ext = 1e5 (Zenodo file headers); analytic Eqs. (10), (18), (19); fit Eq. (22); alpha = 1e-3 to 1e-4 quoted.
**What standard practice requires.** One consistent parameter set reproducing sign, size and field dependence (P-12, P-13).
**Assessment.** Eq. (2) follows from Eqs. (11,12) (checked). Gaps: Eq. (10) is dimensionally inconsistent and disagrees with Eq. (18); the numerics use alpha = 0.1 while the fit quotes 1e-3 to 1e-4; linear response gives |Im/Re| = omega/(alpha Omega_ext) for Omega_int = 0, which is 3e-6 to 3e-5 for the quoted alpha and the Omega_ext implied by C3, against about 0.1 measured; the B^2 expansion reaches 1.5 at Bd; no dipolar wall anisotropy is included.
**Claims affected.** D-02, D-04, D-06, E-04, E-05.
**What would close it.** Report Omega_int, Omega_ext, alpha, beta, P, lambda, j_th; solve the full model at 17 Hz with them.

## Topic 5: Replication and uncertainty
**Assessment.** Gap: no uncertainty on Q, Q_DW, alpha or C3; the number of devices behind Figs. 2-4 is not stated (devices A, B, C appear only in ED captions). Six tilt angles agree, which is repeatability within one device.
**Claims affected.** C-01, E-05.
**What would close it.** Report a second device with error bars.

## Topic 6: Availability
**Assessment.** v1 states none. The published version deposits source data [C-012], which allowed the checks above; code is "upon request" [C-011].

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties | departs | Topic 5 |
| P-3 | Null control | complies | claim B-03 |
| P-4 | Alternatives measured | not enough detail to tell | claims B-04, B-08 |
| P-5 | Processing described | departs | Topic 3 |
| P-6 | Evidence proportionate | departs | claims B-04, D-02 |
| P-7 | Consistent conditions | departs | Topic 2 |
| P-8 | Numbers recompute | departs | claims C-01, C-03 |
| P-9 | Replication | departs | Topic 5 |
| P-10 | Circuit phase, f and j | not enough detail to tell | Topic 1 |
| P-11 | Joule heating | not enough detail to tell | claim B-08 |
| P-12 | Model sign and size | departs | Topic 4; claim D-04 |
| P-13 | Dimensional and limit checks | departs | claim D-06 |

## Effect on verdicts
No verdict changed.
