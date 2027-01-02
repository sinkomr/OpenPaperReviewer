# Phase 5: Methods deep-dive

## Topic 1: Crystals and characterization

**What the paper does.** Horizontal Sn-flux growth; XRD and EDS described (pp. 3–4).

**What standard practice requires.** Show the characterization for the crystals measured.

**Assessment.** Gap: no characterization data; no residual resistivity ratio. The growth itself is sound and the crystals give clear oscillations.

**Claims affected.** A-01, A-02

**What would close it.** Diffraction, composition and resistivity data.

## Topic 2: Heat capacity and torque through the transition

**What the paper does.** 2τ and large-pulse heat capacity; torque against temperature (Fig. 1).

**What standard practice requires.** Rate or pulse-size dependence before reading hysteresis as first order [C-001].

**Assessment.** Sound for the transition temperature, with two independent probes. Gap: sweep rates not given.

**Claims affected.** A-03, A-04, A-05

**What would close it.** Sweep rates and an empty-cantilever run.

## Topic 3: Torque and VSM spectra

**What the paper does.** Second-order background, FFT over 2–14 T and 8–14 T, pseudo-Voigt fits (pp. 4–6).

**What standard practice requires.** Stated windows for every spectrum and a check of window dependence.

**Assessment.** Two dominant peaks are robust across torque and VSM. Gap: an unexplained 40–50 T peak; θ = 0 torque is weak and differs from VSM; azimuth not stated.

**Claims affected.** B-02 to B-08

**What would close it.** Window and background variation; state the azimuth.

## Topic 4: Angle dependence and pocket shape

**What the paper does.** One-pocket ellipsoid formula for each frequency (p. 5).

**What standard practice requires.** Compare with warped-cylinder and multi-pocket models; check masses against areas.

**Assessment.** Gap: printed α parameters differ from the plotted curve; β mass ratio opposes the area ratio; only one rotation plane.

**Claims affected.** B-06, B-07, F-07

**What would close it.** Two azimuths, mass at intermediate angles.

## Topic 5: LK masses and Dingle temperatures

**What the paper does.** Temperature fits at an average window field; Dingle fits at 2 K (pp. 6–7).

**What standard practice requires.** State the inverse-field average used [C-004]; propagate mass errors into TD.

**Assessment.** Masses are plausible; windows unstated; TD and several Table I uncertainties too small.

**Claims affected.** C-01, C-03, C-04, C-05

**What would close it.** Windows, Dingle plots, recomputed table.

## Topic 6: Landau-fan phase analysis

**What the paper does.** Band-pass filtering, extrema indexed, linear fits with free slope (p. 8, Fig. 8).

**What standard practice requires.** Index derived from the measured quantity and applied alike [C-003]; care with which extremum is indexed [C-005].

**Assessment.** Gap: α and β indexed oppositely; α follows a rule that contradicts the paper’s own M_osc. This decides the topological claim.

**Claims affected.** D-01 to D-06

**What would close it.** Refit both bands with one rule, or fit the unfiltered data with a two-band LK expression.

## Topic 7: DFT and frequency extraction

**What the paper does.** Pristine PBE calculation, SKEAF, rigid ±20 meV shifts (pp. 4, 8–9).

**What standard practice requires.** Compare the measured phase; explore realistic EF and structure uncertainty.

**Assessment.** Bands and DOS are consistent with ARPES [C-006]. Gap: no CDW-phase calculation; several text statements disagree with the figures (E-03, E-06). The methods cite both the PBE and PBEsol papers, so the functional used for relaxation is unclear.

**Claims affected.** E-01 to E-10

**What would close it.** CDW-phase calculation; state the functional.

## Topic 8: Availability

**What the paper does.** Data on request; no code statement (p. 11).

**What standard practice requires.** Deposit data behind the main results.

**Assessment.** Gap: Berry-phase analysis cannot be reproduced from deposited data.

**Claims affected.** D-04, C-04

**What would close it.** Deposit M(H) and τ(H) files and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 8 |
| P-2 | Analysis steps repeatable | departs | C-01, C-03 |
| P-3 | Uncertainties propagated | departs | C-04, B-03 |
| P-4 | Controls for artefacts | departs | A-04, A-05 |
| P-5 | Alternatives tested | departs | B-06, E-09 |
| P-6 | Window and background robustness | not enough detail to tell | B-08 |
| P-7 | Evidence proportionate | departs | D-04, D-05 |
| P-8 | Values consistent | departs | B-03, B-05, E-03 |
| P-9 | Derived numbers recompute | departs | B-07, C-04, D-02 |
| P-10 | Separate panels, separate data | complies | Figs. 5, 6 traces differ; Topic 2 |
| P-11 | Samples behind results | departs | B-04, C-05 |
| P-12 | One index convention | departs | D-01 |
| P-13 | Topology robust to δ, spin | departs | D-04 |
| P-14 | One pocket shape | departs | B-06 |
| P-15 | Window field stated | departs | C-01 |
| P-16 | DFT of measured phase | departs | E-09 |

## Effect on verdicts

No verdict changed.

A note on P-10: the heat-capacity curve was compared by eye with Fig. 3(b) of [C-001]; the two differ in peak temperature, height and background.
