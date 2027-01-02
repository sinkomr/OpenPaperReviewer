# Methods deep-dive

## Topic 1: Dual-gated transport and gate coordinates

**What the paper does.** Maps R03,12(VTG, VBG) and follows the resistance ridge (Fig. 2a); all later quantities are the ridge maximum versus VBG.

**What standard practice requires.** Stated sweep direction and history, back-gate leakage, and a field axis when the claim is about electric fields.

**Assessment.** The map is informative and the ridge is clear. Gap: no leakage data, no sweep direction or hysteresis for Figs. 3, 4 and S8 (SM p. 23 reports both directions only for the second macroscopic bar), no conversion of VBG into a field along the ridge, and capacitances that disagree with the drawn slopes. Gate history affects quantization in this material [C-001].

**Claims affected.** A-03, A-04, B-02, D-03.

**What would close it.** Both sweep directions, leakage trace, computed field versus VBG.

## Topic 2: Edge and bulk separation

**What the paper does.** Finite-difference model with edge and bulk conductivities [C-006]; bar 1 from two maxima, bar 2 from 45 traces.

**What standard practice requires.** More data than parameters, residuals and parameter uncertainties [C-006].

**Assessment.** Sound for ρedge: it agrees with 2·R03,12/L by hand except near +1 to +2 V, where the bulk fit matters, and bar 2 is strongly overdetermined (Fig. S5). Gap: bar 1 is exactly determined and no uncertainties are quoted.

**Claims affected.** C-02, C-03, C-10. No verdict depends on the gap.

**What would close it.** All geometries for bar 1 with error bars.

## Topic 3: Testing ballistic helical transport

**What the paper does.** One microscopic geometry in local and nonlocal configurations, plus a second bar, local only.

**What standard practice requires.** Length independence across several edge lengths, crossover to the diffusive regime, and preferably a magnetic-field or trivial-regime control [C-001, C-004].

**Assessment.** Gap. Lengths of 3-3.5 µm are not clearly below λ, and a resistive edge of 8-9 kΩ/µm gives local values near the observed ones. The nonlocal ratio discriminates only weakly. Earlier work supplies a length series for the nominal structure [C-001], not for these devices.

**Claims affected.** D-02, D-03, D-04.

**What would close it.** Length series on the same chip and cool-down.

## Topic 4: Activation gap

**What the paper does.** Linear fit to ln Rmax versus 1/T at high temperature, 21 back-gate values (Fig. 2b,c).

**What standard practice requires.** Stated fit window and uncertainty (unverified judgement).

**Assessment.** Data follow activation over roughly a decade in R. The window and the meaning of the ±3 meV bars are not stated.

**Claims affected.** B-01, B-03, F-03.

**What would close it.** Window, error definition and sensitivity to the window.

## Topic 5: Materials characterization

**What the paper does.** STEM, AFM, Hall and SdH data (Figs. 1, S1, S3, S4, S9).

**What standard practice requires.** Layer thicknesses and interface quality by microscopy; carrier data from magnetotransport (unverified judgement).

**Assessment.** Sound for structure and densities. AFM does not bound electrical disorder.

**Claims affected.** A-01, A-05.

**What would close it.** Transport-based disorder measure.

## Topic 6: Replication and availability

**What the paper does.** Two macroscopic and two microscopic devices; no data or code statement.

**What standard practice requires.** Device count, selection rule, wafers, and accessible data.

**Assessment.** Four devices is a real strength against a single-device claim. Gap: selection, wafers and data availability are unstated.

**Claims affected.** E-01, E-02, F-02, F-04.

**What would close it.** Device yield table and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on derived values | departs | A-04, B-03, Topic 2 |
| P-3 | Control without helical transport | departs | D-02, F-01 |
| P-4 | Alternatives tested by measurement | departs | C-09, D-02 |
| P-5 | Selection and sweep disclosure | departs | Topic 1 |
| P-6 | Conclusions match results | departs | D-06, F-01, F-04 |
| P-7 | Values agree across paper | departs | A-04, C-10, D-04 |
| P-8 | Device number and reproducibility | not enough detail to tell | E-01, F-02 |
| P-9 | Length independence of resistance | departs | D-02 |
| P-10 | Local/nonlocal discrimination | complies | D-02, D-05 |
| P-11 | Overdetermined edge/bulk fit | not enough detail to tell | Topic 2 |
| P-12 | Gap fit window stated | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
