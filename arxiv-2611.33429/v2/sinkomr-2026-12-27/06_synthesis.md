# Review of "Dancing dervishes, spinning skirts and whirling waves"

| | |
|---|---|
| Paper | arXiv:2611.33429v2 (Kaneelil, Yin, Mahadevan) |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-26 to 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a soft sheet clamped at its centre and spun in air passes from a draped state, sometimes through a flat one, to a slowly drifting saddle wave, and proposes that sag-induced curvature sets the onset as So ∝ (Gr/ε)^(2/3). The states, the retrograde drift and a departure from flat-plate behaviour are well shown. The quantitative account is weaker than stated. The main reason: the theoretical resonance is obtained with the sag's own stretching stress left out, and in an independent check that keeps it (axisymmetric base state) no resonance is found for any of the measured sheets. The fitted exponent also rests on one material, mostly on one large radius, and one phase-boundary constant does not describe all three materials.

**In plain language.** The experiments show nicely that a spinning floppy disc can sag, flatten and then develop a slow wave. The simple formula for when the wave starts fits one rubber-like material reasonably, but not the others as well. The mathematical explanation leaves out a force that may matter a great deal.

## 2. What the paper establishes

- Three states and two sequences, with retrograde drift in the whirling state (A-01, A-02), hysteresis (A-06), and an m = 2 shape in the examples shown (A-04).
- The whirling threshold in So is far from constant (D-04). For VPS, the onset frequency falls with radius about as R^(-0.84±0.15) and hardly depends on thickness (from the review's reading of Fig. 3b), which excludes flat-plate behaviour and supports the thickness independence (C-02, E-06).
- The numerics behind the theory points reproduce independently to about 1% (C-03, C-04, C-06).
- Spanning three materials and seven radii, and showing up- and down-sweeps, are sound practice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The resonance depends on a dropped stretching stress (C-01, C-05)

The base stress used for the perturbation is centrifugal only (SI S18-S21). The omitted stretching stress from the sag is, in the operator, of the same order, (Gr/ε)²/So², as the shell term that produces the resonance; the SI states it is O(1) at threshold but would only change the prefactor, without showing this. An independent Rayleigh-Ritz calculation (Methods, Topic 4) reproduces the paper's points when the term is omitted. With an axisymmetric von Kármán base state that keeps it, none of the 17 measured sheets has a root of m²So = λ at any spin, and λ/(m²So) is 0.52-0.61 at the measured spins (for α = 0.2 a root survives only below Gr/ε of about 64). That base state is in tension at the measured spins, but at lower spins, where the paper's theory puts the onset, its rim is compressed and would flute. The calculation therefore does not show that no resonance exists in the real sheet. It shows that the stated result is not secured. A dimensional argument does fix the exponent 2/3 if a root survives. Resolution: solve with the full base stress, including fluting.

#### I-2: The fitted law and phase boundaries are less firm and less general than stated (D-01, D-07, E-01)

The fit b = 0.60 (reproduced: 0.59 ± 0.10, 95%) uses only the 10 VPS points; without the two R = 9.5 cm points it is 0.42 ± 0.10 (standard error; the 95% interval still includes 0.6). Because So and Gr/ε share R and h, a constant rotation rate would already give slope 0.78 on these axes, so the slope alone says little; the direct radius dependence is the firmer result. The constant c2 is about 7 (VPS), 15 (HDPE) and 30 (rubber), against one surface with 6.6, and flat states appear above that surface in Fig. 4(c). The theory gives no prefactor (it is 5.5 times low). The diagram is a useful empirical map, accurate to a factor of a few across materials.

#### I-3: The draped-to-flat law rests on two points (B-01)

Re-fitting Fig. S2 gives an exponent of 0.88 ± 0.08 with all points and 0.63 ± 0.14 without the two HDPE points (standard errors). So = c1 Gr is an expectation the data do not pin down.

## 4. Minor and cosmetic points

- D-02: page 5 says theory and experiments both approach a constant at small Gr/ε. The theory does; no data lie below Gr/ε of about 90, and the lowest points do not establish a plateau.
- D-03: HDPE does depart from the unscaled theory by more than 5.5 times (15-18), but rubber departs most (36-63).
- D-06: the stated inputs give Ωs/Ω = 0.09-0.16, not 0.09-0.2.
- A-07: whirling values of Ωs/Ω span about 0.08-0.5.
- A-05: stills cannot show all three states, and p.5 predicts no flat state for the dancer.
- E-03: the dancer comparison has a 6% margin, extrapolates far beyond the tested air loading and Gr/ε, and gives no source for 0.36 Hz. Skirts are reported to show three or more lobes (Guven et al.).
- A-08: Ωs/Ω does not measure flatness.
- A-03: the sequence-2 whirling shape is not up-down symmetric.
- A-09: Young's modulus of rubber and VPS has no source.
- B-02: the SI video sheet is flat above the predicted boundary.
- C-07: the ±15% holds at large Gr/ε only.
- C-08: the air near a spinning sheet is not quiescent.
- E-05: the code repository was not opened.
- SI S9-S10 carry a factor 1/So inconsistent with the stated scaling. The SI does not say that the computed points keep bending in the base sag.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Guven et al. [11] and Yin et al. [12] were read on arXiv and support their use. Delapierre et al. [9] and the fabric source (SI [1]) could not be read; statements about them stay unverified. Other references were not checked.

## 7. Methods

Profilometry gives clear state identification, but calibration, frame rate and onset criteria are not stated. The fits reproduce but are sensitive to selection. The eigenvalue numerics are correct for the model solved. There is no reduced-pressure control. Sample counts and a data deposit are absent.

## 8. What would settle the open questions

1. Solve the whirling condition with the full sagged, stretched (and fluted) base state. This settles I-1.
2. More sheets at Gr/ε above 3e4 in two or more materials, varying h at fixed R; fit Ω directly. This with 1 is the smallest set for the Major findings.
3. Onsets in partial vacuum.
4. A sample table with E, onset criterion and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: three states | established |
| A-02: retrograde whirling | established |
| C-01: gravity-induced whirling resonance | established in part |
| C-02: geometric mean, thickness independence | established |
| D-01: fitted power law | established in part |
| E-01: phase diagram | established in part |
| E-06: geometry can transform stability | established |

C-02 is established as a property of the minimal theory with experimental support for weak thickness dependence; whether that theory holds is C-01.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Three states | 1 | Supported | none | High |
| A-02 | Retrograde whirling | 1 | Supported | none | High |
| A-03 | Up-down symmetric shape | 1 | Partially Supported | Minor | Medium |
| A-04 | Only m=2 | 1 | Supported | none | Medium |
| A-05 | Dancer shows all states | 2 | Unsupported | Minor | High |
| A-06 | Hysteresis | 1 | Supported | none | High |
| A-07 | Whirling pattern speed | 1 | Partially Supported | Minor | High |
| A-08 | Sequence 2 never flattens | 1 | Unsupported | Minor | Medium |
| A-09 | Material constants | 1 | Unsupported | Minor | High |
| B-01 | Draped-to-flat law | 2 | Partially Supported | Major | Medium |
| B-02 | Existence of flat state | 2 | Partially Supported | Minor | Medium |
| C-01 | Gravity-induced whirling resonance | 2 | Partially Supported | Major | Medium |
| C-02 | Geometric mean, thickness independence | 2 | Supported | none | Medium |
| C-03 | Two regimes | 2 | Supported | none | High |
| C-04 | White circles | 2 | Supported | none | High |
| C-05 | Neglected term only changes prefactor | 2 | Unsupported | Major | Medium |
| C-06 | Stress fraction | 1 | Supported | none | High |
| C-07 | Alpha sensitivity | 1 | Partially Supported | Minor | Medium |
| C-08 | Added mass at resonance | 1 | Partially Supported | Minor | Medium |
| D-01 | Fitted power law | 2 | Partially Supported | Major | High |
| D-02 | Flat-plate limit in experiments | 2 | Unsupported | Minor | High |
| D-03 | Larger discrepancy for HDPE | 1 | Partially Supported | Minor | High |
| D-04 | Sow not constant | 1 | Supported | none | High |
| D-05 | Rubber threefold | 1 | Supported | none | Medium |
| D-06 | Aerodynamic speed estimate | 2 | Partially Supported | Minor | High |
| D-07 | Gravity-modified Eq. (3) with one constant | 2 | Partially Supported | Major | High |
| E-01 | Phase diagram | 2 | Partially Supported | Major | High |
| E-02 | Dancer threshold numbers | 1 | Supported | none | Medium |
| E-03 | Dervish draped, Kathak whirls | 2 | Unsupported | Minor | Medium |
| E-04 | Same scaling as membrane unwrinkling | 1 | Supported | none | Low |
| E-05 | Code availability | 1 | Cannot Evaluate | Minor | High |
| E-06 | Geometry changes stability | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Guven, Hanna, Müller, New J. Phys. 15, 113055 (2013) | full_text | confirmed |
| C-002 | Yin, Kaneelil, Mahadevan, arXiv:2607.19561 | full_text | confirmed |
| C-003 | Delapierre et al., Int. J. Solids Struct. 139, 163 (2018) | metadata | unverified |
| C-004 | Atalie, Ferede, Rotich, Fashion and Textiles 6, 3 (2019) | metadata | unverified |

## Appendix C: Limits of this review

- The SI video was not available.
- The code repository was not opened.
- [9] and SI [1] could not be read (network policy, unresolvable host). Other references were not checked.
- All re-fits use values read from the paper's figures; no data tables exist.
- The calculation behind I-1 is the review's own, with an axisymmetric base state, the lowest mode and no air. It is not peer-checked, and a fluted base state could change it.
