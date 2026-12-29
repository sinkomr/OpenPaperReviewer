# Methods deep-dive

## Topic 1: Count-rate and switching-current measurements

**What the paper does.** Fits count rate vs bias; Isw from 250 sweeps; normalizes Idet and Isat to Isw (Secs. II B, III A).

**What standard practice requires.** Show the curves behind derived points; state devices per condition; test saturation at more than one wavelength [C-006].

**Assessment.** Sound: repeated Isw sweeps with spread shown, low dark counts, same film for all detectors. Gap: one curve of four is shown and it does not reproduce its plotted point; device number and illumination power unstated; one wavelength.

**Claims affected.** B-01, B-05, B-06, F-02

**What would close it.** All four curves with fits, several devices per fluence, a second wavelength.

## Topic 2: Irradiation and controls

**What the paper does.** He-ion microscope, straight segments only for detectors, cloverleafs fully irradiated (Sec. II A); unirradiated references.

**What standard practice requires.** Comparable reference and irradiated devices [C-010].

**Assessment.** Sound: an unirradiated control and a fluence series, partial irradiation following published work. Gap: Tc, Rs and beta inputs come from fully irradiated structures and are applied to partly irradiated wires.

**Claims affected.** C-02, C-05

**What would close it.** Tc measured on the nanowires.

## Topic 3: Retrapping current and beta_eff

**What the paper does.** Reports Iret and a derived beta_eff (Fig. 3).

**What standard practice requires.** State the heat-balance equation and inputs [C-003].

**Assessment.** Gap: no equation; the values are reproduced by Iret^2 Rs/[w^2(Tc^4-1)] with cloverleaf data. Ref. 22's Eq. 2 carries an extra factor of 4 [C-003], so the absolute scale differs from that convention. The text calls the variation comparable to uncertainty although the plotted bars are much smaller than it.

**Claims affected.** C-02, C-04, C-05

**What would close it.** Equation, inputs and device-to-device spread.

## Topic 4: Transport and resistance fit

**What the paper does.** van der Pauw Rs, Tc and D on two films, five fluences; four-parameter empirical fit (Eq. 1) [C-002].

**What standard practice requires.** Constrained fit with stated fixed parameters and degrees of freedom; justified exclusions.

**Assessment.** Sound: two films, a clear and consistent Tc trend, D measured. Gap: fit unconstrained for Film B, eta at 1 for Film A, d0 = 5 nm for both films, one point excluded on a presumed defect.

**Claims affected.** D-05, D-07, D-08

**What would close it.** Covariance, d0, inspection of the excluded structure.

## Topic 5: SRIM and oxidation model

**What the paper does.** Recoil profiles mapped to thickness loss with a threshold cthr and to Si content (Sec. III C).

**What standard practice requires.** Simulated composition tested against a measured one [C-003].

**Assessment.** Gap: no composition or thickness measurement after irradiation; cthr is free. Sound: the paper states that SRIM uses a static target, that cthr is phenomenological and that contributions cannot be separated.

**Claims affected.** E-04, E-08

**What would close it.** Depth profiles of O and Si.

## Topic 6: Statistics, uncertainty and availability

**What the paper does.** Error bars in Figs. 2-4 and 9; data on request.

**What standard practice requires.** Define bars; deposit data.

**Assessment.** Gap: bars are defined only for Isw; no repository or code.

**Claims affected.** C-04, D-04

**What would close it.** Definitions of the bars and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | figure, text, conclusion agreement | departs | B-03, B-05, B-06, D-06; Topic 1 |
| P-2 | derived numbers follow from plots | departs | B-03, B-06 |
| P-3 | independent devices per condition | not enough detail to tell | B-01; Topic 1 |
| P-4 | comparable control devices | complies | Topic 2 |
| P-5 | second wavelength or efficiency | departs | F-02; Topic 1 |
| P-6 | beta_eff extraction stated | departs | C-02; Topic 3 |
| P-7 | fit constrained | departs | D-07; Topic 4 |
| P-8 | alternatives tested by measurement | departs | C-05, E-08 |
| P-9 | simulation checked against composition | departs | E-04, E-08; Topic 5 |
| P-10 | exclusions and error bars | departs | D-05; Topic 6 |
| P-11 | data and analysis availability | departs | Topic 6 |
| P-12 | citations support statements | departs | A-03 |

## Effect on verdicts

No verdict changed.
