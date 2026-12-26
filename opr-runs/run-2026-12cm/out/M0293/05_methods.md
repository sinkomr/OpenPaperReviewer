# Phase 5: Methods deep-dive

## Topic 1: Imaging optics

**What the paper does.** Half-ball lens with flat face on a glass slide, curved face under PDMS toward the sample (Fig. 1a, Sec. 4.1); resolution from d = 0.61λ/(n·NA) (Eqs. 1-8); two-dimensional ray drawings (Fig. 2a,b).

**What standard practice requires.** The factor n applies to a hemispherical solid immersion lens in contact with the sample, sample at the sphere centre [C-001]. Performance is shown by imaging fine features [C-002].

**Assessment.** Gap. The arrangement shown is reversed. Paraxially (reviewer derivation, object in air at height s below a convex surface of radius R): n/s' = (n−1)/R − 1/s, so m = −s'/(n·s) = 1/(1 − (n−1)s/R), and the Lagrange invariant gives NA_object = m·NA. For R = 1.5 mm, n = 1.519:

| s (mm) | m | NA_eff = 0.28 m | 0.61λ/NA_eff (nm) |
|---|---|---|---|
| 0 | 1.00 | 0.280 | 1190 |
| 0.1 | 1.04 | 0.290 | 1148 |
| 0.3 | 1.12 | 0.312 | 1066 |
| 0.6 | 1.26 | 0.353 | 943 |
| 0.99 | 1.52 | 0.425 | 783 |
| 1.5 | 2.08 | 0.582 | 572 |

The values at large s are paraxial limits that aberrations would not let a simple half-ball reach. The table ignores the PDMS layer (a few percent at contact) and aberrations. The finding would be falsified by a measured magnification of 1.52 with the flakes in contact with the stamp.

**Claims affected.** A-01 to A-07.

**What would close it.** Magnification and resolution against a calibrated target as a function of s.

## Topic 2: Stamp preparation and transfer procedure

**What the paper does.** PDMS gel-film squares taped on the lens; motorized stage; release at 6 µm/s (Sec. 4.2, p. 6).

**What standard practice requires.** Stamp material, thickness and treatment stated, since residue depends on them [C-004].

**Assessment.** Gap: grade, thickness, treatment, contact force, temperature and speed sweep are not given. The room-temperature PDMS route itself is described plainly.

**Claims affected.** B-01, B-02, B-03, C-05, D-02.

**What would close it.** A full protocol.

## Topic 3: Statistics and placement metrology

**What the paper does.** States > 95%, > 98%, ≥ 10 µm and 10 µm without trials or definitions.

**What standard practice requires.** Counts and offsets from targets over many transfers, for example 80 flakes per stamper size [C-007].

**Assessment.** Gap. No replication unit, no uncertainty; flake spacing is reported as placement accuracy.

**Claims affected.** B-01, B-03, B-04, B-06, B-07, C-07.

**What would close it.** A trial table and offset histogram.

## Topic 4: Sample characterization

**What the paper does.** Optical images with outlines; one PL intensity map.

**What standard practice requires.** AFM or spectroscopy for cleanliness and layer number [C-004].

**Assessment.** Gap for cleanliness, monolayer identity and strain. The image sequence of Fig. 3c and the etched-substrate images are clear records of assembly.

**Claims affected.** C-01, C-03, C-04, C-06.

**What would close it.** AFM, Raman and PL spectra before and after transfer.

## Topic 5: Data, figures and availability

**What the paper does.** Data on request; no code; video referred to but not supplied. Scale bars on images.

**Assessment.** Gap: the two Fig. 1b bars disagree for the same feature (reviewer reading), dispersion units in Table 1 are wrong, the Fig. 4 caption starts with "(c)" for panel (a), and the ray-tracing setup is not given.

**Claims affected.** A-03, A-06, A-08, B-09.

**What would close it.** Deposit of images, calibration files and the video.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Samples and values consistent | departs | claims B-07, B-08; Topic 5 |
| P-3 | Derived numbers and units | departs | claims A-01, A-08 |
| P-4 | Figures show the text | departs | claims A-03, B-07 |
| P-5 | Separate panels, separate data | complies | no repeated panel seen |
| P-6 | Flat or lens-free control | departs | claims A-02, B-05 |
| P-7 | Alternatives tested | departs | claims A-07, C-03 |
| P-8 | Evidence in proportion | departs | claims D-01, A-02 |
| P-9 | Conclusions match results | departs | claims A-01, D-01 |
| P-10 | Processing described | not enough detail to tell | claim A-06; Topic 5 |
| P-11 | Trial numbers | departs | Topic 3 |
| P-12 | Uncertainties | departs | Topic 3 |
| P-13 | Calibration of scale | not enough detail to tell | claim A-03 |
| P-14 | Measured resolution | departs | Topic 1 |
| P-15 | Aplanatic-point condition | departs | Topic 1; claim A-04 |
| P-16 | Placement error statistics | departs | claim B-06 |
| P-17 | Surface cleanliness measured | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
