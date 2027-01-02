# Phase 5: Methods deep-dive

## Topic 1: Wannier-centre and Zak-phase analysis

**What the paper does.** Wilson-loop Wannier charge centres for the (101) normal (Fig. 2i); no Zak phase value is printed.

**What standard practice requires.** The Zak phase summed over all occupied bands, whose value (0 or π) is the invariant [C-002].

**Assessment.** Gap, and decisive: Fig. 2i implies 2π ≡ 0 (two centres at 0.5, the rest in ± pairs). The Methods name Fe 3d and Sb 5p Wannier functions (which would give 14 occupied bands), while Fig. 2i shows 18 per period; the parity argument is the same either way.

**Claims affected.** B-05, B-06, C-09, D-11, F-01.

**What would close it.** Print θ(k∥) and the band list.

## Topic 2: Slab calculation

**What the paper does.** 60-atom (101) slab, PBE, SOC after relaxation (Sec. V H).

**What standard practice requires.** State the termination; compare terminations.

**Assessment.** Sound as a demonstration that surface branches exist (B-02, B-03); termination and correlation effects are not addressed.

**Claims affected.** B-07, D-13.

**What would close it.** Termination study; slab DFT+DMFT.

## Topic 3: XRD valence density and CHOD

**What the paper does.** Temperature series at a synchrotron, high-angle refinement, core subtraction, orbital fit (Sec. V B–D). The procedure is described in useful detail and the authors state that absolute densities are affected by unremoved systematics.

**What standard practice requires.** Systematic error estimate, replicate crystal, common plotting scales.

**Assessment.** The real-space measurement is a strength; the error bars are fit covariance only and no repeat is shown. Crystals were measured, films were gated.

**Claims affected.** C-01, C-02, C-07, D-09.

**What would close it.** Second crystal, difference maps, XRD or spectroscopy on films.

## Topic 4: DFT+DMFT

**What the paper does.** U = 5 eV, J = 0.8 eV, CTQMC; local spectra at 100–400 K (Fig. 3e).

**What standard practice requires.** Report the quantity compared with experiment and state temperatures relevant to it.

**Assessment.** Gap: no occupancies, no orbital resolution, and no gap at E_F at 100 K. Related FeSi work finds occupations nearly constant [C-005].

**Claims affected.** C-05, C-06, C-09.

**What would close it.** Occupancies versus T.

## Topic 5: Ionic-liquid gating

**What the paper does.** DEME-TFSI, voltage applied at 220 K, 0–5 V (Sec. V F, G).

**What standard practice requires.** Reversibility and leakage checks, since ionic-liquid gating can be electrochemical [C-008].

**Assessment.** Gap: neither is reported; response only above 3 V.

**Claims affected.** D-03, D-08, E-06.

**What would close it.** Return-to-0 V measurements on the same device.

## Topic 6: Second-harmonic transport

**What the paper does.** 13 Hz, 93 µA, H-linear fits; current linearity and H-direction checks are said to be in the supplement (Sec. III C, V G). Recomputed current density 93 µA/(300 µm × 23.6 nm) = 1.31×10⁷ A/m², matching; γ values are consistent with the Fig. 4d slopes.

**What standard practice requires.** Separate thermal second harmonics, including ∇T_z Nernst [C-007]; assign the interface [C-014].

**Assessment.** Signal itself well displayed; interpretation has two gaps. FeSb2 crystals have very large Nernst response [C-006].

**Claims affected.** D-04, D-05, D-07, E-10.

**What would close it.** Thermal calibration; substrate and thickness series.

## Topic 7: Hall, magnetoresistance and hysteresis

**What the paper does.** Linear background fitted at 3–5 T and subtracted (Fig. 5 caption); raw data as insets.

**What standard practice requires.** Multicarrier analysis, repeated loops, stated symmetrization.

**Assessment.** Gap: processing of loops (sweep rate, antisymmetrization) is not stated; AHE in ungated films on MgO has been reported [C-004].

**Claims affected.** E-02 to E-05.

**What would close it.** Two-band fits; sweep-rate repeats; magnetometry or MOKE.

## Topic 8: Availability and replication

**What the paper does.** Placeholder data link; film B in the supplement; supplement not in the arXiv posting.

**What standard practice requires.** Working link; supplement with the preprint.

**Assessment.** Gap.

**Claims affected.** D-07, D-15, E-05, E-11, F-04.

**What would close it.** Post the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 8 |
| P-2 | Uncertainties, including systematics | departs | Topics 3, 7 |
| P-3 | Controls and nulls | departs | Topics 5, 6 |
| P-4 | Processing shown and justified | not enough detail to tell | Topic 7 |
| P-5 | Evidence proportionate to tier | departs | B-05, D-11, E-06 |
| P-6 | Text, figures, methods agree | departs | C-05, D-09, Topic 1 |
| P-7 | Sample numbers and replication | not enough detail to tell | D-15, Topic 3 |
| P-8 | Total Zak phase reported | departs | Topic 1 |
| P-9 | Electrostatic gating shown | departs | Topic 5 |
| P-10 | Thermal second harmonic excluded | not enough detail to tell | D-07 |
| P-11 | Signal assigned to an interface | departs | D-04 |
| P-12 | Ferromagnetism separated from artefacts | departs | Topic 7 |

## Effect on verdicts

No verdict changed.
