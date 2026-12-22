# Methods deep-dive

## Topic 1: TDTR

**What the paper does.** 532 nm pump at 1 MHz, 100 nm Al, multilayer fit, three or more spots (Sec. 4.5); one trace (Fig. 4b).

**What standard practice requires.** A multilayer model [C-013] with stated layer thicknesses and properties, sensitivity to each parameter and an uncertainty [C-012]. The heated depth is about sqrt(κ/(π f C)) [C-012].

**Assessment.** Gap. With κ ≈ 11 W m⁻¹ K⁻¹ [C-004] and C ≈ 3.3e6 J m⁻³ K⁻¹ (recall): sqrt(11/(3.14 × 1e6 × 3.3e6)) m ≈ 1.0 µm. The Ga2O3 thickness is not given and no thinning step is described. The measured TBR (6 m² K GW⁻¹) is the resistance of only ≈67 nm of Ga2O3, so error in Ga2O3 thickness or κ moves TBR strongly. No uncertainty or spot-to-spot spread. Sound: the two compared annealed samples were measured by one stated instrument.

**Claims affected.** D-01, D-02, D-03, D-04.

**What would close it.** Thickness, all inputs, sensitivity and residual plots, both traces, spread.

## Topic 2: Vibrational EELS

**What the paper does.** Nion at 60 kV, 35/25 mrad; maps and three extracted spectra per sample (Fig. 3a-d); overlaps (p.6-7).

**What standard practice requires.** Stated background removal and integration windows, control of delocalized signal, a reproducible reference (unverified judgement, P-14).

**Assessment.** Gap. The bulk references differ between lamellae (their mutual Ga2O3/SiC overlap is 47.6% vs 61.1%); overlaps are not defined; no replicates. Sound: maps for all four conditions are shown, and the quoted overlaps reproduce from the plotted curves; a ≈55 meV interfacial maximum is clear.

**Claims affected.** C-04, C-05, C-06, C-07, C-08.

**What would close it.** Raw spectra, common calibration, repeat lines, off-axis data.

## Topic 3: Molecular dynamics

**What the paper does.** NEP89 potential, VACF PDOS, NEMD and spectral heat current (Sec. 4.3).

**What standard practice requires.** Conductance with statistical error, size and structure dependence, comparison with experiment (unverified judgement, P-15).

**Assessment.** Gap. No conductance is reported; integrating Fig. 3f gives ≈280 and ≈223 (MW m⁻² K⁻¹ if the printed axis unit W is a slip for MW) against 165 and 86 measured. One structure per case. The interlayer models differ in disorder as well as composition. Sound: steady heat flow is shown (Fig. S7c,d) and the protocol is described.

**Claims affected.** C-09 to C-14.

**What would close it.** Reported G with replicas; amorphous-Si and sharp-interface controls.

## Topic 4: Structure and chemistry (TEM, EDS, core and low-loss EELS, GPA)

**What the paper does.** Figs. 2, S3-S5.

**What standard practice requires.** Representative areas and quantified composition and strain (P-6, P-11).

**Assessment.** Sound for the presence and crystallinity of the interlayers. Gap: one region per condition; εyy has an offset of order 1% in the nominal bulk; EDS is not quantified.

**Claims affected.** B-02, B-05, B-08.

**What would close it.** Several lamellae or regions, quantified profiles.

## Topic 5: Design of comparisons

**What the paper does.** Four samples: direct/Si × annealed/not (p.4).

**What standard practice requires.** A control isolating the proposed mechanism (C-CONTROLS).

**Assessment.** Sound 2×2 design for structure. Gap: thermal data only for the two annealed samples; no Si-thickness series (acknowledged p.8).

**Claims affected.** D-05, C-13.

**What would close it.** TDTR on GaOSiC-P and GaOSiC-Si; thickness series.

## Topic 6: XRD, mechanical test, device model and availability

**What the paper does.** Fig. S1, S2; 2D FEM (Sec. 4.4); data on request.

**What standard practice requires.** Instrument correction for line-width analysis; model inputs; accessible data [C-AVAILABILITY card].

**Assessment.** Gap: Williamson-Hall with three points and no instrument correction; unexplained peak sets; FEM material properties missing; no repository or code. Sound: tensile failure inside Ga2O3 is shown with photographs and values.

**Claims affected.** A-05, A-07, A-08, A-09, E-01.

**What would close it.** Indexed like-for-like scans, property table, deposited data and model files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties stated and carried | departs | D-01, D-02, C-08 |
| P-3 | Calibration and model inputs | departs | Topics 1, 6 |
| P-4 | Control without the effect | departs | Topic 5 |
| P-5 | Alternatives tested by measurement | departs | D-05, C-03 |
| P-6 | Processing described and robust | departs | Topics 2, 4, 6 |
| P-7 | Evidence proportional, independent lines | departs | E-03, D-02 |
| P-8 | Conclusions match best values | departs | D-06 |
| P-9 | Numbers agree and recompute | departs | C-11, C-12, E-01 |
| P-10 | Figures show what text says | departs | A-05, B-02, C-11 |
| P-11 | Sample numbers and scatter | departs | Topic 4 |
| P-12 | Film thickness vs penetration depth | not enough detail to tell | Topic 1 |
| P-13 | TDTR sensitivity and uncertainty | departs | Topic 1 |
| P-14 | EELS references reproducible | departs | C-06, C-08 |
| P-15 | NEMD reporting and comparison | departs | Topic 3 |

## Effect on verdicts

No verdict changed. Phase 7 lowered the severity of C-12 and C-14 to Minor (see 07_verification.md).
