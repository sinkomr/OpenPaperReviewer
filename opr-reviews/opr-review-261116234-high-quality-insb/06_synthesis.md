# Review of "High-Quality InSb Nanowires Grown by Molecular-Beam Epitaxy via Precise Catalyst Modulation"

| | |
|---|---|
| Paper | arXiv:2611.16234 v1 (related DOI 10.1021/acs.jpclett.6c02486) |
| Notices on the paper | none found (arXiv page and Crossref record checked; ACS landing page not reachable) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows InSb nanowires by MBE without foreign catalysts, by converting the Ga droplets on self-catalyzed GaAs stems into In droplets and growing InSb from them on Si(111). The main text establishes that this route works (A-01): TEM and EDS show an InSb segment grown axially on a GaAs stem with an In-rich tip. It also shows that a ~6× lower total flux at the same Sb/In ratio gives thin segments up to ~2.6 μm long instead of thick, widening ones. The zinc-blende InSb shows no planar defects in the regions imaged. One device has a field-effect mobility of ~1.9×10⁴ cm²/Vs, and another shows a field-induced first conductance plateau. Each headline is broader than its evidence. "Free of twins, stacking faults" rests on one small HRTEM field and a [111] cross-section that cannot show such faults (C-01). "Linear" length tuning rests on two time points (B-03). The mobility comes from one device and one sweep with no uncertainty (D-01). Ballistic transport is shown only at high field in one device (D-06). The quantum-dot, Kondo and coherence claims rest only on supplementary material that was not available (D-08, E-07). "Substrate-independent" is shown on one substrate (E-08). The single most important reason is that almost every result comes from one sample, one wire or one device, with no counts, yields or uncertainties.

**In plain language.** The authors found a new way to grow very thin crystals of indium antimonide, a material used in quantum-computing research, without using gold or silver to seed them. Their images show the method works and that the crystals look clean where they looked. The electrical results are promising. But they come from a single crystal or device each time, and some key evidence is in supplementary files we could not obtain. So how good and how reproducible the material is remains to be shown.

## 2. What the paper establishes

- **The growth route works (A-01, A-06, C-07).** Fig. 3a shows a straight InSb segment (~1.4 μm × ~140 nm) on a ~40 nm GaAs stem. Fig. 3e-g show an In-rich hemispherical tip, the ordinary signature of In-assisted VLS growth, and Fig. 3i-j show the Ga/As and In/Sb sides of the junction. No Au or Ag is used.
- **Total flux at fixed Sb/In ratio controls widening (B-01, B-02, B-05).** Fig. 2 shows thick wires and heavy parasitic deposition at high flux, and thin segments of ~110-150 nm that lengthen from ~0.8 μm to up to ~2.6 μm between 25 and 60 min at ~6× lower flux.
- **Zinc-blende InSb with no defects in the imaged field (part of C-01), and a single-crystalline cross-section (part of C-05).** The FFT zone axes are stated, and the TEM preparation, including FIB with low-voltage cleaning, is described.
- **A credible field-effect mobility measurement for one device (D-01 in part, D-02, D-03).** The extraction follows the published model of [36] [C-001], with the capacitance computed from a cross-section of the measured device (Fig. 5c), which is good practice. The value is fairly described as "not the highest but decent" against MOVPE InSb wires (2.5×10⁴ and 4.4×10⁴ cm²/Vs averages [C-001], [C-005]).
- **A robust field-induced first plateau (part of D-05, D-06).** The ~0.5 × 2e²/h plateau persists from ~2 to 6 T in a 320 nm device. It is insensitive to the assumed contact resistance (~4% per kΩ). With a mean free path of ~0.2 μm estimated from device A, quasi-ballistic transport is plausible.
- The paper acknowledges its own limits: residual As (~4%) from the As₄ background (p. 15), the surface oxide (Fig. 5d), and a mobility below the best reported.
- Citations of background statements on foreign-catalyst impurities and self-catalyzed growth are supported (E-03, E-04).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright on the evidence available. Each stands in a narrower form, or its evidence is in missing material.

### 3.2 Major

**Twin- and stacking-fault-free structure is shown only locally (C-01).** The evidence is one HRTEM field of a few tens of nm (Fig. 3b) out of a ~1.4 μm segment, an FFT (Fig. 3c), and a FIB cross-section along <111> (Fig. 4). In a [111] projection, stacking faults and rotational twins on the (111) planes perpendicular to the wire axis are not visible, so Fig. 4 cannot support this claim. The number of wires examined is not stated. Resolution: <110>-zone images of whole segments for several wires, with a planar-defect count per μm.

**Atomically sharp heterointerface (C-04), with the related C-02 and C-03.** The conclusions state "atomically sharp GaAs/InSb heterointerfaces". No atomic-resolution chemical image is shown, and the EDS transition in Fig. 3j is ~70 nm wide, largely from the taper. The ~14.6% mismatch interface on a ~40 nm stem would be expected to relax by misfit dislocations unless the stem is below the critical radius [C-017]. No Fourier filtering or strain mapping is shown. Ga and As signals remain at ~50 counts in the InSb (Fig. 3g, 3j), consistent with the ~4% As stated on p. 15 (C-06).

**"Linear" length tuning (B-03).** Two growth times per flux cannot show linearity. 0.8 μm/25 min and 2.6 μm/60 min are not proportional, and 2.6 μm is described in the text as a maximum. Both fluxes give ~0.8 μm at 25 min despite a ~6× flux difference. This is not discussed, and it bears on the proposed mechanism (B-04, Unsupported).

**Mobility from one device (D-01).** There is one forward sweep, the direction that gives the higher value in [36] [C-001]. No reverse sweep, uncertainty, fit range, residual analysis or device count is given, and μ ∝ 1/C carries the unstated capacitance uncertainty. The additional data are in the missing S6.

**Ballistic transport (D-06).** One device shows plateaus only at finite field, at the level reported earlier for MOVPE InSb wires (>4 T) [C-002]. The conclusions' unqualified "Ballistic transport" is stronger than the abstract's "quasi-ballistic". The higher plateaus depend on an assumed 1 kΩ (D-05). The g-factor of ~25 cannot be derived from what is shown (D-07).

**Quantum dots, Kondo, and coherence (D-08, E-07).** These rest entirely on Fig. S5, which was not available, so they could not be evaluated.

**Generality and robustness (E-08, E-09).** Only Si(111) is used, yet the paper calls the route "substrate-independent" and applicable to "arbitrary substrates". "Robust platform" is stated without yields or replicate growths.

## 4. Minor and cosmetic points

- A-02, A-04, A-05: catalyst-conversion control, composition and mechanism rest on missing S1-S3. A-03 (In droplet size control) is asserted. The cited [33] concerns In droplets on GaAs, not Ga templates (abstract only, ref_33.md).
- B-04: the adatom-saturation mechanism is untested. The cited model [35] treats V/III ratio and re-emission, not total flux at fixed V/III [C-008].
- C-05: "the In and Sb atoms show consistent atomic ordering" cannot be read from a [111] projection, where columns contain both species. Strain is not measured.
- C-06: ~4% As has no method or uncertainty, and it is unclear whether it means x in InAsₓSb₁₋ₓ.
- D-04: the surface oxide is shown, but its role as "a major disorder source" is untested.
- E-01: "unavoidable disorder" for MOCVD wires is too strong. Ex situ superconductor deposition after surface cleaning has given a hard induced gap in MOVPE InSb wires [C-018].
- E-02, E-06: the statements on Sb surfactant suppression and on why MBE InSb studies are limited carry no citation. Prior MBE InSb quantum-dot work [C-004] is not cited.
- E-05: the characterisation of prior self-catalyzed InSb as defective or narrow-window could not be checked. The abstract of [31] reports defect-free ZB InSb [C-006].
- Cosmetic: V/III ratio is 1.5 (Methods) vs 1.58 (Results). "Figure S3" and "Figure S4" are each cited for two different contents. The Fig. 3j caption says "across the catalyst region in (h)" for the interface scan. The EDS line scans are called "quantitative" but plotted as raw intensities.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [36] Gül et al. 2015 (full text, C-001): supports the method as used. It also shows sweep-direction dependence and multi-device averaging, which this paper does not report.
- [31] So et al. 2017 (abstract, C-006): prior foreign-catalyst-free MBE InSb on InAs stems on Si(111) with stacking-fault-free ZB InSb. Could not access the full text for the "narrow window" point.
- [33] Dukhan et al. 2021 (abstract, C-009): could not access. The abstract concerns In droplet formation on GaAs and does not address Ga templates.
- [35] Dubrovskii and Leshchenko 2022 (abstract, C-008): supports in part. It models VS radial growth, but for V/III and re-emission, not total flux.
- [30] Arif et al. 2020 (abstract, C-007): could not access. The abstract shows a systematic axial/radial growth series of the kind this paper lacks.
- Not read in full: [32] (record only, C-016), [16], [25]-[28], [34] (abstracts).
- Uncited works opened in full: Kammhuber et al. 2016 (C-002), Fan et al. 2015 (C-004), Gül et al. 2017 (C-018). Gazibegovic et al. 2017 (C-003) was read and first used for E-01, then removed: it was retracted in 2022 (doi:10.1038/s41586-022-04704-2).

## 7. Methods

- Growth reporting (Topic 1): partial. Ga and As fluxes, temperature measurement, cooldown and the provenance of TEM and device samples are missing, and the V/III ratio is inconsistent.
- Morphology statistics (Topic 2): one image per condition and two time points. The flux effect on width is clear.
- TEM (Topic 3): preparation and zone axes are stated (sound). Sampling is minimal. The <111> cross-section is the wrong projection for planar defects, and dose is not given.
- EDS (Topic 4): maps establish the In-rich tip and segment separation (sound). There is no quantification or detection limit, and "near zero" Ga/As overstates.
- Mobility (Topic 5): the published model is used with a measured geometry (sound). There is one device and one sweep, and no uncertainty.
- Quantum transport (Topic 6): series resistance is assumed, there is no bias spectroscopy, and g is not reproducible.
- Replication (Topic 7): no counts of growths, wires or devices anywhere.
- Availability (Topic 8): no data statement, and all six supplementary items are missing.

## 8. What would settle the open questions

1. The supplementary material (S1-S6), especially Fig. S5 (QD and Kondo data: stability diagrams, zero-bias peaks versus T and B) and S6 (all mobility devices). This is the smallest set that would resolve the Cannot Evaluate verdicts on D-08 and E-07, and test D-01 and D-06.
2. Mobilities for all devices in both sweep directions, with mean, spread and the capacitance uncertainty (D-01).
3. <110>-zone images of whole InSb segments for several wires, with a planar-defect count (C-01).
4. Atomic-resolution HAADF and GPA or Fourier-filtered imaging across the InSb/GaAs junction (C-02, C-04).
5. Length and diameter histograms at three or more growth times at the low flux, and the yield of InSb segments (B-03).
6. Bias spectroscopy at several fields on the short device, giving the series resistance, lever arm and g with uncertainty (D-05, D-06, D-07).
7. Growth on a second substrate (E-08).

No finding is Critical, so no set is needed to resolve Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: self-catalyzed axial InSb on GaAs stems via Ga→In droplets | established |
| B-03: low flux enables linear length tuning 0.8-2.6 μm at constant diameter | established in part |
| C-01: pure zinc-blende, free of twins and stacking faults | established in part |
| D-01: electron mobility near 19 000 cm²/Vs | established in part |
| D-06: (quasi-)ballistic transport | established in part |
| D-08: quantum dots and Kondo effects | not established |
| E-07: coherent quantum transport capability | not established |
| E-08: substrate-independent route | established in part |
| E-09: robust platform for high-performance devices | established in part |

(D-08 and E-07 are "not established" because their evidence could not be evaluated, not because it was found wanting.)

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Self-catalyzed axial InSb on GaAs stems | 2 | Supported | none | High |
| A-02 | Residual Ga precisely controlled by As time | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | In droplet size set by In flux/time | 1 | Unsupported | Minor | Medium |
| A-04 | Tip constituent switched Ga to In (Fig. S2) | 2 | Cannot Evaluate | Minor | Medium |
| A-05 | Mechanism: residual Ga template traps adatoms | 2 | Cannot Evaluate | Minor | Low |
| A-06 | In-rich catalyst implies self-catalyzed VLS | 1 | Supported | none | Medium |
| B-01 | High-flux lengths and diameters | 1 | Supported | none | Medium |
| B-02 | Low-flux length up to 2.6 um, width ~unchanged | 1 | Supported | none | Medium |
| B-03 | Linear length tuning at constant diameter (abstract) | 2 | Partially Supported | Major | High |
| B-04 | Adatom-saturation mechanism of radial growth | 2 | Unsupported | Minor | Medium |
| B-05 | Low-flux diameter ~150 nm | 1 | Supported | none | Medium |
| C-01 | Pure zinc-blende, twin- and fault-free (abstract) | 2 | Partially Supported | Major | Medium |
| C-02 | No misfit dislocations or defects at interface | 3 | Partially Supported | Minor | Medium |
| C-03 | No significant interdiffusion at junction | 2 | Partially Supported | Minor | Medium |
| C-04 | Atomically sharp heterointerfaces (conclusions) | 3 | Unsupported | Major | Medium |
| C-05 | Cross-section: consistent In/Sb ordering, no strain | 2 | Partially Supported | Minor | Medium |
| C-06 | As content ~4% | 1 | Cannot Evaluate | Minor | Medium |
| C-07 | Straight wire, uniform diameter | 1 | Supported | none | High |
| D-01 | Mobility near 19 000 cm2/Vs (abstract) | 2 | Partially Supported | Major | Medium |
| D-02 | C = 2.44e-17 F by FEM | 1 | Supported | none | Medium |
| D-03 | Mobility 'not the highest but decent' | 1 | Supported | none | Medium |
| D-04 | Surface oxide as major disorder source | 1 | Partially Supported | Minor | Medium |
| D-05 | Plateaus at 0.5, 1.0, 1.5 at 4.15 T | 2 | Partially Supported | Minor | Medium |
| D-06 | Ballistic/quasi-ballistic transport (headline) | 2 | Partially Supported | Major | Medium |
| D-07 | g-factor ~25 | 2 | Unsupported | Minor | Medium |
| D-08 | Quantum dot and Kondo effects (Fig. S5) | 2 | Cannot Evaluate | Major | Low |
| E-01 | MOCVD: unavoidable interface disorder | 1 | Partially Supported | Minor | Medium |
| E-02 | Sb surfactant suppresses axial growth | 1 | Unsupported | Minor | Low |
| E-03 | Foreign catalysts introduce impurities | 1 | Supported | none | Medium |
| E-04 | Self-catalyzed growth avoids catalyst impurities | 1 | Supported | none | Medium |
| E-05 | Prior self-catalyzed InSb defective or narrow window | 1 | Cannot Evaluate | Minor | Low |
| E-06 | MBE InSb limited by narrow window and reproducibility | 1 | Unsupported | Minor | Medium |
| E-07 | Coherent quantum transport capability (abstract) | 2 | Cannot Evaluate | Major | Low |
| E-08 | Substrate-independent, arbitrary substrates | 2 | Partially Supported | Major | High |
| E-09 | Robust platform for high-performance devices | 2 | Partially Supported | Major | Medium |
Verdict counts: 10 Supported, 12 Partially Supported, 6 Unsupported, 0 Contradicted, 7 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gül et al., Nanotechnology 26, 215202 (2015) [ref 36] | full_text | confirmed |
| C-002 | Kammhuber et al., Nano Lett. 16, 3482 (2016) | full_text | confirmed |
| C-003 | Gazibegovic et al., Nature 548, 434 (2017), retracted 2022 | full_text | removed |
| C-004 | Fan et al., Nanoscale 7, 14822 (2015) | full_text | confirmed |
| C-005 | Badawy et al., Nano Lett. 19, 3575 (2019) | abstract | confirmed |
| C-006 | So et al., Nanotechnology 28, 135704 (2017) [ref 31] | abstract | confirmed |
| C-007 | Arif et al., Nanomaterials 10, 494 (2020) [ref 30] | abstract | confirmed |
| C-008 | Dubrovskii and Leshchenko, Nanomaterials 12, 1698 (2022) [ref 35] | abstract | confirmed |
| C-009 | Dukhan et al., J. Phys.: Conf. Ser. 2086, 012005 (2021) [ref 33] | abstract | confirmed |
| C-010 | Bar-Sadan et al., Nano Lett. 12, 2352 (2012) [ref 25] | abstract | confirmed |
| C-011 | Breuer et al., Nano Lett. 11, 1276 (2011) [ref 26] | abstract | confirmed |
| C-012 | Mandl et al., Nanotechnology 22, 145603 (2011) [ref 16] | abstract | confirmed |
| C-013 | Mohammad, J. Appl. Phys. 110, 084310 (2011) [ref 28] | abstract | confirmed |
| C-014 | Zhang et al., Nano Lett. 13, 3897 (2013) [ref 27] | abstract | confirmed |
| C-015 | Dubrovskii et al., Tech. Phys. Lett. 50, 106 (2024) [ref 34] | abstract | confirmed |
| C-016 | Anandan et al., J. Cryst. Growth 522, 30 (2019) [ref 32] | metadata | unverified |
| C-017 | Glas, Phys. Rev. B 74, 121302 (2006) | abstract | confirmed |
| C-018 | Gül et al., Nano Lett. 17, 2690 (2017) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (S1-S6) was not available: no arXiv ancillary files, and the ACS landing page returned HTTP 403. Six claims are Cannot Evaluate for this reason (A-02, A-04, A-05, C-06, D-08, E-07), and C-03, C-05, D-01 and D-06 were judged without the supplementary data they point to.
- No raw data were available. Values read from figures (lengths, widths, plateau positions, EDS counts) are estimates from the rendered PDF at 100-400 dpi.
- References [30], [31], [33], [35] were read only as abstracts, because the MDPI, PMC and IOP pages were not reachable through this session's network. [32] was checked only as a record (C-016, unverified). E-05 is Cannot Evaluate in part for this reason.
- The review was run in a single agent with no sub-agents, including Phase 7, which was therefore not done in a fresh context (07_verification.md).
- Lattice constants of InSb and GaAs (6.479 and 5.653 Å) used in C-02 are standard handbook values, quoted from knowledge and not from a source opened in this run. No verdict rests on them beyond the mismatch magnitude.
