# Methods deep-dive

## Topic 1: Drive and imaging conditions

**What the paper does.** Gives voltage and frequency for the series-capacitor test only (§2.1); names a camera model (§4).

**What standard practice requires.** Drive waveform, exposure, gain, optics and working distance for every intensity comparison (reviewer's judgement, no source).

**Assessment.** Gap. Grey values, CV and resolution all depend on these.

**Claims affected.** C-01, C-02, E-01, E-05.

**What would close it.** A table of conditions per figure.

## Topic 2: Image processing

**What the paper does.** Grayscale and pseudocolour mapping (§4); segmentation, CV and "height" maps without definitions (Figs. 3, 4).

**What standard practice requires.** Every step between raw frame and plotted value stated (card C-PROCESSING).

**Assessment.** Gap. Light intensity is displayed on colour bars and axes labelled height in µm or mm, whose maxima resemble the mold relief. A reader would take these as reconstructed topography; no calibration from intensity to height is given, and §2.5 calls the same profile an intensity profile.

**Claims affected.** D-03, D-04, E-03.

**What would close it.** Intensity in grey levels, or a measured calibration with its error; raw frames and code.

## Topic 3: Replication and uncertainty

**What the paper does.** Spectra repeated three times; no other replicate count; no error bars except a band in Fig. 2B of unstated meaning.

**What standard practice requires.** Independent devices per condition with spread (card C-STATISTICS).

**Assessment.** Gap. Nominally identical devices differ by a factor of 1.7 between Fig. 2F/I and Fig. 2J.

**Claims affected.** C-03, C-04, C-05, D-03, D-04.

**What would close it.** Three or more devices per condition.

## Topic 4: Mechanics and strain

**What the paper does.** Reports strain to 95 % without saying how it was measured; loads by a flat 15 mm indenter at 5 mm/min.

**What standard practice requires.** Measured thickness against load.

**Assessment.** Gap. 95 % exceeds the pore fraction implied by the recipe and the capacitance ratio (D-01).

**Claims affected.** B-04, B-05, D-01.

**What would close it.** Stress–strain curves and porosity.

## Topic 5: Simulation

**What the paper does.** Effective-medium and explicit-pore models (§4).

**What standard practice requires.** Stated constants; a test against data not used as input.

**Assessment.** Gap (B-04, B-06). The explicit-pore idea is a useful way to see where field shadows come from.

**Claims affected.** B-04, B-06, D-01.

**What would close it.** Model files; equal scales.

## Topic 6: Controls and availability

**What the paper does.** Varies filler, curing ratio, thickness and pore size; data on request.

**What standard practice requires.** A comparison lacking the claimed ingredient; open data (cards C-CONTROLS, C-AVAILABILITY).

**Assessment.** The filler series is a sound internal control for the role of BaTiO3. There is no solid-layer control for porosity, and no data or code deposit.

**Claims affected.** A-02.

**What would close it.** Solid-layer device; repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties | departs | Topic 3 |
| P-3 | Calibration and description | departs | Topic 1; C-02 |
| P-4 | Non-porous control | departs | A-02; Topic 6 |
| P-5 | Alternatives tested | departs | B-04, D-03 |
| P-6 | Processing described | departs | Topic 2 |
| P-7 | Conclusions match results | departs | E-01, E-05 |
| P-8 | Physical limits | departs | D-01, D-04 |
| P-9 | Consistency of values | departs | C-03, E-03 |
| P-10 | Figures match text | departs | D-02, E-03 |
| P-11 | Replicates | departs | Topic 3 |
| P-12 | Resolution test | departs | E-01 |
| P-13 | Uniformity analysis | not enough detail to tell | D-04 |
| P-14 | Simulation comparison | departs | B-04, D-01 |

## Effect on verdicts

No verdict changed.
