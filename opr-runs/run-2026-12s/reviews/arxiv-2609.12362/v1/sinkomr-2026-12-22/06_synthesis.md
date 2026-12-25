# Review of "Observation of topological surface phonons in diamond with nonlinear optics"

| | |
|---|---|
| Paper | arXiv:2609.12362v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary information the paper refers to was not available.

## 1. Summary

The paper reports sum-frequency spectroscopy (SFS) of diamond (111) and (100) surfaces and assigns a broad resonance near 1190 cm⁻¹ on (111) and near 1120-1135 cm⁻¹ on (100) to topological surface phonons (TSPs). The resonances are shown, and their positions lie within 25-55 cm⁻¹ of calculated surface modes. The topological assignment is not established. It rests on position: a gap in the projected bulk spectrum does not exclude other surface vibrations, no isotope or termination control is given, and on (100) the measured bulk frequencies leave no gap at the probed momentum. Several statements also conflict with the paper's own figures (linewidths cross the quoted gap edge; SSP is not weaker than PPP) or with symmetry (a four-fold surface cannot give a four-fold surface-dipole pattern). The most important reason is that nothing measured distinguishes a TSP from an adsorbate, defect or ordinary surface mode.

**In plain language.** The authors shine two laser beams on diamond and see vibrations that seem to come from near the surface. They say these are a special "topological" kind of vibration predicted by theory. The vibrations appear at roughly the expected frequencies, but other ordinary causes, such as molecules stuck to the surface, have not been ruled out.

## 2. What the paper establishes

- Calculated bulk phonons of diamond contain nodal lines and nexus points, consistent with earlier theory (A-01), and the calculated dispersion follows published scattering data reasonably (A-02). Diamond's bulk phonons as a topological semimetal is established on that basis, though not new to this paper (F-04).
- Calculations show a surface branch in the (111) projected gap with out-of-plane motion, and a small frequency shift but changed geometry on hydrogenation (A-04, A-05, A-08).
- The prepared surfaces are crystalline and flat by XRD and AFM (B-01); the leading-order SFS selection rule is stated correctly (B-03).
- SFS shows a broad band and a sharp 1334 cm⁻¹ line on (111) (C-01); the broad band's fitted position is reproducible over about 50 measurements (C-08); the 1334 line and its three-fold pattern are stable under ultrasonic cleaning and ageing (D-01).
- Experimental confirmation of topological surface phonons in a crystal did not turn up in this run's search (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The low-frequency resonances are not identified as topological surface phonons (C-03, E-01, F-03)

On (111) the argument is that a peak in the bulk gap "can only be" a TSP (p. 8). A gap excludes bulk eigenmodes, not adsorbate (for example C-O-type), hydrocarbon or disordered-carbon, step, defect or ordinary surface modes; none is tested. The gap quoted, 1067-1227 cm⁻¹, is calculated; measured L-point frequencies give about 1029-1206 cm⁻¹ [C-008], so the 1195 cm⁻¹ average sits 11 cm⁻¹ below the edge and several plotted centres lie above it. The paper's own Fig. 2a puts the calculated gap at about 1025-1205 cm⁻¹, not the quoted range. On (100), Γ̄ projects the bulk Γ-X line, where measured acoustic and optical branches together cover 0-1332 cm⁻¹ [C-008], and Fig. 4b shows continuum there: there is no gap argument at all. The discovery claim therefore does not stand. What remains is the observation of broad SF resonances near calculated surface-mode frequencies. Resolution: D and ¹³C substitution, controlled terminations in vacuum, and calculations of the measured (reconstructed, partly oxidised) surfaces.

### 3.2 Major

#### I-2: Bulk and higher-order terms are not excluded, and the four-fold patterns are not explained (B-04, E-03, E-04)

A surface electric-dipole tensor on a surface with four-fold symmetry is independent of azimuth, and two equally present 2×1 domains much smaller than the coherence area do not change that. The four-fold patterns of Figs. 4f,g therefore need another source, such as bulk quadrupole terms [C-009], [C-010] or large incoherent domains, which are not shown. The statement that centrosymmetry "directly eliminates bulk phonons' contribution" (p. 7) is not supported by the paper's own data. A tensor analysis including bulk terms would settle it.

#### I-3: Text statements that the figures do not bear out (C-05, C-06, C-09)

Fig. 3d shows the SSP band at least as strong as the PPP band (heights 0.072 and 0.058 arb. u. above the value at 1400 cm⁻¹; about equal with a sloping baseline), not weaker, so the out-of-plane dipole inferred from the ordering does not follow. Fig. 3i's linewidth bars extend above 1227 cm⁻¹ in 49 of 51 bars separated by pixel colour, although p. 11 says all data "including the broadening" lie inside the gap. Normalised, fitted amplitudes and a corrected gap statement would resolve this.

#### I-4: The 1334 cm⁻¹ line has ordinary explanations that are not tested (B-05, C-02)

SFG on H-terminated diamond (111), reported in the paper's Ref. [41], places a CH bend at 1331 cm⁻¹ [C-005]. The paper states that its peaks are separated from adsorbate modes, citing Ref. [42], whose abstract gives no frequencies [C-006]. The line also coincides with the bulk Raman phonon, which can enter through higher-order terms. Isotope substitution and a surface/bulk decomposition would discriminate.

#### I-5: The calculated (100) mode is not shown to be separate from bulk (A-10)

The 1095 cm⁻¹ mode is taken from a finite slab; the semi-infinite calculation (Fig. 4b) has the surface branch meeting the nexus point inside the continuum at Γ̄. Layer-resolved spectral weight at Γ̄ for the reconstructed surface is needed.

#### I-6: Abstract-level framing goes beyond the results (F-05, F-06, D-03)

"Consistent theory and experiments" holds only for approximate frequencies. The treatments change the sub-1300 cm⁻¹ spectrum, but disorder is not measured and the mode is not identified; the irregular 1190 cm⁻¹ pattern is much the same before and after treatment, so assigning it "only" to random disorder is not established.

## 4. Minor and cosmetic points

- F-04: the nodal lines and nexus points are calculated properties anticipated by earlier theory [C-001]; 'unveiled' should not be read as new or measured (no finding against the claim itself).
- A-03: agreement with scattering data does not itself show the nodal line; no data points lie on L-W-X.
- A-06: the "trivial" mode (1324 cm⁻¹) is not above the bulk maximum.
- A-07, C-07, E-05: evidence is only in the SI.
- A-09: in the SSH toy model the edge energy shifts linearly (±0.94 Δt); it is small only against the gap.
- A-11 (citation form): "[41-43]" for non-Abelian topology points to surface-chemistry papers; [35-37] appear intended.
- B-02: "rich C-H" rests on a small fitted XPS shoulder.
- B-06: absence in ordinary Raman does not show Raman "cannot probe" a mode that the paper's own A ∝ dR makes Raman active.
- C-04, E-02: offsets are 25-55 cm⁻¹ and their cause is not tested.
- D-02, D-04: the variable "disorder" is not isolated.
- F-02: HREELS has been used on diamond surfaces, as in Ref. [40] [C-004].
- F-07, F-08: Ref. [45] is a calculation of in-plane thermal conductivity in other materials, not a demonstration about interfacial resistance [C-007].
- Fig. 4h labels SSP "before ultrasonic" and Fig. 3i "after"; the (100) position is given as 1120 and 1135 cm⁻¹ (p. 13).

## 6. References

Ref. [14] supports the theoretical framework and names diamond among nexus-phonon materials. Ref. [32] (abstract) supports the measured dispersion, not topology. Ref. [33] could not be read. Ref. [40] (abstract) supports the C-H statement. Ref. [41] (abstract) conflicts with the claimed separation from adsorbate modes. Ref. [42] could not be judged from its abstract. Ref. [45] supports in part. The other references were checked for record only; corrections are on record for Refs. [24], [25] and [47], none of which a claim leans on.

## 7. Methods

SFS is a suitable probe for surface vibrations of diamond, and repeating it over many spots, times and treatments is a strength. Missing are normalisation, fit model, raw spectra, uncertainties, counts of spots and crystals, and computational settings. No control or isotope experiment is reported. The azimuthal analysis does not use the tensor selection rules. Surface chemistry is characterised for one state only. Data are said to be in the SI, which is not posted with the preprint.

## 8. What would settle the open questions

Smallest set for the Critical issue (first two):

1. SFS on D- and H-terminated, and ¹³C, diamond under controlled atmosphere: does each band move as a lattice mode or an adsorbate mode should?
2. Calculations of the measured terminations and reconstructions, with q = 0 layer-resolved spectral weight and SF tensor, compared with the measured polarization and azimuth dependence.
3. Azimuthal and polarization tensor fits including bulk quadrupole terms; rotation-walk control.
4. Normalised raw spectra with fit parameters and uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: 1190 cm⁻¹ band on (111) is the TSP | not established |
| E-01: 1120 cm⁻¹ band on (100) is the TSP | not established |
| F-03: discovery of TSPs in diamond | not established |
| F-04: diamond is a phonon topological semimetal | established (calculation; anticipated earlier) |
| F-05: consistent theory and experiments | established in part |
| F-06: disorder effect on TSPs revealed | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Calculated bulk degeneracies | 1 | Supported | none | Medium |
| A-02 | Agreement with neutron and X-ray data | 1 | Supported | none | Medium |
| A-03 | Agreement confirms bulk topology | 2 | Partially Supported | Minor | Medium |
| A-04 | (111) surface branch at 1160 | 2 | Supported | none | Medium |
| A-05 | TSP vibration pattern | 2 | Supported | none | Medium |
| A-06 | Trivial modes above bulk | 1 | Contradicted | Minor | Medium |
| A-07 | Calculated disorder robustness | 2 | Cannot Evaluate | Minor | High |
| A-08 | Hydrogenation in calculation | 2 | Supported | none | Medium |
| A-09 | SSH illustration | 1 | Partially Supported | Minor | High |
| A-10 | (100) localized surface mode | 2 | Partially Supported | Major | Medium |
| A-11 | Non-Abelian nexus point | 1 | Supported | none | Medium |
| B-01 | Sample quality | 1 | Supported | none | Medium |
| B-02 | Surface chemistry after plasma | 1 | Partially Supported | Minor | Medium |
| B-03 | Dipole selection rule | 1 | Supported | none | High |
| B-04 | Bulk contribution eliminated | 2 | Unsupported | Major | Medium |
| B-05 | Separation from adsorbate modes | 2 | Contradicted | Major | Medium |
| B-06 | Raman blindness | 2 | Unsupported | Minor | High |
| C-01 | Two resonances on (111) | 2 | Supported | none | Medium |
| C-02 | 1334 assigned to surface mode | 2 | Unsupported | Major | Medium |
| C-03 | 1190 assigned to TSP | 3 | Unsupported | Critical | Medium |
| C-04 | Frequency agreement (111) | 2 | Partially Supported | Minor | Medium |
| C-05 | PPP stronger for TSP | 1 | Contradicted | Major | Medium |
| C-06 | Out-of-plane dipole | 2 | Unsupported | Major | High |
| C-07 | IR null result | 2 | Cannot Evaluate | Minor | Medium |
| C-08 | Stable position across measurements | 2 | Supported | none | Medium |
| C-09 | Widths inside bulk gap | 2 | Contradicted | Major | High |
| D-01 | 1334 stable and threefold | 1 | Supported | none | Medium |
| D-02 | 1190 band responds to treatment | 2 | Partially Supported | Minor | Medium |
| D-03 | Irregular anisotropy from disorder | 2 | Unsupported | Major | Medium |
| D-04 | Broadening as TSP feature | 2 | Unsupported | Minor | Medium |
| E-01 | (100) TSP at 1120 | 3 | Unsupported | Critical | Medium |
| E-02 | Frequency agreement (100) | 2 | Partially Supported | Minor | High |
| E-03 | Fourfold 1334 pattern | 2 | Contradicted | Major | Medium |
| E-04 | Fourfold TSP pattern from domains | 2 | Unsupported | Major | Medium |
| E-05 | Oxidation blue shift | 2 | Cannot Evaluate | Minor | Medium |
| F-01 | TSPs previously unconfirmed | 2 | Supported | none | Medium |
| F-02 | HREELS and insulators | 1 | Contradicted | Minor | Medium |
| F-03 | Discovery of TSPs | 3 | Unsupported | Critical | Medium |
| F-04 | Diamond as phonon semimetal | 2 | Supported | none | Medium |
| F-05 | Consistent theory and experiment | 3 | Partially Supported | Major | Medium |
| F-06 | Disorder effect revealed | 2 | Partially Supported | Major | Medium |
| F-07 | Interfacial heat transport | 2 | Partially Supported | Minor | High |
| F-08 | Implications for devices | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Ubiquitous Topological States of Phonons in Solids: Silicon as a Model Material, Nano Letters 22, 2120 (2022) | full_text | confirmed |
| C-002 | Warren, Yarnell, Dolling and Cowley, Lattice Dynamics of Diamond, Physical Review 158, 805 (1967) | abstract | confirmed |
| C-003 | Burkel, Inelastic Scattering of X-Rays with Very High Energy Resolution, Springer Tracts in Modern Physics 125 (1991) | metadata | unverified |
| C-004 | Lee and Apai, Surface phonons and CH vibrational modes of diamond (100) and (111) surfaces, Phys. Rev. B 48, 2684 (1993) | abstract | confirmed |
| C-005 | Chin et al., Interaction of atomic hydrogen with the diamond C(111) surface studied by infrared-visible sum-frequency-generation spectroscopy, Phys. Rev. B 52, 5985 (1995) | abstract | confirmed |
| C-006 | Enriquez et al., Oxidative etching mechanism of the diamond (100) surface, Carbon 174, 36 (2021) | abstract | confirmed |
| C-007 | Su et al., Topological surface phonons modulate thermal transport in semiconductor thin films, Materials Today Physics 66, 102165 (2026) | full_text | confirmed |
| C-008 | Mounet and Marzari, First-principles determination of the structural, vibrational and thermodynamical properties of diamond, graphite, and derivatives, Phys. Rev. B 71, 205214 (2005) | full_text | confirmed |
| C-009 | Sipe, Moss and van Driel, Phenomenological theory of optical second- and third-harmonic generation from cubic centrosymmetric crystals, Phys. Rev. B 35, 1129 (1987) | abstract | confirmed |
| C-010 | Brixius et al., Second-harmonic generation as a probe for structural and electronic properties of buried GaP/Si(001) interfaces, J. Phys.: Condens. Matter 30, 484001 (2018) | full_text | confirmed |
| C-011 | Zhang et al., Advances in Phonons: From Band Topology to Phonon Chirality, arXiv:2505.06179 (2025) | full_text | confirmed |
| C-012 | Li et al., Direct Observation of Topological Phonons in Graphene, Phys. Rev. Lett. 131, 116602 (2023) | abstract | confirmed |
| C-013 | Watts et al., Finite-Size Effect in Phonon-Induced Elliott-Yafet Spin Relaxation in Al, Phys. Rev. Lett. 128, 207201 (2022) | abstract | confirmed |
| C-014 | Scollon and Kennett, Persistence of chirality in the Su-Schrieffer-Heeger model in the presence of on-site disorder, Phys. Rev. B 101, 144204 (2020) | abstract | confirmed |
| C-015 | Shi et al., Disorder-induced topological phase transition in a one-dimensional mechanical system, Phys. Rev. Research 3, 033012 (2021) | abstract | confirmed |
| C-016 | Xu et al., Catalog of topological phonon materials, Science 384, eadf8458 (2024) | abstract | confirmed |
| C-017 | Chin et al., Vibrational spectra of hydrogen on diamond C(111)-(1×1), Phys. Rev. B 45, 1522 (1992) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary information was not supplied and is not in the arXiv posting; claims resting on it are Cannot Evaluate or judged on the main text only.
- Ref. [33] was not reached; Ref. [42] and several other sources were read as abstracts only. The Shen textbook (Ref. [31]) was not opened.
- No raw data. Values read from figures carry the reading uncertainty stated in the extraction.
- Adsorbate frequencies other than the C-H bend were not verified from a source; they are listed as untested alternatives, not as findings.
- The priority search behind F-01 was limited.
