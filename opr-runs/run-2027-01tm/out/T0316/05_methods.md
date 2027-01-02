# Phase 5: Methods deep-dive

## Topic 1: Switching-current determination and the size of the diode signal

**What the paper does.** Ic is taken as the switching current on sweeps outward from zero, positive then negative, with a lock-in AC current of 1–10 nA added (Methods, p. 9). ΔIc at nv ≠ 0 is a few to tens of nA (ED Fig. 3d,g).

**What standard practice requires.** A stated voltage or dV/dI criterion, current step and sweep rate, and some measure of the spread of switching currents, which is stochastic [C-014].

**Assessment.** Gap. None of these is stated. The AC excitation is comparable to ΔIc in the circular device. The agreement of independent field cools within each vortex plateau (Fig. 2, ED Fig. 3) shows the sign is reproducible; |η| and the high-nv behaviour are less secure.

**Claims affected.** C-04, C-06, C-09.

**What would close it.** State the criterion and step; show raw I–V at several nv of both parities and switching histograms; repeat one plateau with smaller excitation and with reversed sweep order.

## Topic 2: Field cooling and vortex number

**What the paper does.** Every field point is cooled from above Tc of Nb; vortex entry is tracked by resistance jumps; the period is compared with the geometric area for three devices (SI IV).

**What standard practice requires.** Unverified judgement: a fixed vortex number per plateau and a zero-field reference.

**Assessment.** Sound. The periodicity with one λeff across three sizes is good evidence that nv is what the paper says. Remanent field is not discussed; the antisymmetry of η about B = 0 (Fig. 2e) argues it is small.

**Claims affected.** B-04, C-05.

**What would close it.** A statement of the magnet zero calibration.

## Topic 3: Controls

**What the paper does.** One graphene Corbino junction with an extensive gate and temperature scan, and one linear 3DTI junction (Fig. 4, ED Fig. 4).

**What standard practice requires.** A control differing in the one variable it is meant to isolate.

**Assessment.** The nulls are well documented; the isolation is a gap (superconductor, contacts, length, size, protocol all change).

**Claims affected.** E-02, E-04, E-05.

**What would close it.** A non-topological Corbino junction of matched geometry and contacts; more linear devices measured with the same field-cooling protocol.

## Topic 4: Model and its comparison with data

**What the paper does.** Fig. 3 and SI V.

**What standard practice requires.** Hamiltonians, parameters, sign conventions and the impurity stated; the comparison made in one convention.

**Assessment.** Gap. The trivial model is not defined; Δ′ and impurity size for Fig. 3 are not given; the main text writes a continuum model while SI V describes a four-ring ladder; plotted polarity is opposite to the circular-device data; ref. [28]'s preprint assigns the boundary conditions differently [C-002]. A later preprint finds trivial models with the same parity dependence [C-001].

**Claims affected.** D-04, D-05, D-06, D-07.

**What would close it.** Release of code and parameters for both models.

## Topic 5: Replication, uncertainty and data availability

**What the paper does.** One circular, one square, one graphene, one linear device (and one larger square for periodicity). Standard deviations within plateaus in ED Fig. 3a,b only. Data "presented in the Article, Extended Data, and Supplementary Information"; further data on request; no code statement.

**What standard practice requires.** Numbers of devices and cool-downs; uncertainties on headline quantities; deposited raw data.

**Assessment.** Gap in disclosure. It does not by itself overturn the observation, which has two devices and many field cools.

**Claims affected.** C-04, C-10.

**What would close it.** State device and cool-down counts; deposit I–V data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 5 |
| P-2 | Code and analysis described | departs | Topics 4, 5 |
| P-3 | Uncertainties on headline quantities | departs | Topic 5; C-04, C-06 |
| P-4 | Current and field calibration | not enough detail to tell | Topic 2 |
| P-5 | Controls show absence | complies | E-01, E-03, E-06 |
| P-6 | Protection against expectation | not enough detail to tell | Topic 1 |
| P-7 | Alternatives tested by measurement | departs | C-02, E-02, F-01 |
| P-8 | Processing steps described | departs | Topic 1 |
| P-9 | Unprocessed data shown | complies | Fig. 2a,b maps |
| P-10 | Robust to processing choices | not enough detail to tell | Topic 1 |
| P-11 | Evidence proportionate | departs | F-01, F-02, D-07 |
| P-12 | Independent lines of evidence | departs | F-01 (DC transport only) |
| P-13 | Conclusions match results | departs | E-05, F-03 |
| P-14 | Values within limits | complies | ED Table 1 |
| P-15 | Same samples and values | departs | the introduction speaks of a series of controls, one device of each kind is shown; [28] and text differ on boundary conditions; otherwise consistent |
| P-16 | Derived numbers recompute | complies | A-05, A-06, B-04 |
| P-17 | Figures and labels | departs | C-08 |
| P-18 | Separate data in separate panels | complies | Fig. 2, ED Fig. 3 (shared data stated) |
| P-19 | Device and sweep counts | departs | Topic 5; C-10 |
| P-20 | Effect sizes with uncertainties | not enough detail to tell | C-06 |
| P-21 | Ranges and selection disclosed | complies | p. 4 states where it fails |
| P-22 | Scatter consistent with measurement | not enough detail to tell | C-09 |
| P-23 | Switching criterion and statistics | departs | Topic 1 |
| P-24 | ΔIc against step and excitation | departs | Topic 1 |
| P-25 | Trivial route excluded | departs | D-06, D-07, F-01 |
| P-26 | Harmonics and node lifting separated from inhomogeneity | complies | B-07, E-07 |
| P-27 | Model reproducible | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
