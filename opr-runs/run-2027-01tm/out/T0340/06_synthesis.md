# Review of "Evidence of Spin-Valley Coupling in Dirac Material BaMnBi2 Probed by Quantum Hall Effect and Nonlinear Hall Effect"

| | |
|---|---|
| Paper | J. Phys.: Condens. Matter 38, 025502 (2026), doi:10.1088/1361-648X/ae3413; read as arXiv:2512.24395v3 with the publisher's supplement |
| Notices on the paper | none found (arXiv, publisher page, Crossref) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport and second-harmonic transport on BaMnBi2. The data show quantum oscillations of a small quasi-two-dimensional pocket, Hall flattenings that follow B cos(theta), and a transverse second-harmonic voltage in two devices. The headline degeneracy of 4 is not established: it is obtained from 1/rho_xy although rho_xx is comparable to rho_xy. Inverting the resistivity tensor, from values read off the paper's figures, gives about 1.8 from the step for the main sample, and single plateaus give 3.4 and 2.3, so no consistent value follows. A developed quantum Hall state is not shown. The nonlinear signal is real at the level of the data shown, but an intrinsic Berry curvature dipole origin is not isolated.

**In plain language.** The authors say electrons in this crystal come in four equivalent families with locked spin and momentum. Their main count uses a shortcut that does not hold for their data, and the fuller calculation does not give one consistent number. A second electrical effect they report is seen, but its cause is not pinned down.

## 2. What the paper establishes

- Quantum oscillations from about 5 T with a frequency near 11-13 T, agreeing with an independent 12.9 T (B-01, C-03, C-09).
- Hall flattenings near 8.5 and 23 T, set by B cos(theta) and flat to 20 K (B-02, B-06, B-09).
- Large resistivity anisotropy (B-05) and twin domains consistent with an orthorhombic structure (A-02).
- A transverse second-harmonic voltage, quadratic at low current and independent of frequency, seen in two devices and up to 300 K (D-01, D-02, D-08, D-12).

## 3. Main problems

Numbers marked "read off" are my readings of published figures, uncertain by a few per cent.

### 3.1 Critical

#### I-1: The degeneracy of 4, and the contrast with BaMnSb2, are not established (C-04, E-03)

The step of 1/rho_xy, 1150 (ohm cm)^-1, divided by 2e^2/(hc) (c = 24.2 angstrom) gives 3.6. That equals the Hall conductivity step only if rho_xx << rho_xy. In Fig. 1d,e rho_xx/rho_xy is 0.77 at 8.5 T and 0.33 at 23 T. With sigma_xy = rho_xy/(rho_xx^2+rho_xy^2) the values are 1099 and 537 (ohm cm)^-1 (read off), a step of 562 and s = 1.8. Sample C gives 2.8 by the paper's route and 1.0 by inversion. The best reply is the 23 T plateau alone, where rho_xx/rho_xy is smallest: read as filling 1/2 it gives 3.4, but 8.5 T gives 2.3 and sample C 2.2 and 1.4. This does not show that s = 2; it shows that these data do not fix s. The contrast with BaMnSb2 (degeneracy 2, established there with quantized plateaus and vanishing sigma_zz or a very large Hall angle) rests on the same number.

### 3.2 Major

#### I-2: A developed quantum Hall state is not shown (C-01, C-02, B-12)

There is no vanishing sigma_xx or sigma_zz, and the Hall ratio rho_xy/rho_xx is only 1.3 and 3.0. The half-integer values of Fig. 3a fix only a ratio near 3 between the two 1/rho_xy plateaus; the inverted Hall conductivities are in a ratio near 2.05. Sample C has no rho_xx minimum at 23 T. The oscillation phase agrees with a pi Berry phase reported independently.

#### I-3: The density cross-check does not support s = 4, and alternatives are set aside on it (C-05, C-08, C-10)

n_SdH = 0.92e19 (1.04e19 with the 13 T of sample A) against n_Hall = 0.69e19 cm^-3 is a 33-50 per cent mismatch; s = 2 would be 25-33 per cent low. Kondo et al. tentatively report a second set of pockets (61 T) that a single-band Hall density ignores. Dead layers and inhomogeneous transport therefore remain open, and "two pairs of cones" has no measured support.

#### I-4: Valley splitting does not explain away the 23 T behaviour (B-11)

The temperature dependence at 23 T is attributed to valley splitting, but no split level is resolved there; incomplete quantization explains the same data. The only feature offered is one weak maximum near 33 T, whose reading is itself open (C-13, C-14 in section 4).

#### I-5: An intrinsic Berry curvature dipole is not isolated (D-07, D-09, E-02)

In S. Fig. 9b E_perp/E^2 rises from 0.30 to 0.86 with sigma^2 (intercept 0.27), and the S. Fig. 9c line has a large negative intercept, so sigma2 is not proportional to sigma. There is no measurement with current rotated relative to the polar axis, and heating is not excluded (D-05): resistance is almost temperature independent at low T, so a linear first harmonic cannot detect it, while the second harmonic falls by about half from 2 to 10 K. The supplement itself says skew and side-jump scattering cannot be fully ruled out. Even an intrinsic dipole would show broken inversion symmetry, not spin-valley locking.

#### I-6: The evidence for a spin-valley-locked state is compatibility, not a test (E-01)

Neither measurement senses spin or distinguishes four spin-polarized valleys from two spin-degenerate ones. The state rests on the calculation and earlier work of Kondo et al.; the present data are compatible with it.

## 4. Minor and cosmetic points

- A-03 (Cosmetic): The c-axis data are from sample B; C is a second in-plane sample.
- B-03 (Minor): Holds at the lower minimum; at 23 T rho_zz shows a shoulder, not a maximum.
- B-04 (Minor): Large anisotropy fits weak coupling; coherent or incoherent interlayer transport is not decided.
- B-07 (Minor): rho_xy is flat to 40 degrees at 10 T but falls about 13 percent at 23 T.
- B-08 (Minor): The cos-squared line is not a discriminating null for a quasi-2D metal.
- C-06 (Minor): 0.92e19 follows from 11.5 T (sample B); sample A has 13 T, giving 1.04e19.
- C-07 (Minor): The calculation shows the extra pockets, but the source argues they are not at the Fermi level.
- C-11 (Minor): A small mass is shown; the value needs an unstated field window.
- C-12 (Minor): Lower than the 0.13-0.14 values; "comparable" to 0.05 depends on the window.
- C-13 (Minor): The 33 T maximum may come from a second oscillation frequency, which is not discussed; valley splitting is only suggested.
- C-14 (Minor): Tilt independence does not exclude Zeeman splitting: for spins locked out of plane, Zeeman over cyclotron energy is tilt independent for any g (Kondo et al.; Sakai et al.).
- C-15 (Minor): A suggestion by analogy with no calculation; the cited paper does not contain the term.
- C-16 (Cosmetic): Kondo et al. is Ref. 21; Ref. 20 is a BaMnSb2 study with no such structure.
- D-04 (Minor): V_par is near zero to 7 mA then jumps negative; mixing would scale with V_perp.
- D-05 (Minor): Resistance is almost temperature independent at low T, so a linear 1f voltage cannot detect heating.
- D-06 (Minor): Fitting a fourth-order term does not identify it while heating is open.
- D-10 (Minor): The printed formula has wrong units, and panels 9b and 9c differ in scale by about 3e5.
- D-11 (Minor): S. Fig. 9a is at 5 mA and reaches about 0.2 µV with plateaus; 0.6 µV is the 10 mA value.
- D-13 (Minor): Data end near TN with noise near half the signal; nothing is tested across it.
- D-14 (Minor): Symmetry implies partial cancellation; the size of the suppression is not measured.
- D-15 (Cosmetic): The stripe widths are tens of micrometres; lengths are hundreds.
- E-06 (Minor): Ref. 21 already presents evidence for spin-valley coupling in BaMnBi2.
- E-07 (Minor): No protection property is measured or argued.
- Text that is not a claim in the registry: S. Fig. 3 labels two reflections (004) (see A-01); "alpha pockets near the Y point" mixes the axes of Ref. [21] with the rotated axes of Fig. 1b (see C-09).

## 5. Concerns raised at intake (focused only)

None: standard review.

## 6. References

Record checks of the reference list found no reference that contradicts its bibliographic record among those matched (see 01_checklist_and_references.md). Ten sources behind the main claims were read as arXiv versions (04_references/). The most consequential problems: Ref. [20] is Sakai et al., on BaMnSb2, but is cited as "Kondo et al." for a double minimum (C-16) and is cited for a q-quadratic term it does not contain (C-15); Ref. [21] argues that the diagonal pockets behind the count of 10 do not reach the Fermi level (C-07).

## 7. Methods

The central gap is the use of 1/rho_xy without tensor inversion. Others: no uncertainties or device dimensions, no stated FFT window for the mass, no current-direction or thermal controls for the second harmonic, and a dimensionally wrong formula in the supplement, printed as (V_perp I^2 l^3)/(V_par w^2 d)^2 instead of I V_perp l^3/(V_par^3 w^2 d) (D-10). See 05_methods.md.

## 8. What would settle the open questions

1. sigma_xy and sigma_xx in e^2/h per layer, from matched dimensions, on two or more crystals (I-1, I-2).
2. A two-band Hall fit including the 61 T pockets (I-3).
3. Higher field, to resolve or not resolve split levels at 23 and 33 T (I-4).
4. A single-domain device with current along and across the polar axis, a thermometer on the chip, and a general scaling fit (I-5).
5. A spin-sensitive probe such as spin-resolved ARPES (I-6).

## 9. Assessment of the headline claims

| Headline claim | established | established in part | not established | contradicted |
|---|---|---|---|---|
| E-01: Evidence for the spin-valley-locked state |  | x |  |  |
| C-01: Stacked quantum Hall effect |  | x |  |  |
| C-04: Spin-valley degeneracy of 4 |  |  | x |  |
| D-01: Second-harmonic Hall signal | x |  |  |  |
| D-07: Intrinsic Berry-curvature-dipole contribution |  | x |  |  |
| E-02: NLHE as evidence of valley-contrasted Berry curvature |  | x |  |  |
| E-03: Contrast with BaMnSb2 |  |  | x |  |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal quality | 1 | Supported | none | High |
| A-02 | Orthorhombic structure from domains | 1 | Supported | none | High |
| A-03 | Which samples were measured | 1 | Contradicted | Cosmetic | High |
| B-01 | Quantum oscillations from about 5 T | 1 | Supported | none | High |
| B-02 | Hall plateau features at the rho_xx minima | 1 | Supported | none | High |
| B-03 | rho_zz out of phase with rho_xx | 1 | Partially Supported | Minor | High |
| B-04 | Interlayer tunneling despite metallic rho_zz | 2 | Partially Supported | Minor | Medium |
| B-05 | Resistivity anisotropy | 1 | Supported | none | High |
| B-06 | Plateau heights independent of tilt | 2 | Supported | none | High |
| B-07 | Angle independence at 10 and 23 T | 2 | Partially Supported | Minor | High |
| B-08 | Departure from cos^2(theta) | 2 | Unsupported | Minor | Medium |
| B-09 | Temperature range of plateaus and oscillations | 1 | Supported | none | High |
| B-10 | Temperature independence at 10 T | 2 | Supported | none | Medium |
| B-11 | 23 T deviations attributed to valley splitting | 2 | Unsupported | Major | High |
| B-12 | Reproduction in sample C | 2 | Partially Supported | Major | High |
| C-01 | Stacked quantum Hall effect | 2 | Partially Supported | Major | High |
| C-02 | Half-integer quantization | 2 | Partially Supported | Major | High |
| C-03 | Small oscillation frequency | 1 | Supported | none | Medium |
| C-04 | Spin-valley degeneracy of 4 | 2 | Unsupported | Critical | High |
| C-05 | Carrier-density cross-check | 2 | Unsupported | Major | High |
| C-06 | n_SdH of sample A | 1 | Contradicted | Minor | High |
| C-07 | Expected degeneracy of 10 | 1 | Partially Supported | Minor | High |
| C-08 | Dead layers dismissed | 2 | Unsupported | Major | High |
| C-09 | Frequency matches the alpha pocket | 1 | Supported | none | High |
| C-10 | Two pairs of spin-valley cones | 2 | Unsupported | Major | High |
| C-11 | Effective mass 0.027 m0 | 2 | Partially Supported | Minor | Medium |
| C-12 | Mass compared with other compounds | 1 | Partially Supported | Minor | Medium |
| C-13 | 33 T feature as valley splitting | 2 | Unsupported | Minor | Medium |
| C-14 | Zeeman splitting argued unlikely | 2 | Contradicted | Minor | High |
| C-15 | q-quadratic origin | 2 | Unsupported | Minor | High |
| C-16 | Double minimum attributed to Ref. 20 | 1 | Contradicted | Cosmetic | High |
| D-01 | Second-harmonic Hall signal | 2 | Supported | none | High |
| D-02 | Sign reversal | 1 | Supported | none | High |
| D-03 | Nonlinear Hall angle | 1 | Supported | none | High |
| D-04 | Longitudinal signal as geometric mixing | 2 | Unsupported | Minor | High |
| D-05 | Deviation not due to heating | 2 | Unsupported | Minor | High |
| D-06 | Quartic term as higher-order response | 2 | Unsupported | Minor | Medium |
| D-07 | Intrinsic Berry-curvature-dipole contribution | 2 | Partially Supported | Major | High |
| D-08 | Reproduction in sample E | 1 | Supported | none | High |
| D-09 | Scaling with conductivity | 2 | Contradicted | Major | High |
| D-10 | Formula for the nonlinear conductivity | 1 | Contradicted | Minor | High |
| D-11 | Value at 2 K | 1 | Partially Supported | Minor | High |
| D-12 | Signal at 300 K | 1 | Supported | none | Medium |
| D-13 | Magnetic order plays no role | 2 | Unsupported | Minor | Medium |
| D-14 | Suppression by domains | 2 | Partially Supported | Minor | Medium |
| D-15 | Domain size | 1 | Partially Supported | Cosmetic | High |
| E-01 | Evidence for the spin-valley-locked state | 2 | Partially Supported | Major | Medium |
| E-02 | NLHE as evidence of valley-contrasted Berry curvature | 2 | Partially Supported | Major | Medium |
| E-03 | Contrast with BaMnSb2 | 2 | Unsupported | Critical | Medium |
| E-04 | Origin of the difference | 1 | Supported | none | Medium |
| E-05 | No earlier QHE demonstration | 1 | Supported | none | Medium |
| E-06 | Only known bulk example beyond TMDCs | 1 | Partially Supported | Minor | Medium |
| E-07 | Device potential and topological protection | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kondo et al. 2021 | full_text (arXiv version) | confirmed |
| C-002 | Liu et al. 2021 | full_text (arXiv version) | confirmed |
| C-003 | Sakai et al. 2020 | full_text (arXiv version) | confirmed |
| C-004 | Li et al. 2016 | full_text (arXiv version) | confirmed |
| C-005 | Min et al. 2023 | full_text (arXiv version) | confirmed |
| C-006 | Sodemann and Fu 2015 | full_text (arXiv version) | confirmed |
| C-007 | Du et al. 2019 | full_text (arXiv version) | confirmed |
| C-008 | Kang et al. 2019 | full_text (arXiv version) | confirmed |
| C-009 | Masuda et al. 2016 | full_text (arXiv version) | confirmed |
| C-010 | Mao et al. 2001 | full_text (arXiv version) | confirmed |

## Appendix C: Limits of this review

- Values of rho_xx, rho_xy and second-harmonic voltages were read from published figures; no raw data were used.
- All outside sources were read as arXiv versions, not the published ones.
- The conductivity inversion assumes isotropy in the plane and that rho_xx and rho_xy of one sample are measured with correct geometry factors; twins are present.
- The literature search was limited to sources behind the claims; no exhaustive search for prior work.
- The sources the paper cites for other compounds' effective masses ([32]-[35], C-12) and its refs. [45], [50] were not opened; no finding above Minor depends on them.
- No human has checked this review.
