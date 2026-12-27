# Methods deep-dive

## Topic 1: Growth and composition

**What the paper does.** Reacts 0.0528 g Ti with 0.2071 g Te in a sealed ampoule filled to 0.5-5 Torr of nitrogen (Sec. II, p. 2), and identifies the product by XRD (Fig. 2).

**What standard practice requires.** Charge ratio, composition of the product, transport agent, temperatures and pressure. The cited growth study [32] names its transport agent [C-019].

**Assessment.** Gap. Masses, temperatures and times are given clearly, which is what lets the ratio be checked: Te:Ti = 1.47. The product's composition and the hot pressure are missing, and both are needed for conclusions about "high pressure" and "non-stoichiometric" surfaces.

**Claims affected.** A-01, A-02, A-04, B-13, D-12, E-01.

**What would close it.** Quantified composition of cleaved crystal, a pressure calculation from the free volume, and a conventional control crystal.

## Topic 2: Electron microscopy and diffraction

**What the paper does.** Compares SAED, images and EDS before and after exposure at 190 kV (Figs. 3-5).

**What standard practice requires.** Dose rate and total dose, the operative variable for beam damage [C-018]; calibrated and indexed patterns (unverified judgement).

**Assessment.** Gap. Following the same flake through three stages is the right design and shows the loss of order well. Dose, indexing, and scale bars for Fig. 3(b, c) are missing, and the fringe spacings in Fig. 4 do not all match their labels.

**Claims affected.** A-07, B-01 to B-06, B-11 to B-13, D-10.

**What would close it.** Dose log, indexed patterns, ring assignment, and a flake transferred without ethanol.

## Topic 3: X-ray and electron line identification

**What the paper does.** Labels EDS and XPS survey lines (Figs. 5, 6).

**What standard practice requires.** Agreement with tabulated energies [C-003]; Auger lines recognized by their shift between anodes [C-002].

**Assessment.** Gap. Three assignments fail: the 0.26 keV EDS peak is carbon, not copper; the silicon peak grows and is not a detector artefact; and the "new" XPS Auger lines are displaced by the Al-Mg photon-energy difference of 233 eV.

**Claims affected.** B-08, B-09, B-10, C-01, C-02.

**What would close it.** Corrected labels, and the anode used for each XPS spectrum.

## Topic 4: XPS of core levels

**What the paper does.** Fits Ti 2p and Te 3d before and after more than 10 min in air (Fig. 8).

**What standard practice requires.** One source and energy reference, stated fit constraints.

**Assessment.** Sound for the main result. The oxide share is read within one core level, so it is little affected by the source change or by absolute intensity, and Ti, Te and O tell the same story. The paper says openly that the "before" sample had been in air for a few minutes. Charging of the mount (C 1s near 288 eV, O 1s above 535 eV) and the energy reference need a comment.

**Claims affected.** C-04 to C-08, E-03 (all stand); C-07 needs a caveat.

**What would close it.** An in-situ cleaved spectrum and a stated reference.

## Topic 5: Tunnelling spectroscopy

**What the paper does.** Shows one I-V curve for a fresh and one for an exposed surface at 298 K, over about ± 24 mV (Fig. 9).

**What standard practice requires.** A bias range and feature size well above the thermal width of 3.5 kT = 90 meV at 298 K [C-004]; dI/dV, set-point tests and repeats (unverified judgement).

**Assessment.** Gap. The current rises about 20-fold between 8 and 20 mV, where the thermal limit is 3.2-fold. The curve cannot be a room-temperature density of states on the axis shown.

**Claims affected.** D-04 to D-08, D-11, E-04.

**What would close it.** Raw files with bias calibration, wide-range dI/dV, and low-temperature spectra.

## Topic 6: Scanning tunnelling topography

**What the paper does.** Quotes two RMS roughness values (Sec. IV.v).

**What standard practice requires.** Images, scan size, plane subtraction and spread over areas (unverified judgement).

**Assessment.** Gap. No image is shown.

**Claims affected.** D-01, D-02.

**What would close it.** The images and statistics.

## Topic 7: Controls and replication

**What the paper does.** Says the exposure cycle was repeated "several times" (p. 3) and that re-exfoliation restored metallic behaviour (p. 6).

**What standard practice requires.** Numbers of samples and the control data shown (C-CONTROLS, C-STATISTICS).

**Assessment.** Gap. Re-exfoliation is a good control, but its data are absent. There is no conventional crystal, no solvent-free flake, and no count of samples or curves. Air and beam exposures were done on different samples yet are combined in one conclusion.

**Claims affected.** B-11, B-13, D-05, D-08, D-10, E-01.

**What would close it.** The three controls named, with counts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Values beyond limits | departs | D-05, D-06, A-02; Topic 5 |
| P-2 | Uncertainties stated | departs | A-05, B-03, D-01, D-06 |
| P-3 | Numbers recomputed, composition | departs | A-04, A-05; Topic 1 |
| P-4 | Same XPS source and reference | departs | C-01, C-07; Topics 3, 4 |
| P-5 | Figures match the text | departs | B-07, B-08; Topic 3 |
| P-6 | Controls and tested alternatives | departs | B-11, B-13, D-08; Topic 7 |
| P-7 | Conventional crystal compared | departs | E-01, E-02, A-08 |
| P-8 | Electron dose recorded | departs | B-04, B-06; Topic 2 |
| P-9 | Patterns indexed and calibrated | departs | A-07, B-04, B-12 |
| P-10 | Lines correctly identified | departs | B-09, B-10, C-01; Topic 3 |
| P-11 | STM images, set point, dI/dV | departs | D-01, D-05; Topics 5, 6 |
| P-12 | Gap above thermal width | departs | D-05, D-06; Topic 5 |
| P-13 | Samples, areas, curves counted | departs | D-01, D-05, D-08; Topic 7 |
| P-14 | Samples described consistently | departs | A-02; "mono to few-layer" (p. 3) against "bulk" (p. 6) |
| P-15 | Conclusions match results | departs | B-13, D-05, D-12 |
| P-16 | Data and code available | departs | no availability statement in the paper |
| P-17 | Processing described | not enough detail to tell | XPS fits and false-colour SAED carry no parameters |
| P-18 | Separate panels differ | complies | Figs. 3-9: before and after panels show different data |
| P-19 | Scatter fits the measurement | complies | XPS scatter in Figs. 7, 8 looks natural; steps in Fig. 9 are treated in D-05 |
| P-20 | Calibration described | departs | A-05, A-07, C-07 |

## Effect on verdicts

No verdict changed.
