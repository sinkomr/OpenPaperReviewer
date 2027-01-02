# Phase 5: Methods

## Topic 1: Samples and their characterization

**What the paper does.** HiTUS growth and two anneals (pp. 4-5); XRD of two stacks (Fig. S5); VSM of one 80 nm film (Fig. S7).

**What standard practice requires.** Measured composition, thickness of every layer, and identification of any deliberate or accidental dopant. Ref. 13 shows that low-temperature order depends sharply on x [C-001].

**Assessment.** Gap. Sound: the growth recipe and anneal temperatures are stated, and both stacks show the same (101) reflection. Missing: composition, thicknesses, fluorine detection, interface analysis. The XRD legend labels the substrate peaks near 33 and 69 degrees Si (100) and Si (200); for Cu K-alpha these angles correspond to Si (200), normally forbidden, and (400) (recall, not checked).

**Claims affected.** A-02, A-03, A-04, F-03, D-05.

**What would close it.** EDS or RBS composition, layer thicknesses, XPS or SIMS depth profiles.

## Topic 2: Controls for an interface origin

**What the paper does.** Compares the FM/BiSb stack with the bare FM film, Pt- and Ta-capped FM films and a WSM/BiSb stack (pp. 8-11).

**What standard practice requires.** Controls matched in thickness, thermal history and chemistry, varying one thing (P-13; unverified judgement).

**Assessment.** Gap. Sound: three useful comparisons were made, and the metal-capped films do show no horns. Missing: anneal and thickness matching, a non-topological Bi-containing or resistive cap, a thickness series. Each control differs from the stack in more than topology.

**Claims affected.** D-04, D-05, D-06, H-01, H-03.

**What would close it.** Thickness series of both layers and a trivial resistive cap with identical anneal.

## Topic 3: Two-component decomposition

**What the paper does.** Sums two measured loops (Fig. 2d) and fits two tanh terms (Fig. S8).

**What standard practice requires.** Stated component weights and background treatment; fit shown against data; switching fields in field units. Two-component behaviour mimicking THE is established [C-006].

**Assessment.** Gap. Sound: the authors test for THE and use two independent views (minor loops and superposition). Problems: the Fig. 2d inputs are rescaled by about 0.67 and 1.2 while the text says no adjustments; C is read as coercivity although the switching field is -C/B; no fit overlay or residuals; no linear Hall term in the fit function although Fig. 4a has a high-field slope. Extrapolating the Fig. 4a high-field slopes at 300 K gives a saturated AHE of about +0.26 µΩ·cm, the sign and size the fits imply (0.024 Ω, about 0.23 µΩ·cm), which supports the 300 K fit. At 5 K the fits imply a net negative saturated value, and the loop is still open at 3 T, so this could not be checked.

**Claims affected.** E-03, F-04, F-05, F-06, F-07.

**What would close it.** Data-plus-fit plots with residuals at each temperature, stated background, and -C/B.

## Topic 4: Minor loops and FORC

**What the paper does.** FORC of Hall minor loops at 300 K (Fig. 3), custom MATLAB, ref. 26.

**What standard practice requires.** Step sizes and smoothing stated; ref. 26 shows that sparse reversal curves smear the map [C-005].

**Assessment.** Sound for the question asked: dense reversal curves and two well-separated features. Gap: steps and smoothing not stated; 300 K only.

**Claims affected.** E-02.

**What would close it.** Processing parameters and a 5 K FORC map.

## Topic 5: Temperature dependence and exchange bias

**What the paper does.** Loops at a few temperatures; field cooling at +5 T (film transport) and ±7 T (stack moment).

**What standard practice requires.** Onset mapped with more temperatures; training and minor-loop checks.

**Assessment.** Mostly sound: reversal of the shift with cooling field (Fig. 4d) is a proper test. Gap: three temperatures do not locate the onset; no probe of the spin structure.

**Claims affected.** G-01, G-04, F-02.

**What would close it.** M(T) and bias field against T.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** States that horns were reproduced across several samples (p. 8); error bars on fit parameters (Fig. S8); data on request.

**What standard practice requires.** Sample counts, uncertainty on headline quantities, deposited data.

**Assessment.** Gap: no counts, no sample identifiers, no deposited data or code.

**Claims affected.** D-02.

**What would close it.** A sample table and a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code access | departs | Topic 6 |
| P-2 | Uncertainties and constants | departs | F-04, F-07; Topic 6 |
| P-3 | Controls for headline results | complies | D-03; Topic 2 |
| P-4 | Alternatives tested by measurement | departs | H-01, D-04, D-05 |
| P-5 | Processing described | departs | Topics 3, 4 |
| P-6 | Evidence for tier-3 claim | departs | H-01, F-08 |
| P-7 | Internal consistency | departs | E-03, F-02, F-06 |
| P-8 | Same data in same panels | departs | E-03 |
| P-9 | Sample numbers | departs | D-02 |
| P-10 | Weights, fit, background | departs | E-03, F-06; Topic 3 |
| P-11 | FORC separation | complies | E-02; Topic 4 |
| P-12 | Measured Mn excess | departs | A-03, F-03 |
| P-13 | Matched interface controls | departs | D-04, H-03; Topic 2 |

## Effect on verdicts

No verdict changed.
