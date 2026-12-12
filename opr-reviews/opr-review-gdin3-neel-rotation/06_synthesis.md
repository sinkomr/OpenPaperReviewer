# Review of "Field-Induced Néel Vector Rotation and Magnon Gap in the Frustrated Antiferromagnet GdIn3"

| | |
|---|---|
| Paper | arXiv:2612.11246, v1 |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Five outside sources the review mentions remain unverified (C-008 to C-012: two cited works reached only as records, one paper record not found as cited, one review and one book not opened); no verdict of Contradicted or severity of Critical rests on any of them.

## 1. Summary

The paper reports flux-grown GdIn3 single crystals, magnetization along [100] and zero-field heat capacity, a three-neighbour molecular-field exchange analysis and DFT band structures. The structural, magnetic-ordering and exchange-model results hold, and the magnetization data do show a field-induced reorientation of the Néel vector near 0.5 T (D-05). The second headline, a magnon gap ∆/kB ≈ 28.45 K, does not stand: it rests on one fit of the low-temperature magnetic heat capacity with no comparison of equal freedom, the paper's own low-T fit shows an excess T³ term, the fitted energy matches the molecular-field single-spin excitation energy 3kBTN/(S + 1) ≈ 31 K, and a 28 K anisotropy gap is inconsistent with the paper's own spin-flop field of 0.5 T (F-07, F-08). The "independent validation" by a 32 T transition compares 21 T with 32 T (F-09). The single most important reason: the paper's spin flop at 0.5 T implies a k = 0 gap below 1 K.

**In plain language.** The authors grew crystals of a gadolinium-indium compound and confirmed that its magnetic moments order in an alternating pattern below 46 K, and that a small magnetic field of about half a tesla turns the direction of that pattern. That part is well supported. They also claim, from how the heat capacity behaves at low temperature, that magnetic waves in the crystal need a minimum energy (a "gap") of about 28 K. That claim is not supported: the same data can be described without a gap, and a gap that large would not let a half-tesla field turn the moments, which the paper itself shows happening.

## 2. What the paper establishes

- **Samples and structure (A-01, A-02).** Single crystals of cubic AuCu3-type GdIn3, a = 4.606(1) Å, with a sharp single-grain Laue pattern and a clean Rietveld fit.
- **Magnetic order (C-01, F-01).** Antiferromagnetic order at TN ≈ 46 K shown by a χ cusp and a λ peak in Cp, consistent with the bulk TN ≈ 44 K and C-type structure found earlier by resonant x-ray diffraction (C-006; G-02).
- **Paramagnetic moment and dominant AFM exchange (C-02).** µeff ≈ 7.99 µB and θCW ≈ −105 K; values recomputed from Fig. 3(b) agree.
- **Field-induced Néel-vector reorientation (D-01, D-02, D-04, D-05, D-06).** Above 1 T, χ along [100] is flat at about χ(TN), the molecular-field perpendicular susceptibility, while the low-field χ at 2 K is about 0.63 χ(TN), close to the two-thirds expected for a cubic domain average; the 2 K M(B) curve changes slope at 0.3-0.6 T and this vanishes above TN. Together these show the Néel vector turning perpendicular to the field near 0.5 T. The authors correctly state that the high-field structure cannot be fixed from bulk data (D-07).
- **Molecular-field exchange analysis (E-01 to E-05).** Every equation was recomputed: j3 = −0.0977 K, j1 + 2j2 = 1.7995 K, θCW = −3TN for a J1-J2 model, and the C-over-G condition (C-type is also lower than A-type and ferromagnetic order). The paper is explicit that only J3 and J1 + 2J2 are fixed.
- **Entropy and heat-capacity jump (F-02, F-05).** About 87% of R ln 8 is released by just above TN and about 96% by 300 K with the chosen background, consistent with all Gd3+ moments ordering; the measured peak exceeds the MFT step of 20.15 J mol⁻¹ K⁻¹ (recomputed).
- **Altermagnetism excluded (G-03).** The translation argument is correct.
- **Methods done well.** Clear presentation of the molecular-field algebra in appendices, correct use of the S = 7/2 MFT formulas (C-001, C-002), and magnetization data at many fields and temperatures that make the reorientation visible.

## 3. Main problems

### 3.1 Critical

#### The magnon gap is not established and conflicts with the paper's own spin-flop field (F-07, F-08)

- **What is wrong.** The gap rests on a single comparison in Fig. 6(c) between Eq. (19) with n = −1/2 (three free parameters: γ, βm, ∆) and an unspecified "T³ fit"; no residuals, criterion, uncertainty or fit range are given. Read from the figure, Cmag at 4, 8 and 12 K is reproduced equally well by a gapless γ′T + bT³ form. The inset of Fig. 6(a) shows Cp = γT + βT³ from 2 to 6.5 K with β about three times the phonon value implied by the paper's own θD ≈ 170 K: an excess T³ term, the signature of gapless antiferromagnetic magnons, where a 28 K gap would suppress the magnon term by e⁻¹⁴ at 2 K. The fitted ∆ is close to the molecular-field single-spin excitation energy 3kBTN/(S + 1) = 30.7 K (∆/TN = 0.62 vs 3/(S + 1) = 0.67), and fitting Eq. (19) to the paper's own MFT model gives ∆ ≈ 20 K; MFT's activated low-T behaviour is a known failure of the theory (C-001).
- **Conflict.** The paper treats ∆ as the anisotropy gap lifting the Goldstone mode (F-11) and states Bc = ∆/gµB. The k = 0 gap of an easy-axis antiferromagnet closes at the spin-flop field (C-003, C-004), so the paper's Bsf ≈ 0.4-0.5 T (Fig. 4(b)) corresponds to a gap of ≈ 0.5-0.7 K, not 28 K; and χ already reaches χ⊥ by 1 T (Fig. 3(a)), which a 28 K anisotropy gap (≈ 21 T) would not allow.
- **What would resolve it.** A direct measurement of the zero-field magnon energy (antiferromagnetic resonance, or inelastic neutron scattering on a 160Gd-enriched crystal); short of that, Cmag to 0.4 K with a measured non-magnetic background (LaIn3 or YIn3) and fits of gapped and gapless forms with equal freedom and residuals.

### 3.2 Major

#### "Independent validation" by the 32 T transition (F-09)

∆/gµB = 21.18 T (recomputed) is compared with a 32 T transition from [15] and called "close agreement" and "quantitative consistency". The values differ by a factor 1.5. The magnetization of 3.5 µB quoted at 32 T is what the paper's own linear 2 K M(B) extrapolates to (C-05), and the relevant gap-closing field in the paper's own data is the 0.5 T flop. [15] could be reached only as a record (C-008), but the conclusion does not depend on its content. Resolution: AFMR frequency versus field along [100].

#### The gap attributed to weak symmetry-breaking interactions (F-11)

The argument that a finite gap reveals weak anisotropy depends on ∆ being a real anisotropy gap (F-08). An interaction weak enough to let the Néel vector rotate at 0.5 T cannot produce a 28 K gap; the anisotropy indicated by the data is of order 1 K.

#### "Frustrated antiferromagnet" (C-03)

f = |θCW|/TN = 2.29 is read as "considerably high frustration". The paper's own MFT gives f = 3 for an antiferromagnetic J1-J2 C-type model, and the measured f is smaller; values of 3-5 arise in MFT of ordinary multi-shell antiferromagnets (C-002). What stands is that exchange beyond nearest neighbours is present; strong frustration is not shown. The cited Ramirez review (C-010) was not opened.

## 4. Minor and cosmetic points

- B-04 (Contradicted): the "emergence" of flat 4f bands in the AFM phase follows from treating 4f as core in the NM calculation and as valence in the AFM calculation (Sec. II B), not from magnetic order. No Hubbard U is used for 4f.
- B-02, B-03, B-05, B-06: Dirac-crossing statements lack a symmetry analysis and repeat, without citing it for this purpose, the calculated result of Yin et al. [20] (C-007), whose ARPES places the Dirac pair at −1.5 eV and sees no reconstruction below TN; only C-type order is computed. The text says no spin-polarized DFT was done, although the AFM calculation is spin-polarized.
- C-04: Bc′ from the stated χ(TN) = 0.0527 emu mol⁻¹ is 74 T, not 78 T.
- D-03: "weakly first-order" has no hysteresis or jump behind it; a gradual crossover does not indicate first order.
- F-02: the dotted "ln(8)" line in Fig. 6(b) is drawn at Smag/R ≈ 2.0 instead of 2.08.
- F-03, F-04: two incompatible Sommerfeld coefficients (19.18, 33.18) and Debye temperatures (170, 121 K) are reported without reconciliation; the low-T coefficients are taken in the ordered state where magnons contribute.
- F-06: the magnetovolume explanation of the large peak is untested; fluctuations or a first-order component are as likely.
- F-12: the cited sources do not support a frustration-induced gap; [62] (C-005) calls a long-wavelength gap of this kind unphysical, and [61] could not be found as cited (C-011). The paper later states the opposite (gapless Goldstone modes).
- F-13, F-14: MFT uses only S and TN and does not test RKKY; ∆/TN ≈ 0.62 is the MFT ratio 3/(S + 1), not a measure of frustration.
- G-01, G-06 (Contradicted): prior work [15]-[17] is described as polycrystalline and [17] as neutron powder diffraction; [17] used resonant x-ray diffraction on single crystals (C-006), and [16], [18], [19] are single-crystal studies by title.
- G-04: the skyrmion proposal rests on a C/E-type coexistence the paper itself says was not established.
- A-03: XRD does not verify composition; no EDX/WDX is reported.
- No uncertainties are given for θCW, µeff, J3, γ, β, θD or ∆, which are quoted to three to five significant figures (Topic 7).
- Reference records: [14], [43], [71] titles do not match their records; [16] page and [61] volume/year mismatch; [57] (PRB 72, 024433) is a different work.
- E-04: Eq. (7) gives 0.23475 K where Eq. (B7) gives 0.23476 K (rounding).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- Supports: Johnston 2015 [31] (C-001) and Johnston et al. 2011 [30] (C-002) for the MFT formalism; Bogdanov et al. [33] (C-003) for spin-flop phenomenology; Yin et al. [20] (C-007) for growth, and in part for the DFT topology statements it is not cited for.
- Supports in part: Malachias et al. [17] (C-006) supports the C-type structure (k equivalent) but used resonant x-ray diffraction on single crystals and gives TN ≈ 44 K.
- Does not support: Zhitomirsky & Chernyshev [62] (C-005) for a frustration-induced magnon gap.
- Could not access: Kletowski et al. [15] (C-008, record only; the 32 T value is unchecked), Silva et al. [16] (C-009, record only), Ramirez [29] (C-010, record only), Rastelli et al. [61] (C-011, not found as cited), Jensen & Mackintosh [27] (C-012, book).
- Outside source added by the review: Werner et al. (C-004) for gap closing at the spin-flop field.

## 7. Methods

- Crystal growth and characterization (Topic 1): phase and orientation sound; composition and growth details missing.
- Magnetometry (Topic 2): clean data, one field direction, no fit ranges, uncertainties, hysteresis or demagnetization details.
- Heat-capacity processing (Topic 3): the central gap; incompatible backgrounds, unspecified fits, no model comparison, no non-magnetic reference.
- Consistency between techniques (Topic 4): spin-flop field, χ plateau and ∆ disagree by more than an order of magnitude; 21 T vs 32 T presented as agreement.
- Molecular-field analysis (Topic 5): algebra sound and transparently underdetermined; no propagated uncertainties.
- DFT (Topic 6): inconsistent 4f treatment between phases, no U, no symmetry analysis; does not bear on the magnetic headlines.
- Uncertainties and availability (Topic 7): no uncertainties, one crystal, no data statement.

## 8. What would settle the open questions

1. **(Resolves the Critical finding.)** A direct measurement of the zero-field magnon gap and its field dependence along [100]: antiferromagnetic resonance or inelastic neutron scattering on a 160Gd-enriched crystal (F-07, F-08, F-09, F-11).
2. Cmag down to 0.4 K with the lattice term from a measured non-magnetic reference (LaIn3/YIn3), and fits of gapped and gapless forms with equal parameter counts, residuals and uncertainties (F-07, F-03, F-04).
3. M(B) at 2 K along [100], [110] and [111] with increasing and decreasing field through 0-1 T (D-03, D-05).
4. Stated fit ranges and uncertainties for θCW and µeff, propagated into J3 and J1 + 2J2 (C-02, E-02).
5. DFT with the same 4f treatment for all phases (with U), band irreps at the crossing, and energies of FM/A/C/G orders (B-02 to B-06).
6. Corrected descriptions of [15]-[17] and corrected reference records (G-01, G-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: high-quality single crystals by In flux | established |
| A-02: cubic AuCu3-type structure | established |
| C-01: cusp at TN ≈ 46 K, long-range AFM order | established |
| C-02: µeff ≈ 7.99 µB, θCW = −105.16 K | established |
| C-03: considerably high frustration (title "Frustrated") | established in part |
| D-04: M(B) anomaly near 0.4-0.5 T at 2 K | established |
| D-05: field-induced Néel-vector rotation (title) | established |
| D-06: anomaly consistent with spin-flop-like reorientation | established |
| E-05: J1-J2-J3 MFT gives a consistent description | established |
| F-01: λ anomaly at TN | established |
| F-02: entropy approaching R ln 8 | established |
| F-07: gapped fit rules out a gapless magnon spectrum | not established |
| F-08: magnon gap ∆/kB ≈ 28.45 K (title) | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High-quality flux-grown single crystals | 1 | Supported | none | Medium |
| A-02 | Cubic AuCu3-type structure | 1 | Supported | none | High |
| A-03 | Phase purity and composition by XRD | 1 | Partially Supported | Minor | High |
| B-01 | Metallic multiband bands | 1 | Supported | none | High |
| B-02 | Dirac crossing protected by C4z | 2 | Partially Supported | Minor | Medium |
| B-03 | Dirac crossing persists in AFM | 2 | Partially Supported | Minor | Medium |
| B-04 | 4f "emergence" from magnetic order | 2 | Contradicted | Minor | High |
| B-05 | DOS at EF stabilizes AFM via RKKY | 1 | Partially Supported | Minor | High |
| B-06 | Coexistence of Dirac fermions and moments demonstrated | 2 | Partially Supported | Minor | Medium |
| C-01 | Cusp at TN ≈ 46 K | 1 | Supported | none | High |
| C-02 | µeff 7.99 µB, θCW −105.16 K | 1 | Supported | none | Medium |
| C-03 | Considerably high frustration | 2 | Partially Supported | Major | Medium |
| C-04 | Bc′ ≈ 78 T | 1 | Partially Supported | Minor | High |
| C-05 | 32 T transition reported in [15] | 1 | Cannot Evaluate | Minor | Low |
| D-01 | χ plateau above 1 T | 1 | Supported | none | High |
| D-02 | χ change is a spin-flop signature | 2 | Supported | none | Medium |
| D-03 | Spin flop weakly first-order | 2 | Unsupported | Minor | High |
| D-04 | M(B) anomaly at 0.4-0.5 T | 1 | Supported | none | High |
| D-05 | Compelling evidence for Néel-vector rotation | 2 | Supported | none | Medium |
| D-06 | Abstract: spin-flop-like reorientation | 2 | Supported | none | High |
| D-07 | E-type only a possibility | 1 | Supported | none | High |
| E-01 | Two-neighbour model gives θCW = −3TN | 1 | Supported | none | High |
| E-02 | J3 and J1 + 2J2 values | 1 | Supported | none | High |
| E-03 | J3 ferromagnetic | 1 | Supported | none | Medium |
| E-04 | C-over-G condition | 1 | Supported | none | High |
| E-05 | Consistent phenomenological MFT description | 1 | Supported | none | High |
| F-01 | λ anomaly at TN | 1 | Supported | none | High |
| F-02 | Entropy approaching R ln 8 | 1 | Supported | none | Medium |
| F-03 | Debye-Einstein background, γ = 19.18 | 1 | Partially Supported | Minor | High |
| F-04 | Low-T γ = 33.18, β = 4.4 | 1 | Partially Supported | Minor | High |
| F-05 | Jump exceeds MFT value | 1 | Supported | none | High |
| F-06 | Excess from magnetovolume coupling | 2 | Unsupported | Minor | High |
| F-07 | Gapped fit rules out gapless spectrum | 3 | Unsupported | Critical | Medium |
| F-08 | Magnon gap ∆/kB ≈ 28.45 K | 3 | Contradicted | Critical | Medium |
| F-09 | 21 T vs 32 T validation | 2 | Contradicted | Major | High |
| F-10 | Dipolar anisotropy ≈ 0.1 K | 1 | Cannot Evaluate | Minor | Low |
| F-11 | Gap from weak symmetry breaking | 2 | Unsupported | Major | Medium |
| F-12 | Frustration opens a gap without anisotropy | 2 | Unsupported | Minor | Medium |
| F-13 | MFT reproduces Cmag; RKKY framework | 1 | Partially Supported | Minor | High |
| F-14 | ∆/TN consistent with frustration | 2 | Unsupported | Minor | High |
| G-01 | Earlier studies on polycrystals | 1 | Contradicted | Minor | High |
| G-02 | [17] identified C-type, k = (0,1/2,1/2) | 1 | Supported | none | High |
| G-03 | Not an altermagnet | 1 | Supported | none | High |
| G-04 | C/E coexistence favours skyrmions | 2 | Unsupported | Minor | High |
| G-05 | GdIn3 as a platform | 1 | Partially Supported | Minor | Medium |
| G-06 | [17] was neutron diffraction on powder | 1 | Contradicted | Minor | High |

Totals: 21 Supported, 11 Partially Supported, 7 Unsupported, 5 Contradicted, 2 Cannot Evaluate (46 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Johnston, PRB 91, 064427 (2015) | full_text | confirmed |
| C-002 | Johnston et al., PRB 84, 094445 (2011) | full_text | confirmed |
| C-003 | Bogdanov, Zhuravlev, Rößler, PRB 75, 094425 (2007) | full_text | confirmed |
| C-004 | Werner et al., PRB 103, 174406 (2021) | full_text | confirmed |
| C-005 | Zhitomirsky & Chernyshev, RMP 85, 219 (2013) | full_text | confirmed |
| C-006 | Malachias et al., PRB 77, 094425 (2008) | abstract | confirmed |
| C-007 | Yin et al., PRMaterials 6, 084203 (2022) | abstract | confirmed |
| C-008 | Kletowski et al., Physica B 281-282, 163 (2000) | metadata | unverified |
| C-009 | Silva et al., Mater. Lett. 175, 9 (2016) | metadata | unverified |
| C-010 | Ramirez, Annu. Rev. Mater. Sci. 24, 453 (1994) | metadata | unverified |
| C-011 | Rastelli, Reatto, Tassi, as cited (J. Phys. C 12, 1525 (1979)) | none | unverified |
| C-012 | Jensen & Mackintosh, Rare Earth Magnetism (1991) | none | unverified |

## Appendix C: Limits of this review

- No supplementary material exists or is referred to; nothing was missing.
- Publisher sites (APS, Elsevier, AIP) did not resolve from this session; sources were read through arXiv full texts, OpenAlex abstracts and Crossref records. Kletowski et al. [15] (the 32 T value), Silva et al. [16], Ramirez [29], Rastelli et al. [61] and the book [27] were not read; C-05 and F-10 are Cannot Evaluate for this reason.
- Values read from figures (Cmag at 4, 8, 12 K; Smag/R; 1/χ endpoints) were taken from rendered plots and carry about 5-10% reading error; no numerical data were available.
- The MFT heat capacity used in F-07 was computed in this review from the paper's Eqs. (20)-(23) (S = 7/2, TN = 46 K); the fit of Eq. (19) to it is a check of scale, not a reanalysis of the data.
- The run was a single agent without sub-agents; Phase 7 was not done in a fresh context.
