# Methods deep-dive

## Topic 1: SC-XRD design

**What the paper does.** One refinement per condition (seven in all), Table I; pristine crystal measured once.

**What standard practice requires.** Structures supplied as CIFs and validated [C-009]; to attribute a change to a treatment, a before/after or replicate design.

**Assessment.** Gap: no replicates, no same-crystal comparison, no blank; no wavelength, R factors, completeness or CIFs. Sound: all volumes recompute from the cell parameters; temperatures match within 2 K; all data index in one space group.

**Claims affected.** D-03, D-04, F-01, F-02, F-03.

**What would close it.** Same crystals before and after coating, several per face and time, sham depositions, CIFs.

## Topic 2: Deposition and layer identification

**What the paper does.** PLD at room temperature; conditions, thickness and composition deferred to [11]; FIB images at 8 min.

**What standard practice requires.** Composition and phase of the deposit on the substrate actually studied (unverified judgement).

**Assessment.** Gap: on λ-Ga the image shows only a faint dark band; nothing identifies it.

**Claims affected.** A-01, C-01, C-03, C-04.

**What would close it.** EDS line scan, XRD or Raman of the layer, thickness calibration.

## Topic 3: Optical analysis

**What the paper does.** Reflectivity 800-35000 cm^-1; half-space KK with shared extrapolations.

**What standard practice requires.** For thin films whose penetration depth is comparable to thickness, the substrate must be modelled [C-004].

**Assessment.** Sound: measured reflectivities are shown, extrapolations are drawn dashed in Fig. 1(b), and the negative 30-s result is disclosed. Gap: σ1 is not a film property; extrapolated region drawn as data in Fig. 1(c); quoted peak positions are not maxima; the figure's polarization labels put the broad maximum in the other polarization from the text's.

**Claims affected.** B-02, B-05, B-06.

**What would close it.** Layered-model fit; measurement geometry.

## Topic 4: DFT

**What the paper does.** PW91-GGA on experimental structures without relaxation, 4×4×4 mesh.

**What standard practice requires.** Converged DOS; stated cell setting (unverified judgement).

**Assessment.** Sound: procedure and parameters stated; bands agree in form with [C-002]. Gap: DOS unconverged; axis setting unstated; no estimate of coordinate-error effects.

**Claims affected.** E-01, E-04, E-07.

**What would close it.** Dense-mesh tetrahedron DOS; perturbation test.

## Topic 5: Consistency and availability

**What the paper does.** Uses its own axis choice; optics film times differ from crystal times; no data statement.

**What standard practice requires.** Stated conventions and available data.

**Assessment.** Gap.

**Claims affected.** A-04, B-02.

**What would close it.** Axis mapping, data and CIF deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Uncertainties and calibration | departs | claims C-04, D-03; Topic 1 |
| P-3 | Control or blank | departs | claims D-04, F-01 |
| P-4 | Alternatives tested | departs | claim D-04 |
| P-5 | Processing described and robust | departs | claims B-05, E-04 |
| P-6 | Evidence matches claim | departs | claims D-04, E-07 |
| P-7 | Consistent values and axes | departs | claims A-04, B-02, B-06 |
| P-8 | Figures match text | departs | claims B-02, B-06 |
| P-9 | Independent sample number stated | departs | Topic 1 |
| P-10 | Refinement validation and CIFs | departs | Topic 1 |
| P-11 | Layer identified by composition | departs | claim C-01; Topic 2 |
| P-12 | Layered optical model | departs | claim B-05; Topic 3 |
| P-13 | DOS convergence | departs | claim E-04; Topic 4 |

## Effect on verdicts

No verdict changed.
