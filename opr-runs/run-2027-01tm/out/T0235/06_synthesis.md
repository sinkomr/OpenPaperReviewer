# Review of "Chemical tuning of electronic and transport properties of the Bi-Se-Te family of topological insulators"

| | |
|---|---|
| Paper | arXiv:2603.26918v2 (3 April 2026) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports laser ARPES, EDS and resistivity on three Bridgman-grown Bi-Se-Te compositions. The ARPES trend stands: as Te rises the Dirac point moves toward the Fermi level, the surface Fermi contour shrinks and the bulk-band intensity at E_F disappears, and the resistivity rises by a factor of about 600 at low temperature. The central transport conclusion, that surface states dominate the conduction in the most Te-rich crystal, is not established: it rests on the flattening of one resistivity curve, which all three crystals show to some degree and which bulk impurity conduction can also produce. The paper also has internal disagreements: the 24% Te points of Fig. 2b, c do not match Figs. 2a and 4, Figs. 4 and 5a put the broader band on opposite sides, a resistivity unit is off by 1000, and the formula given for the recommended crystal names a different composition from the one measured.

**In plain language.** The authors changed the mix of selenium and tellurium in a crystal and watched how its electrons behave. The shift of the electronic levels is clearly seen. The claim that at the highest tellurium content electricity flows mainly along the surface has not been tested directly. Several numbers in the paper disagree with each other and should be checked.

## 2. What the paper establishes

- A shift of the Dirac point toward E_F with increasing Te, seen in every spot shown (C-03), with a smaller Fermi contour (C-09) and a lower surface chemical potential (C-04).
- Bulk conduction-band intensity at E_F at 24% Te and none at 40% and 50% (C-02, C-06).
- Sharp surface-state spectra with two spots per composition, which lets a reader see the spread, and a full table of EDS readings (B-01, B-02).
- Resistivity curves going from weakly metallic to strongly insulating, with factors of about 160 and 590 at low temperature (E-02, E-06, E-09, E-10), and a strong flattening below about 10 K in the most Te-rich crystal (E-11).
- The background statements on backscattering, air exposure, hydrogen doping and bulk conduction in binaries (A-03 to A-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Surface-state dominance is not shown (F-01)

The evidence is one ρ(T) curve (Fig. 6c). No part of the transport measurement is described: no thickness, geometry, contacts, Hall, magnetoresistance or gating. The flattening does not single out this crystal: the 40% curve, and the bulk-metallic 24% curve, also level off.

![Resistivity of all three crystals on logarithmic axes](figures/rho_loglog.png)

*All three curves level off at low temperature. Redrawn from the vector data of Fig. 6 of Doyle et al., arXiv:2603.26918v2; the three panels are combined on logarithmic axes, and the 50% curve is cut at 60 K, above which it cannot be resolved.*

With ρ = 2.4 Ω·cm the sheet conductance is t/ρ. For two equal surfaces with k_F = 0.042 Å⁻¹ and σ = (e²/h)·k_F·l/2, the surfaces alone need a transport mean free path of about 26 nm if t = 10 µm, 0.26 µm if t = 100 µm, and 2.6 µm if t = 1 mm. The ARPES width corresponds to about 20 nm (a single-particle length). Since t is not given, the claim cannot even be checked for plausibility. Ren et al. found only about 6% surface conduction in a Bi2Te2Se crystal with ρ above 1 Ω·cm [C-012]; surface dominance has been shown elsewhere by separating the channels [C-011]. In the Bi2Te2Se crystal the resistivity also saturates at low temperature, so a plateau alone does not decide. The absence of a bulk band at E_F in ARPES (Fig. 1f) does not rule out impurity-band or inhomogeneous bulk conduction, which that measurement does not probe.

**Resolution:** sheet conductance at 2 K against thickness for one 50% crystal (surface conduction does not scale with t; bulk does), or Hall and quantum-oscillation separation. The paper could meanwhile say that the data are compatible with a surface contribution.

### 3.2 Major

#### I-2: Which band is broader at 24% Te (D-03, D-04)

Fig. 5a gives the positive-k band a width of 0.0154 Å⁻¹ and the negative-k band 0.0062 Å⁻¹. Fig. 4, at E_F for the same composition, gives 0.0053 and 0.0134 Å⁻¹. The two spots of Fig. 3 also show opposite senses. The asymmetry is therefore not a fixed property of the 24% composition, and single-scan acquisition does not exclude a spatial or detector cause.

![Momentum cuts at 24% Te showing the broader side changing](figures/mdc_24Te.png)

*The broader peak is on the left in Fig. 4 and Fig. 3b and on the right in Fig. 3a. Redrawn from the vector data of Fig. 4 and from one image row of Fig. 3a, b of Doyle et al., arXiv:2603.26918v2; rows normalised; image intensities are colour-scale values, not counts.*

**Resolution:** widths at every spot, and a 180° azimuthal rotation.

#### I-3: The transport route to the surface states (F-02)

The abstract says the plateau opens "the possibility of studying their transport properties". What the data support is narrower: the 50% Te crystals, with no bulk band at E_F in ARPES (Fig. 1f) and a much more resistive bulk, are candidates for such study. That surface transport can be measured in them has not been shown, because that rests on I-1.

## 4. Minor and cosmetic points

- F-03: the formula given for the recommended crystal, Bi2(Se0.5,Te0.5)3, is not what was measured. The "50% Te" crystals are about 50 at.% Te and 10 at.% Se (Table I), that is Bi2(Se1−xTex)3 with x ≈ 0.83. The labels 24, 40 and 50% correspond to x ≈ 0.39, 0.67 and 0.83. Correct it, since a reader who grows x = 0.5 would make a different material.
- C-05: Se and Te are isovalent, so substitution does not by itself lower the electron count per site. Defect balance (Se vacancies, antisites) is the usual control [C-010]; none is measured here. The observed shift stands.
- C-07: Fig. 2b plots −0.331 eV at 24% Te while the EDC in Fig. 2a peaks at −0.369 eV; Fig. 2c plots Δk = 0.147 Å⁻¹ against 0.163 in Fig. 4. −0.33 eV matches Fig. 3a, b.
- C-08: "approximately linear" rests on three points without uncertainties.
- C-10: the Dirac point differs by about 40 meV between 24% spectra, more than Fig. 3 shows. Time since cleave is not given, although a related study finds shifts of about 100 meV at low temperature from UV-assisted hydrogen adsorption (and otherwise no significant aging in good vacuum) [C-008].
- C-01: Fermi-surface maps have k_x extents about 1.4 times their k_y extents; check the momentum calibration.
- E-05: "∼ 4 Ωcm" should be mΩ·cm.
- E-03: the Lifshitz-transition explanation has no temperature-dependent data for this material.
- E-04: flattening at 24% Te does not identify surface conduction.
- E-08: semiconducting behaviour up to 300 K cannot be read from the linear plot above about 200 K.
- B-03: the data deposit could not be opened from this session.
- A-02 (cosmetic): the cited experiments [6], [7] do not measure spin.
- Presentation: Fig. 1e, f have unlabelled energy axes on a scale different from Fig. 1d; Fig. 4 legend reads "24%%"; Fig. 5a legend reads "nagetive"; Fig. 3 caption says "same batch" where the text says "same cleaved surface"; the abstract's family formula is never connected to the "% Te" labels.

## 6. References

[14], [13], [12], [18] and [1] support the statements they are attached to. [8] and [9] support composition or doping control of the chemical potential in related compounds, not Se:Te tuning as such. [7] is spin-integrated ARPES and does not support the spin-texture part of its sentence. [5] and [17] were not opened. [18] shows a Lifshitz transition in WTe2 only.

## 7. Methods

The ARPES resolution and sample quality are good, and showing two spots per composition is sound. Gaps: momentum calibration and unlabelled axes; no control or report of surface aging; no fit details or uncertainties; composition not given for the measured pieces; no description at all of the resistivity measurement. The raw-data repository could not be checked.

## 8. What would settle the open questions

1. Thickness dependence (or gating, Hall and oscillations) at 2 K on the 50% crystal: settles I-1. **This is the smallest set that resolves the Critical finding.**
2. A transport methods section with geometry, thickness and the composition of each measured piece.
3. A table of every ARPES spectrum with spot, cleave, time since cleave, E_D, Δk and both widths: settles C-07, C-10 and I-2.
4. Azimuthal rotation for the width asymmetry.
5. Hall density and defect analysis across the three growths (C-05).
6. Calibrated momentum axes and corrected units and formula.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: Dirac-point binding energy falls with Te | established |
| C-04: Te lowers the chemical potential | established |
| C-06: less bulk-band weight | established |
| E-10: metallic to semiconducting resistivity | established |
| E-11: near-saturation at the highest Te | established |
| F-01: surface states dominate conductance | not established |
| F-02: opens surface-transport study | partly established: the crystals are candidates; surface transport is not demonstrated |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | QSH wording | 1 | Supported |  | High |
| A-02 | Prior ARPES and spin texture | 1 | Partially Supported | Cosmetic | Medium |
| A-03 | Bulk band in binaries | 1 | Supported |  | Medium |
| A-04 | Backscattering suppression | 1 | Supported |  | High |
| A-05 | Survival in air | 1 | Supported |  | High |
| A-06 | Hydrogen exposure shifts EF | 1 | Supported |  | High |
| A-07 | QAHE and Majorana platform | 1 | Supported |  | Medium |
| B-01 | EDS verification | 1 | Supported |  | Medium |
| B-02 | Te spread in the high-Te growth | 1 | Supported |  | High |
| B-03 | Data deposit | 1 | Cannot Evaluate | Minor | High |
| C-01 | Fermi-surface rounding | 1 | Partially Supported | Minor | Medium |
| C-02 | Bulk conduction band at 24% Te | 1 | Supported |  | High |
| C-03 | Dirac point moves toward E_F | 2 | Supported |  | High |
| C-04 | Chemical potential falls with Te | 1 | Supported |  | Medium |
| C-05 | Electron count per lattice site | 2 | Unsupported | Minor | High |
| C-06 | Less bulk-band weight at E_F | 1 | Supported |  | Medium |
| C-07 | Source of the Fig. 2b values | 1 | Contradicted | Minor | High |
| C-08 | Linear dependence | 1 | Partially Supported | Minor | Medium |
| C-09 | Fermi caliper shrinks | 1 | Supported |  | High |
| C-10 | Representativeness of the spots | 1 | Partially Supported | Minor | High |
| C-11 | Matrix-element shading | 1 | Supported |  | Medium |
| D-01 | Unequal MDC widths | 1 | Supported |  | High |
| D-02 | Weak energy dependence at 40 and 50% Te | 1 | Supported |  | Medium |
| D-03 | Left-right asymmetry at 24% Te | 2 | Contradicted | Major | High |
| D-04 | Excluding measurement non-uniformity | 2 | Unsupported | Major | High |
| E-01 | Bulk band masks surface transport at 24% Te | 1 | Supported |  | Medium |
| E-02 | Minimum near 150 K at 24% Te | 1 | Supported |  | High |
| E-03 | Lifshitz-transition explanation | 2 | Unsupported | Minor | High |
| E-04 | Low-temperature flattening at 24% Te | 2 | Unsupported | Minor | High |
| E-05 | Units of the low-Te resistivity | 1 | Contradicted | Minor | High |
| E-06 | 40% Te curve | 1 | Supported |  | High |
| E-07 | Smaller bulk contribution at 40% Te | 1 | Supported |  | Medium |
| E-08 | Semiconducting up to 300 K at 50% Te | 1 | Partially Supported | Minor | High |
| E-09 | Three orders of magnitude | 1 | Supported |  | High |
| E-10 | Metallic to semiconducting | 1 | Supported |  | Medium |
| E-11 | Near-saturation at 50% Te | 2 | Supported |  | Medium |
| F-01 | Surface states dominate the conductance | 2 | Unsupported | Critical | High |
| F-02 | Opens surface-transport study | 2 | Partially Supported | Major | Medium |
| F-03 | The recommended composition | 2 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X.-L. Qi and S.-C. Zhang, The quantum spin Hall effect and topological insulators, Physics Today 63, 33 (2010) | full_text | confirmed |
| C-002 | M. Z. Hasan and C. L. Kane, Topological insulators, Rev. Mod. Phys. 82, 3045 (2010) | full_text | confirmed |
| C-003 | H.-J. Noh et al., Spin-orbit interaction effect in the electronic structure of Bi2Te3 observed by angle-resolved photoemission spectroscopy, EPL 81, 57006 (2008) | full_text | confirmed |
| C-004 | L. Locatelli et al., Magnetotransport and ARPES studies of the topological insulators Sb2Te3 and Bi2Te3 grown by MOCVD on large-area Si substrates, Sci. Rep. 12, 3891 (2022) | abstract | confirmed |
| C-005 | H. Zhang et al., Topological insulators in Bi2Se3, Bi2Te3 and Sb2Te3 with a single Dirac cone on the surface, Nat. Phys. 5, 438 (2009) | metadata | unverified |
| C-006 | P. Roushan et al., Topological surface states protected from backscattering by chiral spin texture, Nature 460, 1106 (2009) | full_text | confirmed |
| C-007 | C. Chen et al., Robustness of topological order and formation of quantum well states in topological insulators exposed to ambient environment, PNAS 109, 3694 (2012) | full_text | confirmed |
| C-008 | R. Jiang et al., Reversible tuning of the surface state in a pseudobinary Bi2(Te-Se)3 topological insulator, Phys. Rev. B 86, 085112 (2012) | full_text | confirmed |
| C-009 | Y. Wu et al., Temperature-induced Lifshitz transition in WTe2, Phys. Rev. Lett. 115, 166602 (2015) | full_text | confirmed |
| C-010 | S. K. Kushwaha et al., Comparison of Sn-doped and nonstoichiometric vertical-Bridgman-grown crystals of the topological insulator Bi2Te2Se, J. Appl. Phys. 115, 143708 (2014) | full_text | confirmed |
| C-011 | S. K. Kushwaha et al., Sn-doped Bi1.1Sb0.9Te2S bulk crystal topological insulator with excellent properties, Nat. Commun. 7, 11456 (2016) | full_text | confirmed |
| C-012 | Z. Ren et al., Large bulk resistivity and surface quantum oscillations in the topological insulator Bi2Te2Se, Phys. Rev. B 82, 241306 (2010) | full_text | confirmed |
| C-013 | C. K. Kim et al., Absence of a Dirac gap in ferromagnetic Crx(Bi0.1Sb0.9)2−xTe3, J. Appl. Phys. 129, 083902 (2021) | full_text | confirmed |
| C-014 | I. I. Klimovskikh et al., ACS Nano 19, 36411 (2025) | none | unverified |

## Appendix C: Limits of this review

- The Harvard Dataverse deposit (doi:10.7910/DVN/NR8EMI) could not be reached (host blocked), so no raw data were checked.
- Values from Figs. 2, 4, 5 and 6 come from the PDF's vector paths with axis calibration by the reviewer; values from Figs. 1 and 3 come from embedded raster images (about ±0.01 eV, ±0.003 Å⁻¹). Image intensities are colour values, so widths from them are indicative.
- Sources read on arXiv were not compared with their published versions. [6] was read only in part. [5] and [17] were not opened; [2]-[4], [10], [11], [15] were checked as records only.
- The surface-conduction estimate assumes two equal surfaces and a single Dirac cone each; the required mean free path scales linearly with thickness.
