# Review of "Unconventional superconductivity in locally non-centrosymmetric CeNi2As2"

| | |
|---|---|
| Paper | arXiv:2609.35004v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports crystals of CaBe2Ge2-type β-CeNi2As2 and bulk superconductivity near 0.4–0.5 K, seen consistently in resistivity, ac susceptibility and heat capacity, in a heavy-electron state with a high and rising in-plane resistivity and upper critical fields far above the weak-coupling Pauli value. These results are established. The parts that compare with CeRh2As2 are weaker. No measurement determines parity; the c/ab anisotropy of Hc2 is assigned to Rashba spin-orbit coupling without fixing the g-factor, although the crystal-field ground doublet in the paper's own Table S1 has a g-factor anisotropy of the same size; and the step from "no second phase here" to "the odd-parity state in CeRh2As2 has another origin" is not supported, with disorder in particular left open. The most important reason is that the quantities that would make the two compounds comparable (g-factor, αR/tc, disorder level) are not fixed.

**In plain language.** The authors made a new superconducting crystal, and the evidence that it superconducts is solid. They then argue that because it lacks a second superconducting state seen in a sister material, the accepted explanation of that sister material is in doubt. The data do not yet allow that step, because the two materials may differ in ways that were not measured, for example in how clean the crystals are.

## 2. What the paper establishes

- Phase-pure-looking β-CeNi2As2 crystals by powder and single-crystal diffraction (A-01).
- Superconductivity, apparently not reported before (A-02), in three independent probes with a large heat-capacity jump, so it is bulk (A-03).
- Heavy quasiparticles condense: a large Ce-derived C/T, against a La reference (A-05).
- A normal state with in-plane resistivity still rising at Tc (B-07), moderate transport anisotropy (B-06), Curie-Weiss moment as for Ce3+ (B-01).
- Hc2 above the Pauli value in both directions, also with crystal-field g-factors (C-02), below WHH orbital estimates (C-03, C-05).
- Normalized Hc2(T) curves that coincide with those of CeRh2As2 where that compound is in its low-field phase (C-09).
- The unconventional character, in the usual sense for Ce heavy-fermion superconductors (D-07).

Good practice visible in the paper: simultaneous ρab and ρc on one focused-ion-beam device, Hc2 from three probes, a measured non-magnetic reference, and open statements about sample#4's inhomogeneity and impurity phase.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Anisotropy of Hc2 and αR/tc (C-06, C-08)

Table S1 gives a Γ6 = |±1/2⟩ ground doublet. For it g_c = 0.86 and g_ab = 2.57, so a Pauli field would be 3.0 times larger along c than in the plane with no spin-orbit coupling; measured, 6.9/2.2 = 3.1. The authors can answer that the bilayer Rashba model alone gives a ratio of about 2.7 at αR/tc = 3.5 [C-001]. Both cannot act in full (the product would be about 8), so the Rashba share depends on g, which the paper does not fix. The excited doublet at about 11 K mixes in, and the raw low-temperature susceptibility ratio of about 1.8 would give a g ratio of only about 1.36, leaving Rashba coupling the larger part; but that ratio includes an isotropic exchange term that flattens it. The CeRh2As2 study the paper builds on did include anisotropic g-factors [C-001]. The quoted αR/tc ∼ 3.5 comes with no fit parameters, g-factors or uncertainty. Resolution: state the inputs, determine g (Knight shift, ESR, or CEF with χ), refit.

#### I-2: Parity and the implications for CeRh2As2 (D-01, D-03, D-04)

One superconducting boundary is seen in each field direction (established). That this is "only an even-parity state" is an inference: nothing measured is sensitive to parity. The challenge to the local non-centrosymmetry picture assumes the two materials differ only in ways that do not matter. Their in-plane resistivity at Tc differs by a factor of two or more (≈ 125 against 37–60 µΩ cm [C-003, C-005]), and impurity scattering suppresses the odd-parity phase in the standard bilayer model [C-004], although that study finds the phase fairly robust for its CeRh2As2 parameters, so the size of the effect here is open. An absent phase in one compound does not by itself require a new mechanism in the other. What stands: any account of CeRh2As2 should explain why a structural analogue with a similar Hc2 shape shows no second phase. Resolution: cleaner β-CeNi2As2 crystals, field sweeps at base temperature, and a Knight-shift measurement.

#### I-3: Triplet pairing "ruled out" (C-04)

Hc2 below both orbital estimates excludes pure orbital limiting. It does not exclude triplet states that are partly Pauli limited for every direction (for example d = x kx + y ky + z kz), a d-vector that rotates with field, or non-unitary states. Heavy-fermion Hc2 has misled parity assignments before; CePt3Si has nearly isotropic Hc2 against simple expectation [C-002]. Narrower statement: the data disfavour triplet states without Pauli limiting for c or ab. Resolution: Knight shift through Tc.

#### I-4: "Quantitatively similar to UBe13" (B-09)

ρ(Tc) (≈ 125 against ≈ 130 µΩ cm) and C/T (≈ 0.9 against ≈ 1.1 J mol⁻¹ K⁻²) are close [C-002]. Resistivity magnitude alone does not measure incoherence: UBe13 has few carriers, no carrier density is given here, and disorder, which the paper suspects of limiting Tc, can raise ρab. What stands: superconductivity sets in while ρab is high and still rising. Resolution: carrier density or mean free path, and a disorder series.

## 4. Minor and cosmetic points

- **Heat capacity normalization and labels (A-04, A-07).** Fig. 3(b) is 0.93–0.94 times Fig. 2(c) from 0.1 to 0.42 K, though both are labelled sample#3. The zero-field curve of Fig. S1, labelled sample#2, is the Fig. 2(c) curve.
- **Tc offset (A-04).** Stated 30–50 mK; Figs. 2 and S3 give about 60–90 mK against ρ and χ of samples #1 and #2.
- **α-phase exclusion (A-07).** "Free of any" minority phase needs a detection limit.
- **Uniqueness of the resistivity at Tc (B-08).** The statement holds in-plane, where CeRh2As2 is much lower (37–60 µΩ cm). Along c, a CeRh2As2 microstructure cited by the paper shows about 129 µΩ cm just above Tc, in its ordered state [C-005], against ≈ 122 here. Say "in-plane", here and for the second-example-in-forty-years remark.
- **Residual γ (A-06).** 0.3 J mol⁻¹ K⁻² is an extrapolation; the lowest plotted value is about 0.42.
- **CEF (B-02).** The quoted formula and θ values give B20 = 1.93 K, not 2.29 K (first splitting 7 K instead of 11 K); B40 is −0.17 K in the text and −0.18 K in Table S1.
- **Kondo temperature (B-03).** 12–36 K is given without a method, and C/T still rising at 0.5 K points to a lower scale as well.
- **Non-Fermi liquid (B-05).** CEF contributions are not separated.
- **Hc2 values (C-01).** 2.2 and 6.9 T are for χ onset on sample#2; ρ and C give larger c-axis values at the same temperature. Some Fig. 4(c) points have no matching curve in Fig. 4(a).
- **Compound name (C-07).** No Hc2 measurement is cited for "CePtSi3"; if CePt3Si is meant, its Hc2 is nearly isotropic [C-002].
- **Odd state expected (D-02).** Conditional on αR/tc and on clean crystals.
- **Dimensionality (D-06).** The 200% versus <10% contrast compares a ratio with a difference and uses the temperature range where CeRh2As2 has an ordering upturn [C-005].
- **Cosmetic.** "The goal of this work discover", "growing of", "quasi-quartet CEF quartet", "ab-plan", "10 µA a"; several reference hyperlinks carry a spurious arxiv.org/abs/ prefix.

## 6. References

The cited records that were looked up exist and match. [12] supports the model but included anisotropic g-factors that the paper does not carry over (its preprint quotes αR/tc = 2.5; the 3.4 attributed to the published version is repeated by [36]). [36] supports the pressure statement. [44] supports a ratio of about 2 only below the ordering temperature. [20] and [38] support their use. Ott et al. [2] and Rauchschwalbe et al. [24] on UBe13 were not opened; a review was used instead. [21] and [22] were not opened.

## 7. Methods

Sound: diffraction identification of the phase, calorimetric proof of bulk superconductivity with a La reference, two-direction transport on one device, Hc2 from several probes. Gaps: no uncertainties; no fit inputs or g-factors behind αR/tc; inconsistent heat-capacity scale and sample labels; no parity-sensitive probe or disorder series; no data or code statement.

## 8. What would settle the open questions

1. Cleaner crystals (several-fold lower residual resistivity) searched for a second phase by field sweeps of C and χ near base temperature (I-2).
2. Knight shift through Tc in both field directions; it tests parity and fixes the spin susceptibility (I-2, I-3).
3. Quasiparticle g-factors and a refit of Hc2(T) with inputs listed (I-1).
4. Hall effect or quantum oscillations and a resistivity series to compare mean free paths with UBe13 and CeRh2As2 (I-4).
5. Sample masses, labels and uncertainties; inelastic neutron scattering for the CEF levels.

No Critical finding was made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: β-phase crystals grown | established |
| A-02: first observation of superconductivity | established |
| A-03: superconductivity near 0.4 K in three probes | established |
| A-05: heavy-fermion superconductivity | established |
| B-09: normal state quantitatively like UBe13 | established in part |
| D-01: only an even-parity state | established in part |
| D-03: challenges the local non-centrosymmetry explanation | established in part |
| D-07: unconventional superconductivity | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals of the CaBe2Ge2-type phase | 1 | Supported | none | High |
| A-02 | First observation of superconductivity | 2 | Supported | none | Medium |
| A-03 | Superconductivity in three probes near 0.4 K | 2 | Supported | none | High |
| A-04 | Tc offset between probes | 1 | Contradicted | Minor | High |
| A-05 | Large Ce-derived γ that condenses | 2 | Supported | none | High |
| A-06 | Residual γ and disorder | 1 | Partially Supported | Minor | Medium |
| A-07 | Heat capacity of sample#3 | 1 | Partially Supported | Minor | Medium |
| B-01 | Effective moment and weak anisotropy | 1 | Supported | none | High |
| B-02 | Two low-lying CEF doublets | 2 | Partially Supported | Minor | Medium |
| B-03 | Kondo temperature from entropy | 1 | Unsupported | Minor | Medium |
| B-04 | Quadrupolar degrees of freedom | 2 | Supported | none | Medium |
| B-05 | Non-Fermi-liquid C/T | 2 | Partially Supported | Minor | Medium |
| B-06 | Resistive anisotropy within a factor of two | 1 | Supported | none | High |
| B-07 | Coherence maximum not reached in ρab | 2 | Supported | none | High |
| B-08 | Only UBe13 is as resistive at Tc | 3 | Partially Supported | Minor | Medium |
| B-09 | Normal state quantitatively similar to UBe13 | 3 | Partially Supported | Major | Medium |
| B-10 | Incoherence disfavours superconductivity | 1 | Supported | none | Low |
| C-01 | Upper critical fields | 2 | Partially Supported | Minor | High |
| C-02 | Pauli limit exceeded | 1 | Supported | none | High |
| C-03 | Orbital limiting fields | 1 | Supported | none | Medium |
| C-04 | Spin-triplet superconductivity ruled out | 3 | Unsupported | Major | High |
| C-05 | Pauli limited with an enhanced limiting field | 2 | Supported | none | Medium |
| C-06 | Anisotropy attributed to Rashba spin-orbit coupling | 3 | Unsupported | Major | Medium |
| C-07 | Similar anisotropy in other compounds | 1 | Unsupported | Minor | Medium |
| C-08 | Value of αR/tc | 3 | Unsupported | Major | Medium |
| C-09 | Low-field phase diagrams almost identical | 2 | Supported | none | High |
| D-01 | Only an even-parity state | 3 | Partially Supported | Major | High |
| D-02 | An odd-parity state should still appear | 2 | Partially Supported | Minor | Medium |
| D-03 | Challenge to the local non-centrosymmetry explanation | 3 | Partially Supported | Major | Medium |
| D-04 | Another mechanism for the odd-parity state | 3 | Unsupported | Major | Medium |
| D-05 | Pressure evolution of Tco/Tce in CeRh2As2 | 1 | Supported | none | High |
| D-06 | Weaker two-dimensionality suppresses the odd state | 2 | Unsupported | Minor | Medium |
| D-07 | Unconventional superconductivity | 2 | Supported | none | Medium |
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Khim et al., Field-induced transition within the superconducting state of CeRh2As2, Science 373, 1012 (2021) | full_text | confirmed |
| C-002 | C. Pfleiderer, Superconducting phases of f-electron compounds (arXiv 2009; review) | full_text | confirmed |
| C-003 | K. Semeniuk et al., Exposing the odd-parity superconductivity in CeRh2As2 with hydrostatic pressure, Phys. Rev. B 110, L100504 (2024) | full_text | confirmed |
| C-004 | D. Möckli and A. Ramires, Superconductivity in disordered locally noncentrosymmetric materials: an application to CeRh2As2, Phys. Rev. B 104, 134517 (2021) | full_text | confirmed |
| C-005 | S. Mishra et al., Anisotropic magnetotransport properties of the heavy-fermion superconductor CeRh2As2, Phys. Rev. B 106, L140502 (2022) | full_text | confirmed |
| C-006 | Y. Luo et al., Magnetism and crystalline electric field effect in ThCr2Si2-type CeNi2As2, Phys. Rev. B 86, 245130 (2012) | full_text | confirmed |
| C-007 | C. Lee, D. F. Agterberg and P. M. R. Brydon, Unified picture of superconductivity and magnetism in CeRh2As2, Phys. Rev. Lett. 135, 026003 (2025) | full_text | confirmed |
## Appendix C: Limits of this review

- All outside sources were read as arXiv versions; published versions were not opened.
- UBe13 primary papers [2], [24] and the earlier synthesis papers [21], [22] were not reached.
- Heat-capacity, resistivity and Hc2 values were read from plots and embedded images; no data files are available.
- The g-factor estimate uses ionic crystal-field states; renormalized quasiparticle g-factors may differ.
- [3]–[11], [13], [14], [16], [18], [19], [23], [26]–[35], [37], [39]–[43], [45]–[47] were checked for their records at most, not for content, unless listed above.
