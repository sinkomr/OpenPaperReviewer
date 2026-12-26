# Methods deep-dive

## Topic 1: Resonator loss extraction

**What the paper does.** Notch fit of S21 (Eqs. D1, D2), ten repeats per power, medians, four-parameter TLS fit (Eq. 1), 16 resonators of one design (Sec. II.E, App. D).

**What standard practice requires.** Power sweep from single photons upward and a stated loss model; participation-ratio variation to locate losses [C-011].

**Assessment.** Sound for the total and the power-independent loss: same design and package, four resonators per chip, raw circle fit shown, and an earlier α-Ta chip on this design reaching much lower δother [C-001]. Gap: nsat and β2 are loosely constrained (errors exceed values in several fits), and no geometry series locates the loss.

**Claims affected.** D-01, D-05, E-01.

**What would close it.** Width or trench series with participation ratios.

## Topic 2: Replication and uncertainty

**What the paper does.** One wafer and chip per structure; box plots pool 40 values per chip.

**What standard practice requires.** The independent unit stated; spread between units quoted.

**Assessment.** Gap. Repeats and resonators on one chip are not independent samples of a film recipe. The two wafer pairs for each of the cap and buffer effects agree, which limits the concern. Errors on FδTLS,0 omit resonator spread.

**Claims affected.** D-02, D-03, D-08, D-09.

**What would close it.** A repeat deposition of each structure.

## Topic 3: Oxygen and oxide characterization

**What the paper does.** O-K EDS on two capped devices; XPS on ground planes about 3 h after BHF.

**What standard practice requires.** Detection limit, background and specimen-oxidation control for light elements; boundary-resolved chemistry for boundary oxides (unverified judgement).

**Assessment.** XPS is sound for surface oxidation and was timed to mimic the cooldown, a good choice. EDS shows oxygen decaying from the capped surface but does not support chemical state or grain-boundary location.

**Claims affected.** C-02, C-03, E-05.

**What would close it.** SIMS or atom-probe profiles.

## Topic 4: Structural characterization

**What the paper does.** XRD with rocking curves and RSMs, AFM, TEM.

**What standard practice requires.** Allowed reflections labelled; grain size quantified.

**Assessment.** Orientation comparison is sound. "V 001" is V 002; grain size is qualitative; XRD was not taken on capped films or after processing.

**Claims affected.** A-02, A-03.

**What would close it.** Grain statistics; XRD after BHF.

## Topic 5: Data and code availability

**What the paper does.** No statement; fit parameters are tabulated (Table IV).

**What standard practice requires.** Data deposit or a reason.

**Assessment.** Gap; does not change a verdict.

**Claims affected.** none.

**What would close it.** Deposit of S21 traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | analysis repeatable | complies | Topic 1 |
| P-3 | consistent samples and values | departs | E-03 |
| P-4 | recomputable numbers | departs | D-08, D-09 |
| P-5 | figures match text | departs | B-04 |
| P-6 | separate data in panels | complies | D-07 |
| P-7 | controls per effect | complies | D-02, D-03 |
| P-8 | blinding, fixed analysis | not enough detail to tell | Topic 1 |
| P-9 | alternatives tested | departs | D-01, E-05 |
| P-10 | evidence proportionate | departs | C-03 |
| P-11 | independent lines | complies | A-01, A-02 |
| P-12 | conclusions match results | departs | E-03 |
| P-13 | values beyond limits | departs | A-03 |
| P-14 | processing described | complies | Topic 1 |
| P-15 | raw data shown | complies | Fig. 7 inset |
| P-16 | robust to fit choices | not enough detail to tell | D-05 |
| P-17 | independent sample number | departs | Topic 2 |
| P-18 | effect sizes, uncertainties | departs | D-04 |
| P-19 | exclusions disclosed | complies | Fig. 8 caption shows outliers |
| P-20 | plausible scatter | complies | D-07 |
| P-21 | uncertainty stated | departs | A-02, C-05 |
| P-22 | uncertainty propagated | departs | D-09 |
| P-23 | calibration described | not enough detail to tell | C-02 |
| P-24 | loss channels separated | departs | Topic 1 |
| P-25 | TLS part constrained | departs | D-05 |
| P-26 | EDS above background | not enough detail to tell | C-02 |
| P-27 | XPS represents measured surface | complies | C-04, C-07 |

## Effect on verdicts

No verdict changed.
