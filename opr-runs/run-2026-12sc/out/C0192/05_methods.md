# Phase 5: Methods deep-dive

## Topic 1: Switching-current statistics

**What the paper does.** 1000 sweeps in two sets with reversed order, half-normal-state voltage criterion, current returned to zero after switching, temperature held to 20 mK (Methods, p. 6).
**What standard practice requires.** Histograms in both directions compared with their widths, heating excluded; ref. [6] uses the same protocol with histogram modes [C-001].
**Assessment.** Sound for the zero-field measurements. Gap: no means, widths or uncertainty of ΔIsw are tabulated, and temperatures are not stated for Figs. 3a and 3e, whose zero-field currents (19.1, 17.1 µA) differ from Fig. 3f (23.35 µA).
**Claims affected.** C-01, D-02, D-03, E-01, E-04.
**What would close it.** A table of Ic±, widths and T per device.

## Topic 2: Residual and trapped flux

**What the paper does.** Magnet removed for statistics; one comparison of zero-field and 100 mT field cooling shown (Fig. 3e); repeated thermal cycles reported.
**What standard practice requires.** A field-offset calibration or shielding/compensation, since vortices and screening currents give diode effects in ordinary superconductors [C-005].
**Assessment.** Gap. Removing the magnet is a real strength. Ambient field and shielding are not discussed. The swept-field data cross ΔIsw = 0 at +0.5 mT, not at zero (Fig. 3b).
**Claims affected.** C-05, D-01, D-04, F-01.
**What would close it.** Shielded or compensated cooldowns with deliberate perpendicular fields of both signs.

## Topic 3: Controls and replication

**What the paper does.** One main device, two further junctions (ED Fig. 4), one reversed junction before and after NbSe2 intercalation.
**What standard practice requires.** Several junctions per configuration; a baseline without the treatment. Ref. [6] shows pristine TaS2-bottom junctions with a zero-field diode and TaS2/TaS2 and NbSe2/NbSe2 homojunctions without [C-001].
**Assessment.** The reversed junction is a useful null. Gap: no unintercalated TaS2-bottom baseline in this paper, one junction per reversed configuration, and the NbSe2 intercalation (Mg anode) can act on both crystals.
**Claims affected.** E-02, E-05, E-08, F-01.
**What would close it.** Baseline and replicate junctions.

## Topic 4: Critical-field analysis

**What the paper does.** R(T) at 0–9 T, Fig. 2b of Hc/HP against T/Tc with dashed curves.
**What standard practice requires.** Stated Tc criterion, measured field range, stated fit law; the usual 2D form is a square root [C-003].
**Assessment.** Gap. Points at Hc/HP up to 3.9 lie beyond what 9 T allows (at most about 1.8); criterion, fit law and HP formula (written as 1.85 kBTc, an energy) are not given in usable form. Pauli-limit violation itself is sound (Fig. 2a).
**Claims affected.** B-01, B-02, B-03.
**What would close it.** Show the underlying data and analysis.

## Topic 5: Modelling

**What the paper does.** Two-harmonic junction integral with an arctan vortex phase; linear term at low field (Methods).
**What standard practice requires.** The phase offset must enter harmonic n as nφ0; parameters and code stated.
**Assessment.** Gap. As printed, sin(nφ(x) + φ0) gives Ic+ = |Ic−| identically (reviewer's analytic and numerical check). The plotted results need a different expression. Values of Leff, a and γv are not given (the caption of Fig. 3c writes λv for the winding). In ED Fig. 3b the legend colours are hard to match to the curves (a flat line and five non-zero ones).
**Claims affected.** C-06.
**What would close it.** Corrected equation, parameters, code.

## Topic 6: Structure

**What the paper does.** STEM on five intercalated crystals, EDS on one heterostructure, unintercalated cross-sections.
**Assessment.** Sound for TaS2 expansion; the oxide layer is shown openly and its origin addressed. Gap: NbSe2 spacing after treatment is not quantified, and it is not stated whether any imaged specimen is a measured device.
**Claims affected.** A-01 to A-04.
**What would close it.** Line profiles of NbSe2; specimen list.

## Topic 7: Availability

**What the paper does.** Data on reasonable request; no code statement; simulation code not offered.
**What standard practice requires.** Deposited data and code.
**Assessment.** Gap.
**Claims affected.** B-03, C-06.
**What would close it.** A repository with I–V data, switching lists and simulation script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties and criteria | departs | Topics 1, 4 |
| P-3 | Null control shown | complies (reversed junction); no pristine baseline | Topic 3; E-01 |
| P-4 | Alternatives tested by measurement | departs | D-04, E-02 |
| P-5 | Device numbers | departs | Topic 3 |
| P-6 | Processing and model described | departs | Topic 5 |
| P-7 | Independent evidence for tier-3 | departs | F-06 |
| P-8 | Conclusions match results | departs | E-05, F-01, F-06 |
| P-9 | Internal agreement | departs | C-02, C-06; ED Fig. 4 caption labels |
| P-10 | Separate panels, separate data | complies: Figs. 2f, 3a, 3d replot one data set, which the text indicates | Fig. 3 |
| P-11 | Flux excluded | departs | Topic 2 |
| P-12 | Histogram shift against width | complies | C-01, D-02 |
| P-13 | Ising analysis | departs | Topic 4 |
| P-14 | Junction size and magnetic thickness | not enough detail to tell | B-08 |

## Effect on verdicts

No verdict changed.
