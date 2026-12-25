# Phase 5: Methods deep-dive

## Topic 1: Helicity-resolved Raman and polarisation calibration

**What the paper does.** Backscattering with half- and quarter-wave plates and notch filters (Fig. 2b); DoCP from Eq. 1; symmetric-stack null and 1LG control at 2.33 eV (Figs. 2, S1).

**What standard practice requires.** Selection rules by pseudo-angular momentum [31] (abstract read, C-007) and a demonstrated polarisation purity at each laser line (unverified judgement).

**Assessment.** Sound design at 2.33 eV: t(2+2) gives a flat null and enantiomers reverse sign. Gap: no purity check is shown at other energies, and at 2.18 eV both t(2+1) enantiomers read about +0.12 where symmetry requires opposite values.

**Claims affected.** A-02, C-04, E-05.

**What would close it.** A table of 1LG or symmetric-stack DoCP at every laser line used.

## Topic 2: Devices, angles and replication

**What the paper does.** Two sites per sample (Fig. 4), three (Fig. 5b); one device per configuration as far as the text shows; one gated device.

**What standard practice requires.** Uncertainty that includes device-to-device variation, and stated uncertainty of twist angle (unverified judgement).

**Assessment.** Gap. Site scatter gives small error bars while mirrored devices disagree by up to about 0.37. Angle, sense and stacking determination are not in the main text.

**Claims affected.** C-04, C-05, E-02.

**What would close it.** Replicate devices, angle measurements with errors, raw spectra and fit procedure.

## Topic 3: Symmetry analysis

**What the paper does.** D3 and C3 Raman tensors (Eq. 2) and chiral combinations (Eq. 3).

**What standard practice requires.** Tensors for the point group, tabulated in the literature [39] (abstract read, C-009); the forms in Eq. 2 were checked numerically.

**Assessment.** Sound. The algebra was recomputed: intensities, Eq. 3 and the sign change under both operations of Eq. 4 follow. The model is phenomenological: c and e are free, so it fixes where DoCP must vanish or change sign, not its size.

**Claims affected.** A-04, A-05, B-02, B-06, C-03.

**What would close it.** Nothing needed for symmetry; computed c and e for magnitudes.

## Topic 4: Calculations against experiment

**What the paper does.** First-principles mode maps (Fig. 2e), tight-binding DoCP (Figs. 5b2, 5f2), Stark-term gate model.

**What standard practice requires.** Matched parameters and disclosed fit choices (unverified judgement).

**Assessment.** Gap. Fig. 5b2 has wrong signs at the two ends; Fig. 5f2 uses another angle and energy, selected by the zero-field DoCP; the G tensors are not computed. Parameters are in the unavailable supplement.

**Claims affected.** B-08, E-04 (Minor), F-03.

**What would close it.** Parameters, energy shift and broadening; calculation at the measured angle and energy.

## Topic 5: Gating

**What the paper does.** Single back gate on 90 nm SiO2, one sweep from -40 to +40 V at 1.58 eV (Figs. 5c, 5e, 5f1).

**What standard practice requires.** Forward and backward sweeps and separation of field and density (unverified judgement).

**Assessment.** Gap. The modulation is large and visible in both intensity channels; reversibility and mechanism are untested.

**Claims affected.** F-02, F-03, F-04.

**What would close it.** Hysteresis loops and a dual-gated device.

## Topic 6: Availability

**What the paper does.** Refers all methods to Supplementary Materials; no data or code statement.

**What standard practice requires.** Methods available with the preprint.

**Assessment.** Gap. The supplement is not on arXiv, so preparation, angle determination, measurement and computation cannot be assessed.

**Claims affected.** A-02, A-07, D-01, E-03.

**What would close it.** Post the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement availability | departs | Topic 6 |
| P-2 | Uncertainty of DoCP and angle | departs | Topic 2; B-03, E-02 |
| P-3 | Nulls and controls | not enough detail to tell | Topic 1; A-02, B-02 |
| P-4 | DoCP extraction procedure | not enough detail to tell | Topic 2; B-03 |
| P-5 | Evidence in proportion | departs | B-08 |
| P-6 | Text and figure agreement | departs | C-04, E-04, D-03 |
| P-7 | Device and site numbers | departs | Topic 2 |
| P-8 | Selection rules obeyed | complies | Topic 3; C-01 |
| P-9 | Purity at every energy | not enough detail to tell | Topic 1 |
| P-10 | C-mode identification | complies | B-04; A-06 |
| P-11 | Matched theory comparison | departs | Topic 4 |
| P-12 | Gate reversibility and separation | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
