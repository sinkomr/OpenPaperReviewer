# Phase 5: Methods deep-dive

## Topic 1: thermomechanical cycling

**What the paper does.** One description of a single microwire, gauge 16.4 mm, cooled and heated between -150 and 150 °C at 20 °C/min under 20, 50 and 100 MPa; Ms and strain by tangents (p.2-3, Figs. 6, 7).

**What standard practice requires.** A constant-force thermal-cycling test defines start and finish temperatures, actuation and residual strain, and states rates and cycle history (ASTM E3097, not opened: unverified judgement) [C-011].

**Assessment.** Sound in outline: three loads, closed loops, raw curves shown, tangent lines drawn on the data. Gaps: number of cycles and specimens, loading order, zero-strain reference, temperature calibration and lag; Ms and Mf interchanged in Table 1; heating and cooling labels exchanged in Fig. 7.

**Claims affected.** D-01, D-04, D-05, D-06, D-08.

**What would close it.** Repeat cycles and a second wire, a slower rate check, a consistent table of Ms, Mf, As, Af and residual strain.

## Topic 2: in-situ XRD and lattice analysis

**What the paper does.** 2D-detector frames on a wire in a straining holder, peaks detected automatically and mapped to pole figures with custom code (p.2); lattice parameters quoted (p.3).

**What standard practice requires.** Reflections, fit, calibration and uncertainty origin for lattice parameters.

**Assessment.** Sound: the pole figures with simulated positions and shadowed regions show the orientation clearly, and the preload limitation is stated. Gap: no 2θ data, no calibration, no fit, state of each parameter not given; the derived 15.4 % has about ±1.3 points that are not stated.

**Claims affected.** C-01, C-04, C-05, C-08, E-01.

**What would close it.** Integrated profiles with fits, a standard, and propagated uncertainties.

## Topic 3: electron microscopy

**What the paper does.** Two segments of one wire on one stub, one held at 15 % strain (Fig. 1); SEM, EDX, EBSD.

**What standard practice requires.** Candidate phases and indexing statistics for EBSD; repeated, calibrated measurements for dimensions.

**Assessment.** Sound: comparing both states on one wire avoids wire-to-wire variation, and the maps are clear. Gaps: only two indexing phases, no indexing statistics, surface only; the diameters in the text do not match the images.

**Claims affected.** B-02, B-03, B-04, E-05.

**What would close it.** Indexing with γ included, a cross-section, diameters at several points.

## Topic 4: consistency between techniques

**What the paper does.** Compares lattice strain (XRD) with cycling strain (DMA), and orientation from EBSD and XRD.

**What standard practice requires.** Comparison with stated uncertainties, on defined specimens.

**Assessment.** Sound for orientation and for the size of the strain: EBSD and XRD agree, and 13.2-14.0 % sits between the lattice values and within their uncertainty (14.6 % volume-conserving). Gaps: microscopy and XRD probe stress-induced martensite at room temperature, DMA thermally induced martensite at -40 to -90 °C; no room-temperature stress-strain curve links them.

**Claims affected.** C-08, E-01, E-02.

**What would close it.** A room-temperature tensile stress-strain curve to 15 % with XRD at several strains.

## Topic 5: statistics and replication

**What the paper does.** Single values; no count of wires or cycles.

**What standard practice requires.** Stated number of independent specimens and repeats.

**Assessment.** Gap. The description is that of a case study of one wire; nothing speaks to wire-to-wire variation along a drawn length.

**Claims affected.** D-05, D-06, D-07.

**What would close it.** At least a few specimens from different positions, with spread reported.

## Topic 6: availability

**What the paper does.** No data or code statement; custom pole-figure code not supplied.

**What standard practice requires.** Data in a repository or a stated reason; analysis code or an equivalent description.

**Assessment.** Gap.

**Claims affected.** None changes.

**What would close it.** Deposit raw DMA files, diffraction frames and the reconstruction code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties stated | departs (lattice values only) | C-04, C-08; Topic 2 |
| P-3 | Uncertainty propagated | departs | C-08, D-05 |
| P-4 | Instrument calibration | not enough detail to tell | Topics 1, 2 |
| P-5 | Controls and reference states | complies (unstrained segment, three loads) | Topic 3 |
| P-6 | Alternatives tested | departs | E-04, E-05, E-07 |
| P-7 | Processing described | complies in part; fit of lattice values absent | Topic 2 |
| P-8 | Unprocessed data shown | complies for DMA, departs for XRD | Topics 1, 2 |
| P-9 | Independent methods agree | complies | Topic 4 |
| P-10 | Conclusions matched to results | departs in places | E-04, E-06, E-07, E-08 |
| P-11 | Values and labels consistent | departs | B-02, D-04, D-08 |
| P-12 | Figures show what text says | departs (Fig. 7 labels, Fig. 2 diameters) | B-02, D-08 |
| P-13 | Number of specimens and cycles | departs | Topic 5 |
| P-14 | Constant-load cycling reporting | departs in part | Topic 1 |
| P-15 | Lattice strain against literature | departs (not done in paper; done here) | C-04, C-08 |
| P-16 | Slope fit and uncertainty | departs | D-05 |
| P-17 | EBSD phases and quality | departs | E-05 |

## Effect on verdicts

No verdict changed.
