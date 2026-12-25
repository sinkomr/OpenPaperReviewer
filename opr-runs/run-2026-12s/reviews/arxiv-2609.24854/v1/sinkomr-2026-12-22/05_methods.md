# Methods deep-dive

## Topic 1: Temperature comparison across instruments

**What the paper does.** 16 K data are from a DA30L hemispherical analyser (samples cleaved at 16 K), 1.5 K data from an ARToF analyser (cleaved at 1.5 K) (Sec. 2; Figs. 3, 4). Intensities are in arbitrary units; the momentum cuts differ (kx = 0 and about 0.09 Å^-1).

**What standard practice requires.** A temperature dependence measured on one cleave and one instrument with fixed geometry, since intensity depends on geometry, matrix element and resolution as well as temperature [C-006].

**Assessment.** Gap. Temperature is confounded with analyser, cleave, momentum and possibly polarisation alignment.

**Claims affected.** C-02, C-03, C-06.

**What would close it.** A temperature series on one cleave.

## Topic 2: Resolution, Fermi cut-off and smoothing

**What the paper does.** States about 1 meV resolution; quotes EDC widths without fits; shows smooth 1.5 K curves (Fig. 4d,e).

**What standard practice requires.** A measured reference edge, and widths interpreted with the Fermi function and resolution [C-006].

**Assessment.** Gap. No reference edge; edges in Fig. 4d,e extend a few meV above EF; any smoothing is not described. The widths read from the image (about 5–10 meV) include the quoted 7.1 meV.

**Claims affected.** A-02, C-03, C-04.

**What would close it.** Gold edge at the same settings; smoothing parameters; lineshape fits.

## Topic 3: Extraction of band parameters

**What the paper does.** Quotes velocities, masses, FB positions, ranges and widths without fitting procedure or uncertainty (pp. 6–8).

**What standard practice requires.** MDC or EDC fits with uncertainties.

**Assessment.** Gap, mostly of disclosure: the masses reproduce from kF/vF and rough readings of the velocities agree within their precision.

**Claims affected.** B-04, B-06, B-07, E-03.

**What would close it.** Fitted dispersions and EF momentum profiles, with uncertainties.

## Topic 4: Flat features: second derivative, polarisation and momentum coverage

**What the paper does.** Shows intensity, second derivative and raw EDCs for FB1 and FB2 (Figs. 5, 6). Derivative parameters are not given. FB1 and FB2 are each shown with their own geometry; measurement temperature and bias are not stated.

**What standard practice requires.** Features confirmed in raw data, derivative settings stated (curvature or derivative methods change peak appearance [C-007]), and geometry dependence reported.

**Assessment.** Sound in showing raw EDCs, which makes FB1 and FB2 checkable. Gap in coverage: FB2 is shown in two cuts, and is not visible in the cuts of Fig. 5d, which use the other polarisation.

**Claims affected.** D-04, E-04, F-03.

**What would close it.** A -70 meV constant-energy map and all cuts in the Fig. 6 geometry; an overlay of FB1a on the Γ–Z band.

## Topic 5: Surface character and termination

**What the paper does.** Infers surface origin from the bulk gap and cites earlier work (p. 5).

**What standard practice requires.** kz dependence, or reliance on a study that has it.

**Assessment.** Sound by reliance on [18], which measured the photon-energy dependence [C-001]. Termination and number of cleaves are not discussed.

**Claims affected.** B-02.

**What would close it.** Statement of reproducibility over cleaves.

## Topic 6: Samples, replication and availability

**What the paper does.** Characterises crystals by transport and magnetisation (Fig. 1c). Gives no number of crystals or cleaves, no data or code statement.

**What standard practice requires.** Number of independent cleaves and a data statement.

**Assessment.** Sample characterisation is sound and shows the plateau in the material used. Gaps: replication and availability.

**Claims affected.** none directly.

**What would close it.** State cleaves reproduced; deposit data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Values agree across sections | complies | A-01, B-03 |
| P-3 | Derived numbers recompute | complies | A-03, B-07 |
| P-4 | Figures show what text says | departs | B-04, E-04 |
| P-5 | Comparisons hold other things fixed | departs | Topic 1; C-02, C-03 |
| P-6 | Ordinary alternatives tested | departs | Topic 1; D-04 |
| P-7 | Conclusions match results | departs | F-03, F-04 |
| P-8 | Second line of evidence | not enough detail to tell | F-03 |
| P-9 | Processing steps described | departs | Topics 2, 4 |
| P-10 | Features present in raw data | complies | D-01, E-01 |
| P-11 | Cleaves and reproducibility stated | departs | Topic 6 |
| P-12 | Choice of cuts disclosed | departs | E-04 |
| P-13 | Uncertainties and extraction method | departs | Topic 3 |
| P-14 | EF and resolution calibration shown | departs | Topic 2 |
| P-15 | Resolution and Fermi cut-off considered | departs | Topic 2; C-03 |
| P-16 | Surface character by kz dependence | complies | Topic 5; B-02 |
| P-17 | Flat feature in raw data and polarisations | departs | Topic 4; E-04 |

## Effect on verdicts

No verdict changed in this phase (D-04 was later changed in Phase 7; see the verification log).
