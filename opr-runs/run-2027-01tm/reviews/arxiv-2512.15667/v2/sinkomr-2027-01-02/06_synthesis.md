# Review of "Pressure-Induced Changes in Structure, Magnetic Order and Development of Superconductivity in the Ferromagnetic Topological Insulator MnBi8Te13"

| | |
|---|---|
| Paper | arXiv:2512.15667v2 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps MnBi8Te13 under pressure with resistance, magnetoresistance, magnetometry, powder XRD and DFT. It shows that ferromagnetism is suppressed by about 4 GPa, that a second field-sensitive transition replaces it, and that superconductivity with an onset near 6.8 K appears above about 16.6 GPa, with diamagnetism at two pressures. It shows no superconductivity in one MnBi6Te10 crystal. Weaker than stated are the bulk nature of the superconductivity, the antiferromagnetic character of the intermediate state and a second "dome", a series-wide set of transition pressures, and the proposed mechanism. The most important reason concerns the mechanism: the paper's own indexing puts the superconducting phase in a two-atom cubic cell, which leaves no Mn layers or Bi2Te3 spacers, and site disorder is not discussed.

**In plain language.** Squeezing this magnetic crystal very hard turns it into a superconductor, and that observation looks solid. But at those pressures the crystal has rearranged into a simple structure where the atoms are probably mixed at random, so explanations based on its original layers do not carry over. Some of the magnetic phases drawn in the paper rest on faint signals.

## 2. What the paper establishes

- The Curie temperature falls with pressure in three crystals and in magnetization (B-01); c is the easy axis at low pressure (B-02).
- Superconductivity appears under pressure, with near-zero resistance, field suppression and diamagnetism (D-01, D-03); Hc2(0) is far below the Pauli limit (D-04).
- MnBi8Te13 and MnBi6Te10 undergo two successive structural changes (A-01).
- One MnBi6Te10 crystal shows no superconducting drop (E-01), its magnetic transition moves to lower temperature (E-02), and with [C-001] no superconductivity is reported for n < 3 (E-03).
- At 4.1 GPa both ferromagnetic and new-state signatures are present (B-07), and the MR is similar for both field directions above 3.6 GPa (B-09).
- Among three configurations, DFT finds AFMg2 lowest above about 5 GPa (C-01).
- Methods done well: three transport crystals shown side by side (Figs. S1-S6), an empty-cell background for magnetometry, and plain statements that neutron or μSR data are needed.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The superconducting phase is a dilute-Mn cubic phase, and the mechanism does not account for that (E-05, E-04, F-05)

The superconducting phase is indexed to Im-3m with a ≈ 3.60 Å (from the 2θ ≈ 9.8° line in Fig. S10c), a cell with one site and two atoms. A 1:8:13 composition can only fill it statistically. In Bi2Te3 and related compounds this phase is a disordered substitutional alloy [C-012, C-013]. The Discussion nevertheless explains superconductivity partly by the growing spacing between Mn layers (E-05). That spacing holds for the layered phases, and the dilution part of the argument survives, but the layered picture is not shown for the superconducting phase. The Im-3m indexing itself is unrefined. The Mn-free bcc phase itself superconducts at similar temperatures [C-011, C-013]. The paper notes superconductivity in Bi2Te3 as the high-n end (p. 15, Fig. 7) but cites no work on it and does not connect its cubic cell with this disordered phase. A more economical reading, not tested here, is a Bi-Te alloy superconductor that tolerates dilute Mn; that is consistent with the abstract's emphasis on Mn concentration, but one positive Mn compound cannot isolate it (E-04; n = 0 amorphizes), and "Mn-based superconductor" overstates the role of Mn (F-05). Resolution: site-occupancy or local-structure data above 20 GPa, and Tc against Mn content at fixed Bi:Te ratio.

#### I-2: Bulk superconductivity is not established (D-02)

Diamagnetism is shown at 19.6 and 24.1 GPa only and does not saturate by 2 K. Recomputed from Fig. 2f, the shielding fraction is about 48 % for the 120×120×20 µm³ of Fig. 2g (N = 0.8; 60 % for N = 0.75) and about 31 % for the 150×150×20 µm³ of the Methods. No field-cooled curve or heat capacity is given. The text calls the 16.6 GPa state non-bulk and the higher-pressure state "on the verge" of bulk, while abstract, Conclusion and Fig. 1a say bulk. Resolution: ZFC and FC data with confirmed dimensions, or heat capacity.

#### I-3: The antiferromagnetic assignment and the second dome rest on indirect and weak signals (B-04, B-08)

A new field-sensitive transition is clear in crystals s#2 and s#3. Its antiferromagnetic character is inferred; the paper says "likely AFM" in places but not in the abstract. The magnetization null cannot help: about 1e-9 mol of Mn would give only 0.5-1.5e-7 emu even as a Curie-Weiss paramagnet, below the stated 1e-6 emu. The second dome comes from one crystal (s#3), from anomalies of under 1 % at 8.4-16 GPa with no field dependence shown. The two-stage magnetoresistance at 6.3 and 8.4 GPa is not tied to this anomaly, and the text (p. 7) assigns the two-step transition to s#2 where Fig. 3(c) is s#3. Resolution: neutron diffraction or μSR; field dependence of the higher anomaly on a second crystal.

#### I-4: The series-wide statement on transition pressures is broader than the evidence (A-02)

The two compounds measured here transform at similar pressures. The cited source finds MnBi4Te7 still in its first phase at 11.7 GPa and the second phase at 14.4 GPa, not ~10 GPa; its last transition, completed above 18.6 GPa, is near the window seen here. MnBi2Te4 amorphizes from a rhombohedral phase [C-001]. The paper states the MnBi2Te4 exception (p. 8), but the Conclusion says "members of the Mn-Bi-Te series". This is the narrowest of the Major findings; no superconductivity result depends on it. Resolution: restrict the statement to n = 1-3 and quote each compound's onsets.

## 4. Minor and cosmetic points

- MnBi4Te7 transition pressures are misquoted (A-06) and MnBi2Te4 is said to go monoclinic, which [C-001] does not report (A-03).
- [12] gives a Curie temperature of 10.5 K, not "~12 K" (B-03).
- The Hc2 function of [47] is orbital-only; it cannot show Pauli or spin-orbit effects (D-05).
- The s#1 curves show no visible anomaly where Fig. 1a plots s#1 transitions (B-05); the M(T) null is offered as support for AFM (B-06).
- The AFMa-FM crossing at 1.3 GPa rests on differences of about 0.01 meV/f.u. (C-02); AFMg2 is not selected by any measurement (C-03).
- Recovery of the layered Mn order on decompression is not shown (A-04); the in-plane instability is asserted (A-05).
- Coexistence of superconductivity and AFM order has no observation behind it, as the paper says (D-06).
- The Abrikosov-Gor'kov curve predicts about 4.3 K at n = 2, where none is seen, and its 9.5 K end point is uncited (E-06).
- References: [13] is on Anderson localization (F-01); [49] is theory, not ARPES (F-03); [21], [22] do not test superconductivity (F-02).
- Four-fold Dirac nodes are asserted without analysis (F-04).
- Presentation: resistance axes differ by about ten times between Fig. 2a/S1 and Figs. 2b,d/6a; sample size 120 vs 150 µm; X-ray wavelength 0.4306/0.4346/0.4340 Å; "up to 30 GPa" vs 40 GPa for MnBi6Te10; the Fig. S7 caption says H along c while its header says H // ab; p. 7 credits to s#2 a two-step transition shown for s#3 in Fig. 3(c).

## 5. Concerns raised at intake

None (standard review).

## 6. References

[23] supports the null superconductivity results and the MnBi4Te7 phase sequence, not a ~10 GPa first onset or a monoclinic MnBi2Te4. [12] supports FM order, at 10.5 K. [47] is an orbital-limit formula. [13] and [49] do not support their sentences. [33] supports its use. [21] and [22] do not report superconductivity searches. The numbers attributed to [41] and [43] were not found in the preprint versions. Bi-Te high-pressure studies the paper does not cite [C-011, C-012, C-013] bear on the interpretation.

## 7. Methods

Transport: three crystals, all shown, but no criteria for the MnBi8Te13 magnetic transitions, no pressure or temperature uncertainties, non-hydrostatic at high pressure, and inconsistent resistance scales. Magnetometry: sound background subtraction; sample size inconsistent, no field-cooled data, insensitive to AFM. XRD: clear changes; no refinement or lattice parameters for high-pressure phases. Magnetic order: indirect probes only. DFT: no statement on spin-orbit coupling or convergence. No data statement.

## 8. What would settle the open questions

1. Site occupancies or local structure of the phase above 20 GPa.
2. ZFC and FC magnetization with confirmed sample size, or heat capacity (bulk question).
3. Neutron diffraction or μSR at 5-16 GPa.
4. Tc against Mn content in the bcc phase.
5. Criteria, uncertainties, corrected axes and wavelength, and a data deposit.

No Critical finding was made; items 1 and 2 address the most consequential Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: series shares critical pressures | established in part |
| B-01: TC falls with pressure | established |
| B-04: FM replaced by AFM order | established in part |
| B-08: second AFM dome | established in part |
| C-01: DFT FM to AFMg2 near 5 GPa | established |
| D-01: superconductivity under pressure | established |
| D-02: bulk superconductivity | established in part |
| E-01: no superconductivity in MnBi6Te10 | established |
| E-03: none for n < 3 | established |
| E-04: Mn concentration crucial | established in part |
| F-05: rare Mn-based superconductor | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | two-step structural sequence | 2 | Supported |  | Medium |
| A-02 | family-wide critical pressures | 2 | Partially Supported | Major | Medium |
| A-03 | MnBi2Te4 behaviour | 1 | Contradicted | Minor | High |
| A-04 | reversibility | 2 | Partially Supported | Minor | Medium |
| A-05 | in-plane instability | 2 | Unsupported | Minor | High |
| A-06 | MnBi4Te7 transition pressures | 1 | Contradicted | Minor | High |
| B-01 | FM transition temperature falls | 1 | Supported |  | High |
| B-02 | c easy axis | 1 | Supported |  | High |
| B-03 | ordering temperature attributed to [12] | 1 | Contradicted | Minor | High |
| B-04 | FM replaced by AFM order | 2 | Partially Supported | Major | Medium |
| B-05 | anomaly in sample 1 | 1 | Unsupported | Minor | Medium |
| B-06 | M null as support for AFM | 2 | Unsupported | Minor | Medium |
| B-07 | coexistence at 4.1 GPa | 2 | Supported |  | Medium |
| B-08 | second dome (AFM2) | 2 | Partially Supported | Major | Medium |
| B-09 | isotropic MR above 3.6 GPa | 1 | Supported |  | Medium |
| C-01 | FM to AFMg2 near 5 GPa | 2 | Supported |  | Medium |
| C-02 | AFMa-FM crossing at 1.3 GPa | 2 | Unsupported | Minor | Medium |
| C-03 | likely AFMg2 above 5 GPa | 2 | Unsupported | Minor | Medium |
| D-01 | pressure-induced superconductivity | 2 | Supported |  | High |
| D-02 | bulk superconductivity | 2 | Partially Supported | Major | Medium |
| D-03 | field suppression | 1 | Supported |  | High |
| D-04 | orbital limiting | 1 | Supported |  | High |
| D-05 | what the WHH fit contains | 1 | Contradicted | Minor | High |
| D-06 | coexistence with AFM | 2 | Unsupported | Minor | High |
| E-01 | no superconductivity in MnBi6Te10 | 1 | Supported |  | Medium |
| E-02 | ordering temperature of MnBi6Te10 | 1 | Supported |  | Medium |
| E-03 | no superconductivity for n < 3 | 2 | Supported |  | Medium |
| E-04 | Mn concentration | 2 | Partially Supported | Major | Medium |
| E-05 | layer-spacing mechanism | 2 | Partially Supported | Major | Medium |
| E-06 | Abrikosov-Gor'kov extrapolation | 2 | Unsupported | Minor | High |
| F-01 | citation [13] | 1 | Unsupported | Cosmetic | High |
| F-02 | citations [21]-[23] | 1 | Partially Supported | Minor | Medium |
| F-03 | ARPES attributed to [49] | 1 | Unsupported | Minor | High |
| F-04 | Dirac nodes in the metallic AFM states | 2 | Unsupported | Minor | Medium |
| F-05 | rare Mn-based superconductor | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pei et al., Chin. Phys. Lett. 37, 066401 (2020) | full_text | confirmed |
| C-002 | Hu et al., Sci. Adv. 6, eaba4275 (2020) | full_text | confirmed |
| C-003 | Prozorov and Kogan, Phys. Rev. Appl. 22, 064006 (2024) | full_text | confirmed |
| C-004 | Wang et al., Phys. Rev. Lett. 114, 096803 (2015) | full_text | confirmed |
| C-005 | Mong et al., Phys. Rev. B 81, 245209 (2010) | full_text | confirmed |
| C-006 | Shao et al., Nano Lett. 21, 5874 (2021) | full_text | confirmed |
| C-007 | Chen et al., Nat. Commun. 10, 4469 (2019) | full_text | confirmed |
| C-008 | Guan et al., Phys. Rev. Materials 6, 054203 (2022) | full_text | confirmed |
| C-009 | Swatek et al., Phys. Rev. B 101, 161109 (2020) | full_text | unverified |
| C-010 | Li et al., Phys. Rev. Lett. 124, 167204 (2020) | full_text | confirmed |
| C-011 | Zhang et al., Phase diagram of pressure-induced superconductivity in Bi2Te3, arXiv:1009.3746 | full_text | confirmed |
| C-012 | Einaga et al., Pressure-induced phase transition of Bi2Te3 into the bcc structure, arXiv:1012.4932 | full_text | confirmed |
| C-013 | Stillwell et al., Superconducting Bi2Te: the (Bi2)m(Bi2Te3)n series, arXiv:1511.02944 | full_text | confirmed |

## Appendix C: Limits of this review

- [12] and [23] were opened in published form (the [12] page only partly verbatim); other sources were read as arXiv preprints.
- The numbers attributed to [41] and [43] were not found in the preprints; no open copy of the published [41] was found. This leaves one source unverified and no verdict rests on it; references [34-38], [44], [48] and most background references were not opened. The superzone-gap analogy is unchecked.
- Values read from figures carry the reading accuracy of the plots; no raw data are available.
- The density (7.7 g/cm³) in the moment estimate and the demagnetization factors are assumptions of this review.
- The ad hoc checklist items P-9, P-10, P-12 and P-14 are unverified judgement.
