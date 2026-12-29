# Phase 5: Methods deep-dive

## Topic 1: Counting phase-separated vesicles

**What the paper does.** Fluorescence microscopy of 5-20 µm vesicles with rho-PE; percentage two-phase with N = 60-240 and n = 2-8 preparations for Figs. 2b and 3, with SD bars.

**What standard practice requires.** A stated classification rule, preparation counts, and control of light-induced oxidation, which can enlarge domains in dye-labelled vesicles [C-011].

**Assessment.** Sound: SD over independent experiments and vesicle numbers are given for Figs. 2b and 3, and a temperature stage is used. Gap: no classification rule, blinding, illumination protocol, or preparation count for Figs. 1, 2c, 2d. SDs up to 30 points show large preparation-to-preparation variation.

**Claims affected.** B-06, C-04.

**What would close it.** State the rule and illumination; report paired per-preparation values.

## Topic 2: Osmotic down-shock as the source of tension

**What the paper does.** 1:9 dilution of vesicles in 200 mM glucose with water; 5 min wait (p. 4).

**What standard practice requires.** An isotonic mock dilution and a measured or bounded tension; aspiration gives direct control [C-003].

**Assessment.** Gap: neither is reported. Bilayers rupture at about 1-25 mN/m [C-002], so the Laplace value cannot be sustained.

**Claims affected.** B-01, D-02, D-06, F-01.

**What would close it.** Isotonic control; tension measurement; symmetric-solute comparison.

## Topic 3: Composition design with PEG-lipids

**What the paper does.** PEG-lipid replaces the lipid with the same tails.

**What standard practice requires.** The same rule is used in prior work [C-001]; comparing grafting sites also needs matched free-lipid content or measured partitioning.

**Assessment.** Sound for showing suppression. For comparing DP with DO, the change in free DPPC follows from grafting onto DPPC; partitioning is not measured and only one composition is used.

**Claims affected.** C-01, C-03, E-05.

**What would close it.** Labelled PEG-lipid partitioning; a second composition.

## Topic 4: Miscibility temperature from sigmoidal fits

**What the paper does.** Two-parameter fit of 4-6 temperatures (p. 4, Fig. 2c,d).

**What standard practice requires.** Tm with a stated uncertainty; Veatch and Keller, for example, give error bounds and a ±1 °C systematic term [C-012].

**Assessment.** Gap: no Tm, α, error bars or replicate count. The reviewer read 50 % crossings of 29.6, 31.9, 22.2, 27.2 °C (±0.4 °C).

**Claims affected.** B-07, D-07, F-02.

**What would close it.** A table of fitted values with uncertainties.

## Topic 5: Numerical reproduction of the model

**What the paper does.** Fig. 4a, 5, 6 from Eqs. (1)-(7); no numerical procedure or code.

**What standard practice requires.** Enough detail to rebuild; sensitivity of conclusions to T, S and normalisation.

**Assessment.** Sound: the reviewer minimised Eq. (2)+(3) over η on a grid of 19001 points and built lower convex hulls on composition grids (201-301 points per axis). Results: binodal 0.264-0.854 at T = 1.1, S = 0; 0.204-0.800 at S = 0.5; 0.091-0.683 at T = 1.05; u_max 0.545 (Fig. 5b), 0.45 (Fig. 5c), 0.275 and 0.715 (Fig. 6). Tc(x=0.5) shifts, in K at 300 K, from S = 0: 0.3 (S = 0.007), 1.5 (0.07), 2.8 (0.175), 3.1 (0.21), 4.7 (0.5), 6.0 (0.9). Gap: conclusions depend on T (grafting site), on S (size of the shift), and are not compared with data in kelvin.

**Claims affected.** D-02, D-03, D-07, E-02, E-03, E-04, E-05.

**What would close it.** Release code; show Tm(u, γ) against data.

## Topic 6: Availability

**What the paper does.** Data on reasonable request; no code statement (p. 23).

**What standard practice requires.** A repository for counts and code.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit per-preparation counts, fit values and the phase-diagram code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties carried through | departs | claims B-07, D-07; Topic 4 |
| P-3 | Temperature, composition calibration | not enough detail to tell | stage ±0.1 °C stated only |
| P-4 | Null controls | departs | claims B-01, B-04; Topic 2 |
| P-5 | Randomization or blinding | not enough detail to tell | Topic 1 |
| P-6 | Alternatives tested | departs | claims B-01, C-01, D-06 |
| P-7 | Processing steps described | departs | Topic 1 |
| P-8 | Evidence proportionate to conclusions | departs | claim F-04 |
| P-9 | Values within established limits | departs | claims F-01, D-02 |
| P-10 | Internal consistency, recomputation | departs | claims D-02, D-07 |
| P-11 | Replicates and scatter | departs | claims B-06, C-04; Topic 1 |
| P-12 | Photo-oxidation excluded | not enough detail to tell | Topic 1 |
| P-13 | Tm with uncertainty | departs | Topic 4 |
| P-14 | Tension measured or bounded | departs | Topic 2 |
| P-15 | PEG-lipid partitioning measured | departs | claims A-03, C-01 |
| P-16 | Model sensitivity | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
