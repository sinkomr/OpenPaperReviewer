# Review of "Microscopic signatures of Chern number sign reversal in twisted bilayer WSe2"

| | |
|---|---|
| Paper | arXiv:2512.07217v1 |
| Notices on the paper | none found on the arXiv page; a later journal version (doi:10.1103/1jks-ld4b) exists and was not reviewed |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM and STS on a strain-graded twisted WSe2 bilayer at 78 K and claims the first demonstration that the Chern number of the moiré frontier bands changes sign at a twist angle near 1.42°. The data show that the difference between K-valley dI/dV at the sites labelled XM and MX is positive in regions labelled 1.19° and 1.25°, near zero at 1.42° and negative at 1.48°. That observation does not establish a Chern number or its sign. No topological quantity is measured, and in the one region above the proposed crossing the brightest site is MM, not MX, which the theory and an earlier STS study do not associate with a reversed topological state. The twist angles also depend on how a visibly anisotropic lattice is reduced to one period.

**In plain language.** Two thin crystal sheets stacked at a slight twist form a large repeating pattern. The authors map where electrons near the top of the filled states sit in that pattern and see the balance between two spots shift as the pattern size changes. They conclude that a "topological" property of the electrons flips sign. The property itself is not measured, and the maps leave other explanations open.

## 2. What the paper establishes

- A tear-and-stack twisted WSe2 device with a moiré pattern whose period varies along an imaged strip (A-01; A-02 in part).
- Γ-valley and K-valley features can be told apart by the two spectroscopy modes (A-04).
- The MX/XM contrast is largest near the uppermost peak and its reversal between regions holds over at least 0.1 V (B-08).
- K-state dI/dV differs strongly between the two non-MM sites, while Γ-state dI/dV does not (B-03, B-07). The Γ data are a useful internal control.
- The sign of the XM minus MX difference is not the same in all regions (B-05, B-06, in part). This is the observation worth following up.
- Raw points are shown with the smoothed line profiles in Fig. 3.

## 3. Main problems

### 3.1 Critical

#### I-1: No topological quantity is measured (D-01, D-03, F-02, F-03)

The paper goes from a two-site LDOS comparison to a Chern number sign reversal, to its physical origin, to tunable topology and to the solution of a cross-material puzzle. No Hall response, compressibility slope, edge state or model fit that yields a Chern number is given. Three things block the inference.

1. At 1.48° the profile peaks at MM (Fig. 3c: MM 0.70, MX 0.56, XM 0.33 a.u.; Extended Fig. 9). In the cited calculation the top-layer weight moves from XM (small angle) through MM (about 1.54°) to MX (large angle) [C-001], and a continuum-model study associates an MM maximum with C = 0 [C-002]. At 1.54° (C = 0) the calculated second band sits at MX, so MM and MX above XM is also what a broadened C = 0 state could give. The 1.48° data therefore do not single out C = +1.
2. At 78 K the thermal width of dI/dV is 3.5 × 0.0862 meV/K × 78 K ≈ 23.5 meV (about 24 meV with the 2 mV modulation, if rms). The calculated top band at 1.25° is about 2.5 meV wide with further bands within about 12 meV [C-001].
3. Compressibility measurements at 330 mK find zero-field Chern insulators only for 1.2–1.25° and report no zero-field Chern insulator of either sign above [C-003]. This does not exclude one, since interactions and disorder decide whether a gap forms.

![Spectra and line profile at 1.48 degrees](figures/k_ldos_148.png)

*Left: at 1.48°, MX and XM have no peak, and only MM does. Right: the line profile is highest at MM, with no maximum at MX. From Extended Data Fig. 8a and Fig. 3c of Lv et al., arXiv:2512.07217v1; cropped and placed side by side.*

**What would resolve it.** Transport or compressibility measurements of the Chern number on both sides of the proposed angle, or at least a model fitted to low-temperature maps that returns C with an uncertainty.

### 3.2 Major

#### I-2: The twist angles and the critical value are not secured (A-02, C-01)

The three moiré periods differ: in the 1.48° topograph (Fig. 2e) they are 12.7, 14.3 and 14.5 nm (±0.5 nm, autocorrelation of the printed image), which the paper's formula turns into 1.48°, 1.31° and 1.30°. Along Fig. 2b the horizontal period changes from 17.1 to 11.5 nm while the other two change much less, which indicates changing strain or scan distortion along with any twist change. The area of the Fig. 2e cell, which is less sensitive to strain, gives about 1.37° if drift is small, below the proposed crossing. The crossing rests on one region (1.42 ± 0.03°) whose neighbour above (1.48 ± 0.07°) overlaps it, and the Extended Fig. 9 caption gives about 1.45°. **Resolve with** a twist-plus-heterostrain fit on drift-corrected topographs of each region.

#### I-3: MX and XM are labelled without a criterion (A-03)

Every comparison depends on the labels. The paper offers the continuous strain gradient as the means of telling the sites apart, but shows no tracking, and continuity cannot fix which site is MX to begin with. In Fig. 2c–e MX is the lower site; with the height bar as printed in Extended Fig. 2a it is the higher one. Work on tMoTe2 on the same kind of substrate used height against relaxation calculations and took XM to be lowest [C-004]; whether that carries over to this sample is not known. **Resolve with** a stated criterion and continuous registry tracking.

#### I-4: The reversal is narrower than described (B-05, B-06, D-04)

The difference does change sign, but "abrupt" is not shown with four angles. MX is not enhanced above the threshold: its value (0.56 a.u.) is below those at 1.19° (0.80) and 1.25° (0.95), though setpoints differ; XM is what drops. At 1.48° neither MX nor XM has a peak of its own, and at 1.25° MX already exceeds XM below −1.29 V (Extended Fig. 6a). One region per angle and one device leave strain, tip, setpoint and bias choice as alternatives to twist angle. **Resolve with** several regions per side, a common setpoint, energy-matched spectra and tip-height traces.

#### I-5: The layer texture is inferred, not measured (D-02)

STM records a scalar conductance from the top surface. The earlier STS study the paper cites says the in-plane (azimuthal) pseudospin component is not measurable by STS [C-002]. The maps can serve as a proxy for the z-component under a model; "direct measure" of skyrmion textures is not an observation. Page 4 speaks only of tracking the z-component, which is the narrower statement that stands. **Resolve with** a model fit to the maps, stated as such.

#### I-6: The state at the critical angle is not as the cited theory has it (E-03)

The paper says that at θ0 the flat-band state is localized symmetrically in MX and XM with uniform layer pseudospin, "as theoretically predicted". The cited calculation has the top-layer weight at MM near 1.54° [C-001]. This matters because the paper reads the MX = XM plateau at 1.42° as the transition, yet MM is the minimum there (Extended Figs. 2c, 9), the opposite of the calculated state.

## 4. Minor and cosmetic points

- Γ modulation is about 0.14–0.19 V where peaks exist (B-01); the K–Γ separation read from the spectra is about 0.23–0.28 V and K variations are tens of mV (B-02).
- Dipole directions and one-layer confinement at MX and XM are theory; opposite relative layer weight follows from symmetry (B-04).
- The 1.42° contrast is zero at the mapped bias but not clearly across the band (B-09).
- The larger contrast at 1.19° than 1.25° depends on how it is plotted, and the angles overlap (B-10); the relaxation explanation then has nothing established to explain (D-06). The polarization attribution is theory, untested (D-05).
- In the cited calculation the tMoTe2 sign change is in the second band, not the topmost (note to E-02).
- Ref. [31], cited for the STS method among others, is relevant; [32] appears not to be a source for it (abstracts only read).
- The priority statement cannot be checked (F-01).
- "sigh reversal" in the abstract should read "sign reversal".
- No data or code statement.
- Refs. [1], [2]: Nature volume is 622, not 662 [C-005] [C-006]. Ref. [18] is in Nature Physics, not Nature Materials [C-007]. Ref. [23]: volume 597, not 579 [C-008].

## 5. Concerns raised at intake

None (standard review).

## 6. References

[6] (theory) supports a top-band reversal in tWSe2, but not the described state at θ0 or a top-band reversal in tMoTe2. [12] supports the two-mode STS method and a proxy reading of layer polarization, not a direct texture measurement. [5] supports the Chern number it is cited for. [11] supports the method statements. [12], [5] and [11] were read as preprints.

## 7. Methods

Sound: separating K from Γ with two STS modes, using Γ as a no-asymmetry control, and showing raw points with smoothed profiles. Gaps: single-period twist angles on an anisotropic lattice; no site-assignment criterion; setpoints and tip height not reported; 78 K resolution; undescribed normalization; one device and one region per angle; no model from LDOS to Chern number; no data statement.

## 8. What would settle the open questions

1. Chern number by transport or compressibility at several angles from about 1.2° to 1.7° (smallest set for I-1).
2. Low-temperature STS on several regions and a second device, with a fitted continuum model giving C (also I-1).
3. Strain-resolved angles and a stated MX/XM criterion (I-2, I-3).
4. Setpoints, Z traces and common-setpoint spectra (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: Chern number sign reversal demonstrated | not established |
| D-02: skyrmion textures directly measured | established in part |
| D-03: polarization is the origin | not established |
| B-05: abrupt MX/XM inversion | established in part |
| B-06: MX enhanced above threshold | established in part |
| C-01: critical angle 1.42° | established in part |
| D-04: flat-band relocation seen | established in part |
| F-02: continuous tunability of topology | not established |
| F-03: sign puzzle resolved | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | fabrication | 1 | Supported | none | High |
| A-02 | twist-angle range | 1 | Partially Supported | Major | Medium |
| A-03 | telling MX from XM | 2 | Unsupported | Major | Medium |
| A-04 | separating K and Γ states | 1 | Supported | none | Medium |
| B-01 | Γ-valley moiré modulation | 1 | Partially Supported | Minor | Medium |
| B-02 | K-valley position and variation | 1 | Partially Supported | Minor | Medium |
| B-03 | K-state site contrast | 2 | Supported | none | High |
| B-04 | layer assignment | 2 | Partially Supported | Minor | Medium |
| B-05 | inversion of the MX/XM contrast | 2 | Partially Supported | Major | Medium |
| B-06 | MX intensity above the threshold | 2 | Partially Supported | Major | High |
| B-07 | inversion only in K states | 2 | Supported | none | High |
| B-08 | energy dependence of the inversion | 2 | Supported | none | High |
| B-09 | equal contrast at 1.42° | 2 | Partially Supported | Minor | Medium |
| B-10 | larger contrast at 1.19° than 1.25° | 2 | Unsupported | Minor | Medium |
| C-01 | critical angle of 1.42° | 2 | Partially Supported | Major | Medium |
| D-01 | Chern number sign reversal demonstrated | 3 | Unsupported | Critical | High |
| D-02 | skyrmion textures measured directly | 3 | Partially Supported | Major | High |
| D-03 | polarization as origin of the reversal | 3 | Unsupported | Critical | High |
| D-04 | relocation of the flat-band wavefunction | 2 | Partially Supported | Major | Medium |
| D-05 | attribution to piezoelectric and ferroelectric competition | 2 | Partially Supported | Minor | Medium |
| D-06 | relaxation as further support | 2 | Unsupported | Minor | Medium |
| E-01 | opposite Chern numbers in the two systems | 1 | Supported | none | Medium |
| E-02 | predicted reversal in both materials | 1 | Supported | none | High |
| E-03 | the state at the critical angle | 1 | Contradicted | Major | Medium |
| F-01 | first confirmation of the inversion | 2 | Cannot Evaluate | Minor | Low |
| F-02 | continuous tunability of topology | 3 | Unsupported | Critical | High |
| F-03 | the sign puzzle is resolved | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Nat. Commun. 15, 4223 (2024) | full_text | confirmed |
| C-002 | Zhang et al., Nat. Phys. 21, 1217 (2025) | full_text | confirmed |
| C-003 | Foutty et al., Science 384, 343 (2024) | full_text | confirmed |
| C-004 | Thompson et al., Nat. Phys. 21, 1224 (2025) | full_text | confirmed |
| C-005 | Cai et al., Nature 622, 63 (2023) | abstract | confirmed |
| C-006 | Park et al., Nature 622, 74 (2023) | abstract | confirmed |
| C-007 | Huang et al., Nat. Phys. 17, 715 (2021) | abstract | confirmed |
| C-008 | Li et al., Nature 597, 650 (2021) | abstract | confirmed |
| C-009 | Li et al., Nature 625, 494 (2024) | abstract | corrected |
| C-010 | Kim et al., Nano Lett. 16, 1989 (2016) | abstract | confirmed |

## Appendix C: Limits of this review

- The journal version and its Supplemental Material were not read (publisher returned HTTP 403).
- C-002, C-003 and C-004 were read as arXiv preprints; their supplements were not checked.
- Periods and profile values were measured from the published images, not raw data. Scan drift cannot be separated from strain.
- Refs. [1], [2], [18], [23], [31] and [32] were read as abstracts only; of the remaining references only the bibliographic records were checked.
- No human has checked this review.
