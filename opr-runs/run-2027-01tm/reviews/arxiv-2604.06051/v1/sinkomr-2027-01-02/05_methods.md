# Methods deep-dive

## Topic 1: Polarization-resolved HHG spectroscopy

**What the paper does.** Normal-incidence transmission, Rochon analyser, monochromator and ICCD; linear polarization along ΓM or ΓK (p. 10).

**What standard practice requires.** Calibrated polarization separation and stated integration and normalization.

**Assessment.** Sound for polarization: the selection rules appear cleanly (Figs. 3, 6). Gap: how peaks are integrated into yields, and the spectrometer response correction across 327–720 nm, are not described; the pump intensity used for each figure is not given.

**Claims affected.** B-02, B-03.

**What would close it.** State the integration windows, response correction and intensity per data set.

## Topic 2: Films and their characterization

**What the paper does.** MBE growth with a buffer to reduce twinning; 5 nm CaF2 cap (p. 11).

**What standard practice requires.** Structure, twin balance and carrier density for a thickness series, since twins cancel second-order responses [C-006].

**Assessment.** Gap: none is reported for any film.

**Claims affected.** A-01, B-06, B-11, B-13.

**What would close it.** XRD or SHG azimuthal scans, AFM and Hall data for all eight thicknesses.

## Topic 3: Thickness series and replication

**What the paper does.** Eight thicknesses, one value each (Fig. 4).

**What standard practice requires.** More than one film or spot for the thicknesses that carry the conclusion, with scatter.

**Assessment.** Gap: number of films and spots not stated; no uncertainty in Fig. 4. The trend itself is large (25-fold in even yield) and smooth at the thin end.

**Claims affected.** B-02, B-05, B-12.

**What would close it.** Repeat films at 6, 8, 11 and 50 nm; state thickness uncertainty.

## Topic 4: Two-colour THz measurement

**What the paper does.** Delay scans and fixed-delay contrast for two crystal orientations (Fig. 5); THz waveform measured in air.

**What standard practice requires.** Field at the sample, field-strength dependence, and a sample with known answer.

**Assessment.** Sound in design: the orientation flip with H5 and 50 nm as nulls is a good internal control. Gap: no field-strength dependence, no trivial film, and the large 6 nm contrast at −1.5 ps is not discussed.

**Claims affected.** C-02, C-05, C-06, D-05.

**What would close it.** THz amplitude scan at two delays; (Bi,In)2Se3 control; waveform at the sample position.

## Topic 5: Simulation

**What the paper does.** Two-band surface-state SBEs, fixed T2 = 10 fs, T1 = 1 ps, Fermi level 0.25 eV (p. 13; SI §4).

**What standard practice requires.** Sensitivity to the fixed parameters and comparison with data.

**Assessment.** Gap: no parameter sweep; agreement is qualitative; Eq. (4a) prefactor is wrong as printed (D-08); code on request only. The model's limits are stated in SI §4.

**Claims affected.** C-08, D-04, D-05, D-08.

**What would close it.** Release code; sweep T2 and Fermi level.

## Topic 6: Data availability

**What the paper does.** States that source data are provided (p. 14).

**What standard practice requires.** Data reachable with the version read.

**Assessment.** Gap for v1: none attached.

**Claims affected.** E-07.

**What would close it.** Deposit the spectra and delay scans.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | E-07; Topic 6 |
| P-2 | Code and analysis detail | departs | D-08; Topics 1, 5 |
| P-3 | Same samples everywhere | complies | Topic 3 |
| P-4 | Numbers recomputable | departs | B-02, B-03 |
| P-5 | Figures match text | departs | A-03, B-14 |
| P-6 | Separate data separate | complies | Figs. 3, 5, 6 and S3 show distinct noise |
| P-7 | Null controls | complies | C-03; Topic 4 |
| P-8 | Alternatives tested | departs | B-06, B-11 |
| P-9 | Evidence in proportion | departs | C-05, D-05 |
| P-10 | Conclusions matched | departs | B-04, D-05 |
| P-11 | Processing described | not enough detail to tell | Topic 1 |
| P-12 | Films and spots | departs | Topic 3 |
| P-13 | Scatter against noise | complies | A-02; Fig. 5 |
| P-14 | Uncertainty and calibration | departs | Topic 3 |
| P-15 | Gap near 6 QL checked | departs | B-06 |
| P-16 | Twins quantified | departs | A-01; Topic 2 |
| P-17 | Trivial control | departs | B-06, C-05 |
| P-18 | Interface fields considered | departs | B-06; SI §1 names non-identical faces only |

## Effect on verdicts

No verdict changed.
