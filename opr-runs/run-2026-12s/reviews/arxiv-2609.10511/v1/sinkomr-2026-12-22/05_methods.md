# Methods deep-dive

## Topic 1: two-terminal Corbino measurement

**What the paper does.** Two-terminal dc voltage at 1 uA with 300-400 ohm contacts over a few-ohm annulus (p. 3).
**What standard practice requires.** Separation of contact and bulk terms, shown I-V linearity [C-007].
**Assessment.** Gap. The field-induced signal (up to about 650 ohm) is well above noise and a field-independent contact term cancels, which is sound. The contact resistance changes by up to about 30 ohm with T, and its field dependence is not tested. No I-V data.
**Claims affected.** A-04, A-05, B-06, E-02.
**What would close it.** Multiterminal Corbino, or several Ra at fixed Rb - Ra; I-V at 0 and 0.2 T.

## Topic 2: replication and data

**What the paper does.** Two devices per radius; all six in Fig. 3.
**What standard practice requires.** Stated replication and availability.
**Assessment.** Sound on replication: pairs agree to about 4 %. Data DOI given but not reachable here; no code; no uncertainties.
**Claims affected.** B-03, B-04, E-07.
**What would close it.** alpha with fit uncertainties; deposited analysis script.

## Topic 3: extraction of lG and tau2

**What the paper does.** Fits alpha(T) with Eq. (1) with priors (Sec. IV, SM IV).
**What standard practice requires.** Model overlaid on data, residuals, identifiability [C-005].
**Assessment.** Gap. Model and data are never overlaid. Reproduced here from Table I: agreement within about 4 % for 11 and 12 um up to 50 K and +10 to +15 % at 60 K; for 18 um -5 % to -11 % between 20 and 50 K, and the data exceed the model's maximum from about 30 K. The global relative RMS is 5.4 %, close to the 5.6 % the paper quotes. Parameters depend on priors; ls is not determined.
**Claims affected.** D-01 to D-10.
**What would close it.** Overlay, per-temperature inversion with errors, priors relaxed.

## Topic 4: validity of the model in field

**What the paper does.** Uses zero-field viscosity up to 0.2 T.
**What standard practice requires.** 2 omega_c tau2 << 1 or lee below the cyclotron radius, or field-dependent coefficients [C-001, C-002].
**Assessment.** Gap. 2 omega_c tau2 reaches 4 at 10 K, and the low-temperature traces of Fig. 2 curve upward in B^2.
**Claims affected.** B-02, C-05, D-05, D-06, E-03, E-04.
**What would close it.** Field-window analysis and eta_xx(B) solution.

## Topic 5: consistency of inputs and references

**What the paper does.** Anchors rho0 to mobility; takes windows from Hall bars.
**What standard practice requires.** Show the independent data.
**Assessment.** Gap: Hall-bar rho(T) and fits are not shown; published values span wide ranges [C-005, C-006]; reference numbering is wrong in the main text. Sound: ns, mu and rho0 are mutually consistent; the Stokes and Ohmic limits of the solution check out.
**Claims affected.** C-01, C-03, C-04, D-02.
**What would close it.** Plot the bulk data used; renumber.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | not enough detail to tell | E-07 |
| P-2 | analysis reproducible | departs | D-03; Topic 3 |
| P-3 | contact and linearity controls | departs | A-04, A-05; Topic 1 |
| P-4 | alternatives tested | departs | E-01, E-03 |
| P-5 | figures match text | departs | B-06, D-03 |
| P-6 | data versus model marked | departs | D-03, D-06 |
| P-7 | uncertainties | departs | A-01, D-05; Topic 2 |
| P-8 | samples and values consistent | complies | B-04 |
| P-9 | number of devices | complies | B-04 |
| P-10 | fit ranges and residuals | departs | B-02; Topic 3 |
| P-11 | field dependence of viscosity | departs | C-05; Topic 4 |
| P-12 | baseline and boundary separation | departs | E-02; Topic 1 |
| P-13 | identifiability and priors | departs | D-09; Topic 3 |
| P-14 | citation numbering | departs | C-03 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed some verdicts and severities (see 07_verification.md).
