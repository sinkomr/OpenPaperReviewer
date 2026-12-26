# Phase 5: Methods deep-dive

## Topic 1: Ion irradiation and ion range

**What the paper does.** 350 keV Ar+, normal incidence, 0.5 uA/cm^2, 1e15-1e17 cm^-2; states the ions "fully traverse the Nb film" (Sec. II).

**What standard practice requires.** A range and damage profile, normally from SRIM [C-011].

**Assessment.** Gap. No profile is given. Reviewer's check: a binary-collision Monte Carlo (ZBL universal screened Coulomb potential; impact parameter uniform in a disc of area n^(-2/3); free path n^(-1/3); Lindhard-Scharff electronic stopping S_e = k_e sqrt(E); amorphous target n = 8.57/92.906 x 6.022e23 = 5.55e22 cm^-3; 4000 ions, followed to 100 eV).

| electronic stopping scale | mean depth (nm) | straggle (nm) | fraction stopping < 165 nm | < 180 nm |
|---|---|---|---|---|
| 0.8 | 181 | 76 | 0.42 | 0.49 |
| 1.0 | 169 | 68 | 0.47 | 0.54 |
| 1.2 | 158 | 62 | 0.53 | 0.63 |
| 1.5 | 144 | 54 | 0.63 | 0.73 |

Validation: the same code gives 116 nm and 230 nm for 100 and 200 keV Ar in Si, about 15 % above values recalled (not verified) from standard tables. Not modelled: channelling, sputtering, dose-dependent change. This is the reviewer's calculation, not SRIM, and should be replaced by SRIM or a measured profile. Film damage by Ar retention and sputter thinning at 1e17 cm^-2 (about 18 nm for an assumed sputter yield of 1, an order-of-magnitude estimate) are both unaddressed.

**Claims affected.** A-02, C-01, C-03, E-01.

**What would close it.** SRIM profile; SIMS or RBS; thickness after irradiation.

## Topic 2: DC magnetometry and threshold mapping

**What the paper does.** Zero-field-cooled m(H); thresholds read where jumps begin and end (Figs. 4, 5, 7-9).

**What standard practice requires.** A stated criterion and field step, on virgin branches at least [C-007]; return branches where "complete" suppression is claimed.

**Assessment.** Sound in showing dense, well-resolved jumps and clear disappearance of them; the systematic trend with fluence is convincing. Gaps: no jump criterion or field steps (except 0.2 Oe for the histogram), no uncertainties on thresholds, return branch only at 3.5 K.

**Claims affected.** B-02, B-04, C-01, D-03.

**What would close it.** Full loops at 2 K, stated criterion and steps, repeats.

## Topic 3: Jump-size statistics

**What the paper does.** Histogram of jumps, 400-600 Oe, 3.0 K (Fig. 4c).

**What standard practice requires.** Totals, a location and width of each distribution, and the detection criterion.

**Assessment.** Gap. The text's description disagrees in part with the plotted counts (B-09, B-11, B-12). Measured counts and moments:

| sample | total | mean (1e-4 emu) | std (1e-4 emu) |
|---|---|---|---|
| Nb | 144 | 3.24 | 1.89 |
| Nb/Cu | 123 | 3.24 | 1.42 |
| Nb/Ag | 147 | 3.22 | 1.89 |
| Nb/Au | 145 | 3.03 | 1.87 |

Method: bar heights measured in pixels on the embedded 3213 x 2192 image (7.88 px per count), reading error about +-1 count; each bar taken at its centre k x 1e-4 emu (bin edges are not stated; another convention shifts all means equally). Width at half maximum, linearly interpolated: Nb 1.8, Cu 3.8, Ag 2.9, Au 2.4 x 1e-4 emu.

**Claims affected.** B-08 to B-12.

**What would close it.** Release of the jump list.

## Topic 4: Magneto-optical imaging

**What the paper does.** One image per sample at one field and temperature (Figs. 6, 11).

**What standard practice requires.** Allowance for run-to-run irreproducibility of dendrites [C-006].

**Assessment.** Sound for the presence or absence of dendrites and for the combined sample's smooth pillow pattern; too little for graded comparisons between coated samples. Panels are distinct data; scale bars agree with the sample sizes (2.0 and 2.5 mm).

**Claims affected.** B-13, D-08.

**What would close it.** Repeats with counts.

## Topic 5: Controls, samples and replication

**What the paper does.** Bare, coated, irradiated and combined films; co-deposited metal films for rho.

**What standard practice requires.** Controls for each treatment (done), more than one sample per condition, and jc before and after.

**Assessment.** Sound design: the 2 x 2 comparison (bare, Cu, irradiated, both) exists at 3.5 K (Fig. 10) and, across Figs. 7-9, at 2 K. Gaps: no replication stated; interface and irradiated-film resistivity not characterized; jc not extracted although it changes by about a factor of 2 (E-02).

**Claims affected.** D-03, E-01, E-02, E-03.

**What would close it.** jc(B), rho of irradiated films, replicate samples.

## Topic 6: Internal consistency and derived numbers

**What the paper does.** Tables I, II, Eq. (1).

**What standard practice requires.** Derived numbers reproducible from stated inputs.

**Assessment.** Gap, small. S uses 165 nm instead of 180 nm (B-07). "Table I" for Table II; "Fig. 4(c)" for the isotherm window 4(b); "-2.0" labels in Fig. 2; "Nb-5E16" in Fig. 10; "below 1" without unit; "Flunce".

**Claims affected.** B-07, A-01.

**What would close it.** Corrections.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the headline curves or a reason why not.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Depositing m(H) data and the jump list.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 7 |
| P-2 | analysis described | departs | Topics 2, 3 |
| P-3 | uncertainties propagated | departs | B-04, B-07 |
| P-4 | calibrations described | not enough detail to tell | Topic 2 |
| P-5 | controls present | complies | Topic 5 |
| P-6 | alternatives tested | departs | E-01, C-03, E-02 |
| P-7 | evidence matches "complete" | departs | D-03 |
| P-8 | conclusions match results | departs | B-02, E-02, E-03 |
| P-9 | samples and values consistent | departs | Topic 6 |
| P-10 | derived numbers recompute | departs | B-07, B-12 |
| P-11 | figures show what text says | departs | B-09 (in part), B-11, B-12 |
| P-12 | separate data distinct | complies | Topic 4 |
| P-13 | independent samples | departs | Topic 5 |
| P-14 | differences above noise | departs | B-08 |
| P-15 | scatter fits measurement | complies | D-02 |
| P-16 | boundary criterion, both branches | departs | Topic 2, D-03 |
| P-17 | MOI repeats | departs | Topic 4, B-13 |
| P-18 | ion range calculated (benchmark record only: unverified judgement) | departs | Topic 1 |
| P-19 | contact characterized | departs | B-05, E-05 |
| P-20 | jc reported | departs | E-02, C-03 |

## Effect on verdicts

No verdict changed.
