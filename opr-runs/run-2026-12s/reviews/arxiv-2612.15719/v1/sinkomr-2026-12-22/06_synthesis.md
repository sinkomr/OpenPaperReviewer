# Review of "Compact high-Q Terahertz Resonators: HTSC versus BCS Reflectors"

| | |
|---|---|
| Paper | arXiv:2612.15719, v1 |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a Fabry–Pérot resonator made of 30 nm YBCO films on both faces of a 0.45 mm sapphire plate and compares it with a published MoRe device. The headline claims stand: below Tc the resonances narrow strongly, lines near 0.04 cm⁻¹ are resolved, Q of order 100 survives to 50 K, and YBCO keeps high Q where MoRe degrades. No Critical or Major problem was found. The main reservation is that no fitting procedure or uncertainty is given for Table I; refits of the plotted points agree with it only to about 10–20%. Smaller problems concern the MoRe entry near 7 cm⁻¹ and film characterization that is asserted rather than shown.

**In plain language.** The device filters terahertz light very sharply, and the superconducting coating keeps working well above the temperature the older coating needs. It lets only a few percent of the light through at best. The main measured figures hold up, but the paper does not say how they were extracted or how precise they are.

## 2. What the paper establishes

- A monolithic resonator with regular modes (A-01), resolved by BWO spectroscopy where TDS is too coarse (A-04, C-04).
- At 5 K, linewidths down to 0.043 cm⁻¹, Q about 150–300 and peak transmittance 0.47 to about 7% (C-02); at 28.9 cm⁻¹ higher Q and transmittance than MoRe (D-01). Both rest on unreported fits.
- Strong narrowing below Tc (C-01, C-07), Q of order 100 near 50 K (C-03), and flat behaviour near 5 K (C-09).
- Film response: flat normal-state spectra, large negative ε′ below Tc, λL(0) ≈ 0.30 µm (B-01 to B-05).
- Transmittance trends follow the film conductivity (C-05, C-06, E-04, E-05). A thin-film calculation made for this review reproduces 0.47% at 7.2 cm⁻¹ from the paper's own σ1.
- The explanation of the peak-frequency dip near Tc by the internal reflection phase reproduces the observed 0.28 cm⁻¹ shift (C-08).
- MoRe transmits more at low frequency and degrades above its gap (D-02, D-05, D-06), and the YBCO mirrors have a useful range and temperature advantage (E-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- C-02, D-01, D-04 (Supported): state the line-shape fit and uncertainties behind Table I. The 28.9 cm⁻¹ sweep has no point at the apex, so its highest plotted point is 5.3% while 7.3% is consistent with a line fit. The 18.05 cm⁻¹ Q could be anywhere from about 250 to 300.
- Fig. 5 plots about 5.0% and width 0.075 cm⁻¹ at 21.7 cm⁻¹; the Fig. 4 points there reach 4.1% and fit broader (0.11–0.14 cm⁻¹). No registered claim rests on this point.
- D-03: the MoRe row at 7.2 cm⁻¹ (0.034 cm⁻¹, Q 180, F 100) does not recompute, and [12] lists MoRe modes at 5.8 and 8.8 cm⁻¹.
- D-07: MoRe's advantage in Q and width needs the lowest modes or temperatures below 5 K.
- B-06: nodal and extrinsic residual loss are not separated; the film of [26] with similar λ(0) showed extrinsic behaviour.
- A-02, A-03: equivalence of the two faces and the dc/THz agreement are asserted without data.
- E-01: the substrate-interference explanation is calculated for [16] only; [15] used MgO plates.
- E-02, E-03: statements resting on [13] could not be checked.
- MoRe Tc is given as ≈7 K in the text; Fig. 7 and [12] give about 7.7 K.
- Q at 90 K (7 cm⁻¹) is about 5 in the text and Fig. 5 and about 3 in Fig. 7d.
- The abstract on the arXiv page omits a sentence printed in the PDF.
- The published abstract of [26], as indexed, gives λ(0) = 1570 and 3400 Å; the preprint gives the 1750 and 3600 Å that the paper quotes.

## 6. References

Fifteen records found by DOI search all match. [26] supports the quoted values (preprint). [16] supports its numbers in part. [12] confirms the MoRe device and modes; its 5 K values were not seen. [15] and [21] could not be judged from abstracts. [13] was not reached.

## 7. Methods

BWO resolution is ample and cross-checked against TDS; growth conditions are detailed. The path from spectrum to Table I is not described, there are no uncertainties, repeat counts or data statement, and device films are not shown to match the control film. Refits of the Fig. 4 points agree with Table I within about 10–20%. A thin-film consistency check agrees at 7.2 and 32.4 cm⁻¹, gives a broader line than tabulated or plotted at 18.05 cm⁻¹, and is inconclusive at 21.7 and 28.9 cm⁻¹.

## 8. What would settle the open questions

1. The BWO spectra with the fits behind Table I and Fig. 5, with uncertainties. There are no Critical or Major findings to resolve.
2. The measured MoRe mode frequencies behind the first table row.
3. Per-face film characterization and R(T) of the control film.
4. Residual conductivity across films of different quality.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Monolithic design | established |
| C-01: Narrowing below Tc | established |
| C-02: 5 K resonance parameters | established |
| C-03: Q near 50 K | established |
| D-01: Comparison at 28.9 cm⁻¹ | established |
| D-02: MoRe transmits more at low frequency | established |
| E-04: Loss limits transmittance | established |
| E-05: Negative permittivity and reflectivity | established |
| E-06: Potential of HTSC mirrors | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Monolithic design | 1 | Supported | none | High |
| A-02 | Two films equivalent | 1 | Unsupported | Minor | Medium |
| A-03 | dc and THz conductivity | 1 | Unsupported | Minor | High |
| A-04 | BWO resolves narrow lines | 1 | Supported | none | High |
| B-01 | Normal-state response | 1 | Supported | none | High |
| B-02 | Inductive response below Tc | 1 | Supported | none | High |
| B-03 | Penetration depth | 2 | Supported | none | Medium |
| B-04 | Within thin-film range | 1 | Supported | none | Medium |
| B-05 | Linear superfluid density | 1 | Supported | none | Medium |
| B-06 | Origin of residual conductivity | 2 | Partially Supported | Minor | Medium |
| C-01 | Narrowing below Tc | 1 | Supported | none | High |
| C-02 | 5 K resonance parameters | 2 | Supported | none | Medium |
| C-03 | Q near 50 K | 2 | Supported | none | High |
| C-04 | Range of resolved modes | 1 | Supported | none | High |
| C-05 | Opposite transmittance trends | 1 | Supported | none | High |
| C-06 | Trends follow conductivity | 1 | Supported | none | High |
| C-07 | Linewidth falls on cooling | 1 | Supported | none | High |
| C-08 | Peak shift from reflection phase | 2 | Supported | none | High |
| C-09 | Stability at 5 K | 1 | Supported | none | High |
| D-01 | Comparison at 28.9 cm⁻¹ | 2 | Supported | none | Medium |
| D-02 | MoRe transmits more at low frequency | 1 | Supported | none | High |
| D-03 | Comparison near 7 cm⁻¹ | 1 | Partially Supported | Minor | High |
| D-04 | Selectivity against power | 2 | Supported | none | Medium |
| D-05 | MoRe degrades above its gap | 1 | Supported | none | Medium |
| D-06 | High Q from larger gap | 1 | Supported | none | Medium |
| D-07 | Where MoRe is preferable | 1 | Partially Supported | Minor | High |
| E-01 | Earlier two-plate resonances | 2 | Partially Supported | Minor | Medium |
| E-02 | What the earlier work lacked | 1 | Cannot Evaluate | Minor | Low |
| E-03 | Q against Pechen et al. | 2 | Cannot Evaluate | Minor | Low |
| E-04 | Loss limits transmittance | 1 | Supported | none | High |
| E-05 | Negative permittivity and reflectivity | 1 | Supported | none | High |
| E-06 | Potential of HTSC mirrors | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [12] Terentiev et al. 2026 | abstract | confirmed |
| C-002 | [26] preprint cond-mat/9504062 | full_text | confirmed |
| C-003 | [26] published abstract | abstract | confirmed |
| C-004 | [16] Pechen et al. 1992 | abstract | confirmed |
| C-005 | [15] Renk et al. 1990 | abstract | confirmed |
| C-006 | [13] Pechen et al. 1994 | metadata | unverified |
| C-007 | [21] Lorenz et al. 2001 | abstract | confirmed |
| C-008 | [25] Hardy et al. 1993 | abstract | confirmed |
| C-009 | [14] Basov and Timusk 2005 (dropped: abstract does not state the point) | abstract | removed |
| C-010 | [19] Drozdov et al. 1998 | abstract | confirmed |
| C-012 | [20] Mogro-Campero et al. 1995 | metadata | unverified |
| C-013 | [22] Gorshunov et al. 2008 | abstract | confirmed |

## Appendix C: Limits of this review

- Full texts of [12]–[16], [19]–[22] and [25] were not read; [13] and [20] only as records. So E-02 and E-03 are not evaluated.
- The raw data are not available; spectra were taken from the figure's vector coordinates.
- The thin-film check uses values read by eye from Fig. 2 and a single substrate index.
- No supplementary material exists or was referred to.
- The checklist benchmark cards' own sources were not opened.
