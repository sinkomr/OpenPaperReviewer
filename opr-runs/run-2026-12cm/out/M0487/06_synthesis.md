# Review of "Structural Response to the Hidden Charge Order in Sr3Fe2O7"

| | |
|---|---|
| Paper | arXiv:2611.22864v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resonant x-ray and elastic neutron scattering on Sr3Fe2O7 and concludes that the charge order below about 330 K also moves the atomic nuclei. That central result holds: neutrons see a strong superlattice peak that is narrow in plane, broad along c and temperature dependent. Two things need revision. The paper presents the structural question as more open than it was: its own reference [7] already reports neutron Larmor diffraction evidence of an orthorhombic distortion at the transition; what is new here is the neutron observation of the superlattice reflections (I-1). And the structural modelling of the L dependence does not support the conclusion drawn from it: the "isolated bilayer" curve is not a structure factor of the published structure, and one computed from that structure fits the scan poorly (I-2).

**In plain language.** Below a certain temperature the electrons in this iron oxide arrange themselves in a checkerboard. The paper shows with neutrons that the atoms shift too, and this is convincing. It was, however, already known from the earlier study that the crystal lattice changes at that temperature, and the paper's simple model of how the atoms are arranged does not work as described.

## 2. What the paper establishes

- A nuclear superlattice peak with a doubled in-plane period appears in the charge-ordered state, shown by elastic neutron scattering; magnetic origin is excluded by its persistence far above T_N and its flatness through the magnetic transitions (C-01, C-07, C-08).
- The order is long in plane and correlated over about one unit cell or less along c (E-01, C-02); body-centring frustration is the natural explanation (E-02).
- The x-ray peak is not magnetic (B-05), vanishes near 330 K (B-03), ignores the 112 K transition (B-04), and its spectra depend strongly on photon energy (B-06, B-07). Charge order is present (B-09, with Ref. [7]).
- For near-equal twin populations the published Bmmb positions predict a dominant L = 2 reflection that the neutron data do not show (D-03, D-04), a useful observation in itself.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The structural component was left open only in a narrower sense than stated (A-04)

The abstract says earlier detection was by resonant x-ray scattering and left open whether the transition has a structural component. Ref. [7] states that it used neutron Larmor diffraction as well; it reports (b−a)/a = 4×10⁻⁴ setting in below T_CO, a c-axis thermal-expansion anomaly taken as evidence of a structural transition, and a Bmmb powder refinement (arXiv:2108.02527v1; published abstract also names neutron Larmor diffraction). The related statement in §4 that the average structure shows no orthorhombic distortion (C-05) conflicts with the same source. What Ref. [7] did not observe, and this paper does, is the superlattice reflection with neutrons; it also could not determine the oxygen positions accurately. In that narrower sense a question was open. Stating it that way would resolve the issue.

#### I-2: The bilayer curve is not a structure factor of the published structure (D-02)

Eq. 2 puts a cross-section-weighted mean atomic distance into a single sin². A structure factor adds amplitudes from each atom, and in the Bmmb positions of Ref. [7] the undisplaced Sr and Fe contribute essentially nothing to (½ ½ L); oxygen does. As printed, Eq. 2 also lacks a factor of 2 needed to give the plotted curve (maximum at L = 2.91). The paper calls the curve crude and schematic, but §4 compares its d/c with the fit and §5 calls it the structure factor of an isolated bilayer. In the reviewer's fits to the digitized scan (reduced χ²): the red curve 76 as drawn and 22 rescaled; one bilayer correctly computed from the same positions about 87; Eq. 1, with a free amplitude per peak, about 2.4. The published positions therefore do not account for the L dependence as the figure suggests.

The §5 comparison with Bmmb Bragg intensities survives only in a narrow form (D-07, Minor). For near-equal twins the Bragg peaks do worse than the bilayer (about 160–190 at the fitted width, 94–102 with the width freed). With a free twin ratio (about 88:12) they do better (about 39). The twin populations of the neutron crystal are not reported.

Ref. [7] says the oxygen positions are poorly determined, and these fits neglect resolution and Lorentz factors. A correct bilayer calculation with refined oxygen displacements would settle it.

## 4. Minor and cosmetic points

- §5's "better described by the structure factor of an isolated bilayer than by the Bragg intensities" holds only as a ranking for near-equal twins; neither describes the scan, and no Bragg curve is shown (D-07; see I-2).
- "Skyrmion host" is not established by the paper or the magnetic studies read (A-02).
- Sr3Fe2O7 is an insulator only below the transition (A-06).
- The 1960s Mössbauer description could not be checked beyond an abstract (A-05).
- X-ray diffraction is not only an indirect lattice probe, especially off resonance (A-03).
- "Demonstrate" Bmmb is stronger than Ref. [7]'s "simplest crystallographic description compatible"; twin domains are not mentioned (B-01).
- "Resolution limited" is stated without a resolution measurement for x-rays or neutrons (B-02, C-09).
- Valence and symmetry differences are not extracted from the energy scans without modelling; a background rising above the edge is not discussed (B-08, B-06).
- ξc = 1/FWHM is one convention; 2/Δq would give about a third of the value, and Ref. [7] quotes about 0.65 lattice spacings (C-03). The 0.70(2) width for the earlier data is not shown (C-04).
- T_CO = 324(1) K reproduces, but moves from about 321 to 333 K with the fit window (C-06).
- The neutron data stop at 315 K, at about half intensity; "disappear around ∼330 K" is an extrapolation for neutrons (C-10).
- Eq. 1 has reduced χ² ≈ 2.4 and unreported amplitudes (D-01); d/c depends on which peaks are included, about 0.072–0.088 (D-05).
- The difference between d/c values does not show that only "minor fine-tuning" is needed; the peak ratios differ by several-fold (D-06).
- The envelope argument adds nothing to the width-based evidence for short correlation (D-08).

## 6. References

Ref. [7] supports the earlier charge order and space-group assignment, but only in part the paper's description of that work, and not its description of the average structure. Refs. [1], [2] and [5] support their background uses, though none identifies a skyrmion lattice. Ref. [6] could be read only as an abstract. Other references were checked as records; the two dataset DOIs could not be checked at DataCite.

## 7. Methods

The neutron measurement is well suited to the question: energy analysis, higher-order suppression, a strong signal and a full temperature series to 315 K. Data are deposited. Gaps: no momentum resolution; no structure-factor calculation from the atomic model; twin domains not addressed; no data above 315 K; REXS spectra uncorrected; fit parameters and several experimental details not reported.

## 8. What would settle the open questions

1. Rewrite the abstract, §1 and §4 to state what Ref. [7] measured (resolves I-1).
2. Compute the bilayer structure factor from amplitudes and displacements, report the twin ratio, and refine oxygen displacements against the L scan, ideally at more (H, K) (resolves I-2).
3. Neutron scans from 320 to 350 K.
4. Report momentum resolution and the definition of correlation length.
5. Resonant modelling of the energy scans.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: hidden charge order below ∼330 K previously reported | established |
| A-04: a structural component was left open | holds only in a narrower form (internal displacements not yet observed) |
| C-01: neutrons show a structural modification | established |
| E-01: ordered in plane, about one cell along c | established |
| E-02: stacking disorder from body-centring frustration | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Earlier report of hidden charge order | 1 | Supported | none | High |
| A-02 | "Skyrmion host" | 2 | Unsupported | Minor | Medium |
| A-03 | X-rays as an indirect probe of the lattice | 1 | Partially Supported | Minor | Medium |
| A-04 | Whether a structural component was left open | 2 | Partially Supported | Major | Medium |
| A-05 | Mössbauer in the 1960s | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Insulator near a metal-insulator transition | 1 | Partially Supported | Minor | High |
| A-07 | Earlier diffraction missed the peaks | 1 | Supported | none | High |
| A-08 | Possible relevance to other hidden-order materials | 2 | Supported | none | Medium |
| A-09 | Oxygenation | 1 | Supported | none | Medium |
| B-01 | Space group from existence and extinctions | 2 | Partially Supported | Minor | High |
| B-02 | Widths in plane and along c | 1 | Partially Supported | Minor | Medium |
| B-03 | X-ray transition temperature | 1 | Supported | none | Medium |
| B-04 | Insensitivity to magnetic order | 1 | Supported | none | Medium |
| B-05 | Polarization analysis | 1 | Supported | none | High |
| B-06 | Energy-dependent structure factor | 1 | Supported | none | Medium |
| B-07 | (1 1 12) edge | 1 | Supported | none | High |
| B-08 | Iron-site differences from the energy dependence | 2 | Partially Supported | Minor | Medium |
| B-09 | Charge order is present | 2 | Supported | none | High |
| C-01 | Neutrons show a structural modification | 2 | Supported | none | High |
| C-02 | Broad, modulated peaks | 1 | Supported | none | High |
| C-03 | Widths and correlation lengths | 2 | Partially Supported | Minor | High |
| C-04 | Width from the Ref. [7] data | 1 | Cannot Evaluate | Minor | Medium |
| C-05 | No orthorhombic distortion in the average structure | 2 | Contradicted | Minor | High |
| C-06 | Neutron transition temperature | 1 | Partially Supported | Minor | High |
| C-07 | Insensitivity to magnetic transitions | 1 | Supported | none | High |
| C-08 | No magnetic intensity expected | 1 | Supported | none | High |
| C-09 | Neutron peaks resolution-limited in plane | 1 | Partially Supported | Minor | Medium |
| C-10 | Disappearance near 330 K | 2 | Partially Supported | Minor | High |
| D-01 | Fit of the L scan | 1 | Partially Supported | Minor | High |
| D-02 | The "isolated bilayer" structure factor | 2 | Contradicted | Major | High |
| D-03 | Ratios disagree with the Bmmb prediction | 2 | Supported | none | Medium |
| D-04 | Not fully captured by the bilayer curve | 1 | Supported | none | High |
| D-05 | Fitted d/c | 1 | Partially Supported | Minor | Medium |
| D-06 | Minor fine-tuning of the bilayer structure | 2 | Unsupported | Minor | Medium |
| D-07 | Bilayer description better than Bmmb Bragg intensities | 2 | Partially Supported | Minor | Medium |
| D-08 | What the envelope implies about frustration | 2 | Unsupported | Minor | Medium |
| E-01 | Ordered in plane, about one cell along c | 2 | Supported | none | High |
| E-02 | Stacking disorder from body-centring frustration | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. [7], Kim et al., PRL 2021 (read as arXiv v1) | full_text | confirmed |
| C-002 | Ref. [6], Gallagher et al., 1966 | abstract | unverified |
| C-003 | Ref. [5], Kim et al., PRL 2014 (arXiv v1) | full_text | confirmed |
| C-004 | Ref. [1], Andriushin et al., PRB 2023 (arXiv v2) | full_text | confirmed |
| C-005 | Ref. [2], Andriushin et al., npj QM 2024 (arXiv v1) | full_text | confirmed |

## Appendix C: Limits of this review

- References [7], [1], [2], [5] were read as arXiv versions; the published versions were not opened. I-1 rests on Ref. [7]'s preprint text and the published abstract.
- Ref. [6] was read only as an abstract. Refs. [3], [4], [8]–[18] were not read; [17] and [18] were not checked at DataCite (host not reachable).
- The data repositories were not opened.
- The structure-factor calculations use oxygen positions that Ref. [7] calls inaccurate; the twin populations of the neutron crystal are unknown.
- Numbers taken from Fig. 3 were digitized from its vector drawing; fits are the reviewer's own and omit resolution, Lorentz, absorption and Debye–Waller factors.
- The published PRL may report other widths than its preprint.
- The checklist items P-17 and P-18 rest on unverified judgement.
- The checklist cards' benchmark sources were not opened and no finding relies on them.
