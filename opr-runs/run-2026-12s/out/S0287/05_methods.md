# Methods deep-dive

## Topic 1: SANS geometry and sample

**What the paper does.** One 6.7 × 5.7 × 0.6 mm crystal, beam ∥ b, λ ≈ 11 Å, about 18 m (p. 3).

**What standard practice requires.** Stated crystal axes on the detector, field direction relative to the beam, and, for a lattice search, the beam along the expected tube axis with rocking scans (unverified as to source [C-001]).

**Assessment.** Gap. Which detector axis is c is not stated. No rocking or rotation scan is reported. The beam is perpendicular to the tube axis of any lattice stabilized along c. If c is the 0.6 mm thickness (inferred from Fig. 1b), the beam crosses 5.7 mm or more of an edge-on plate; no transmission measurement or correction is reported.

**Claims affected.** F-02, E-04, D-01.

**What would close it.** Axis labels, sample photograph in the beam, transmission values, a beam ∥ c measurement.

## Topic 2: Intensity integration and d

**What the paper does.** Sums background-subtracted counts over sectors; d from the intensity-weighted mean |q| (Eqs. 1, 2).

**What standard practice requires.** Signed sums with counting errors, so that no-signal data give zero.

**Assessment.** Gap. The supplement violates linearity, and the plotted values of Figs. 2-4, SM2 and SM3 are reproduced by keeping only positive pixels (A-04; the 400 K panels are not reproduced). This adds an offset of about 4.5-8.6 ×10^3 to I in the noise-dominated data, compresses contrast ratios (345 K suppression plotted as 2.0 times, about 4 times in signed sums) and makes d in the off-signal regions a property of noise and ROI. SM1's radial-range test shifts d by up to about 200 Å. Sound: the sector definitions are tabulated (Table S1) and the rotation and width tests leave I(H) unchanged.

**Claims affected.** A-04, B-02, C-02, B-03.

**What would close it.** Reduction script; signed I(q) profiles.

## Topic 3: Low-Q limit and beamstop

**What the paper does.** Masks the beamstop; the supplement says the distribution is truncated by it (p. 13).

**What standard practice requires.** Feature position clear of the mask and resolution.

**Assessment.** Gap. From the image pixels (upper-bound estimate, since near-zero data look like masked ones) the blank square reaches about 1.1-1.7 ×10^-3 Å^-1 in Figs. 2-3 and about 0.8-1.4 ×10^-3 in Figs. 4-5. ROI inner radii are 0.5-1 ×10^-3. The lobes sit on or within about a pixel of the mask edge. No peak is resolved in any scan. The blank region differs between data sets, so the Fig. 4a bars near |Qy| = 0.0012-0.0015 could be partly hidden in Fig. 2a at 310 K.

**Claims affected.** D-01, D-05, B-04, E-04.

**What would close it.** Lower-Q data (longer distance, longer wavelength, VSANS or USANS).

## Topic 4: Field comparison and demagnetization

**What the paper does.** Compares scans in applied field.

**What standard practice requires.** Internal field, or the shape factor stated.

**Assessment.** Gap. Rectangular-prism (Aharoni formula, recalled, not checked against a source) factors for 6.7 × 5.7 × 0.6 mm are 0.81 through the thickness and 0.09-0.10 in plane; with 4πM ≈ 2.6 kG this is about 2.1 kOe against 0.25 kOe, if the thickness is along c.

**Claims affected.** E-01; strengthens C-03.

**What would close it.** Replot against internal field; state the orientation of the plate.

## Topic 5: Backgrounds and controls

**What the paper does.** Subtracts a paramagnetic-state pattern (440 K for Fig. 2, 455 K elsewhere); repeats field scans with same-temperature high-field references (SM2-SM4).

**Assessment.** Largely sound. Both backgrounds are above TC = 423 K [C-007], and the high-field-reference maps confirm the field dependence at 310 and 345 K without the thermal background. Gaps: the reason for two background temperatures is not given; field history and measurement order are not stated; the 400 K "control" excludes a sample-independent pattern but not mask shaping of the line (D-05).

**Claims affected.** C-01, C-06, D-05, D-07.

**What would close it.** State history and order; a paramagnetic-state field scan.

## Topic 6: Replication, uncertainties and availability

**What the paper does.** One crystal, one pass per scan; error bars on d without definition; none visible on I in most panels. Data on request; no code.

**Assessment.** Gap, mostly affecting quantitative statements. Qualitative trends are large against point-to-point scatter.

**Claims affected.** B-03, C-02.

**What would close it.** Define errors; deposit reduced 2D data and script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis accessible | departs | Topic 6 |
| P-2 | Uncertainties with origin | departs | Topic 6 |
| P-3 | Control with effect absent | not enough detail to tell | Topic 5; D-05 |
| P-4 | Alternatives tested | departs | C-02, E-01, E-04 |
| P-5 | Processing described and matches | departs | Topic 2; A-04 |
| P-6 | Robust to processing choices | complies for sector choice, departs for summing rule and inner radius | Topic 2 |
| P-7 | Conclusions match results | departs | F-02, E-04 |
| P-8 | Values agree and recompute | departs | A-04, B-04, D-03 |
| P-9 | Separate panels, separate data | complies (no repeated map noticed by eye; not tested numerically) | all figures |
| P-10 | Replication and scatter | not enough detail to tell | Topic 6 |
| P-11 | Geometry can show lattice; rocking | departs | F-02 |
| P-12 | Signal clear of beamstop | departs | Topic 3 |
| P-13 | Demagnetization considered | departs | Topic 4 |
| P-14 | Signed, unbiased integral | departs | Topic 2 |
| P-15 | Field and temperature history | departs | Topics 1, 5 |

## Effect on verdicts

No verdict changed.
