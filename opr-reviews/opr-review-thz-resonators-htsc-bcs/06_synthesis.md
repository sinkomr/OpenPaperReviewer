# Review of "Compact high-Q Terahertz Resonators: HTSC versus BCS Reflectors"

| | |
|---|---|
| Paper | arXiv:2612.15719, v1 (9 Dec 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper characterizes one monolithic THz Fabry–Pérot resonator made of 30-nm YBCO films on both faces of a 0.45-mm sapphire plate, and compares it at 5 K with a previously published MoRe-on-silicon resonator. The measured device figures hold up: resonances narrow sharply below Tc, Q = 150–300 with 0.5–7 % peak transmittance at 5 K, Q ≈ 100 near 50 K, and at 28.9 cm-1 YBCO beats MoRe in both Q and transmittance. The numbers in Table I recompute correctly, and the mechanism (MoRe losing its advantage above its ≈ 20 cm-1 gap) is sound. The main thing not established is the attribution of the low peak transmittance to intrinsic nodal-quasiparticle absorption rather than film imperfections, which the paper itself leaves open elsewhere. Smaller issues are missing uncertainties, a single device, values quoted from [26] that differ from that source's abstract, and the earlier MoRe numbers, which could be checked only against abstracts.

**In plain language.** The authors coated both sides of a thin sapphire plate with a high-temperature superconductor so that it acts as a pair of mirrors for terahertz light. Cooled to 5 K, it lets through very sharp frequency peaks, and it still works at 50 K, far above the temperature at which the authors' earlier MoRe-based device stops being superconducting. At higher frequencies it outperforms the earlier device, but it lets through only a few percent of the light, and why that loss happens is not fully pinned down.

## 2. What the paper establishes

- **Device and measurement.** A monolithic YBCO/sapphire/YBCO etalon with substrate-defined parallelism (A-01), measured from 5 to 55 cm-1 and 5–300 K, with BWO resolution far finer than the narrowest line (A-04, A-05) and TDS and BWO agreeing in the normal state (C-05).
- **Film electrodynamics.** Strongly negative ε′ following the London form (B-01); λL(0) ≈ 0.30 µm, internally consistent (recomputed ≈ 0.32 µm at 5 K) and normal for a YBCO film (B-02, B-04); a superfluid-density temperature dependence qualitatively different from fully gapped MoRe (B-06); residual sub-gap conductivity at 5 K (B-07).
- **Resonator figures of merit.** Marked narrowing below Tc (C-01); at 5 K, Q = 154–300, FWHM 0.043–0.21 cm-1, Trpeak 0.47–7.3 %, finesse 17–84, all mutually consistent (C-02, C-03); Q ≈ 100–130 near 50 K (C-04); opposite cooling trends of Trpeak at 7 and 32 cm-1 that track the low- and high-frequency σ1 (C-06, C-07); the general FP statement that negative ε′ gives reflectivity and σ1 limits Trpeak (C-08); the dip of the peak frequency near Tc, which the appendix's phase calculation reproduces in sign and size (≈ −0.29 cm-1 calculated vs ≈ −0.28 cm-1 observed, C-10); weak temperature dependence of YBCO parameters at 5–40 K compared with MoRe (C-11).
- **Comparison with MoRe.** MoRe gives higher Trpeak below ≈ 20 cm-1 (D-02, D-03); above the MoRe gap YBCO has 5–9× higher Q and ≈ 4× higher Trpeak (D-01, D-05), with the MoRe collapse at its BCS gap edge (D-06) and YBCO's persistence attributed to its much larger gap scale (D-07); the paper itself points out that the 5-K comparison puts MoRe at T/Tc ≈ 0.65–0.7 (D-08, E-04).
- **Significance.** The demonstration of potential over a wider frequency band and at much higher temperature than MoRe (E-01) and the extension of earlier single-plate YBCO work in range and resolution (E-02) are supported by the data shown.
- **Methods done well.** A full multilayer Fresnel inversion with a separately measured substrate; cross-checking two spectrometers; disclosure of the reduced-temperature difference in the comparison; a quantitative phase model for the anomalous peak shift.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Attribution of the transmittance limit to nodal quasiparticles (C-09; also B-05).** The conclusion states that Trpeak is limited to 0.5–7 % "by residual sub-gap quasiparticle absorption consistent with the nodal structure of the d-wave order parameter". The residual σ1 and its link to Trpeak are shown (Fig. 2a, 3b, 6a; C-07, C-08). But the nodal assignment rests on a linear-in-T superfluid density read from four low-T points without error bars (Fig. 3d; B-05), and the paper elsewhere says film imperfections contribute and that "the extrinsic part of this absorption may be reduced" (Sec. III.A, III.B, Conclusion). The film's λ(0) ≈ 0.30 µm resembles the lower-quality film of [26], whose abstract associates such films with extrinsic T^2 behaviour [C-005]. Disorder, a degraded first film (A-02), buffer or interface losses and quasi-optical losses are not tested. What stands: Trpeak is limited mainly by residual sub-gap absorption in the films, of undetermined intrinsic/extrinsic share. Resolution: σ1(ν,T) for films of different quality or thickness, or a dirty d-wave fit separating the contributions.

## 4. Minor and cosmetic points

- A-02: restoration of the first YBCO film after the second deposition is supported only by literature; the two films are assumed identical in the inversion and App. B.
- A-03: dc conductivity agreement stated but not shown.
- B-03: de Vaulchier et al. [26] are quoted as λ(0) ≈ 1750 Å and ≈ 3600 Å; the source abstract gives 1570 Å and 3400 Å [C-005]. B-04's conclusion survives.
- B-05: "approximately linear" [νpl]^2(T) not distinguished from T^2.
- D-04 (cosmetic): MoRe finesse 100 at ≈ 6 cm-1 is inconsistent with its FWHM 0.034 cm-1 for a 0.5-mm Si plate (≈ 86–91).
- D-09: the comparison with Pechen et al. [13] could not be checked (source not reachable); Q across different frequencies and plate thicknesses is not like for like, finesse is the fairer measure.
- D-10: the reinterpretation of earlier two-plate resonators lists no parameters, does not overlay the measured spectra of [16] and does not model [15].
- E-03: "promising candidates … frequency-selective filtering" holds only for uses that tolerate 11–23 dB insertion loss; no application is demonstrated.
- Table I gives no uncertainties; extraction of FWHM and Trpeak from BWO scans (lineshape, step, normalization) is not described; "selected resonances" are four of about seven (C-02).
- MoRe Tc written as ≈ 7 K; the [12] abstract and Fig. 7 give 7.7 K (C-11, D-08).
- YBCO Q falls from 263 to 154 between 28.9 and 32.4 cm-1 without discussion (D-07); TDS peaks above 33 cm-1 (Fig. 4b) are not characterized (E-01).
- [25] is cited for an absolute single-crystal λab(0) range; its abstract describes a measurement of the change in λ(T) [C-006].
- Polarization relative to the birefringent r-cut sapphire is not stated (Topic 2).
- No data or code availability statement; one device.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [12] Terentiev et al. 2026 (MoRe resonator; source of all MoRe numbers): abstract only; supports in part — device, ranges, Tc = 7.7 K, BCS gap ratio and higher Q at 2.5 K confirmed; 5-K values not checkable.
- [11] Zhukova et al. 2023 (MoRe films): abstract only; supports in part.
- [26] de Vaulchier et al. 1996: abstract; supports in part — supports that λ(0) ≈ 0.3 µm occurs in films, but quoted values differ from the abstract.
- [25] Hardy et al. 1993: abstract; could not access the content needed (absolute λ range).
- [16] Pechen et al. 1992: abstract; supports in part — reported transmissivity and finesse confirmed; reinterpretation is the paper's own.
- [13] Pechen et al. 1994: metadata only; could not access.
- All 24 references with identifiers have matching records and no notices.

## 7. Methods

- Film growth fully described; the device's own films (thickness, oxygen content, the two sides separately) not characterized (Topic 1).
- THz extraction sound in approach (multilayer Fresnel inversion, measured substrate, two spectrometers); polarization and dynamic range not stated (Topic 2).
- Resonance-parameter extraction not described and no uncertainties; values internally consistent (Topic 3).
- Model fits fine for λL; the linear-in-T form is not tested against alternatives (Topic 4).
- MoRe comparison discloses the temperature mismatch; substrate differences not quantified (Topic 5).
- One device, no uncertainties, no data availability (Topic 6).

## 8. What would settle the open questions

1. Separate intrinsic and extrinsic sub-gap absorption: σ1(ν,T) of YBCO films of different quality or thickness, or a dirty d-wave fit; this is the smallest step that resolves the Major finding (C-09, B-05).
2. Characterize each YBCO face of the device, or a single-sided film taken through the second-deposition cycle (A-02).
3. Give the resonance-extraction procedure, BWO step and transmittance normalization, with uncertainties in Table I and on λL(0) (C-02, B-02).
4. Check the λ(0) values quoted from [26] and the MoRe finesse in Table I (B-03, D-04).
5. Show dc data with Fig. 3b (A-03); list App. A parameters and overlay the measured spectra of [16] (D-10).
6. Use the Fresnel model to estimate how each mirror would perform on the other substrate (Topic 5).
7. Deposit the spectra and tabulated data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: resonances narrow markedly below Tc = 89 K | established |
| C-02: at 5 K FWHM down to 0.043 cm-1, Q 150–300, Trpeak 0.47–7.3 % | established |
| C-04: Q of order 100 near 50 K | established |
| C-08: negative ε′ gives reflectivity, dissipative σ limits Trpeak | established |
| C-09: Trpeak limited by residual absorption consistent with nodal d-wave quasiparticles | established in part |
| D-01: at 28.9 cm-1 YBCO has higher Q (260 vs 30) and Trpeak (7.3 vs 1.6 %) | established |
| D-02: MoRe gives greater Trpeak at low frequencies | established |
| D-07: YBCO stays high-Q because its gap scale is much larger | established |
| E-01: potential over an extended frequency range and at higher temperatures than MoRe | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Monolithic YBCO/sapphire/YBCO device | 1 | Supported | none | High |
| A-02 | First film restored after second deposition | 2 | Unsupported | Minor | Medium |
| A-03 | dc and THz normal-state σ agree | 1 | Unsupported | Minor | Medium |
| A-04 | BWO resolution far below linewidth | 1 | Supported | none | High |
| A-05 | Measured ranges | 1 | Supported | none | High |
| B-01 | Strongly negative ε′, Eq. 1 | 1 | Supported | none | High |
| B-02 | λL(0) ≈ 0.30 µm | 1 | Supported | none | Medium |
| B-03 | λ(0) values quoted from [26] | 1 | Partially Supported | Minor | Medium |
| B-04 | 0.30 µm not anomalous for films | 1 | Supported | none | Medium |
| B-05 | Linear-in-T [νpl]^2, d-wave | 2 | Partially Supported | Minor | Medium |
| B-06 | YBCO vs MoRe T dependence differ | 1 | Supported | none | High |
| B-07 | Residual sub-gap σ at 5 K | 1 | Supported | none | Medium |
| C-01 | Narrowing below Tc | 1 | Supported | none | High |
| C-02 | 5-K FWHM, Q, Trpeak | 2 | Supported | none | Medium |
| C-03 | Finesse up to 84 | 1 | Supported | none | High |
| C-04 | Q ≈ 100 near 50 K | 2 | Supported | none | High |
| C-05 | TDS and BWO agree at 90 K | 1 | Supported | none | High |
| C-06 | Opposite Trpeak cooling trends | 1 | Supported | none | High |
| C-07 | Trends correlate with σ1 | 1 | Supported | none | Medium |
| C-08 | ε′ gives reflectivity, σ1 limits Trpeak | 1 | Supported | none | Medium |
| C-09 | Limit from nodal quasiparticle absorption | 2 | Partially Supported | Major | Medium |
| C-10 | Peak shift from internal reflection phase | 2 | Supported | none | Medium |
| C-11 | Weak T dependence at 5 K vs MoRe | 1 | Supported | none | High |
| D-01 | 28.9 cm-1: Q 260 vs 30, Tr 7.3 vs 1.6 % | 2 | Supported | none | Medium |
| D-02 | MoRe higher Trpeak at low frequency | 2 | Supported | none | Medium |
| D-03 | Q, FWHM comparable near 7 cm-1 | 1 | Supported | none | Medium |
| D-04 | MoRe finesse 100 | 1 | Partially Supported | Cosmetic | Medium |
| D-05 | Q and power ratios | 1 | Supported | none | High |
| D-06 | MoRe Q collapses above gap | 1 | Supported | none | Medium |
| D-07 | YBCO high Q from large gap | 2 | Supported | none | Medium |
| D-08 | MoRe at T/Tc ≈ 0.7 at 5 K | 1 | Supported | none | High |
| D-09 | Q vs Pechen et al. [13] | 1 | Cannot Evaluate | Minor | Low |
| D-10 | Earlier resonances were substrate interference | 2 | Partially Supported | Minor | Medium |
| E-01 | Potential: wider band, higher T | 2 | Supported | none | Medium |
| E-02 | Substantial extension of [13] | 1 | Supported | none | Medium |
| E-03 | Promising for filtering and spectroscopy | 2 | Partially Supported | Minor | Medium |
| E-04 | When MoRe is preferable | 1 | Supported | none | Medium |

Verdict counts: 28 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Terentiev et al., IEEE TTST 16, 393 (2026) [12] | abstract | confirmed |
| C-002 | Zhukova et al., Mesoscience & Nanotechnology 1, 01002 (2023) [11] | abstract | confirmed |
| C-003 | Pechen et al., Z. Phys. B 94, 13 (1994) [13] | metadata | unverified |
| C-004 | Braakman & Blake, J. Appl. Phys. 109, 063102 (2011) [4] | abstract | unverified |
| C-005 | de Vaulchier et al., EPL 33, 153 (1996) [26] | abstract | confirmed |
| C-006 | Hardy et al., PRL 70, 3999 (1993) [25] | abstract | confirmed |
| C-007 | Pechen et al., APL 61, 1980 (1992) [16] | abstract | confirmed |
| C-008 | Renk et al., APL 57, 2148 (1990) [15] | abstract | confirmed |
| C-009 | Basov & Timusk, RMP 77, 721 (2005) [14] | abstract | unverified |

## Appendix C: Limits of this review

- No full text of any cited reference could be opened: IEEE Xplore, Springer, the jmsn.press host and Caltech's repository were blocked from this session, and APS, AIP and IOP served browser checks. All reference checks rest on abstracts or metadata; [13] (Pechen 1994) could not be read at all, so D-09 is Cannot Evaluate and the paper's description of [13] in the Introduction is unverified.
- The MoRe values in Table I and Figs. 3, 5–7 could not be checked against [12]; they are taken from the paper.
- Statements relying on [14] (YBCO gap scale, nodal residual absorption) rest on established knowledge that was not verified in this run beyond the abstract.
- No data, code or supplementary material exist to check the extraction of resonance parameters; plotted values were read from rendered figures at 100–250 dpi.
- The Si refractive index used in D-04 (n ≈ 3.42) is general knowledge, not taken from a source opened in this run.
- The review ran in a single agent without sub-agents (no sub-agent tool available), and Phase 7 was therefore not done in a fresh context.
