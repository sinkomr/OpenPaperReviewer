# Review of "Gate-tunable large second-order and third-order nonlinear Hall effect in topological insulator BiSbTeSe2"

| | |
|---|---|
| Paper | arXiv:2610.05713v1 |
| Notices on the paper | none found. The listing gives a published version (Phys. Rev. Materials 10, 104202; doi:10.1103/y55k-pvgq) that could not be read |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports gate-tunable second- and third-harmonic transverse voltages in thin BiSbTeSe2 devices, calls them large nonlinear Hall effects, ranks the second-order efficiency above earlier topological insulators, and assigns both to scattering and band-geometry mechanisms by temperature scaling. The measured voltages, their gate dependence and sign changes, and a 300 K second-harmonic signal are shown. What is not secured is that the signals are intrinsic responses, and the mechanisms: the second-order scaling needs three fits with sign-changing slopes at a gate point where carrier population changes with temperature.

**In plain language.** Pushing an alternating current through these thin crystals produces small sideways voltages at two and three times the drive frequency, and gate voltages change them strongly. The measurements themselves are clear. The explanation of where the voltages come from is not yet tested well, and the supporting supplementary file was not available.

## 2. What the paper establishes

- Gate control with sign changes of both harmonic voltages (B-02, B-03, B-04); the dual-gate maps are a strong data set.
- Lead-swap parity and near frequency independence, arguing against capacitive pickup (A-04, A-06, A-07).
- Power-law current dependence (A-09) and the plotted efficiencies at one gate point (C-07).
- A temperature-driven sign change of the second-order signal (C-02) and the loss of the third-order signal by 250 K (C-05).
- The surface point-group argument that third order needs broken C3 symmetry (E-02, E-03), compatibility of a twofold angle dependence with that (E-04), and no earlier experimental report found (F-01, low confidence).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Second-order mechanism is not identified by the scaling (D-03, D-01, D-05)

Fig. 3c needs three lines over windows of 7, 3 and 4 points, with negative, positive and near-zero slopes, and Gxx² is not monotonic in temperature. The scaling reading assumes that temperature changes only the scattering time (C-001, C-007); near neutrality, with a sign change in the signal, this is not shown. A BCD term would also need the threefold surface symmetry to be broken (C-001); the paper proposes a possible reduction to Cs for the disk device but does not show it for the fitted device. The data remain compatible, window by window, with a skew-scattering term plus a constant, which is what survives of the "consistent with" statement; neither term is identified. Scaling at fixed carrier density, after artefact controls, would resolve it.

#### I-2: Intrinsic origin of the harmonics is not secured (B-01, C-01, A-05, A-08)

Swapping both lead pairs shows second-order parity but does not exclude thermoelectric or bias self-gating signals; the checks meant to do so are in Figs. S13–S16, not available. A calculation with assumed inputs (B-01) gives a longitudinal self-gating second harmonic of about 76 µV, of which a fraction Vxy/Vxx would reach the Hall probes. At the 0.09 measured at zero gate that is about 7 µV, small beside the 150 µV peak; the fraction at other gates is not reported, and the term would be odd across the resistance maximum, like the data. It is far too small to explain the third harmonic. This is a hypothesis, not a finding that the signals are artefacts. A balanced current drive, V2ω_xx and linear Vxy at the operating gates would decide it. The same applies to the 300 K signal.

#### I-3: Third-order mechanism is not discriminated (D-04, D-02)

One line follows η3 roughly from 15 to 150 K, but the 10 K point lies about 0.7 V⁻² below it and high-temperature points about 1 V⁻² above it, and both variables vary steadily with temperature. In the disk device the V3ω angle form (cos 2θ) is that of the linear transverse voltage implied by the Vxx anisotropy, so mixing by, for example, self-heating (hypothesis) is not excluded. Linear Vxy(θ) would test it.

#### I-4: Efficiency ranking rests on a size-dependent ratio (C-09, C-08)

V⊥/V∥² equals E⊥/E∥² times W/L². No BSTS dimensions are given and the comparison table is unavailable. A factor of 10³ or more over Bi2Se3 is plausible for µm-scale flakes (assumption) but not shown. Dimensions and normalized coefficients would resolve it.

#### I-5: Third-order comparison is absent (C-10)

The abstract says the third-order efficiency is comparable to earlier values; the available text gives none.

#### I-6: Second-order angle data are not fully described by the stated tensors (E-05, E-01)

In Fig. 5b the second harmonic at θ and θ+180° does not cancel (sums of −16 to −26 µV at 0–60°, reading ±2 µV). Any second-order tensor requires cancellation, assuming θ+180° is the reversed configuration. The Vxx and V3ω fits are close.

#### I-7: Explanation of the third-order gate dependence (B-08)

The 1/|E_F| law is attributed to works on a different effect and symmetry class with |E_F|⁻³ or |μ|⁻³ dependences (C-002, C-004), and the limiting argument does not fix sign or peaks. One of those works has a 1/|E| limit of its two-surface magnetoresistance form, which is not a third-order law.

## 4. Minor and cosmetic points

- Vxy is called vanishingly small but is about 9 % of Vxx in Fig. 1a (A-02).
- "Ohmic contacts" is inferred from a four-probe voltage (A-01).
- Signals far from the neutrality point are reduced, not near zero (B-05).
- A surface-state role is inferred from raw voltages at fixed current, which grow where resistance is largest for many mechanisms (B-06).
- Per-surface sign reversal rests on a Rashba material (B-09).
- The surface-transport cause of the third-order decay is asserted (C-06); strain is dismissed without a measurement (E-07); no device function is demonstrated (F-03).
- Gate voltages of Fig. 1b–f are not stated; B-10, B-11, B-07, C-04, E-06 rest on unavailable figures; C-03 and F-02 could not be checked.
- Ref. 53 is a placeholder URL.

## 6. References

Ref. 22 supports the existence of a Bi2Se3 signal and surface cancellation but has no gate study. Refs. 55 and 56 do not give the third-order law attributed to them (Ref. 56 has a related limit for magnetoresistance). Ref. 48 supports the symmetry statements. Refs. 20 and 14 were read only as abstracts and do not settle the uses made of them. Refs. 15, 17, 18, 25, 27 and 32 (comparison values) were not read.

## 7. Methods

Sound: harmonic detection with a frequency series, dense dual-gate mapping, a disk geometry for angle dependence. Gaps: artefact controls (longitudinal harmonics, drive symmetry), normalization by device size, scaling assumptions, parity of angle data, uncertainties, supplement and data access.

## 8. What would settle the open questions

1. **Smallest set for I-1:** scaling at fixed carrier density with disorder or thickness as the variable, after item 2.
2. Balanced versus grounded drive, V2ω_xx, V3ω_xx and linear Vxy on the gate and angle sweeps.
3. Device dimensions and E⊥/E∥ⁿ for all compared systems.
4. Supplementary figures and tables; reversed-configuration raw data for Fig. 5.
5. A quantitative gate model for the two surfaces.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: large second- and third-order NLHE observed | established in part |
| B-02: both gate-tunable | established |
| C-01: second order up to room temperature | established in part |
| C-09: higher efficiency than earlier TIs | established in part |
| C-10: third-order efficiency comparable | not established |
| D-03: second-order mechanisms | established in part |
| D-04: third-order mechanisms | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ohmic contacts | 1 | Partially Supported | Minor | Medium |
| A-02 | Linear Hall voltage | 1 | Contradicted | Minor | High |
| A-03 | R(T) and surface states | 1 | Supported | none | Medium |
| A-04 | V2ω reverses on lead swap | 1 | Supported | none | High |
| A-05 | Lead reversal excludes heating | 2 | Unsupported | Major | High |
| A-06 | V3ω unchanged on swap | 1 | Supported | none | High |
| A-07 | Frequency independence | 1 | Supported | none | Medium |
| A-08 | Contact-junction and heating checks | 2 | Cannot Evaluate | Major | High |
| A-09 | Power-law scaling with current | 1 | Supported | none | Medium |
| B-01 | Large second- and third-order NLHE are observed | 2 | Partially Supported | Major | Medium |
| B-02 | Both responses are gate-tunable | 2 | Supported | none | High |
| B-03 | V2ω changes sign across the resistance maximum | 1 | Supported | none | High |
| B-04 | V3ω sign reversals at 5.8 and 7.2 V | 1 | Supported | none | Medium |
| B-05 | Signals approach zero far from the CNP | 1 | Partially Supported | Minor | High |
| B-06 | Surface states play an important role | 2 | Partially Supported | Minor | Medium |
| B-07 | Valley and peak under different gate sweeps | 1 | Cannot Evaluate | Minor | High |
| B-08 | Two-surface model explains V3ω | 2 | Unsupported | Major | High |
| B-09 | Each surface reverses V2ω at the CNP | 2 | Partially Supported | Minor | Medium |
| B-10 | Tenfold second-order enhancement over gate-free | 1 | Cannot Evaluate | Minor | High |
| B-11 | Third order rises from nearly negligible | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Second-order NLHE up to room temperature | 2 | Partially Supported | Major | Medium |
| C-02 | Sign change near 50 K and extremum near 100 K | 1 | Supported | none | High |
| C-03 | Contrast with BCD-induced behaviour | 2 | Cannot Evaluate | Minor | Medium |
| C-04 | Verified in D4 | 1 | Cannot Evaluate | Minor | High |
| C-05 | V3ω falls to 0.15 µV at 250 K | 1 | Supported | none | Medium |
| C-06 | Decay caused by loss of surface-state transport | 2 | Unsupported | Minor | Medium |
| C-07 | Efficiencies of 0.3 V⁻¹ and 5 V⁻² | 1 | Supported | none | High |
| C-08 | Three orders above Bi2Se3 | 3 | Partially Supported | Major | Medium |
| C-09 | Higher efficiency than previous TI systems | 3 | Partially Supported | Major | Medium |
| C-10 | Third-order efficiency comparable to previous values | 2 | Cannot Evaluate | Major | High |
| D-01 | η2 linear in Gxx² | 2 | Partially Supported | Major | High |
| D-02 | η3 linear in Gxx² | 2 | Partially Supported | Major | Medium |
| D-03 | Second order from skew scattering plus BCD or side jump | 2 | Partially Supported | Major | Medium |
| D-04 | Third order from BPT plus higher-order skew scattering | 2 | Partially Supported | Major | Medium |
| D-05 | Fitted slopes show evolving skew scattering | 2 | Unsupported | Minor | Medium |
| E-01 | Twofold Vxx and V3ω, onefold V2ω | 2 | Partially Supported | Major | Medium |
| E-02 | Point groups that forbid third order | 1 | Supported | none | High |
| E-03 | C3 breaking is required | 1 | Supported | none | High |
| E-04 | Twofold V3ω compatible with BPT | 2 | Supported | none | Medium |
| E-05 | Angle data described by Cs susceptibility tensors | 2 | Partially Supported | Major | Medium |
| E-06 | D2 reproducibility excludes geometry | 2 | Cannot Evaluate | Minor | High |
| E-07 | Strain unlikely dominant | 2 | Unsupported | Minor | Medium |
| F-01 | No third-order NLHE in strong 3D TIs before | 2 | Supported | none | Low |
| F-02 | Gate tunability of earlier TI work is weak | 1 | Cannot Evaluate | Minor | Medium |
| F-03 | Platform for NLHE-based devices | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He et al., Bi2Se3 (arXiv:2012.13249) | full text | confirmed |
| C-002 | Fu et al., HgTe BMR (arXiv:2111.15594) | full text | confirmed |
| C-003 | Nag et al. (arXiv:2209.06867) | full text | confirmed |
| C-004 | Xiang et al. (arXiv:2209.15442) | full text | confirmed |
| C-005 | Lu et al., BiTeBr | abstract | confirmed |
| C-006 | Liu et al., BCP (arXiv:2106.04931) | full text | confirmed |
| C-007 | Kang et al., WTe2 (arXiv:1809.08744) | full text | confirmed |
| C-008 | Kumar et al., TaIrTe4 | abstract | confirmed |
| C-009 | Xu et al., BSTS quantum Hall | abstract | confirmed |
| C-010 | Hu et al., SnTe (Ref. 15) | metadata | unverified |
| C-011 | N. Wang et al., antiferromagnet (Ref. 17) | metadata | unverified |
| C-012 | Gao et al., heterostructure (Ref. 18) | metadata | unverified |
| C-013 | X. Wang et al., Bi2Te3 (Ref. 25) | metadata | unverified |
| C-014 | Kumar et al., Bi2Te3 (Ref. 27) | metadata | unverified |
| C-015 | N. Wang et al. (Ref. 32) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary figures S1–S16 and Tables S1–S2 were not available; the publisher page returned HTTP 403. The published version was not read and may differ.
- Comparison references 15, 17, 18, 25, 27, 32 were not opened (C-010 to C-015, unverified).
- "Full text" sources were arXiv versions, read in the relevant sections.
- Values were read from figure images; no raw data.
- The self-gating and anisotropy estimates are calculations and hypotheses with assumed inputs.
