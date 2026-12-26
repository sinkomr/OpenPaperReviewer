# Review of "Imaging superconducting weak spots through vortex-assisted THz near-field photovoltage"

| | |
|---|---|
| Paper | arXiv:2607.00914, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper scans a THz-illuminated AFM tip across a current-biased NbN strip and records the change in strip voltage at the tapping frequency. It reports enhanced signal near the edges and narrow peaks inside the strip, both varying non-monotonically with current, and attributes them to vortex–antivortex pair nucleation at defects of reduced superfluid density. The measured observations largely hold, above all one clear peak about 300 nm wide that keeps its position over many bias currents. The interpretation is much less secured. Detection at the fundamental tapping frequency, with no isolation control, does not show how much of V_PV is near-field; a plain bolometric response of a biased superconductor, which the data do not exclude, would give the same trends; and no defect or superfluid density is measured at any peak. No claim is judged Critical: each headline statement survives in a narrower form.

**In plain language.** A very fine tip focuses terahertz light onto a superconducting strip and the voltage across the strip changes, more in some spots than others. That is a promising way to look for weak spots. The paper has not yet shown that the signal comes only from the light under the tip, or that whirlpools of current (vortices), rather than simple local warming, produce it.

## 2. What the paper establishes

- The film's superconducting transition, its shift of 0.18 K under far-field THz light, and photon energy above the gap (A-01, A-02, A-05).
- A voltage response that is enhanced near the strip edges, with a localized peak at 12.52 µm (C-01), of width 300 ± 30 nm (C-02) and non-monotonic in current (C-03, C-07).
- Features a few hundred nm wide resolved at 2.52 THz (B-03), and peaks that hold position within mapping runs (C-08).
- Onset near I_c, correlation with dV/dI and broadening with temperature (D-02, D-04, D-05).
- No earlier THz-frequency example of this measurement on a superconductor was found (B-01, Low confidence; a mid-infrared precedent exists [C-007]).

Comparing V_PV with transport taken under the same far-field illumination, at three temperatures, is a sound design.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The signal is not shown to be wholly near-field (B-02)

V_PV is demodulated at Ω ≈ 60 kHz; the 3–100 kHz filter excludes 2Ω (p.9). No harmonic, approach-curve or beam-off control is shown. The offset of about −0.6 µV over bare substrate and in the strip centre (Fig. 1d) is consistent with a constant that can be subtracted, as the paper does for Fig. 4d, and does not affect the position dependence. The group's earlier work cited here says first-harmonic data can contain far-field contributions [C-002]; two of the other works cited for the detection use higher harmonics [C-003, C-017]. First-harmonic detection does have a precedent on a superconductor [C-007]. The narrow peaks are evidently tied to tip position; the zero level and the micrometre-scale edge profile are not established as near-field. Resolution: nΩ scans, approach curves, a beam-off scan.

#### I-2: Vortex nucleation is not separated from local heating (E-01, E-02, E-08)

The evidence is a correlation with dV/dI and a TDGL map. A current-biased superconductor near its transition gives a near-field signal by local heating alone [C-007]; such a signal would be expected to peak at the resistive transition, vanish in the normal state and be larger where Tc is lower. An order-of-magnitude estimate from Fig. 4 (|∂V/∂T| ≈ 5 V/K for the strip, a heated patch 0.5–1 µm across weighted by its share of the strip area) needs about 4–20 mK of local heating for 1 µV, against a 180 mK shift from the far-field beam; the estimate is good to a factor of several. One cited support, on NbN films, reports a bolometric response near Tc [C-006]. The simulation shows that V–AV nucleation can produce the pattern, with the defect placed by hand (see E-05 below). Established: V_PV follows the current-driven resistive state, and vortex nucleation is one possible origin. The same applies to the reading of the maximum as sensitivity to a change of vortex regime (E-08). Resolution: field, power and polarity dependence; simulation inputs and controls.

#### I-3: The peaks are not identified as defects of reduced superfluid density (E-03, F-01)

No superfluid density, gap or composition is measured at a peak, and the paper says one-to-one correlation with electron microscopy is not possible (p.7). Nb-depleted regions elsewhere are in a supplement that was not available. Established: local enhancements of photoresponse; defects are a hypothesis. Resolution: correlative STEM/EDX at the 12.52 µm site, or a strip with an engineered weak spot.

## 4. Minor and cosmetic points

- A-04: ρn = 1006 µΩ·cm is called close to literature values; ref. 15 reports 50–448 µΩ·cm [C-004].
- A-03, F-05: SEM, XRD and EDX evidence is in a supplement not supplied (Cannot Evaluate).
- B-04 (cosmetic): "almost 400 times" uses the wavelength; with the paper's 100 µm limit it is 330.
- B-05: 100 nm resolution is not shown with these tips.
- C-04, C-05: the weaker peaks in Fig. 3 are about twice the scatter; a single-trace ACF does not separate peaks from correlated background.
- C-06: 470 ± 110 nm against 300 ± 30 nm is a 1.5σ difference.
- D-01: at 13.82 K the map shows mostly noise. D-03: at 14.02 K the V_PV maximum is well below the broad dV/dI maximum.
- E-05: the simulation's qualitative features match Fig. 4e, but its plotted current densities (1.2–1.6×10⁻³) exceed the depairing value 1.09×10⁻³ of the stated equation at T/Tc = 0.98, and the |ψ| scale reaches 0.98 where that equation gives 0.14, unless normalisations not given are in use.
- E-06: the paper's own numbers give w/ξ(0) ≈ 3×10³, not 10⁴.
- E-07: no V–AV binding energy is computed.
- F-02: a tip-limited width is not the defect size.
- F-04: "less disruptive" is not quantified.
- Presentation: Fig. 3a colour-bar signs are reversed; Fig. 3 caption swaps panels c and d; Fig. 2a has an unexplained abrupt change near 420 µA.

## 5. Concerns raised at intake

None (standard review; the run was not interactive).

## 6. References

Refs 16, 29 and 37 support their use. Refs 14, 20, 22, 15, 36 and the group 2, 27, 28, 31, 33 support it in part (different system or regime). Ref. 21 uses higher harmonics, not the fundamental for which it is cited, and ref. 32 reports a bolometric response near Tc. Ref. 38 could not be read. An uncited mid-infrared study of near-field bolometric photocurrent on a biased Nb structure [C-007] is directly relevant. Several were read only as preprints or abstracts.

## 7. Methods

- Near-field isolation: gap (first harmonic, no controls).
- Zero, sign and background: gap.
- Features and fits: sound for the main peak; thin for the weaker ones.
- Transport comparison: sound as correlation, not decisive for mechanism.
- Simulation: proportionate hot-spot and defect sizes; units and controls unclear.
- One device; no data statement; supplement unavailable.

## 8. What would settle the open questions

1. Repeat the main line scan at 2Ω (or show approach curves) with beam-off and off-strip controls. (Smallest set for I-1.)
2. Measure V_PV against small perpendicular field, THz power and bias polarity, to separate vortex entry from heating. (I-2.)
3. Structural or compositional analysis of the marked region at a peak, or an engineered weak spot. (I-3.)
4. TDGL input files, unit definitions, and runs without the defect and with a thermal-only model.
5. Independent repeat maps, the supplement and the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: first THz near-field photovoltage nanoscopy in a superconductor | established (as far as searches can tell; low confidence) |
| B-02: the signal is a near-field photovoltage | established in part |
| B-03: 300 nm resolution at 2.52 THz | established |
| C-08: reproducible bulk peaks fixed in position | established |
| E-01: follows the vortex-dissipative state | established in part |
| E-02: enhanced V–AV nucleation at defects | established in part (possible, not discriminated) |
| E-03: peaks are defects of reduced superfluid density | established in part (localized response only) |
| F-01: maps inhomogeneities and vortex-assisted response | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | dark Tc | 1 | Supported | — | High |
| A-02 | far-field bolometric shift | 1 | Supported | — | High |
| A-03 | grain morphology | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | resistivity comparison | 1 | Unsupported | Minor | Medium |
| A-05 | pair-breaking photon | 1 | Supported | — | Medium |
| B-01 | priority of THz near-field photovoltage on a superconductor | 2 | Supported | — | Low |
| B-02 | the signal is a near-field photovoltage | 2 | Partially Supported | Major | Medium |
| B-03 | 300 nm resolution | 2 | Supported | — | Medium |
| B-04 | factor of 400 | 1 | Partially Supported | Cosmetic | High |
| B-05 | 100–300 nm range | 2 | Partially Supported | Minor | High |
| B-06 | topography | 1 | Supported | — | High |
| C-01 | edges and central peak | 1 | Supported | — | High |
| C-02 | mean FWHM | 2 | Supported | — | High |
| C-03 | non-monotonic amplitude | 1 | Supported | — | High |
| C-04 | trace/retrace overlap | 2 | Partially Supported | Minor | Medium |
| C-05 | autocorrelation test | 2 | Partially Supported | Minor | Medium |
| C-06 | broader width | 2 | Partially Supported | Minor | High |
| C-07 | second peak vs current | 1 | Supported | — | Medium |
| C-08 | reproducible peaks fixed in position | 2 | Supported | — | Medium |
| D-01 | edge enhancement at three temperatures | 1 | Partially Supported | Minor | Medium |
| D-02 | onset near Ic | 2 | Supported | — | Medium |
| D-03 | maximum slightly below dV/dI maximum | 2 | Partially Supported | Minor | Medium |
| D-04 | broadening with temperature | 1 | Supported | — | High |
| D-05 | common origin with dV/dI | 2 | Supported | — | Medium |
| E-01 | V_PV follows the vortex-dissipative state | 2 | Partially Supported | Major | Medium |
| E-02 | attribution to V–AV pair nucleation | 3 | Partially Supported | Major | Medium |
| E-03 | peaks are defects of reduced superfluid density | 2 | Partially Supported | Major | High |
| E-04 | vortex resistivity | 1 | Supported | — | Medium |
| E-05 | TDGL reproduces the features | 2 | Partially Supported | Minor | Medium |
| E-06 | experimental width in coherence lengths | 1 | Contradicted | Minor | Medium |
| E-07 | reduced binding energy | 2 | Unsupported | Minor | Medium |
| E-08 | sensitivity to vortex regimes | 2 | Partially Supported | Major | Medium |
| F-01 | maps inhomogeneities and their vortex-assisted response | 2 | Partially Supported | Major | High |
| F-02 | defect size and resolution | 2 | Partially Supported | Minor | High |
| F-03 | factor of 3 over LTLSM | 1 | Supported | — | Medium |
| F-04 | less disruptive than laser microscopy | 2 | Unsupported | Minor | Medium |
| F-05 | Nb-depleted regions | 1 | Cannot Evaluate | Minor | Medium |
| F-06 | outlook | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Woessner, A. et al., Near-field photocurrent nanoscopy on bare and encapsulated graphene, Nature Communications 7, 10783 (2016) | full_text | confirmed |
| C-002 | Batlle Porro, S. et al., Photovoltage microscopy of symmetrically twisted trilayer graphene, Nature Physics 21, 1934-1941 (2025) | full_text | confirmed |
| C-003 | Hesp, N.C.H. et al., Nano-imaging photoresponse in a moiré unit cell of minimally twisted bilayer graphene, Nature Communications 12, 1640 (2021) | full_text | confirmed |
| C-004 | Lamura, G. et al., Granularity-induced gapless superconductivity in NbN films: Evidence of thermal phase fluctuations, Physical Review B 65, 104507 (2002) | full_text | confirmed |
| C-005 | Wu, Y.F. et al., Superconducting NbN and CaFe0.88Co0.12AsF studied by point-contact spectroscopy with a nanoparticle Au array, Physical Review B 101, 174502 (2020) | abstract | confirmed |
| C-006 | Johnson, M.W., Herr, A.M. & Kadin, A.M., Bolometric and nonbolometric infrared photoresponses in ultrathin superconducting NbN films, Journal of Applied Physics 79, 7069-7074 (1996) | abstract | confirmed |
| C-007 | Jing, R. et al., Bolometric Superconducting Optical Nanoscopy (BOSON), arXiv:2504.14547 (2025) | full_text | confirmed |
| C-008 | Ge, J.-Y. et al., Controlled Generation of Quantized Vortex–Antivortex Pairs in a Superconducting Condensate, Nano Letters 17, 5003-5007 (2017) | abstract | confirmed |
| C-009 | Sivakov, A.G. et al., Spatial characterization of the edge barrier in wide superconducting films, Low Temperature Physics 44, 226-232 (2018) | full_text | confirmed |
| C-010 | Zhuravel, A.P. et al., Laser scanning microscopy of HTS films and devices (Review Article), Low Temperature Physics 32, 592-607 (2006) | full_text | confirmed |
| C-011 | Chapman, S.J., Du, Q. & Gunzburger, M.D., A model for variable thickness superconducting thin films, Zeitschrift für angewandte Mathematik und Physik 47, 410-431 (1996) | metadata | unverified |
| C-012 | Zotova, A.N. & Vodolazov, D.Y., Intrinsic detection efficiency of superconducting nanowire single photon detector in the modified hot spot model, Supercond. Sci. Technol. 27, 125001 (2014) | abstract | confirmed |
| C-013 | Berdiyorov, G.R., Milošević, M.V. & Peeters, F.M., Spatially dependent sensitivity of superconducting meanders as single-photon detectors, Applied Physics Letters 100, 262603 (2012) | abstract | confirmed |
| C-014 | Bulaevskii, L.N., Graf, M.J. & Kogan, V.G., Vortex-assisted photon counts and their magnetic field dependence in single-photon superconducting detectors, Physical Review B 85, 014505 (2012) | abstract | confirmed |
| C-015 | Renema, J.J. et al., Experimental Test of Theories of the Detection Mechanism in a Nanowire Superconducting Single Photon Detector, Physical Review Letters 112, 117604 (2014) | abstract | confirmed |
| C-016 | Renema, J.J. et al., Position-Dependent Local Detection Efficiency in a Nanowire Superconducting Single-Photon Detector, Nano Letters 15, 4541-4545 (2015) | abstract | confirmed |
| C-017 | Hesp, N.C.H. et al., Cryogenic nano-imaging of second-order moiré superlattices, Nature Materials 23, 1664-1670 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Notes 1, 2, 5 and Figs. S2, S6 were not available; no data or code.
- Plot values were read from the embedded figure images; the trace/retrace correlation comes from a rough pixel digitisation with overlap occlusion.
- Refs 14, 15, 20, 21, 22, 36, 37 were read as preprints; refs 2, 16, 27, 28, 29, 31, 32, 33 as abstracts; ref. 38 not read, so citation verification is partial. Refs 1, 3–13, 17–19, 23–26, 30, 34, 35, 39 were checked at most as records (ref. 23 not checked).
- The literature search for prior work was two or three web searches, not exhaustive.
