# Review of "Terahertz field-driven nonlinear Hall effect and other second order transport phenomena in two-dimensional tellurene"

| | |
|---|---|
| Paper | arXiv:2607.09256v1 |
| Notices on the paper | none found (arXiv listing; Crossref record of related DOI 10.1103/w8fp-vmm7) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports THz-induced dc currents in two tellurene Hall-bar devices and reads them as second-order transport. The measurements of angle dependence, intensity linearity, gate control, growth at lower frequency and growth on cooling largely hold, and the algebra linking photogalvanic and transport coefficients is correct. The microscopic reading does not: no mechanism is isolated, the explanation of the temperature dependence fails on the paper's own numbers, and the sign rule for electrons and holes is broken by its own data. Several figures disagree with each other. Most important for the data record: two a-axis data sets in Fig. 6 are point for point those of Ref. [23] (Fig. 4), where they carry another sample label, device description and angle reference.

**In plain language.** Terahertz light makes a small direct current in a thin tellurium flake, and the paper shows this convincingly. It does not show why the current arises. Some plots contradict one another, and part of the data already appeared in an earlier paper with a different description.

## 2. What the paper establishes

- The current is linear in intensity where tested and depends on polarisation as a constant plus cos2α and sin2α (B-01, B-03, B-04). Refits of the plotted points reproduce the curves.
- It is gate controlled (E-07), grows from 2.02 to 0.6 THz in sample #A (C-07), and grows by 100–500 times on cooling at the gate voltage compared in sample #B (D-01).
- JL2 can dominate in sample #B (C-03).
- Eqs. (23)–(27) are a correct, complete rewriting of the in-plane second-order tensor (F-02, F-03, F-05). Computed by this review from Fig. 6, the transverse, longitudinal and trigonal parts are all nonzero (F-01), subject to the data questions below.
- Carrier density and intraband absorption are consistent with the device (A-02, A-03); no feature appears at the expected Weyl crossing (E-09); the prior work on Te flakes is reported correctly (G-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: a-axis data shared with Ref. [23] under a different description (C-06)

The marker positions of Fig. 6(a),(b) (J^a at UG = −11 and 10 V, "sample #B") correlate with Fig. 4(a),(e) of Ref. [23] ("sample #A") at r = 0.9999 for both, with residuals of 1–2% of the spread after one linear rescaling [C-001]. The 16 V panel does not match as closely. Ref. [23] describes Ti/Au contacts, ≈20 nm flakes and 20 nm Al2O3, and measures α from the a axis; this paper describes Ni contacts, ≈30 nm and 15 nm Al2O3, and measures α from c. The vertical scales differ in a way that the stated spot and device areas do not explain (factor about 4–5 if Ref. [23] normalises by the total beam power; larger if by the power on the device). The documents do not say which description applies. This affects the NLL/NLH/NLD values and the comparison of a and c. It would be resolved by a provenance statement with device, angle reference and normalisation.

![Overlay of the two data sets](figures/fig6_vs_ref23.png)

*What to look at: each blue point sits inside an orange ring, including the noise. From Fig. 6(a),(b) of Moldavskaya et al., arXiv:2607.09256v1, and Fig. 4(a),(e) of Mönch et al., arXiv:2410.17888v1; marker positions extracted from the vector graphics and redrawn; Ref. [23] values linearly rescaled.*

#### I-2: The gate dependence in Fig. 5(f) disagrees with Fig. 5(a–e) (C-04)

At −11 V, JL2 is +18 nA/W in (f) and −2.6 nA/W from the data of (a); at 10 V, JL1 is −96 against −51 and JL2 −27 against −1.3; at 16 V, −161 against −106 and −90 against −56. Only −2 V agrees. How (f) was obtained is not stated. Raw sweeps and the extraction method would resolve it.

#### I-3: Electrons and holes do not always give opposite signs (E-08)

In sample #B, J0 is 90, −52, −20, −11, −30 nA/W at UG = −11, −2, 4, 10, 16 V: same sign at −2 V as for electrons. At 50 K, J0 changes sign between −2 and −5 V and JL1 between −5 and −7 V, all holes. The paper’s two-carrier explanation of a shifted inversion point does not cover J0. What survives: in sample #A at large |UG|, JL1 and J0 each reverse.

#### I-4: The temperature dependence does not follow from Eq. (11) as argued (D-03)

The text uses j ∝ τ² for ωτ ≤ 1, justified with room-temperature ωτ ≈ 0.1 (electrons) and ≈ 1 (holes). For τ²/(1 + ω²τ²), lengthening τ can gain at most (1 + x²)/x² from ωτ = x: about 100 for x = 0.1 and 2 for x = 1. A cancellation between the two terms of Eq. (11) could allow more, but the paper does not argue or show one. The observed rise at −2 V is 160–500. The rise itself is not in doubt; changes in the skew factors or carrier balance might produce it, but are not evaluated. Measured mobility against temperature would settle it.

#### I-5: The microscopic theory is not tested and no mechanism is isolated (E-01, E-02)

No theoretical expression is compared quantitatively with data. The paper's theory says skew scattering, BCD and side jump all feed all three terms. Ref. [23] attributes currents, including some of the same points, to BCD and side jump [C-001]. Contact, photothermoelectric [C-012], edge and substrate-heating currents are not excluded: no beam scan or contact control is shown. The narrower supported statement is that the currents are second-order responses of a low-symmetry device to which these mechanisms may contribute.

#### I-6: Priority of the observation (G-01)

Ref. [23] already reported THz-driven second-order transport in 2D tellurene at room temperature, with NLH and NLL currents [C-001]. The new content is the frequency and low-temperature dependence, the fuller linear-polarisation study and the naming of the diagonal part.

## 4. Minor and cosmetic points

- A-01: "close parameters", but peak resistance differs about threefold.
- B-02: C1 is compatible with the data, but contacts or flake shape could also lower symmetry.
- C-01: JL2 in sample #A is 0.29 of JL1 in Fig. 2(a), or α has an unreported offset of about 8°.
- C-02: Figs. 2(b) and 4 have the opposite JL1 sign to Figs. 2(a) and 3.
- C-05: a and c currents are of similar order, not "very close", and not normalised for geometry.
- D-02: in Fig. 7(b) the ×10 applies to JL1, not JL2.
- D-04: the reststrahlen explanation is offered without a field calculation; an estimate with an assumed p+ Si conductivity of 10^5 S/m gives |E|² rising with f, opposite to the data. The paper calls for further study.
- C-07 (Supported, note): J0 and JL1 scale differently with frequency (about f^-2 and f^-1.2), which the paper does not discuss.
- E-04: j ∝ 1/τ (conventional) and ∝ Nd² (coherent) at ωτ ≫ 1 do not follow from Eq. (11).
- E-03: the assumed dominance of conventional skew scattering rests on Eq. (20), whose disorder strength is not given; the paper notes this term is absent for single-phonon scattering [C-003].
- E-05 (cosmetic): Eq. (22) is a factor 2 smaller than Eq. (15) implies.
- E-06: growth with gate voltage needs an assumed energy dependence.
- E-10: chirality's role is not tested.
- F-04: the "Nonlinear Diagonal current" is the known trigonal photogalvanic term [C-010], part of the Ohmic response [C-011].
- G-02 (cosmetic): Ref. [35] does not show the disk geometry to be most efficient.
- G-03: polarisation separates coefficients, not mechanisms.
- Also: "see Fig. 5" for the two current directions (Sec. V) should presumably read Fig. 6.

## 6. References

Refs. [50], [51], [53], [7], [24], [6], [25] support their use. [23] supports the symmetry and theory but overlaps with this work (I-1, I-6). [13] supports the mobility statement in part. [35] does not support "most efficient" (G-02). Preprint versions were read for [6], [13], [23], [25], [35], [51], [53].

## 7. Methods

Sound: several frequencies, intensity linearity, simple three-term fits that reproduce the data, correct tensor algebra. Gaps: normalisation inputs and uncertainties not given; no controls against contact, thermal or substrate currents; inconsistent sign conventions and annotation; no quantitative theory comparison; one device per headline trend; no data statement.

## 8. What would settle the open questions

1. Provenance of the Fig. 6 points: device, α reference, normalisation. (I-1)
2. Raw gate sweeps and extraction of Fig. 5(f), with coefficient tables. (I-2, I-3)
3. Mobility against temperature and gate voltage, and Eq. (11) evaluated with it. (I-4)
4. Beam-position scan and a second contact metal or geometry. (I-5)
5. A layered-substrate field calculation for each frequency.

No finding is Critical. Items 1–4 address the Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: current ∝ E², orientation dependent | established |
| E-07: gate control | established |
| C-07: rises at lower frequency | established |
| D-01: rises strongly on cooling | established |
| F-01: NLH, NLL, NLD contributions | established |
| F-02: transport–photogalvanic equivalence | established |
| E-08: opposite signs for electrons and holes | established in part |
| E-01: theories describe the results | established in part |
| E-02: skew, side jump, BCD origin | established in part |
| G-01: observation and comprehensive study | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two similar samples | 1 | Partially Supported | Minor | High |
| A-02 | Density and mobility | 1 | Supported | none | Medium |
| A-03 | Intraband absorption | 1 | Supported | none | High |
| B-01 | Angular form | 1 | Supported | none | High |
| B-02 | C1 symmetry | 2 | Partially Supported | Minor | Medium |
| B-03 | Quadratic, orientation dependent | 1 | Supported | none | High |
| B-04 | Fits to Eq. (3) | 1 | Supported | none | High |
| C-01 | JL2 negligible in sample #A | 1 | Contradicted | Minor | High |
| C-02 | Map of the polarisation-dependent current | 1 | Partially Supported | Minor | High |
| C-03 | JL2 can dominate in sample #B | 1 | Supported | none | High |
| C-04 | Fig. 5(f) against Fig. 5(a–e) | 2 | Contradicted | Major | High |
| C-05 | Currents along a and c | 1 | Partially Supported | Minor | Medium |
| C-06 | Provenance of the a-axis data | 2 | Contradicted | Major | High |
| C-07 | Growth at lower frequency | 2 | Supported | none | Medium |
| D-01 | Increase on cooling | 2 | Supported | none | Medium |
| D-02 | Low-temperature fits | 1 | Partially Supported | Minor | High |
| D-03 | τ² explanation of the temperature dependence | 2 | Contradicted | Major | Medium |
| D-04 | Field-factor explanation of the frequency dependence | 2 | Unsupported | Minor | Medium |
| E-01 | Agreement with theory | 2 | Partially Supported | Major | High |
| E-02 | Origin in skew, side jump and BCD | 2 | Partially Supported | Major | High |
| E-03 | Dominance of conventional skew scattering | 2 | Unsupported | Minor | High |
| E-04 | Disorder scaling of skew current | 1 | Contradicted | Minor | Medium |
| E-05 | Prefactor of Eq. (22) | 1 | Contradicted | Cosmetic | High |
| E-06 | Growth with gate voltage | 1 | Unsupported | Minor | Medium |
| E-07 | Gate control | 1 | Supported | none | High |
| E-08 | Opposite signs for electrons and holes | 2 | Partially Supported | Major | High |
| E-09 | No feature at the Weyl point | 1 | Supported | none | Medium |
| E-10 | Role of chirality | 2 | Unsupported | Minor | High |
| F-01 | NLH, NLL and NLD contributions | 2 | Supported | none | Medium |
| F-02 | Transport and photogalvanic equivalence | 1 | Supported | none | Medium |
| F-03 | Eqs. (24)–(26) | 1 | Supported | none | High |
| F-04 | NLD as a new effect | 2 | Contradicted | Minor | High |
| F-05 | Size of the NLD current | 1 | Supported | none | High |
| G-01 | Observation of THz second-order transport | 2 | Partially Supported | Major | High |
| G-02 | Sun-shape geometry | 1 | Unsupported | Cosmetic | High |
| G-03 | Polarisation analysis and mechanisms | 2 | Partially Supported | Minor | High |
| G-04 | Prior NLHE in Te flakes | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mönch et al., Nano Lett. 25, 476 (2025) | full_text | confirmed |
| C-002 | Deyo et al., arXiv:0904.1917 | full_text | confirmed |
| C-003 | Glazov & Golub, PRB 102, 155302 (2020) | full_text | confirmed |
| C-004 | Golub et al., PRB 102, 085202 (2020) | full_text | confirmed |
| C-005 | Kim et al., Nano Lett. 24, 10820 (2024) | full_text | confirmed |
| C-006 | Cheng et al., Nat. Commun. 15, 5513 (2024) | full_text | confirmed |
| C-007 | Kang et al., Nat. Mater. 18, 324 (2019) | full_text | confirmed |
| C-008 | Qiu et al., Nat. Nanotechnol. 15, 585 (2020) | full_text | confirmed |
| C-009 | Wang et al., Nat. Electron. 1, 228 (2018) | full_text | confirmed |
| C-010 | Glazov & Ganichev, Phys. Rep. 535, 101 (2014) | full_text | confirmed |
| C-011 | Tsirkin & Souza, SciPost Phys. Core 5, 039 (2022) | full_text | confirmed |
| C-012 | Cai et al., Nat. Nanotechnol. 9, 814 (2014) | full_text | confirmed |
| C-013 | Sodemann & Fu, PRL 115, 216806 (2015) | full_text | confirmed |
| C-014 | Paper Ref. [42], mention dropped | none | removed |
| C-015 | Paper Ref. [26], mention dropped | none | removed |

## Appendix C: Limits of this review

- The published Phys. Rev. B version was not opened; findings apply to arXiv v1.
- Numbers marked as refits come from marker positions in the vector graphics, not from the authors' data.
- The a-axis overlap was tested for Fig. 6 against Ref. [23] Fig. 4 only; other reuse was not searched for systematically.
- The substrate estimate rests on an assumed wafer conductivity.
- Several references were read as preprints; background references were not opened.
- Raw data are not available.
