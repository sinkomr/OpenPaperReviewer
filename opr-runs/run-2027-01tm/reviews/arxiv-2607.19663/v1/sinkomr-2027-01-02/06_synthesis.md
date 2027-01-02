# Review of "Raman spectroscopy of van der Waals topological magnet GdGaI"

| | |
|---|---|
| Paper | arXiv:2607.19663v1 (journal reference on the listing: Phys. Rev. B 114, 065128; the published version was not read) |
| Notices on the paper | none found on the arXiv page or the Crossref record |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports circular-polarization Raman spectra of exfoliated GdGaI from 300 to 4 K and in fields to ±9 T. Two experimental results stand: no new peak or softening mode appears on cooling, and the A1g modes show a right-right versus left-left intensity difference that is odd in field. The interpretation as chiral A1g phonons does not stand. Every atom sits on a threefold axis, so an A1g displacement is strictly along c, as the paper's own Fig. 2(b) draws it, and such motion carries no angular momentum. A magnetization-induced antisymmetric Raman tensor, which the paper itself writes down, explains the contrast without it. The contrast grows where bulk data indicate short-range antiferromagnetic correlations, but is not shown to detect them. The null result for a lattice distortion comes without a stated detection limit.

**In plain language.** Light scattered by this magnetic crystal changes slightly with its circular polarization when a magnet is applied, and that measurement looks solid. The paper says this shows atoms moving in circles. The crystal's symmetry only lets these particular atoms move up and down, so that explanation cannot be right; the magnet changes how the material scatters light instead.

## 2. What the paper establishes

- Six Raman-active phonons, three A1g and three Eg, with the expected circular selection rules and frequencies within a few percent of DFT (A-01 to A-04).
- From 300 to 4 K no new Raman peak and no soft mode appears at the noise level of the spectra (B-01). Above 100 K the peak positions follow a volume-only fit (B-07).
- The A1g modes (16-A1g and 6-A1g shown) have a field-odd RR/LL contrast, of order 10 % at 9 T for 16-A1g, vanishing at 0 T and following the bulk magnetization in its field dependence (C-01, C-02, C-04, C-05). Field reversal and the zero-field data are good controls.
- The standard magnetized Raman tensor accounts for this contrast (C-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The A1g phonons cannot be chiral (D-01, D-02, E-03)

*Established fact and derivation.* The structure has Gd at 2c and Ga and I at 2d of P-3m1, all on threefold axes (ref. [55], Extended Data Table 1 [C-001]). A field along c lowers 3m to -3 but keeps C3. A zone-centre Ag eigenvector is invariant under C3, so every atomic displacement u obeys u = C3 u, hence u is parallel to z. The phonon angular momentum, a sum of m u × du/dt over atoms, is then identically zero for any phases and any field. A non-degenerate mode also has no degenerate partner with opposite rotation. The paper's ref. [46] says the same: angular momentum lies along the rotation axis, and z-polarized eigenvectors at such sites carry none [C-003].

![A1g displacement patterns, all along the c axis](figures/fig2b_a1g.png)

*What to look at: every arrow is parallel to c. From Fig. 2(b) of Jiang et al., arXiv:2607.19663v1; cropped to the three A1g panels, other panels blanked.*

The observed contrast needs only the antisymmetric term ie in Eq. (5): magnetization changes the electronic response that an up-and-down vibration modulates. CrI3 A1g modes are described this way, with no phonon angular momentum [C-004], [C-005]. The general result that spin-phonon coupling can give phonons angular momentum [C-006] does not override site symmetry. The third ingredient of the proposed "platform", circularly polarized phonons, falls with this. Degenerate Eg modes could carry angular momentum, but the paper resolves no Eg splitting.

**Resolution:** describe the effect as magneto-optical Raman scattering, and drop the chiral-phonon language from title-level claims.

### 3.2 Major

#### I-2: Detection of short-range antiferromagnetic correlations is not shown (D-06)

The contrast is odd and linear in field, so it is a field-induced magnetic response. The paper links its temperature dependence to correlations by noting that both it and the bulk susceptibility change below about 100 K. The cited data bear out the second part: M/H at 1 T falls below its Curie-Weiss curve below roughly 90 K, with a broad maximum near 60–70 K [C-001]. The contrast at 8 T shows no matching maximum or flattening, no DCP(T) is compared with M(T), and fields differ, so nothing shows that the Raman signal senses the correlations. The visual "onset" near 100 K is where a growing signal clears errors of about 1 %: antisymmetrizing values read from Fig. 5(f) still gives 1.1 ± 0.4 % between 120 and 220 K (calculation; plotted errors about 1 % per trace, points assumed independent), and Fig. 5(e) gives 0.8 ± 0.5 %. What stands is that the contrast is resolved, and grows, in the range where bulk data indicate correlations.

**Resolution:** compare DCP(T) with M(T) at 8 T. A feature shared by both would support the claim.

#### I-3: "Only the expected anharmonic hardening" and the attribution of the deviations (B-02, B-08)

Fig. 4(d) shows 12-A1g at 133.8 cm-1 at 4 K against 129.1 cm-1 from the fit, departing from about 100 K, and its width falls from about 5.5 to 2.6 cm-1. The text calls these systematic deviations and assigns them to spin-phonon coupling. Eq. (3) counts such terms within "anharmonic", but "only the expected" reads as excluding them. The departures are established; their origin is not: no comparison with magnetization or a non-magnetic analogue is made, and electronic changes as the gap grows are not excluded. The contrast's smooth rise also shows no resolved kink at the stated 40 K (D-03, minor). **Resolution:** explicit anharmonic fits, residuals and comparison with a non-magnetic analogue.

#### I-4: The null result has no stated sensitivity, and the mechanism is assigned from it (B-04, B-05, B-06)

Zone folding makes M-point modes allowed, not necessarily visible: their intensity scales with the square of the distortion amplitude. No estimate or noise floor is given, so "negligible" has no number. The data disfavour a strong soft-mode charge-density wave; they do not by themselves show that electron-electron interaction drives the reconstruction, especially with the unexplained 12-A1g anomaly. **Resolution:** simulated folded-mode intensities against distortion amplitude, and diffraction across 200 K.

#### I-5: Probe of spin-phonon coupling (E-04)

What is measured is a magnetization-dependent Raman tensor. No coupling constant or field-induced frequency shift or splitting is reported. **Resolution:** state it as a magneto-optical Raman probe, or calibrate it against a measured coupling.

## 4. Minor and cosmetic points

- B-09: ref. [55] (v1) puts ordering at about 28 K; 40 K is its ARPES temperature scale. Ref. [54] says near 30 K.
- E-01: ref. [55] shows folding directly as a replica hole band; folded conduction bands appear only indirectly.
- D-03: the contrast is resolved below about 100 K; a true onset there, or a change of slope at 40 K, is not shown.
- B-03: line shapes stay Lorentzian but widths fall two- to threefold.
- A-05: the A1g motion is out of plane, but not "Ga–I layers relative to the Gd sheet" for every mode.
- C-07: Fig. 5(d) caption says 1.8 K, the panel says 4 K.
- C-03, D-07: the Eg controls are only in the supplement, which was not obtained.
- Eq. (3) defines ω0 as the harmonic value and Eq. (4) as the 300 K value.
- A -8 T offset of about 1 % above 100 K in Fig. 5(e, f) is not discussed.

## 6. References

Ref. [55] supports the gap onset, the magnetization trend and the deviation from Curie-Weiss behaviour below 100 K, not the 40 K ordering temperature; "folded conduction bands" only indirectly. Ref. [46] supports the direction of angular momentum and, read further, rules out a nonzero value for these modes. Refs. [34] and [36] support the magneto-Raman precedent. Refs. [48] and [54] support their general statements. Ref. [38] had no open copy in the search and was not read.

## 7. Methods

Sound: circular-polarization analysis with field reversal, zero-field checks, substrate background subtraction, 1σ fit errors and an explicit caveat on intensity systematics. Gaps: no detection limit for the null test; a single volume-based baseline, not an explicit anharmonic law; no quantitative DCP-magnetization comparison; flake number and thickness, laser power and spectral resolution not in the main text; no data statement.

## 8. What would settle the open questions

Smallest set for the chirality and correlation findings (1 and 2):

1. Restate the A1g effect as magneto-optical Raman scattering, or show a symmetry-allowed eigenvector with in-plane motion (none exists under C3).
2. DCP(T) against M(T) at ±8 T, with longer integration above 100 K (I-2).

Then: 3. folded-mode intensity estimate and noise floor; 4. anharmonic fits of 12-A1g and 16-A1g; 5. RL/LR spectra in field with the resolution stated; 6. the supplement and raw spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: six Raman-active phonons | established |
| B-01: no new peaks or soft modes | established |
| B-02: only expected anharmonic hardening | established in part |
| B-05: distortion below sensitivity | established in part |
| B-06: electronic rather than electron-phonon origin | established in part |
| C-01: A1g circular dichroism in a field | established |
| D-01: chiral A1g phonons | contradicted |
| D-06: detects short-range AFM correlations | established in part |
| E-03: platform including circular phonons | established in part |
| E-04: probe of spin-phonon coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Six Raman-active modes | 1 | Supported | - | High |
| A-02 | Three modes per channel | 1 | Supported | - | High |
| A-03 | Circular selection rules | 1 | Supported | - | High |
| A-04 | DFT frequencies match | 1 | Supported | - | High |
| A-05 | Displacement patterns | 1 | Partially Supported | Minor | Medium |
| B-01 | No new peaks or soft modes | 2 | Supported | - | High |
| B-02 | Only expected anharmonic hardening | 2 | Partially Supported | Major | Medium |
| B-03 | Line shapes unchanged | 1 | Partially Supported | Minor | High |
| B-04 | Folded M modes should be visible | 2 | Partially Supported | Major | Medium |
| B-05 | Distortion below sensitivity | 2 | Partially Supported | Major | High |
| B-06 | Electronic origin of reconstruction | 2 | Partially Supported | Major | Medium |
| B-07 | Volume fit above 100 K | 1 | Supported | - | Medium |
| B-08 | Deviations are spin-phonon coupling | 2 | Partially Supported | Major | Medium |
| B-09 | Magnetic transition at 40 K | 1 | Contradicted | Minor | High |
| B-10 | ARPES gap onset at 200 K | 1 | Supported | - | High |
| C-01 | Circular dichroism of A1g | 2 | Supported | - | High |
| C-02 | Sign reverses with field | 1 | Supported | - | High |
| C-03 | Eg modes show no difference | 1 | Cannot Evaluate | Minor | Low |
| C-04 | No remanent contrast | 1 | Supported | - | Medium |
| C-05 | DCP follows magnetization | 1 | Supported | - | Medium |
| C-06 | Magnetized Raman tensor | 1 | Supported | - | High |
| C-07 | Field-sweep temperature | 1 | Contradicted | Cosmetic | High |
| D-01 | Chiral A1g phonons | 3 | Contradicted | Critical | High |
| D-02 | C3 fixes angular momentum direction | 2 | Partially Supported | Major | High |
| D-03 | Contrast onset and rise | 2 | Partially Supported | Minor | Medium |
| D-04 | Onset matches phonon deviations | 1 | Supported | - | Low |
| D-05 | Susceptibility deviates below 100 K | 1 | Supported | - | Medium |
| D-06 | Detects short-range AFM correlations | 2 | Partially Supported | Major | Medium |
| D-07 | No resolved Eg splitting | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Folded conduction bands | 1 | Partially Supported | Minor | Medium |
| E-02 | Triplet EI and triple-q order | 1 | Supported | - | Medium |
| E-03 | Platform with circular phonons | 2 | Partially Supported | Major | High |
| E-04 | Probe of spin-phonon coupling | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Okuma et al., arXiv:2405.16781 | full_text | confirmed |
| C-002 | Kaneko et al., PRB 113, 045156 (preprint read) | full_text | confirmed |
| C-003 | Zhang et al., PRB 113, 024302 (preprint read) | full_text | confirmed |
| C-004 | Huang et al., Nat. Nanotechnol. 15, 212 (preprint read) | full_text | confirmed |
| C-005 | Zhang et al., Nano Lett. 20, 729 (preprint read) | full_text | confirmed |
| C-006 | Zhang and Niu, PRL 112, 085503 (preprint read) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplemental material was not obtained: the arXiv listing has no ancillary files and the publisher's page answered HTTP 403. C-03 and D-07 cannot be judged.
- Only arXiv v1 was reviewed; the journal version may differ.
- Sources C-002 to C-006 were read as preprints, in the relevant passages. Ref. [55] may have a later unpublished version.
- Values from plots are read by eye from 600 dpi renderings.
- Two checklist items (P-27, P-28) rest on reviewer judgement, with no verified benchmark.
- Raw data were not available.
