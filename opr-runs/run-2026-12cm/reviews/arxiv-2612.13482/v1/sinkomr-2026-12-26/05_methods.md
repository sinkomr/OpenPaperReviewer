# Phase 5: Methods deep-dive

## Topic 1: Sample series and replication

**What the paper does.** A fascin series (0-2.0 µM at 200 nM KSA, PEP 21 mM) and a KSA series (4 values at 1.0 µM fascin, PEP 30 mM), plus one wide-field sample from another protein stock (pp. 6-7, Fig. S2).

**What standard practice requires.** The number of independent preparations behind each condition and their spread.

**Assessment.** Gap. No replicate count appears anywhere; every curve and histogram reads as one sample. This matters most where a time, a threshold or a functional form is claimed. The two series differ in PEP level, which [C-001] reports changes the degree of bundling, so comparisons across the series are not like for like.

**Claims affected.** B-02, B-09, D-04, D-05, E-01, F-03.

**What would close it.** Three or more independent preparations per condition with the spread shown, and the PEP difference stated where the series are compared.

## Topic 2: Passive and activity controls

**What the paper does.** Images each fascin sample about 1 h after loading and again 22 h later (p. 7). A fascin-free active sample serves as control in the time series.

**What standard practice requires.** A matched sample without the drive, over the same time and analysed the same way.

**Assessment.** Partial. The 0 µM control and the motor dose series are sound and support that activity drives restructuring. No no-ATP sample is shown at 22 h, which matters for the statements that the structures cannot be made otherwise.

**Claims affected.** B-01, B-08, F-01.

**What would close it.** No-ATP samples at each fascin level imaged at 22 h with the same pore and CV pipeline.

## Topic 3: Image-derived quantities (pores, CV, thickness)

**What the paper does.** Ilastik binarization and distance-transform pores on maximum projections; intensity CV; thickness as 4σ of the smoothed intensity along the local normal (pp. 7-8).

**What standard practice requires.** Stated thresholds and smoothing widths, sampling adequate for the rare large objects, and robustness to these choices.

**Assessment.** Gap. The CV trends are large and consistent between images and curves. Threshold, classifier training, field of view and σ are not given. The large-radius part of Fig. 2H is single pores. CV is compared between epifluorescence time series and confocal final stacks, which are not on a common scale. The thickness for 25 nM (81 µm) differs from the visible slab in Fig. 4A.4 (about 119 µm against its scale bar), so the estimator's meaning needs a definition or a test on a slab of known height.

**Claims affected.** B-04 to B-07, D-02, D-05.

**What would close it.** Parameters, pores counted per bin, a threshold sweep, and thickness validated on a known slab.

## Topic 4: Velocity fields and correlation length

**What the paper does.** PIVLab on 4× time lapses; correlation length at 1/e of the radially averaged autocorrelation, with 10 min rolling median and mean (p. 8).

**What standard practice requires.** Interrogation-window settings, uncertainty, treatment of the mean flow, and the field of view against which a long length is read [C-019].

**Assessment.** Partial. The order-of-magnitude separation between the low and high fascin samples is far larger than plausible PIV error, and periodic sign reversals of v_y are unambiguous. Lengths near 1.7 mm are about half the imaged width (about 3.5 mm from the Fig. 3A scale bar; not stated in the text) and may be limited by it; the early spike near 1 mm in several traces suggests sensitivity to whole-field drift.

**Claims affected.** C-01, C-07, F-05.

**What would close it.** State the field of view and PIV settings; show the autocorrelation at late times with and without mean subtraction.

## Topic 5: Orientation and two-channel correlation at early times

**What the paper does.** Structure-tensor Q field projected on the x axis; a product correlation of actin and MT intensities (p. 8, Fig. 5).

**What standard practice requires.** A defined, normalized correlation, with image treatment checked first [C-018] and geometric confounds addressed, and an observation window long enough to see whether a slow process saturates.

**Assessment.** Gap for the threshold claim. The 30 min window ends while Q at 70 nM is still falling. The correlation's normalization is not given. The 250 nM Q(t = 0) sits at the upper bound of 0.5 (top of the axis), which would mean perfect alignment, against 0.40 for 70 nM; the first points should be checked.

**Claims affected.** E-01, E-02, E-08, E-09.

**What would close it.** Hours-long records at 70 nM and intermediate KSA values, and the correlation formula.

## Topic 6: Internal consistency and availability

**What the paper does.** Reports values in text, figures and Methods; no data or code statement.

**What standard practice requires.** One value per quantity, captions that match figures, and accessible data and code.

**Assessment.** Gap. Radius against diameter (p. 2); 25 against 30 nM KSA; "system size of ~2 mm" against a 4 × 18 mm chamber; a Fig. 5 caption that describes absent panels; "brown line" for a black one; a broken figure reference; "Supplementary Fig. 2" for Fig. S3. Supplementary videos are not available with the preprint. The fold changes in CV (about 5.5 and 2.5) do not use the same baseline as the text's figures.

**Claims affected.** A-05, B-04, B-05, C-02, C-06, C-07, E-07, E-10.

**What would close it.** Corrections to text and captions; deposit videos, image stacks and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code and parameters | departs | Topics 3, 4, 6 |
| P-3 | Uncertainties stated | departs | Topic 1; D-04 |
| P-4 | Calibrations described | not enough detail to tell | Topic 3 |
| P-5 | No-drive comparison | departs | Topic 2 |
| P-6 | Protection against expectation | not enough detail to tell | Topic 1 |
| P-7 | Alternatives tested | departs | E-01, B-08 |
| P-8 | Processing described | departs | Topics 3, 4 |
| P-9 | Robustness to parameters | not enough detail to tell | Topic 3 |
| P-10 | Independent lines of evidence | complies for activity-driven change; departs for threshold and percolation | E-01, F-03 |
| P-11 | Conclusions matched to results | departs | E-09, F-05 |
| P-12 | Same values everywhere | departs | Topic 6 |
| P-13 | Numbers recomputable | departs | C-02, C-06 |
| P-14 | Figures show what text says | departs | B-04, C-09, D-05, E-10 |
| P-15 | Separate measurements, separate data | complies | Fig. 3 and S3 curves are declared replots |
| P-16 | Sample number stated | departs | Topic 1 |
| P-17 | Choice of examples disclosed | not enough detail to tell | Topic 1 |
| P-18 | Scatter fits measurement | not enough detail to tell | single traces, no repeats |
| P-19 | Field large enough for pores | departs at large radius | B-06 |
| P-20 | PIV settings and field of view | departs | Topic 4 |
| P-21 | Correlation defined and controlled | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
