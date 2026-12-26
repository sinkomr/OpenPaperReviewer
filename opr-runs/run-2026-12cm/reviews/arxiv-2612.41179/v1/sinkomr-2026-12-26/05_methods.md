# Methods deep-dive

## Topic 1: Simulated pressure and flow

**What the paper does.** Adiabatic, compressible, laminar COMSOL model with no-slip walls and boundary conditions from supply pressure, flow and chamber pressure (pp. 9-10, 19-21; Figs. 2, S6, S7).

**What standard practice requires.** Stated geometry, boundary values, mesh convergence, and a check on the continuum assumption (reviewer's judgement, unverified against a benchmark).

**Assessment.** Sound in outline: the sample pressure agrees in order of magnitude with a choked-orifice estimate, which is only a lower bound (B-02). Gap: no mesh study, line dimensions for Eq. 1, channel-height measurement or slip discussion.

**Claims affected.** B-02, B-04, C-05.

**What would close it.** A convergence test, a channel-height sweep around the measured value, and the line lengths and radii.

## Topic 2: Experimental constraint on sample pressure

**What the paper does.** Matches flow control to pressure control through chamber pressure (Fig. 3a) and heater response (Fig. 3b), then takes the sample pressure as 0.9 of supply pressure (pp. 11-12).

**What standard practice requires.** An observable tied to pressure at the sample position, or a correction from the measured point to the sample; open-cell reports quote sample and column pressure separately [C-005].

**Assessment.** Gap, and the main one. Both matchings give supply-side equivalences. The 0.9 factor is the delivery-line loss to the cell entrance (SI text). The paper's simulations put the entrance near 9 kPa and the sample near 2 kPa at 1 sccm (Figs. 2b, S12). The heater method is sound as a flow-state comparison; its static calibration saturates above a few kPa (Fig. S9c).

**Claims affected.** C-03 to C-08, C-10.

**What would close it.** Report simulated inlet and sample pressures against measured supply pressure; validate the gradient, for example with chips of two channel heights or orifice sizes.

## Topic 3: Temperature under gas flow

**What the paper does.** Calibrates heaters with vendor software at the working flow or pressure (p. 19); argues from an adiabatic simulation that the gas changes the sample temperature by only a few kelvin (p. 11).

**What standard practice requires.** A stated sample-temperature uncertainty under each gas condition (reviewer's judgement, unverified against a benchmark).

**Assessment.** Gap. No calibration accuracy; two different heater chip types are compared; heater power triples between 0.1 and 3 sccm (Fig. S9e). The axis "dP/dT (W/K)" in Figs. 3b and S9 should evidently read mW/K (13 mW over about 175 K is 0.075 mW/K).

**Claims affected.** B-07, B-08, E-04, E-13.

**What would close it.** In situ temperature verification under flow and one chip type for both configurations.

## Topic 4: Open-cell versus semi-open comparison

**What the paper does.** Same MFC flow (1 sccm) into two holders (pp. 6, 14-15, 18).

**What standard practice requires.** Matched chip, temperature programme, time and dose, and a beam-off control; reference 43 blanked the beam between images [C-001].

**Assessment.** Gap. Chips (HTN 0101H, HTN-0203-25) and holders differ; no ramp or hold times; no particle or run counts; no beam control; H2 partial pressure about 0.1 Pa against about 100 Pa. The large contrast in terrace temperature is still worth reporting.

**Claims affected.** E-01, E-03, E-04, E-06, E-07, E-09, E-13, E-14, E-15.

**What would close it.** Matched runs with replicates, initial-state images and beam-off areas.

## Topic 5: Phase identification

**What the paper does.** Local FFT on one region each at 900 °C (open cell) and 500 °C O2 (semi-open) (Figs. S10, S11).

**What standard practice requires.** Indexing of all reflections and phase data for each named product; reference 43 indexed successive products in situ [C-001].

**Assessment.** Gap. FFT assignments are plausible but partial; none exists for the "metallic Fe" of Fig. 4b or the islands labelled "hematite".

**Claims affected.** E-02, E-05, E-11, E-12.

**What would close it.** SAED, nanobeam diffraction or EELS on the labelled features.

## Topic 6: Data, statistics and availability

**What the paper does.** No uncertainties on pressures or temperatures, no replicate counts, no data or code statement, no simulation files.

**What standard practice requires.** Uncertainties on headline quantities and access to model files (reviewer's judgement).

**Assessment.** Gap. Fig. 3a has four supply-pressure points with visible scatter.

**Claims affected.** C-02, C-05.

**What would close it.** Error bars, repeat counts, deposit of the COMSOL model and raw image series.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplements | departs | Topic 6 |
| P-2 | Uncertainty and calibration | departs | Topics 2, 3, 6 |
| P-3 | Controls isolating pressure | departs | Topic 4 |
| P-4 | Processing steps stated | not enough detail to tell | Topic 5; fits in Fig. 3 are stated |
| P-5 | Evidence against claim strength | departs | claims C-07, E-15, F-03 |
| P-6 | Consistency across text and figures | departs | claims B-06, C-06, E-13 |
| P-7 | Replicates and counts | departs | Topic 4 |
| P-8 | Sample-position pressure measured | departs | Topic 2 |
| P-9 | Choked-orifice cross-check | complies | claim B-02 |
| P-10 | Beam effects excluded | departs | Topic 4 |
| P-11 | Phases identified per product | departs | Topic 5 |
| P-12 | Like-for-like partial pressure | departs | claims E-06, E-15 |

## Effect on verdicts

No verdict changed.
