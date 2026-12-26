# Phase 5: Methods

## Topic 1: Infrared thermometry and emissivity

**What the paper does.** Graphite coating, ε = 0.95 chosen against PT100 readings (Figs. 4, 5); PTFE tape ε = 0.97 for the iris (p. 10).

**What standard practice requires.** In-situ emissivity calibration against contact sensors with stated uncertainty (unverified judgement).

**Assessment.** Sound for temperature differences: coating, an in-situ reference and a ±0.03 sensitivity (about 3 percent of the rise) are shown. Gaps: the Fig. 4 reference is evidently the ε = 0.95 IR value rather than PT100; the tape calibration shows no data; the caption and text do not give the PT100 uncertainty budget.

**Claims affected.** A-06, A-07, D-09.

**What would close it.** Plot IR minus PT100 for each ε, and tabulate the tape calibration.

## Topic 2: Power balance and coupling

**What the paper does.** Forward and reflected power from the amplifier, one power meter, other ports from S-parameter ratios (pp. 5, 7).

**What standard practice requires.** Separate dissipation from reflection and transmission, with a component uncertainty budget (unverified judgement).

**Assessment.** The balance is a sound design and the cable loss is measured. Gaps: ±7.5 W is assigned rather than composed; the drive frequency setting and tracking are not described, although earlier work by this route needed retuning [C-003]; the π run had the pickup unconnected, and whether it radiated is not discussed. P_diss includes losses in couplers, antennas and feedthroughs, not only the cell walls.

**Claims affected.** A-09, B-05, B-06.

**What would close it.** A budget table, the frequency-control method, and a coupler temperature.

## Topic 3: Sampling of the surface

**What the paper does.** Camera on part of the surface, extended by an 80° rotation; nine equator profiles; one contour line; seven iris points; 11 PT100s.

**What standard practice requires.** A spread quoted for a whole surface states what surface was sampled (unverified judgement).

**Assessment.** The imaging resolves narrow iris peaks well. Gaps: beam pipes are dropped from the contour spread without saying so; only Li6–Li9 are tabulated; the back-side PT100 data, which could test the unseen half, are not reported; 13.6 K adds offsets from different lines, modes and runs.

**Claims affected.** C-07, D-02, D-03, D-04.

**What would close it.** Full-circumference maps or the PT100 records, and a stated region of interest.

## Topic 4: Replication, controls and uncertainty

**What the paper does.** One cavity, one run shown per mode, always fed from HOM (R).

**What standard practice requires.** A repeat run, or a port swap, to separate cavity from setup asymmetry (unverified judgement).

**Assessment.** Gap: ΔT values carry no uncertainty and no repeat is reported. The rotary switch already allows feeding HOM (L).

**Claims affected.** D-08, E-05.

**What would close it.** One π run fed from HOM (L) and one repeat.

## Topic 5: Transfer from air to vacuum (heat balance)

**What the paper does.** States that gradients depend mainly on conductivity and deposition (abstract); says transferability is not demonstrated (p. 11).

**What standard practice requires.** A heat balance comparing conduction with surface loss on each length scale.

**Assessment.** Gap. Reviewer's calculation. For steady conduction on a thin wall with surface loss, k t ∇²T − h (T − T_air) + p = 0 [W/m²]. A sinusoidal source p cos(qx) gives amplitude ΔT = p / (k t q² + h). Removing h multiplies the amplitude by 1 + h/(k t q²).

Inputs: k ≈ 54 W/(m K) (recalled, not checked), t = 2.8 mm [C-002], so k t ≈ 0.15 W/K. h ≈ P/(A ΔT_ss) with P = 140 W, outer area A ≈ 1 m² (rough estimate), steady rise ≈ 18 K, giving h ≈ 8 W/(m² K) (plausible range 5 to 12).

| Structure | q (1/m) | k t q² (W/m²K) | factor 1 + h/(k t q²) at h = 5, 8, 12 |
|---|---|---|---|
| iris to equator (period about 0.19 m) | 33 | 164 | 1.03, 1.05, 1.07 |
| azimuthal cos 2φ at the equator, R = 0.103 m | 19 | 57 | 1.09, 1.14, 1.21 |
| end to centre along the contour (period about 1.8 m) | 3.5 | 1.8 | 3.8, 5.4, 7.7 |

So local gradients should carry over within tens of percent or better. A structure with a two-cell period (q ≈ 17 1/m, k t q² ≈ 41) gains about 1.2. The end-to-centre pattern need not carry over: it depends on h and on where heat leaves at the ends. The factors are upper bounds, for h going to zero and no end sinks; with h_vac ≈ 3 W/(m² K) the end-to-centre factor is about 2. A 20 min run is also short against metre-scale conduction (L²/α with L = 0.5 m and α ≈ 2.4e-5 m²/s is about 10⁴ s), so the measured long-range pattern is mostly the local deposition divided by heat capacity. The conclusion would be falsified by a vacuum run whose end-to-centre differences match the in-air ones.

**Claims affected.** E-01, E-02, D-03.

**What would close it.** A vacuum run with the 11 PT100s, or a thermal model with both boundary conditions.

## Topic 6: Availability and consistency

**What the paper does.** No data or code statement. The listing abstract differs from the PDF abstract.

**What standard practice requires.** Data for the main results available or a reason given.

**Assessment.** Gap: thermograms and power logs are not offered. Slips: lens "10 cm" (p. 2); CST results cited as Fig. 9 instead of Fig. 7 (pp. 6, 9); Fig. 17 calls its line Li1.

**Claims affected.** A-01.

**What would close it.** Deposit the CSV exports and correct the slips.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties stated and carried | departs | A-09; Topic 4 |
| P-3 | calibration described | departs | A-06; Topic 1 |
| P-4 | setup-effect controls | departs | E-05; Topic 4 |
| P-5 | processing steps described | departs | A-08, D-02 |
| P-6 | conclusions match results | departs | B-06, D-04 |
| P-7 | values agree across sections | departs | D-04, Topic 6 |
| P-8 | derived numbers recompute | departs | D-02; sums in D-03 agree |
| P-9 | number of runs | departs | Topic 4 |
| P-10 | emissivity measured in situ | complies | Topic 1 |
| P-11 | sampling consistent with optics | departs | A-01, A-02 |
| P-12 | power paths separated | complies | Topic 2 |
| P-13 | frequency tracking described | departs | Topic 2 |
| P-14 | coupling agrees with independent work | complies | B-01 |
| P-15 | air-to-vacuum heat balance | departs | E-01; Topic 5 |

## Effect on verdicts

No verdict changed.
