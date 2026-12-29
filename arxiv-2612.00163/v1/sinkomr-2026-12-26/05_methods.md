# Methods deep-dive

## Topic 1: STM angle measurement

**What the paper does.** Manual edge fits and lattice line fits/FFT on consecutive images with one calibration; integer-degree readout; repeatability 0.39° (SI S3, S5).

**What standard practice requires.** A stated way of obtaining each direction and its uncertainty.

**Assessment.** Sound for the question asked (0° against 12° or 21°): common calibration cancels in the difference, and repeat readings give the spread. Gap: 29 retained directions come from the graphene–graphene moiré by an undescribed route [C-002]; no calibration uncertainty.

**Claims affected.** A-07.

**What would close it.** Describe the moiré route and its error.

## Topic 2: Selection and exclusion

**What the paper does.** 45 of 284 readings excluded with stated reasons (SI S5).

**What standard practice requires.** Rules fixed in advance or fully disclosed, with their effect on the result.

**Assessment.** Reasons and counts are disclosed and each is physical. The excluded angles (up to 7°) and their effect on "all within 1°" are not given [C-002].

**Claims affected.** A-02.

**What would close it.** Show excluded readings in Fig. 1d or S6.

## Topic 3: Manipulation as a probe

**What the paper does.** Pushes islands with the feedback loop open and images before and after.

**What standard practice requires.** A friction inference has to account for the motion during which it acts; translation changes the friction torque [C-001].

**Assessment.** Sound as a test of which orientation is selected, with a within-domain control. Gap as a friction measurement: no force, no trajectory, no release at rest.

**Claims affected.** D-03, D-04.

**What would close it.** Rest-release or lateral-force measurements.

## Topic 4: MD design and sampling

**What the paper does.** Fixed-angle runs with anneal and quench, three sizes, kinetic-energy correction of totals, restraint control, five-run dynamics.

**What standard practice requires.** Energy differences above their sampling error, size checks, a control that isolates the channel, and some test of force-field sensitivity.

**Assessment.** Sampling is good for the free runs: errors of about 5 meV against 0.58 eV, three sizes agree. The restrained System 1 points scatter by about 0.05 eV, more than their quoted errors. The restraint control is informative but incomplete at 100 N/m. One Lennard-Jones C–Pb potential; no DFT check.

**Claims affected.** C-04, C-05; caveat on C-01, C-03.

**What would close it.** Frozen-z runs; a second C–Pb interaction.

## Topic 5: Continuum model

**What the paper does.** Linear plate on a foundation (SI S16).

**What standard practice requires.** Derivation, and comparison with the data it is said to reproduce.

**Assessment.** Derivation and q(θ) dependence check out. The absolute depth is low by several times (stated). The k dependence matches Fig. 3f only in being monotonic.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Overlay model and simulation against k.

## Topic 6: Availability and consistency

**What the paper does.** Deposits angle tables, inputs, energies, trajectories and scripts [C-002].

**Assessment.** Sound and useful: the headline statistics, crossing fit and energy profiles could be checked from it. No raw STM images were in the file list.

**Claims affected.** none.

**What would close it.** Deposit raw STM files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | complies | Topic 6 |
| P-2 | uncertainties carried through | departs | D-04 |
| P-3 | angle calibration described | not enough detail to tell | Topic 1 |
| P-4 | control without the effect | departs | C-04 |
| P-5 | exclusions and blinding disclosed | departs | A-02; Topic 2 |
| P-6 | processing and raw data | not enough detail to tell | A-07; Topic 6 |
| P-7 | conclusions match results | departs | C-05, F-05 |
| P-8 | independent lines of evidence | complies | A-01, B-02 |
| P-9 | agreement of text and data | departs | E-02, A-05 |
| P-10 | unit of replication | departs | A-06 (77 K); complies elsewhere |
| P-11 | lattice direction method | departs | A-07 |
| P-12 | sliding–rotation coupling | departs | D-03 |
| P-13 | sampling error and size | complies | C-01, C-02 |
| P-14 | force-field sensitivity | departs | C-01; Topic 4 |

## Effect on verdicts

No verdict changed.
