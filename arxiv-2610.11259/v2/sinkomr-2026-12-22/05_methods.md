# Phase 5: Methods deep-dive

## Topic 1: Critical-current measurement

**What the paper does.** Four-probe DC ramps of 20-30 s in liquid He, Keithley 2182A; 0.1 µV/cm (coil #1) and 1 µV/cm (coils #2, #3) (§5.2, §5.3). Full V-I curves for all three coils at selected fields (Figs. 1c, 2c,d, S2, S6, S7).

**What standard practice requires.** Stated criterion, repeated sweeps and an uncertainty; judgement, no source opened.

**Assessment.** Sound in showing raw transitions; gap in that no repeat, uncertainty, sweep order or field history is given. The criterion differs between coil #1 and coils #2/#3. History matters for this wire below about 400 Oe [C-003].

**Claims affected.** C-01, C-02, C-03.

**What would close it.** Three or more sweeps per point, alternated polarity, a stated ZFC or FC protocol, and Ic at two criteria.

## Topic 2: Field application and coil geometry

**What the paper does.** Hext "almost parallel" to the axis, measured by a Hall device (§5.3). Dimensions of the measured coils are not given; only the FEM geometry is (ID 2 mm, pitch 2.5 mm).

**What standard practice requires.** Calibrated field, alignment bound and sample dimensions; judgement.

**Assessment.** Gap. The large branch of coil #2 changes by about 6 A/Oe between 500 and 510 Oe, so field accuracy and alignment matter.

**Claims affected.** C-03, E-04.

**What would close it.** Coil dimensions, Hall calibration and an angle scan.

## Topic 3: Field model

**What the paper does.** COMSOL with ohmic current distribution, µr = 1e-5, evaluated at the inner wire edge (SI).

**What standard practice requires.** A model whose electrodynamics matches the material, checked in a limit; judgement.

**Assessment.** Gap. In Fig. S4e the 570 Oe edge contour crosses zero current near Hext = 565 Oe, i.e. no screening enhancement of the applied field. A reviewer calculation was run to see what screening would do:

- Nine or eight coaxial tori (major radius 1.825 mm, wire radius 0.825 mm, pitch 2.5 mm), helical pitch angle neglected.
- Surface current filaments on each torus, chosen so that the flux function is constant on each surface and each turn carries I. The surface H equals the surface current density.
- Check: one ring of 100 mm radius gives max |H|/Hext = 2.01 (cylinder value 2) and Ic0 = 223 A (Silsbee 2πaHc = 235 A).
- Result (8 turns, 100 filaments per turn): max |H|/Hext = 2.15-2.16; Ic0 = 64 A at Hc = 570 Oe; at zero current the surface stays below Hc only up to 570/2.16 ≈ 264 Oe; with a compensating current, only up to about 330 Oe (at 300 Oe, between 10 and 125 A); above that no current does.

Measured coils carry current to 550 Oe, so the wire cannot be in a fully screening state there; flux must penetrate. This model cannot describe the intermediate or mixed state and so does not predict the fall above 500 Oe.

**Claims affected.** D-01 (Partially Supported); C-06.

**What would close it.** A stated constitutive law with penetration, validated against straight-wire Ic(Hext) in transverse field.

## Topic 4: Controls

**What the paper does.** Zero-field symmetry, chirality reversal, separate lead taps on coil #1.

**What standard practice requires.** Null, reversal, and exclusion of lead and joint limits; judgement.

**Assessment.** Null and reversal are sound. Lead and joint taps are not reported for coils #2 and #3.

**Claims affected.** C-08.

**What would close it.** Taps across joints during the 480-550 Oe sweeps.

## Topic 5: Replication and comparison

**What the paper does.** One coil per configuration; comparison plot from ref. 1 plus ref. 32.

**What standard practice requires.** Replication and stated inclusion rules for a record claim; judgement.

**Assessment.** Gap. The two nominally similar coils agree to 500 Oe but differ in ΔIc by up to a factor of 2.4 above it; the comparison omits a self-field diode with similar η [C-002].

**Claims affected.** C-03, C-04, E-02.

**What would close it.** Several coils; a comparison table.

## Topic 6: Data availability

**What the paper does.** "Available from the corresponding author upon reasonable request"; no FEM file.

**What standard practice requires.** Deposited data (FAIR principles; card C-AVAILABILITY, source not opened).

**Assessment.** Gap, modest: the V-I plots carry most of the information.

**Claims affected.** none.

**What would close it.** Deposit V-I tables and the COMSOL model.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis availability | departs | Topic 6 |
| P-2 | uncertainties on headline values | departs | C-01, C-02; Topic 1 |
| P-3 | field calibration and alignment | not enough detail to tell | Topic 2 |
| P-4 | null and reversal controls | complies | A-01; Topic 4 |
| P-5 | ordinary alternatives tested | departs | B-03, C-08 |
| P-6 | criterion consistency and robustness | complies | C-01; Topic 1 |
| P-7 | evidence proportionate to claims | departs | E-02, E-04, E-05 |
| P-8 | text and figures agree | departs | C-03, C-06, C-07, E-07 |
| P-9 | number of devices and sweeps | departs | C-03, C-04; Topic 5 |
| P-10 | magnetic history | departs | Topic 1 |
| P-11 | leads and joints not limiting | not enough detail to tell | C-08; Topic 4 |
| P-12 | field model and screening | departs | D-01; Topic 3 |
| P-13 | model geometry equals measured | not enough detail to tell | Topic 2 |
| P-14 | alternating-current rectification | departs | E-04, E-05 |

## Effect on verdicts

No verdict changed.
