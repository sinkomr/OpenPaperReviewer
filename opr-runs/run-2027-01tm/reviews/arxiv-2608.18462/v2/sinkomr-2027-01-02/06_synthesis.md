# Review of "Room-Temperature Polarity Control of the Anomalous Nernst Effect through sublattice-selective composition tuning in quasi-two-dimensional MnAlGe topological magnet"

| | |
|---|---|
| Paper | arXiv:2608.18462v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material was not available.

## 1. Summary

The paper reports that the room-temperature anomalous Nernst effect (ANE) of MnAlGe films changes sign as the Al/Ge ratio is varied, that perpendicular anisotropy survives, that a thermopile combining both signs gives a larger output, and that the reversal comes from intrinsic Berry curvature moved by electron doping. The sign reversal and the series addition in the device are shown. The mechanism is not. With the paper's own calculated composition-to-energy slope, the +200 meV offset used to line experiment up with theory does not follow from the stated peak alignment and predicts the wrong sign of the transverse thermoelectric conductivity at three of the measured compositions. A larger offset repairs most signs, but then the Hall conductivity runs against the calculation; no single offset fits both. The Ge 2p shift quoted as matching theory (0.1–0.15 eV) is about 0.03 eV in the plotted data.

**In plain language.** The authors made a magnetic film whose heat-to-voltage signal flips direction when the recipe changes, and built a small device from the two kinds. That part is convincing. The explanation of why it flips is not yet shown by the data presented.

## 2. What the paper establishes

- A room-temperature ANE sign reversal between x ≈ 0.41 and 0.46 while the anomalous Hall sign is unchanged (D-01, D-02, D-05). It is visible directly in the hysteresis loops.
- The decomposition SANE = SI + SII, with SII negative throughout and the reversal carried by SI (D-06). The plotted values are mutually consistent.
- Out-of-plane hysteresis at all compositions, square up to x ≈ 0.58 (A-03, in part).
- Calculated minority-spin bands shift with Ge content and keep their crossings (B-01, B-02).
- Series addition of opposite-sign polycrystalline elements in a meander (F-01, F-03).
- A positive Seebeck coefficient (D-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The intrinsic Berry-curvature origin is not shown (E-01, E-03, E-04, E-09, E-10)

- **The offset.** p.7 aligns the experimental σ peak α (x = 0.42) with the calculated α′ (μ = +0.02 eV) and states a +200 meV shift at x = 0.5. The paper's shifts (p.4; 110 meV from x = 0.3 to 0.5) put x = 0.42 only 44 meV below x = 0.5, so that alignment implies about +65 meV.
- **Signs and trend.** With x = 0.5 at +0.20 eV, x = 0.47, 0.58 and 0.65 map to about 0.18, 0.26 and 0.32 eV, where Fig. 4d is positive, negative and negative; Fig. 4c is negative, positive and positive. σ at these energies rises again towards the calculated peak γ′ while the measured σ keeps falling. The sign count is sensitive (x = 0.47 is 0.02 eV from a calculated zero): an offset near +0.25 eV matches all signs except the very small value at 0.58, but then x = 0.42 sits near the calculated σ minimum and x = 0.65 near γ′. An offset near +0.07 eV fits σ and not α.
- **Feature matching.** At +200 meV, region c falls in the negative region b′. Both a and c land in positive calculated regions only for x = 0.5 near +0.23 to +0.25 eV, with the measured maxima then near calculated zeros rather than near a′ and c′.
- **Size.** σ is about 10 times and α 17–80 times below the calculation.
- **Alternatives.** σxx implied by Fig. 3 is about 2000–3300 S/cm, below the roughly 10⁴ S/cm where the simple intrinsic regime ends [C-004]; no scaling analysis is given. The paper's source for the calculated curves [C-003] states that they cannot reproduce the measured temperature dependence of α in stoichiometric MnAlGe by any chemical-potential shift (read from its abstract). That is a statement about temperature, not composition; its bearing here is a judgement.

The paper does note the reduced magnitudes and proposes spin fluctuations, but that argument leans on the same theory match. A composition-tuned intrinsic mechanism may well be right; it has not been shown. A calculation of σxy and αxy for the disordered alloy at each x, compared on one energy axis, and temperature-dependent scaling would settle it.

### 3.2 Major

#### I-2: Core-level data do not give the quoted Fermi-shift scale (C-02, C-03)

Fig. 2f reads −1217.22 eV at x = 0.40 and −1217.25 eV at 0.65, a shift of about 0.03 eV (0.04 eV over 0.35–0.70). The text says 0.1–0.15 eV and calls this comparable to the calculated 0.14 eV. A shift of 0.12–0.15 eV appears only when counted from x = 0.2, which includes multiphase compositions. The other levels move in the electron-doping direction by very different amounts, and the two Mn 2p components disagree with each other (C-01). The data support the direction of a shift, not its size.

![Fitted Ge 2p position against x](figures/fig2f_ge2p.png)

*Read the vertical span inside the green single-phase band (x = 0.35–0.70): about 0.04 eV. The horizontal axis is Ge content x, 0.2 to 0.83 (its title is cut off in this crop). From Fig. 2f of Gupta et al., arXiv:2608.18462v2; cropped and enlarged.*

#### I-3: The anisotropy constant cannot be checked (A-05)

Ku (0.41–0.55 MJ/m³) depends on magnetization and in-plane-field data that are only in the supplement, and is plotted at x ≈ 0.58, where no uniform-composition film is listed. A perpendicular easy axis is visible in Fig. 3; the numbers are not checkable here. This is a gap in what could be checked, not a demonstrated error.

#### I-4: Spin fluctuations assigned to the intrinsic term (E-12)

The inference rests on the trend match of I-1 and includes no test separating intrinsic from extrinsic contributions; [C-003] leaves both open.

## 4. Minor and cosmetic points

- A-01: Ge cannot "in all cases" substitute on the Al sublattice for x < 0.5; Fig. 1a occupancies correspond to x = 0.125 and 0.875, not 0.3 and 0.7.
- A-02, A-04, E-11: XRD, Hk and magnetoresistance are only in the supplement.
- A-06: no bulk Ku value found in the main text of reference 13.
- B-03: the same shift is 267 meV and "310mmeV".
- C-01: Mn 2p3/2 shows no clear shift. C-04: "local effects" is asserted.
- D-03: lowest ρAyx plotted is 2.8, not 2.2 µΩ cm.
- D-07: SANE is negative where αxy is positive (x = 0.58, 0.65); it is SI that follows αxy.
- E-05: σxy has a weak shoulder at x = 0.65, not a maximum.
- E-06: linear interpolation gives about 160 meV, not 138 meV.
- E-07: the composition step is not larger than the calculated peak structure.
- E-08: "nearly an order of magnitude" holds for σ, not α.
- F-02: n = 10 gives 3.7 times the n = 2 output, not 5.
- G-01: the low-temperature limitation of reference 12 could not be checked.
- G-02: reference 16 reports no sign reversal of SANE on Cr doping; only αxy changes sign.
- G-03: a 1961 paper (reference 15) is cited with reference 13 for Berry curvature.
- Also: points at x = 0.74–0.75 lie outside the stated single-phase range; the Fig. 3 caption lists Hk,eff, which is not plotted; the reference list heading reads "REFERNCES".

## 6. References

Reference 13 supports the nodal lines and a slight electron doping in bulk (46–60 meV, well below the 200 meV used). Reference 16 (abstract) contradicts its use as an example of Nernst polarity tuning. Reference 24 (abstract) supplies the calculated curves but does not support intrinsic dominance. References 12 and 21 support their use in part. Reference 15 could not be read.

## 7. Methods

The loop measurements and the SI/SII decomposition are internally consistent, and the series addition in the device is clearly shown. Gaps: no temperature-gradient or heat-flux calibration, composition uncertainty, HAXPES peak uncertainties, replicate or device count in the main text; data on request only; theory compared without an alloy-specific calculation.

## 8. What would settle the open questions

1. (Critical set) Calculated αxy and σxy for the disordered alloy at each measured x, on one energy axis with one offset.
2. (Critical set) σxy–σxx and αxy temperature dependence at several x.
3. Ge 2p positions with uncertainties, and valence-band HAXPES.
4. The supplementary material, and Ms and Hk per composition.
5. A thermopile series in n with dimensions and a single-polarity control.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: RT ANE polarity reversal by Al/Ge tuning | established |
| A-05: Ku stays high (0.40–0.55 MJ/m³) | not established (supporting data not available) |
| C-03: HAXPES supports the Fermi shift | established in part |
| E-09: intrinsic Berry-curvature origin | not established |
| E-10: theory agreement confirms intrinsic AHE and ANE | not established |
| F-01: bipolar meander enhances output | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Selective substitution | 1 | Partially Supported | Minor | High |
| A-02 | C38 single phase | 1 | Cannot Evaluate | Minor | High |
| A-03 | Square loops across compositions | 1 | Partially Supported | Minor | High |
| A-04 | Large, constant anisotropy field | 2 | Cannot Evaluate | Minor | High |
| A-05 | Ku stays high | 2 | Cannot Evaluate | Major | High |
| A-06 | Ku comparable to bulk | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Rigid-band electron doping | 1 | Supported | none | Medium |
| B-02 | Nodal features preserved | 2 | Supported | none | Medium |
| B-03 | Size of the calculated Fermi shift | 1 | Partially Supported | Cosmetic | High |
| C-01 | All core levels shift | 2 | Partially Supported | Minor | High |
| C-02 | Ge 2p shift matches theory | 2 | Contradicted | Major | High |
| C-03 | HAXPES supports the EF shift | 2 | Partially Supported | Major | High |
| C-04 | Deviations due to local effects | 1 | Unsupported | Minor | Medium |
| D-01 | RT ANE sign reversal | 2 | Supported | none | High |
| D-02 | SANE values | 2 | Supported | none | Medium |
| D-03 | AHE peak values | 1 | Partially Supported | Cosmetic | High |
| D-04 | Positive Seebeck, hole-like | 1 | Supported | none | Medium |
| D-05 | Sharp change unlike AHE and Seebeck | 1 | Supported | none | High |
| D-06 | SI governs the reversal | 1 | Supported | none | High |
| D-07 | Sign of SANE reflects α | 1 | Contradicted | Minor | High |
| E-01 | Required +200 meV offset | 2 | Contradicted | Major | High |
| E-02 | Electron doping also in bulk | 1 | Supported | none | High |
| E-03 | Trends agree with theory | 2 | Contradicted | Major | High |
| E-04 | Regions a, c map to a′, c′ | 2 | Unsupported | Major | Medium |
| E-05 | σ enhancement at x = 0.65 | 1 | Partially Supported | Minor | Medium |
| E-06 | Interpolated 138 meV | 1 | Contradicted | Minor | High |
| E-07 | Coarse steps hide the peaks | 1 | Unsupported | Minor | Medium |
| E-08 | Suppression by an order of magnitude | 1 | Partially Supported | Minor | High |
| E-09 | Intrinsic origin of the reversal | 2 | Unsupported | Critical | Medium |
| E-10 | Agreement confirms intrinsic AHE and ANE | 2 | Unsupported | Critical | High |
| E-11 | Spin fluctuations suppress the response | 2 | Cannot Evaluate | Minor | High |
| E-12 | Fluctuations act on the intrinsic term | 2 | Unsupported | Major | Medium |
| F-01 | Enhanced thermopile output | 1 | Supported | none | High |
| F-02 | Output scales with pairs | 1 | Partially Supported | Minor | High |
| F-03 | Polycrystalline films keep both signs | 2 | Supported | none | High |
| G-01 | Co3Sn2S2 polarity control only at low T | 1 | Cannot Evaluate | Minor | Medium |
| G-02 | Cr doping as polarity tuning | 1 | Contradicted | Minor | Medium |
| G-03 | Berry curvature from 2D nodal line | 1 | Partially Supported | Cosmetic | Medium |
| G-04 | Bipolar ANE with high Ku was lacking | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ito et al., PR Applied 21, 054012 | abstract | confirmed |
| C-002 | Guin et al., Adv. Mater. 33, 2006301 | full_text | confirmed |
| C-003 | Gupta et al., PRB 113, 184404 | abstract | confirmed |
| C-004 | Nagaosa et al., Anomalous Hall effect (arXiv:0904.4154) | full_text | confirmed |
| C-005 | Noguchi et al., Nat. Phys. 20, 254 | abstract | confirmed |
| C-006 | Cui et al., PRB 78, 205113 | abstract | confirmed |
| C-007 | Kubota et al., APEX 12, 103002 | abstract | confirmed |
| C-008 | Wernick et al., J. Appl. Phys. 32, 2495 | metadata | unverified |
| C-009 | Uchida, Zhou, Sakuraba (arXiv:2102.04183) | full_text | confirmed |
| C-010 | Motizuki et al., JMMM 104, 1923 | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material (Figs. S1, S2, S5–S9, magnetization, methods) was not supplied; arXiv lists no ancillary files and no published version was identified.
- References 16, 24, 12, 21, 23 were read only as abstracts; the NIMS repository copies of 24 and 12 were not reachable from this session. The abstract of 24 concerns temperature dependence, so its bearing on composition dependence is a judgement.
- References 15 and 14 were not read.
- Values were read from figures (±0.01 eV, ±1 S/cm, ±0.002 A m⁻¹K⁻¹, ±0.01 µV/K); the sign analysis also assumes a piecewise-linear x→energy mapping from the two quoted calculated shifts.
- The novelty statement (G-04) was checked by one search only.
- No raw data were available.
