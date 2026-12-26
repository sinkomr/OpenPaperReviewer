# Phase 5: Methods deep-dive

## How the figure comparisons were made

Several findings rest on comparing traces digitized from the figure images embedded in the PDF (`pdfimages`), so the procedure is given here. Pixels were selected by colour; each curve was taken as the colour-weighted mean row in each pixel column, and axes were set from the frame and tick positions. Legend areas and dashed marker lines were excluded.

- **Fig. 1d.** At each of 41 rows (M/Ms ≈ −0.8 to +0.6) the column centre of each branch was found for both colours, and red minus blue taken.
- **Fig. 3a.** The red trace was moved by whole pixels against the blue one and the correlation computed, for the whole window and for the windows 4.3–6.3, 4.3–6.8, 8.6–11.4 and 9.0–11.4 μm after removing a straight line.
- **Fig. 3b.** Dot centres were located and the 20 points from 0 to 4.75 kOe fitted with a straight line.
- **Fig. 4.** The zero-field trace of panel a (not hidden by any other line) was compared with the 5 kOe trace of panel b (drawn on top). Both were put on one 5 cm⁻¹ grid, a 5- or 9-point running mean was subtracted, and the correlation computed against lag. The blue trace of panel b agrees with panel a to about 2 cm⁻¹.

Limits: the images are 138–226 ppi; lines are a few pixels wide; offsets below about one pixel (0.9 Oe, 18 nm, 1.4 nm and 5 cm⁻¹ in Figs. 1d, 3a, 3b and 4) are near the reading limit. Raw data would supersede all of this.

## Topic 1: Field-dependent reflection spectroscopy

**What the paper does.** A 532 nm, 5 mW laser, optics, magnets, spectrometer and "mid-infrared photodiode" (p. 4, Fig. 2a) produce "relative reflection" spectra from 4 to 12 μm (Fig. 3a) and a peak position at 28 fields (Fig. 3b).

**What standard practice requires.** A source that emits at the wavelengths analysed, a reference spectrum, a wavelength and field calibration, a stated peak-finding rule, raw counts.

**Assessment.** Gap, and a basic one. Linear reflection does not change wavelength, and no source other than the visible laser is described. None of the items above is given. Fig. 2a is a rendered drawing, not a schematic with optical paths, and does not show a reflection geometry from which the measurement can be reconstructed.

**Claims affected.** C-02, C-03, C-04, C-05, C-06.

**What would close it.** A full optical description with the source spectrum, reference and calibration, and the raw files.

## Topic 2: Raman scattering in a field

**What the paper does.** Confocal Raman with the sample in a field (p. 8, Fig. 4), at 0 and 5 kOe.

**What standard practice requires.** Excitation wavelength, power, spot, grating, integration time, calibration line; repeated acquisitions; polarization geometry; positions from fits with uncertainties.

**Assessment.** Gap. None of these is given. Band positions are 80–130 cm⁻¹ below published NiO second-order phonon positions [C-014, C-015]. The claimed 74 cm⁻¹ shift exceeds the first-order Zeeman bound for a two-magnon state (about 0.9 cm⁻¹) by about 80 times [C-016]; measured field effects on NiO magnons are in the sub-terahertz and terahertz resonance modes [C-011].

**Claims affected.** D-01, D-05, D-07, D-08, D-09, D-10.

**What would close it.** Independently acquired raw spectra at 0, +5 and −5 kOe and back at 0, with a calibration line in each.

## Topic 3: Independence of traces and data processing

**What the paper does.** Presents three pairs of curves as measurements under different conditions: Py and Py/NiO loops (Fig. 1d), reflection at 0 and 5.2 kOe (Fig. 3a), Raman at 0 and 5 kOe (Fig. 4b). No processing step is described for any.

**What standard practice requires.** Separately acquired curves differ in their noise and fine detail; processing is stated.

**Assessment.** Gap in all three.

- Fig. 1d: corresponding branches are separated by 59.06 ± 0.12 pixels (about 52 Oe) at every height, so shapes and widths are identical.
- Fig. 3a: a rigid shift of about 0.43 μm maps one curve onto the other (r ≈ 0.998), and the broad baseline undulations far from the peak move by about the same amount. Finer noise cannot be matched at this resolution.
- Fig. 4b: the fine structure of the 5 kOe tail matches that of the zero-field tail moved by 80 cm⁻¹ (r up to 0.8; at most about 0.4 elsewhere), and below 1100 cm⁻¹ matches it moved by 5–10 cm⁻¹ (r ≈ 0.9).

This describes what the figures show. The review draws no conclusion about how it came about. For Fig. 4b in particular, the shared noise is incompatible with two independent acquisitions being plotted unmodified. For Fig. 3a, a wavelength-axis offset could move a whole spectrum, but would not by itself make independent noise match; the resolution of the figure limits how firmly its noise can be compared.

**Claims affected.** A-07, C-02 to C-04, D-05, D-08.

**What would close it.** The unprocessed files with acquisition times, and a statement of every operation applied.

## Topic 4: Energy analysis, constants and units

**What the paper does.** A magnon splitting (p. 5) and a magneto-optical energy (p. 7).

**What standard practice requires.** A derivation, constants with correct units [C-016], arithmetic that reproduces.

**Assessment.** Gap. Every energy printed is wrong: 2.6 × 10⁷ eV against 3.8 meV; 1.1 and 1.6 × 10⁷ eV against 3 × 10⁻⁷ eV from the formula. h is 4% high, γ is 1000 times low in units, and the formula has no derivation.

**Claims affected.** E-01 to E-07, F-05.

**What would close it.** Dropping the formula, or deriving an energy from a model, with recomputed numbers.

## Topic 5: Controls, nulls and alternative explanations

**What the paper does.** Compares zero field with a field on one bilayer type. Argues away spin current from Py by attenuation (p. 5) and thermal variation by monotonicity (p. 7).

**What standard practice requires.** A sample where the effect should be absent (Si/SiO2, Si/Py), field reversal, return sweeps, a power or temperature test.

**Assessment.** Gap. No control, reversal, return sweep or temperature check. The spin-current argument is sound as far as it goes; the thermal argument is not.

**Claims affected.** C-05, C-06, D-08, F-02, F-05.

**What would close it.** The controls above, measured in the same session.

## Topic 6: Statistics, uncertainty and replication

**What the paper does.** Gives single values: 400 nm, 74 cm⁻¹, 5 kOe.

**What standard practice requires.** Number of samples and repeats, uncertainties and how obtained.

**Assessment.** Gap. No uncertainty, sample count or repeat is stated anywhere. Fig. 3b's points scatter by only about 1 nm (rms) about a line although the peak they track is about 1.09 μm wide.

**Claims affected.** C-03, C-04, D-05.

**What would close it.** At least three independent repeats, with positions and fit uncertainties.

## Topic 7: Sample characterization

**What the paper does.** XRD, EDS and MOKE (Fig. 1).

**What standard practice requires.** XRD with stated source; EDS with beam energy and method; thickness calibration; for exchange bias both shift and coercivity [C-017].

**Assessment.** Partly sound. XRD identifies polycrystalline NiO with a modest (111) preference, which is a fair demonstration of phase. EDS shows the expected elements but its reading of Fe is low against the nominal stack and the stated sensitivity limit is wrong [C-018]. The MOKE loop pair has the problem of Topic 3, and coercivity is not discussed. The 200 nm "native" oxide is not plausible [C-019, C-020].

**Claims affected.** A-01 to A-07.

**What would close it.** XRR or cross-section microscopy for thickness; raw loops.

## Topic 8: Reporting, references and availability

**What the paper does.** Data on reasonable request (p. 10); no code.

**What standard practice requires.** Archived data for headline results; references that say what they are cited for.

**Assessment.** Gap. No data deposited. References [3] and [4] are missing; five works appear twice; several do not concern what they are cited for ([32], [43], [44], [46], [53]).

**Claims affected.** B-04, B-06, C-07, D-04, D-10.

**What would close it.** A repaired reference list and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Peak extraction described | departs | Topics 1, 2 |
| P-3 | Uncertainties on headline numbers | departs | Topic 6 |
| P-4 | Wavelength, shift, field calibration | departs | Topics 1, 2 |
| P-5 | Control without the effect | departs | Topic 5 |
| P-6 | Ordinary alternatives measured | departs | Topic 5 |
| P-7 | Raw and processed spectra | departs | Topic 3 |
| P-8 | Evidence proportional to claim | departs | claim F-05 |
| P-9 | Independent techniques | departs | claim D-06 |
| P-10 | Conclusions within results | departs | claims F-03 to F-06 |
| P-11 | Values beyond established limits | departs | claims D-05, E-05, A-06 |
| P-12 | Same samples and values throughout | departs | 5 against 5.2 kOe; 400 nm against about 430 nm (C-04) |
| P-13 | Derived numbers recompute | departs | Topic 4 |
| P-14 | Figures show what text says | departs | claim D-02 |
| P-15 | Separate measurements, separate data | departs | Topic 3 |
| P-16 | Samples and repeats stated | departs | Topic 6 |
| P-17 | Effect sizes with intervals | departs | Topic 6 |
| P-18 | Selection of data disclosed | departs | Topic 6 |
| P-19 | Scatter fits the measurement | departs | claim C-03 |
| P-20 | Light source and reference for reflection | departs | Topic 1 |
| P-21 | Shift against Zeeman scale | departs | claim D-05 |
| P-22 | NiO Raman positions | departs | claim D-01 |
| P-23 | Coercivity of biased bilayer | departs | claim A-07 |
| P-24 | EDS limits and quantification | departs | claim A-06 |

## Effect on verdicts

No verdict changed.
