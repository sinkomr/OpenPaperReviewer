# Review of "Direct observation of phonon mode with an antisymmetric Raman tensor"

| | |
|---|---|
| Paper | arXiv:2609.18332v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a weak, sharp Raman peak at 266 cm⁻¹ in antiferromagnetic Cr2O3 with mainly A2 (antisymmetric-tensor) selection rules, assigns it to the normally silent A2g phonon, attributes elliptical atomic motion to it, and attributes its Raman activity to Cr vacancies. The observation and the frequency match with calculation stand. The vacancy mechanism is not established: the only link for this peak is that it is seen at low temperature, and the proposed symmetry lowering with mixing from a nearby A1 phonon would give symmetric intensity, not the antisymmetric intensity observed. The angular-momentum statements disagree with the paper's own site symmetry and with the calculation it cites (Ref. [64], arXiv v2 read), which gives about 1e-8 ħ for this mode, not 1e-4 ħ.

**In plain language.** The authors see a faint vibration signal that light should normally not pick up. That the signal is there, and has the expected polarization pattern, is reasonably convincing. Why it appears is not shown. The statement that atoms in this vibration move in noticeable loops is not borne out by the calculation the paper relies on.

## 2. What the paper establishes

- A peak at 266 cm⁻¹ in RR and XY, not in RL, at most weak in XX (C-01, C-03), within 3 cm⁻¹ of the calculated A2g frequency (D-01).
- The expected Raman-active A1 and E phonons (B-01), with frequencies closer to this calculation than to two earlier ones, mean deviation 3.4 against 13.5 and 14.7 cm⁻¹ (D-06).
- The D3 symmetry analysis and main-text mode count (A-01, A-02) and zero total PAM (D-05).
- Vacancy-linked low-energy modes, on the strength of the cited two-sample study (A-03, B-05).
- Leakage correction with raw data shown, which leaves the 266 cm⁻¹ peak unchanged (A-04).

## 3. Main problems

### 3.1 Critical

#### I-1: Vacancy activation of the mode is not established (E-01, E-02, E-04)

The evidence for this peak is its visibility at low temperature, similar to defect modes. No 266 cm⁻¹ data from a sample with fewer vacancies and no excitation-energy dependence are shown. The A2 representation of D3 already allows an antisymmetric tensor, and what suppresses it is the non-resonant, quasi-static condition. Lowering the local symmetry to C3 and borrowing from an A1 phonon adds that phonon's symmetric tensor, which gives XX and RR intensity, while the data show XY and RR with little XX. Resonance at 1.92 eV, which the paper's introduction mentions and resonance Raman uses for antisymmetric vibrations [C-003], is not tested. The proposed symmetric admixture therefore does not explain the appearance (E-02), and the claimed new detection route (E-04) is a single observation. Resolution: compare crystals of different vacancy content and vary the laser energy.

### 3.2 Major

#### I-2: Angular momentum and elliptical motion of the 266 cm⁻¹ mode (C-05, D-02, D-04; with D-03, Minor)

A2 symmetry does not by itself imply circular atomic motion; in the paramagnetic phase this mode's eigenvector is real and its atoms move on straight lines, as the paper's own condition for nonzero PAM implies (p.11). In the AFM phase each Cr sits on a threefold axis, so in an A-type mode it can move only along c and carries no angular momentum, against the text on p.9-10 (a correction: Fig. 3 itself draws no Cr arrows, and O keeps a nonzero value). Ref. [64] gives 9×10⁻⁹ ħ on O for this mode [C-001], about 1e4 below the stated order of 1e-4 ħ. The O arrows in Fig. 3, amplified 5000-fold relative to a chiral E mode, are compatible with the stated order, so the present calculation may differ from the table in [64]; no values are given to tell. Resolution: publish per-atom values for the 269 cm⁻¹ mode and reword.

## 4. Minor and cosmetic points

- Cr atoms cannot carry angular momentum in this mode, contrary to the sentence on p.9-10; only O can (D-03).
- XX shows a weak bump at 266 cm⁻¹ (about twice the noise) although the text says the mode does not appear in XX (C-02).
- Onset temperature judged by eye over a changing background (C-04).
- Heating coefficient 0.77 K/mW is an upper bound; the data as described give 0.46-0.77 (A-05).
- C2 breaking changes no selection rule for E modes, so it does not explain the 440 and 542 cm⁻¹ peaks (B-06).
- Surface-mode (B-03) and two-magnon (B-04) assignments are not tested against alternatives.
- The spin-lattice framework shifts frequencies by about 0.01 cm⁻¹ in [C-001] and cannot explain the better agreement (D-07).
- The frequency-proximity argument rests on the borrowing mechanism (E-03).
- Novelty statement should be narrowed to the Cr2O3 observation (E-05).
- Comparison with Ref. [56] gives no numbers (B-02).
- SI p.22 lists the optical modes with the acoustic ones included (A-02).
- "Chiral phase" holds only for the unitary subgroup; inversion times time reversal is preserved (C-01).

## 6. References

[64] was read (arXiv v2) and contradicts the paper's angular-momentum values for this mode. [61] was read and supports the vacancies and low-energy modes but not the activation of the 266 cm⁻¹ peak. [49] (abstract) supports the resonance route. Other references of the paper were not read.

## 7. Methods

Sound: polarization control with raw data; DFT frequencies. Gaps: no fitted intensities or uncertainties; temperature onset read by eye; one crystal type and one excitation energy; no per-atom PAM table; effect of the 2% strain not stated; data on request only.

## 8. What would settle the open questions

1. 266 cm⁻¹ XY and RR areas in crystals of different vacancy content (resolves I-1).
2. Excitation-energy dependence in one crystal (resolves I-1).
3. Per-atom PAM of the 269 cm⁻¹ mode (resolves I-2; no experiment needed).
4. Fitted temperature and four-geometry analysis with uncertainties.
5. Magnetic-field dependence, to separate a phonon from a defect excitation.

The smallest set for the Critical finding is items 1 and 2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: A2-channel phonon at 266 cm⁻¹ | established |
| D-01: frequency captured by DFT | established |
| C-05: antisymmetric-tensor phonons carry intrinsic PAM | established in part |
| D-02: elliptical motion captured | established in part |
| E-01: activity due to Cr vacancies | not established |
| E-04: new way to detect A2 phonons | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | D3d to D3 below TN | 1 | Supported |  | High |
| A-02 | Mode counting | 1 | Supported |  | High |
| A-03 | Dilute Cr vacancies in the sample | 1 | Supported |  | Medium |
| A-04 | Leakage removal | 1 | Supported |  | High |
| A-05 | Heating coefficient | 1 | Partially Supported | Minor | High |
| B-01 | Bulk A1 and E phonons | 1 | Supported |  | High |
| B-02 | Agreement with a previous Raman study | 1 | Cannot Evaluate | Minor | Low |
| B-03 | Surface modes | 2 | Unsupported | Minor | Medium |
| B-04 | Two-magnon peaks | 1 | Partially Supported | Minor | Low |
| B-05 | E_B^1 and E_B^2 are defect-induced | 2 | Supported |  | Medium |
| B-06 | E_B^3 and E_B^4 activated by C2 breaking | 2 | Unsupported | Minor | Medium |
| C-01 | A2-channel phonon at 266 cm-1 | 2 | Supported |  | Medium |
| C-02 | Polarization pattern | 1 | Partially Supported | Minor | Medium |
| C-03 | Antisymmetric Raman tensor | 2 | Supported |  | Medium |
| C-04 | Onset near 100-150 K | 1 | Partially Supported | Minor | Medium |
| C-05 | Antisymmetric-tensor phonons carry intrinsic PAM | 2 | Partially Supported | Major | High |
| D-01 | DFT frequency | 1 | Supported |  | High |
| D-02 | Elliptical motion of the 266 cm-1 mode | 2 | Partially Supported | Major | Medium |
| D-03 | Cr and O both have nonzero PAM | 2 | Contradicted | Minor | High |
| D-04 | PAM of the A2 phonon is of order 1e-4 ħ | 2 | Contradicted | Major | Medium |
| D-05 | Total PAM vanishes | 1 | Supported |  | High |
| D-06 | Better agreement than earlier DFT | 1 | Supported |  | High |
| D-07 | Agreement presented alongside the spin-lattice framework | 2 | Unsupported | Minor | High |
| E-01 | Vacancies activate the mode | 3 | Unsupported | Critical | Medium |
| E-02 | Vacancy-induced symmetric character explains low-temperature appearance | 3 | Unsupported | Major | Medium |
| E-03 | Frequency proximity explains a single A2 mode | 2 | Unsupported | Minor | Medium |
| E-04 | A new way to detect A2 phonons | 2 | Partially Supported | Major | Medium |
| E-05 | PAM-carrying A2 phonons unexplored | 2 | Partially Supported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ren et al., PRX 14, 011041 (arXiv v2 read) | full_text | confirmed |
| C-002 | Wu et al., arXiv:2609.00801 | full_text | confirmed |
| C-003 | Spiro and Strekas, PNAS 69, 2622 (1972) | abstract | confirmed |
| C-004 | Shim et al., PRB 69, 144107 (2004), Ref. [56] | metadata | unverified |
| C-005 | Kung et al., PRB 95, 245406 (2017), Ref. [57] | metadata | unverified |
| C-006 | Samuelsen et al., Solid State Commun. 7, 1043 (1969), Ref. [58] | none | unverified |
| C-007 | Larbi et al., JMMM 444, 16 (2017), Ref. [62] | none | unverified |
| C-008 | Fechner et al., PRMaterials 2, 064401 (2018), Ref. [63] | metadata | unverified |

## Appendix C: Limits of this review

The published version of [64] was not opened (host not reachable); the values used are from arXiv v2. [56], [57], [58], [62], [63] and the textbooks were not read, so these are unverified: the comparison with [56] (B-02), the description of [57] (B-03), the magnon energies of [58] (B-04), and the earlier calculated frequencies, taken from the paper's Table I (D-06, D-07). No raw data or calculation inputs were available, and no calculation was rerun. Peak heights were read from the figures (about ±0.04 arbitrary units). No exhaustive novelty search was made.
