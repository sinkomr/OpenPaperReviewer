# Review of "Magnetic interactions and spin-flop transition in LiFeP2O7"

| | |
|---|---|
| Paper | arXiv:2612.30568v1 |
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

The paper reports inelastic neutron scattering and magnetization data on LiFeP2O7 and describes them with five antiferromagnetic exchanges plus the dipole-dipole interaction. The central results hold: an independent reimplementation from the text gives the same dispersion, the same dipolar splitting and the same simulated spin-flop field. The main problem concerns single-ion anisotropy. It is left out of the model and called negligible because D = 4.3 µeV is small, but exchange enhances its effect on an antiferromagnetic gap: the paper's own D moves one zone-centre branch by about 0.11 meV, as large as the discrepancy under discussion. The paper's narrower conclusion, that this term does not explain the discrepancy, holds for the computed axis read as easy. The proposal that dipolar nonreciprocity would be directly observable comes with no size; the reviewer's calculation gives at most 15 µeV.

**In plain language.** The authors measured how magnetic waves travel in this crystal and built a model that reproduces the measurements well. Part of the magnetic "stiffness" is not explained by the model, and one possible source was dismissed too quickly. One suggested future observation concerns a very small effect.

## 2. What the paper establishes

- The magnon spectrum is three-dimensional with a bandwidth near 3 meV and a gap near 0.5 meV (A-01, A-02), and J1-J5 with dipoles describes it (B-01).
- J1-J3 alone cannot give the observed k = 0 order (B-03). J3 and J4 are the strongest couplings, with a degenerate alternative removed by an intensity test (B-05, B-09). The quoted fit errors behave as correlation-inclusive errors (B-06).
- Two non-degenerate branches are revealed by an alternation of about 30 µeV in fitted peak energies (A-04, A-05), and the dipole interaction accounts for it (D-01). Using periodicity to expose a splitting below resolution is a well-designed measurement.
- Moments lie close to a (C-01); the gap is reproduced semi-quantitatively (C-02); a spin-flop occurs at 4.3 T (C-03) and the model gives 3.5 T (C-04).
- No altermagnetic splitting is seen within resolution, and a test coupling shows what 0.25 meV would look like (E-02, E-03).
- DMI compatible with the measured canting changes the gap by less than 1 µeV (C-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The single-ion anisotropy is not negligible in its effect on the spectrum (C-06)

After noting that the data need more anisotropy, the paper says that single-ion anisotropy (D = 4.3 µeV, CASSCF) "is thus negligible" (p. 4). In an antiferromagnet the gap goes as sqrt(2 H_E H_a) [C-001, the paper's ref. 32]; with H_E = 3.15 meV and H_a = 17.4 µeV this is 0.33 meV. Reviewer spin-wave calculation with the paper's couplings:

| D = 4.3 µeV | Zone-centre branches (meV) | Spin-flop (T) |
|---|---|---|
| none | 0.405, 0.527 | 3.5 |
| computed axis (near b), easy | 0.400, 0.417 | 3.5 |
| computed axis (near b), hard | 0.410, 0.618 | 3.5 |
| easy along a (hypothetical) | 0.524, 0.623 | 4.5 |

The paper's conclusion that the term is an unlikely origin of the discrepancy (SM p. 11) survives for the computed axis read as easy. What does not survive is "negligible": read as easy, D moves the upper branch further from the data; with the opposite sign convention, which the paper does not state, it would move it toward them. Dipoles remain the predominant anisotropy in every case above (C-05). Resolution: include D in the spin model, fit or bound it against the zone-centre peaks and H_SF, and state the convention.

## 4. Minor and cosmetic points

- A-03: "resolution limited" without any stated energy resolution.
- B-02: calculated half-integer peaks sit 0.03-0.05 meV above the data (Fig. 2 annotations), and the zone centre 0.1 meV below; "high accuracy" needs that bound.
- B-04: only the three-coupling model is excluded; no reduced four-coupling fits.
- B-08: the J2↔J3, J4↔J5 degeneracy is exact for exchange only; with dipoles the branches differ by up to 8.5 µeV.
- C-07: with the computed axis (read as easy) one branch drops by 0.11 meV, not "slightly". D = +0.035 cm^-1 with an "easy axis" needs its sign convention.
- C-05: the 80% is a share of the spin-flop field, as the paper says; as a share of anisotropy energy, which scales as the field squared, it is about two thirds.
- C-08 (cosmetic): "total zero-field splitting of only ∼4 µeV" is D itself; for S = 5/2 the total is about 6D = 26 µeV.
- D-03: equal domain populations are assumed. The predicted asymmetry is too small to test this from the spectra, and ref. [9] infers a single-domain state in its crystals [C-003].
- D-04: cooling in a field along b "would make the nonreciprocity directly observable by INS" (p. 4), with no size given. The reviewer finds max |E(q) - E(-q)| = 15 µeV, less than the 55 µeV splitting that is below resolution. The cited demonstration in α-Cu2V2O7 concerns a DM interaction of 2.8 meV [C-004]. Detection is not excluded (the peak-fit errors are 3-5 µeV) but needs a stated size, a resolution and a systematic-error budget. The paper's point that the effect is intrinsic and switchable does not depend on this.
- E-05: the comparison with FeF2 quotes it correctly, but the altermagnetic magnon term in LiFeP2O7 is not bounded numerically.
- E-06: the OPARA data DOI had no registry record on 2026-12-26.
- Cosmetic: p. 5 cites "Fig. S6" for the DFT bands (it is S10); p. 4 calls the CASSCF estimate "DFT calculations"; ref. [16] has a placeholder URL.

## 6. References

Refs. [9], [10], [11], [20] and [32] support their use (read as arXiv versions). Ref. [19] supports the DMI demonstration only, not detection of a µeV-scale effect. Ref. [9] also reports single-domain behaviour that the paper does not discuss. Refs. [3] and [15] were not opened; statements about them rest on the account in [9].

## 7. Methods

The LSWT description is complete for exchange and dipoles and reproducible from the text. Resolving the twin solution with intensities and matching the integration ranges of model and data are sound. Gaps: no energy resolution, no list of fitted points, no analysis script, no uncertainty on H_SF, and anisotropy candidates judged by size rather than effect.

## 8. What would settle the open questions

1. Run the spin model with the CASSCF D and axis, then with D free; report gap and H_SF (I-1). This needs no new data.
2. High-resolution INS at the zone centre to resolve the two branches and their polarization (I-1).
3. State the size of E(q) - E(-q) and simulate the single-domain measurement (D-04).
4. Give the energy resolution, fitted points and residuals.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: splitting revealed by peak-energy modulation | established |
| B-01: spectrum described by J1-J5 plus dipoles | established |
| B-05: J3 and J4 strongest | established |
| C-01: model gives the moment direction | established |
| C-02: gap reproduced with a minor discrepancy | established |
| C-03: spin-flop at 4.3 T | established |
| C-04: simulation gives 3.5 T | established |
| C-05: dipoles about 80% and predominant | established |
| D-01: splitting is dipolar | established |
| E-02: no altermagnetic splitting within resolution | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 3D dispersion | 1 | Supported | none | High |
| A-02 | Bandwidth and gap | 1 | Supported | none | High |
| A-03 | Resolution-limited excitations | 1 | Unsupported | Minor | High |
| A-04 | Modulation of peak energies | 2 | Supported | none | High |
| A-05 | Splitting inferred from the modulation | 2 | Supported | none | High |
| B-01 | Model used to describe the spectrum | 2 | Supported | none | High |
| B-02 | High accuracy | 2 | Partially Supported | Minor | High |
| B-03 | J1-J3 cannot give k = 0 | 1 | Supported | none | High |
| B-04 | Minimal model | 2 | Partially Supported | Minor | Medium |
| B-05 | J3 and J4 strongest | 2 | Supported | none | High |
| B-06 | Well-defined uncertainties | 2 | Supported | none | Medium |
| B-07 | Agreement with spin-dimer analysis | 1 | Supported | none | Medium |
| B-08 | Twin degeneracy is exact | 1 | Partially Supported | Minor | High |
| B-09 | Intensities resolve the twin | 2 | Supported | none | Medium |
| C-01 | Moment direction | 2 | Supported | none | High |
| C-02 | Gap reproduced with a discrepancy | 2 | Supported | none | High |
| C-03 | Spin-flop at 4.3 T | 2 | Supported | none | High |
| C-04 | Simulated spin-flop at 3.5 T | 2 | Supported | none | High |
| C-05 | Dipole-dipole predominant, about 80% | 2 | Supported | none | High |
| C-06 | Single-ion anisotropy negligible | 2 | Partially Supported | Major | Medium |
| C-07 | Would slightly lower the gap | 2 | Partially Supported | Minor | High |
| C-08 | Total zero-field splitting 4 µeV | 1 | Partially Supported | Cosmetic | High |
| C-09 | DMI cannot explain the gap | 2 | Supported | none | Medium |
| D-01 | Dipolar origin of the splitting | 2 | Supported | none | High |
| D-02 | Model nonreciprocity | 2 | Supported | none | High |
| D-03 | Equal domain populations | 2 | Unsupported | Minor | Medium |
| D-04 | Nonreciprocity observable by INS | 2 | Unsupported | Minor | Medium |
| E-01 | Altermagnet candidacy | 1 | Supported | none | High |
| E-02 | No altermagnetic splitting seen | 1 | Supported | none | High |
| E-03 | J11 test splitting | 1 | Supported | none | High |
| E-04 | DFT band splitting | 2 | Supported | none | Low |
| E-05 | Similarity to FeF2 | 2 | Partially Supported | Minor | Medium |
| E-06 | Data openly available | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Boventer et al. 2021 | full_text | confirmed |
| C-002 | Toth and Lake 2015 | full_text | confirmed |
| C-003 | Liang et al. 2012 | full_text | confirmed |
| C-004 | Gitgeatpong et al. 2017 | full_text | confirmed |
| C-005 | Sears et al. 2026 | full_text | confirmed |
| C-006 | Guo et al. 2023 | full_text | confirmed |
| C-007 | Bai et al. 2024 | full_text | confirmed |
| C-008 | Whangbo et al. 2004 | metadata | unverified |
| C-009 | OPARA data deposit | none | unverified |
| C-010 | ILL data deposit | metadata | unverified |
| C-011 | Rousse et al. 2002 | metadata | unverified |

## Appendix C: Limits of this review

- Published versions of the sources were not opened; arXiv versions were read. [3], [15] and both data deposits were not read.
- The raw INS data were not seen; values come from annotations and figures.
- The reviewer calculation uses a geometry reconstructed from the bond lengths, with b = 8.07 Å from recollection (checked against the J11 distance); it does not include finite temperature, resolution convolution or quantum corrections beyond the single-ion factor (1 - 1/2S).
- The fit-error propagation assumed evenly spaced fit points.
