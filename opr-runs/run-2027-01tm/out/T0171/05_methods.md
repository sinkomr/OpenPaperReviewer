# Methods deep-dive

## Topic 1: Spherical neutron polarimetry

**What the paper does.** D3 with Cryopad at 2 K, ten reflections, three shown (Fig. 3b; p. 6).

**What standard practice requires.** Where a collinear structure with equivalent domains gives the same matrices, domain populations are unbalanced first, and rival models are fitted with a statistic [C-001].

**Assessment.** Sound: the ratio method removes the strong Eu absorption, and the measured Pyy, Pzz match in-plane moments quantitatively. Gap: no domain biasing, no rival model, no χ² or uncertainties, seven reflections not shown. The reflection (-1 -1 3/2) lies outside the (H,0,L) plane named in Methods (b vertical), so either the label or the description needs checking.

**Claims affected.** C-01 to C-05, C-08.

**What would close it.** SNP after field or strain cooling, all Pij tabulated, helix and collinear fits.

## Topic 2: Unpolarized neutron diffraction and peak fitting

**What the paper does.** D9 scans along (1,1,L); q1 Gaussian, q2 Lorentzian (Fig. 2d-g).

**What standard practice requires.** A stated line-shape model tied to resolution, checked against a nuclear reflection.

**Assessment.** Sound: hot neutrons, Er filter, raw scans with counting errors; two maxima are visible at 5 K. Gap: different shapes for q1 and q2 are not justified, which affects δ2 and relative weights at 2 K; no resolution width; one crystal; no test that both wavevectors share a volume. The beat period is miscalculated.

**Claims affected.** B-03 to B-07, C-07, C-09.

**What would close it.** Common line shape, nuclear-peak widths, fit parameters.

## Topic 3: Resonant soft x-ray scattering

**What the paper does.** Eu M5, π-σ', (0,0,L), 4-14 K (Fig. 4).

**What standard practice requires.** Reading second harmonics as moment distortion needs the rank-two resonant term excluded [C-008].

**Assessment.** Sound: independent confirmation of onset and half-integer position. Gap: peak width about 0.045 exceeds the q1-q2 separation; one energy and channel for 2q.

**Claims affected.** B-08 to B-11.

**What would close it.** Azimuthal and energy scans of 2q.

## Topic 4: ARPES and its comparison with DFT

**What the paper does.** 85 eV, horizontal polarization, 6-17 K; bands shifted 0.5 eV (Fig. 5).

**What standard practice requires.** kz of data and calculation stated and matched (judgement, not verified against a benchmark).

**Assessment.** Sound: three temperatures agree, consistent with an independent study [C-011]. Gap: kz scan not shown; inner Fermi momentum differs by a factor of about 1.8; shift quoted as 0.8 and 0.5 eV; no resolution figures.

**Claims affected.** D-01 to D-06.

**What would close it.** Overlay at matched kz; kz map.

## Topic 5: DFT and topology

**What the paper does.** PBE+U (5 eV), SOC, 9×9×7 mesh (p. 6).

**What standard practice requires.** Node positions and charges from a surface integral of Berry flux, with the protecting symmetry named [C-010, C-001].

**Assessment.** Sound for folding. Gap: no Chern-number method, no magnetic cell or moment description, no comparison of total energies between helix and collinear order, U justified only by an unsupplied supplement.

**Claims affected.** E-01 to E-05, F-01.

**What would close it.** Wilson loops, node table, total energies.

## Topic 6: Crystals and composition

**What the paper does.** Several crystals from one batch; lab x-ray check (p. 5).

**What standard practice requires.** Composition and lattice constants when sample dependence is invoked (judgement).

**Assessment.** Gap: no composition or lattice constants, although stoichiometry is offered to explain disagreement with other work and a 0.5 eV shift is needed. The magnetization crystal is given as 6.5 g, against 103 mg for neutron diffraction; probably a unit error (mg). Growth flux unclear. Eu is a very strong absorber, handled with hot neutrons.

**Claims affected.** A-01, A-02.

**What would close it.** EDS or refinement of occupancies; corrected masses.

## Topic 7: Availability

**What the paper does.** ILL DOIs for neutron data; Zenodo promised; no code (p. 6). The text lists "resistivity" data that the paper does not show.

**What standard practice requires.** Deposited data with identifiers.

**Assessment.** Partly sound: neutron data have DOIs. ARPES data and DFT inputs are not mentioned beyond "the rest of the data".

**Claims affected.** F-02.

**What would close it.** Deposit with DOI, DFT input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 1, 2, 5 |
| P-3 | Uncertainties carried through | departs | C-09; Topic 1 |
| P-4 | Control where effect absent | departs | C-01; D-02 |
| P-5 | Alternatives tested | departs | C-01, E-02 |
| P-6 | Processing described and robust | departs | Topics 2, 4 |
| P-7 | Independent lines of evidence | departs | C-01, E-02 |
| P-8 | Conclusions match results | departs | C-05, F-01 |
| P-9 | Same values everywhere | departs | D-03; Topic 6 |
| P-10 | Derived numbers recompute | departs | C-09 |
| P-11 | Figures show what text says | complies | B-01, D-02 |
| P-12 | Crystals per result stated | departs | Topic 6 |
| P-13 | Scatter fits measurement | complies | Topic 2 |
| P-14 | Helix separated from collinear domains | departs | C-01, C-03 |
| P-15 | All reflections and statistic | departs | C-02 |
| P-16 | Resonant tensor terms excluded | departs | B-10 |
| P-17 | Same volume for q1, q2 | departs | C-07 |
| P-18 | kz matched | not enough detail to tell | D-04 |
| P-19 | Node charge computed | departs | E-02 |

## Effect on verdicts

No verdict changed.
