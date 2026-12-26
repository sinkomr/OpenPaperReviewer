# Review of "Spectroscopic Evidence for Nontrivial Band Topology in Superconducting FeTe/MnTe Heterostructure"

| | |
|---|---|
| Paper | arXiv:2609.39161, v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows FeTe on MnTe(111), reports a superconducting onset near 13 K, and uses ARPES and DFT to argue that this FeTe is topologically nontrivial. The growth, the resistive onset, the hole bands and the K-dosing test stand. The topological case is weaker than the title suggests. The observed feature (δ) shows a V shape in second-derivative data, but the laser-ARPES peak positions trace only one branch, so the Dirac crossing is drawn rather than measured. The photon-energy test covers only part of the kz period. The calculated surface panel (Fig. 4e) has unitless energies and cannot be matched to the paper's own bulk bands (Fig. 4d). Independent work on FeTe on SrTiO3 reports a topological surface state [C-001], and ARPES on other FeTe1−xSex samples reports its loss near the FeTe limit [C-004], [C-006]. The most important reason for caution is that neither the measurement nor the plotted calculation tests the topological character of the observed feature.

**In plain language.** The authors made very thin, well-ordered films of an iron–tellurium compound that become superconducting when cold. They argue that the surface carries a special kind of electron state protected by "topology". Their data hint at this, but the key shape is only half traced, and one of the calculated pictures cannot be checked against the other. The idea may well be right; this paper has not yet shown it.

## 2. What the paper establishes

- A-02: FeTe(001) grows on MnTe(111) with the stated near-commensurate registry (2 × 3.80 Å against √3 × 4.38 Å, about 0.2% apart), in three rotational domains (B-01).
- A-04: a resistive transition with onset near 13 K. Zero resistance is not visible; about 4% of the onset value remains near 2 K.
- A-05: atomically resolved STEM shows an ordered film and interface with no visible interstitial columns in the imaged region.
- B-02: dispersing hole bands, β and γ traced by peaks. The raw spectra are shown beside processed ones.
- B-05, B-06: K deposition reveals an electron band, and the δ feature is not that band. The rigid-shift margin is comfortable: ε minimum −0.13 eV + 0.30 eV = +0.17 eV.
- C-04: δ resembles, qualitatively, the surface state reported in FeTe0.55Se0.45 [C-008].
- D-01, D-02: the calculation as plotted has pz above dxz at Γ, and the parity table gives Z2 = 1 (5 odd pairs at Γ, 6 elsewhere) [C-016].
- A-07, D-05, E-04, E-05: the hedged remark on telluride templates and the background statements hold.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The Dirac-cone state is not resolved as a Dirac cone (C-02, C-03, C-01)

In Fig. 4c the MDC peak markers form a single track, from k ≈ +0.07 Å⁻¹ at EF through k ≈ 0 near −12 meV to k ≈ −0.03 Å⁻¹ at 27 meV binding. No MDC shows two peaks. The second branch exists only as a dashed guide, and the lower part of the track follows the α guide. The second derivatives in Fig. 4b do show a V shape above about −15 meV, so a candidate feature exists, but not a measured two-sided cone.

![Laser-ARPES cut and momentum distribution curves](figures/fig4c.png)

*What to look at: the circles trace one branch; the crossing is in the yellow guides only. From Fig. 4c of S. Su et al., arXiv:2609.39161v1; cropped.*

The two-dimensionality test (Fig. 4a,b) uses 45 eV and 68–78 eV. With an assumed inner potential of 8–20 eV (none is stated) and c ≈ 6.27 Å, the contiguous set spans about half of Γ–Z, and the bulk α and β intensity looks equally unchanged. The end points 45 and 78 eV differ by a full kz period, but the seven energies sample only about 0.35–0.6 of Γ–Z after folding. So little dispersion does not by itself identify a surface state, and the kz values themselves rest on an assumed final state [C-017]; the FeTe0.55Se0.45 work covered a full Γ–Z range [C-008]. **To resolve:** two-peak fits on both sides of the crossing, a second polarization or circular dichroism, and fitted position against kz over a full Γ–Z interval.

#### I-2: The interstitial-Fe fraction is not bounded, and the template's role is untested (A-06, A-01)

"Near-stoichiometric" rests on the absence, by eye, of interstitial contrast in one lamella (atomic-resolution field about 11 nm wide, line profiles 5 nm; Fig. 2). No composition measurement, column statistics, area or sensitivity limit is given. An order-of-magnitude estimate (column intensity ∝ Z^1.7 [C-018], uniform occupancy y) puts an interstitial column at about 0.31 y of a Te column: 1.5% for y = 0.05. Clustering would make some columns easier to see, so this is not a detection limit. ADF-STEM has shown interstitials in as-grown FeTe with x = 0.060, where they were also counted by STM [C-002]. No film on another template or without the Te-rich condition is compared. The 13 K onset matches stoichiometric FeTe [C-002] and makes few interstitials plausible, but does not bound them. **To resolve:** STM counts or quantitative STEM giving an upper bound on y, and a control film.

#### I-3: The surface panel cannot be tied to the bulk bands, and the comparison with experiment is qualitative (D-03, D-04)

Fig. 4e has an energy axis marked "t", "0", "−t" and shows two smooth continua separated by about 1 t with a straight cone. The bulk bands in Fig. 4d, projected onto Γ̄, fill energies from below −0.5 eV to about +0.43 eV, leaving at most about 10 meV open near +0.06 eV. As drawn, the panel cannot be matched to the calculated bands. It might be a close-up of that 10 meV gap with a shifted zero, or an illustrative model; the paper says neither. Separately, the calculated inversion lies near +0.06 eV and the observed crossing guides near −12 meV; no shift or renormalization is stated (another FeTe study shifted its bands by 74 meV and said so [C-001]).

![Bulk bands and surface panel](figures/fig4de.png)

*What to look at: the unitless axis and gap around zero in (e) against the bands in (d). From Fig. 4d,e of S. Su et al., arXiv:2609.39161v1; cropped.*

**To resolve:** the (001) spectrum computed from the Hamiltonian of Fig. 4d, in eV, overlaid on the data with the shift stated.

#### I-4: "Markedly enhanced" coherence is not measured (B-04)

Peaks are visible (Fig. 3d,f), but no widths are given and no interstitial-rich film is measured under the same conditions. Comparison is with other studies [C-012], and one of those cited as incoherent, ref. [15], itself reports sharp small-weight peaks in antiferromagnetic Fe1.02Te [C-019]. Controlled annealing series elsewhere do show coherence recovering [C-001], [C-003], so the direction is plausible. **To resolve:** fitted widths for this film and a reference film.

#### I-5: The evidence for topology is mainly calculation (E-01, E-03)

No experiment in the paper tests topological character. The case is a parity calculation with inputs in a supplement that was not available, plus the feature of I-1. ARPES on FeTe1−xSex crystals and films reports no surface state near the FeTe limit [C-004], [C-006] (not the same samples as here); the paper cites these works for the earlier view and for calculations but does not discuss these measurements. In the other direction, a study of FeTe on SrTiO3 reports a topological surface state with dichroism [C-001]. **To resolve:** helicity test on these films, and correlated calculations for the measured structure [C-005].

## 4. Minor and cosmetic points

- A-03: Fig. 1a says 20 UC FeTe; Fig. 2 shows 20 Te planes, about 6.3 nm, which is about 10 UC.
- B-03: the α maximum is drawn near −35 meV (Fig. 3j) and near −17 meV (Fig. 4c), with no fitted peaks.
- B-06 (verdict Supported): Fig. 3j draws the ε minimum near +0.10 eV; the data and shift give +0.17 eV. The δ feature is not followed after dosing.
- D-06: reference [6] supports loss of topology by an orbital-selective Mott mechanism, not a pz band lying entirely below dxz [C-005].
- E-02: an earlier ARPES report of a possible Dirac-like dispersion in superconducting FeTe (ref. [21]) is cited but not mentioned as such [C-003].
- A-04 (verdict Supported): show resistance on a linear scale to the lowest temperature and its field dependence.
- References [37] and [38], cited for earlier ARPES, appear from their abstracts not to be ARPES studies [C-013], [C-014]. Reference [35] is given article number 011102; the record says 011116 [C-015].
- No uncertainties, data statement or code statement.

## 6. References

Full text opened and the passages bearing on the cited statement read (not every page): [3], [6], [12], [19], [20], [21], [22], [23], [36], [39], [41], [15] and two benchmark sources. [20], [21], [22], [36], [39], [41] support their use, as does [35] (abstract only). [15] (opened in Phase 7) supports "broad" only in part. [3] supports part of its sentence but not loss of inversion near FeTe. [6] supports in part. [19] supports the use made of it and also contains a measurement against the paper's conclusion; [18] (abstract only) likewise. [37] and [38] could not be judged beyond their abstracts. No retraction or correction notice was reported by the record lookup.

## 7. Methods

Sound: diffraction and STEM agree on an ordered oriented film; ARPES raw data are shown beside second derivatives; K dosing tests an alternative; the parity table is explicit. Gaps: no control film or sample list; STEM stoichiometry not quantified; single R(T) curve; no temperature, resolution, inner potential or uncertainties for ARPES in the main text; δ crossing drawn as guides; DFT inputs deferred to a missing supplement and a surface panel that cannot be matched to the bulk bands.

## 8. What would settle the open questions

1. Resolve both branches and the crossing of δ, and test its helicity (dichroism or spin ARPES). (I-1, I-5)
2. Recompute the surface spectrum from the bulk Hamiltonian in eV and state the shift. (I-3)
3. Map kz over a full Γ–Z interval with a determined inner potential. (I-1)
4. Count interstitial Fe by STM on these films, with a control template. (I-2)
5. Report fitted linewidths against a reference film. (I-4)
6. Release Supplementary Notes, data and DFT inputs.

Items 1 and 2 are the smallest set that would most change the assessment.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: MnTe epitaxy stabilizes near-stoichiometric FeTe | established in part |
| A-04: superconducting onset near 13 K | established |
| A-06: interstitial Fe strongly suppressed, close to 1:1 | established in part |
| B-02: well-defined Fe-derived hole bands | established |
| B-04: markedly enhanced coherence | established in part |
| C-03: nearly 2D Dirac-cone-like state | established in part |
| D-02: calculation gives nontrivial Z2 | established |
| D-04: Dirac surface state consistent with experiment | established in part |
| E-01: evidence for nontrivial band topology | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | MnTe higher-order epitaxy stabilizes near-stoichiometric FeTe | 2 | Partially Supported | Major | Medium |
| A-02 | higher-order epitaxial relationship | 1 | Supported |  | High |
| A-03 | stated FeTe thickness | 1 | Contradicted | Minor | High |
| A-04 | superconducting transition near 13 K | 2 | Supported |  | Medium |
| A-05 | no contrast at interstitial sites | 1 | Supported |  | High |
| A-06 | strong suppression, close to 1:1 | 2 | Partially Supported | Major | Medium |
| A-07 | telluride templates may act through stoichiometry | 2 | Supported |  | Medium |
| B-01 | twelvefold symmetry from three domains | 1 | Supported |  | High |
| B-02 | well-defined Fe-derived hole bands | 1 | Supported |  | Medium |
| B-03 | α maximum below EF | 1 | Partially Supported | Minor | Medium |
| B-04 | markedly enhanced quasiparticle coherence | 2 | Partially Supported | Major | Medium |
| B-05 | ε band after K deposition | 1 | Supported |  | High |
| B-06 | ε distinct from δ | 2 | Supported |  | Medium |
| C-01 | no kz dispersion, predominantly two-dimensional | 2 | Partially Supported | Major | Medium |
| C-02 | laser ARPES resolves the Dirac-cone-like dispersion | 3 | Unsupported | Major | High |
| C-03 | nearly two-dimensional Dirac-cone-like state | 3 | Partially Supported | Major | Medium |
| C-04 | resemblance to the FeTe1−xSex surface state | 2 | Supported |  | Medium |
| D-01 | pz stays above dxz at Γ and crosses along Γ–Z | 3 | Supported |  | Medium |
| D-02 | nontrivial Z2 | 3 | Supported |  | Medium |
| D-03 | calculated surface spectral function shows a Dirac state | 2 | Unsupported | Major | Medium |
| D-04 | surface state consistent with experiment | 3 | Partially Supported | Major | Medium |
| D-05 | previous calculations on Te content | 1 | Supported |  | High |
| D-06 | DMFT says pz lies below dxz near FeTe | 1 | Partially Supported | Minor | Medium |
| E-01 | evidence for nontrivial band topology | 3 | Partially Supported | Major | Medium |
| E-02 | intrinsic electronic structure largely unexplored | 1 | Partially Supported | Minor | Medium |
| E-03 | revises the picture of FeTe as nonsuperconducting and trivial | 3 | Partially Supported | Major | Medium |
| E-04 | previous ARPES broad and incoherent | 1 | Supported |  | Medium |
| E-05 | background on FeTe | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Rong et al., Electronic Reconstruction Towards Topological Superconductivity in FeTe, arXiv:2609.24843 (2026) | full_text | confirmed |
| C-002 | Z.-J. Yan et al., Stoichiometric FeTe is a superconductor, Nature 652, 342 (2026) | full_text | confirmed |
| C-003 | H. Xu et al., Reversible Tuning of Magnetic Order and Intrinsic Superconductivity in Strained FeTe Films, ACS Nano 20, 16426 (2026) | full_text | confirmed |
| C-004 | Y. Kim et al., Fragility of Topology under Electronic Correlations in Iron Chalcogenides, Phys. Rev. Lett. 136, 196502 (2026) | full_text | confirmed |
| C-005 | M. Kim, S. Choi, W. H. Brito, G. Kotliar, Orbital-Selective Mott Transition Effects and Nontrivial Topology of Iron Chalcogenide, Phys. Rev. Lett. 132, 136504 (2024) | full_text | confirmed |
| C-006 | H. Lin et al., A topological superconductor tuned by electronic correlations, Nat. Commun. 17, 1188 (2026) | abstract | confirmed |
| C-007 | Z. Wang et al., Topological nature of the FeSe0.5Te0.5 superconductor, Phys. Rev. B 92, 115119 (2015) | full_text | confirmed |
| C-008 | Y.-F. Li et al., Orbital Ingredients and Persistent Dirac Surface State for the Topological Band Structure in FeTe0.55Se0.45, Phys. Rev. X 14, 021043 (2024) | full_text | confirmed |
| C-009 | J. Jiang et al., Distinct in-plane resistivity anisotropy in a detwinned FeTe single crystal, Phys. Rev. B 88, 115130 (2013) | full_text | confirmed |
| C-010 | X. Yao et al., Superconducting Fourfold Fe(Te,Se) Film on Sixfold Magnetic MnTe via Hybrid Symmetry Epitaxy, Nano Lett. 22, 7522 (2022) | full_text | confirmed |
| C-011 | Y. Sato et al., Superconductivity and suppressed monoclinic distortion in FeTe films enabled by higher-order epitaxy, Nat. Commun. 16, 10913 (2025) | full_text | confirmed |
| C-012 | F. Arnold et al., Electronic structure of Fe1.08Te bulk crystals and epitaxial FeTe thin films on Bi2Te3, J. Phys.: Condens. Matter 30, 065502 (2018) | full_text | confirmed |
| C-013 | J. Moon et al., Magnetic Field-Induced Spin Nematic Phase Up to Room Temperature in Epitaxial Antiferromagnetic FeTe Thin Films, ACS Nano 17, 16886 (2023) | abstract | confirmed |
| C-014 | V. Tkáč et al., Multiphase superconductivity at the interface between ultrathin FeTe islands and Bi2Te3, npj 2D Mater. Appl. 8, 52 (2024) | abstract | confirmed |
| C-015 | X. Yao et al., Mystery of superconductivity in FeTe films and the role of neighboring layers, APL Mater. 13, 011116 (2025) | abstract | confirmed |
| C-016 | L. Fu and C. L. Kane, Topological insulators with inversion symmetry, Phys. Rev. B 76, 045302 (2007) | abstract | confirmed |
| C-017 | A. Damascelli, Z. Hussain, Z.-X. Shen, Angle-resolved photoemission studies of the cuprate superconductors, Rev. Mod. Phys. 75, 473 (2003) | full_text | confirmed |
| C-018 | O. L. Krivanek et al., Atom-by-atom structural and chemical analysis by annular dark-field electron microscopy, Nature 464, 571 (2010) | full_text | confirmed |
| C-019 | Z. K. Liu et al., Coherent Polarons in Antiferromagnetically Ordered Fe1.02Te, Phys. Rev. Lett. 110, 037003 (2013) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Notes 1–5 were not supplied and no ancillary files are listed; growth, transport, K dosing, photon-energy and DFT details could not be checked.
- Values from figures were read by eye or from pixel positions of the embedded images, with the uncertainties stated; no raw data were available.
- Sources read as arXiv preprints, not the published versions: [C-002] to [C-005], [C-007] to [C-012], [C-017] and [C-019].
- Where access is recorded as full text, the text was obtained and the passages bearing on the statement were read by searching, not cover to cover.
- Abstract only: [C-006], [C-013], [C-014], [C-015], [C-016].
- The paper's other references were checked only for their bibliographic records; [24] was not resolved.
- The STEM sensitivity and kz estimates are the reviewer's calculations with stated assumptions.
