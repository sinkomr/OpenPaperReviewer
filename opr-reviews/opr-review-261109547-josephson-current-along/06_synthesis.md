# Review of "Josephson current along the domain walls in Weyl fully compensated ferrimagnet Ti2MnAl."

| | |
|---|---|
| Paper | arXiv:2611.09547, v1 (6 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presses a Ti2MnAl flake onto Nb leads 2 µm apart, observes a proximity supercurrent, and from the shape of Ic(B) in perpendicular and in-plane fields, the strong point-to-point scatter of Ic(B), and low-field magnetization loops of separate mg-scale flakes at 80 K, concludes that the supercurrent is carried by one-dimensional chiral states along magnetic domain walls. The supercurrent through the flake is well established (B-01), and the perpendicular-field data show something the paper does not spell out but that is its strongest result: Ic survives to about 0.5 T, more than a thousand times the field at which a uniform 10 µm wide junction would lose it, so the supercurrent must flow through one or a few nm-scale paths (E-01). Nothing in the paper links those paths to domain walls (E-07, not established). The magnetization was measured on other, much larger flakes at 80-150 K, and the domain-wall reading of its loops is untested (A-04, E-08). The topology of Ti2MnAl is a prediction. Ordinary explanations remain open: filamentary contacts of the pressed flake, vortices in the leads, and undersampled interference. The most important reason is that no measurement ties the transport to the magnetic domain state of the device.

**In plain language.** The authors made a junction in which a superconducting current flows through a small crystal of a magnetic material between two niobium contacts. How that current responds to a magnetic field shows that it flows through a few extremely narrow paths rather than across the whole contact. The authors propose that these paths are special electronic states along the boundaries between magnetic domains. The data are consistent with that idea, but they are also consistent with simpler explanations, such as the crystal touching the contacts at only a few points, and the paper contains no measurement that tells them apart.

## 2. What the paper establishes

- A proximity-induced supercurrent flows between Nb leads 2 µm apart through the pressed Ti2MnAl flake (B-01). The zero-resistance state disappears near 3.4 K while the Nb remains superconducting to about 9 K (Fig. 3b), which excludes a direct Nb short (D-02 in its narrower form). The four-point, lock-in measurement with frequency-independence checks is sound practice (Sec. III).
- Within one cooldown the characteristics are identical from 30 mK to 1.2 K (B-04); the zero-resistance state is lost near 1 T in both orientations (B-05).
- Ic(B) has qualitatively different shapes in normal and in-plane fields (B-09), with a plateau to ±0.4 T and a sharp drop in normal field (B-11), and large irregular point-to-point scatter in both (B-06).
- The supercurrent is confined to nm-scale paths: the perpendicular-field envelope implies path widths of order nm (E-01, in its narrower form), and the in-plane field scale implies a current-carrying layer at most a few nm thick if set by flux through the junction (C-03, in its narrower form). Uniform two-dimensional surface states cannot by themselves produce this (E-02).
- Ti2MnAl is correctly described as a predicted compensated-ferrimagnetic Weyl semimetal (F-01; C-001). The flakes are phase-identified by powder XRD (A-01), and two mg-scale flakes show small, nearly linear M(H) at 80 K with a small clockwise low-field loop at one orientation (A-03, A-05), with the sample-holder background checked.

## 3. Main problems

### 3.1 Critical

**Domain-wall chiral states are not shown to carry the supercurrent (E-07; also F-04).** The title and abstract rest on three observations. (i) The anisotropy and nm-scale paths (B-09, E-01) are real, but any narrow conduction path would give them, for example a pressed flake touching the Nb at a few points. The regular 0.09 T period in normal field implies a pair of paths about 10 nm apart (C-05), which conflicts with the paper's own picture of many randomly distributed walls across a 10 µm wide contact (Fig. 7): such a set would scramble the pattern at sub-mT fields. (ii) "Long-range" supercurrent: eIcRn ≈ 1.5-1.8 mV (Figs. 3, 5) is of the order of the Nb gap, a short-junction value. For a diffusive 2 µm bulk path it would need a diffusion constant near 8000 cm²/s against the long-junction scale eRnIc ≈ 10.8 E_Th (C-010). The argument against a bulk supercurrent gives no coherence length and misreads the cited theory (D-04). (iii) The fast fluctuations are not shown to be reproducible (B-07). With an unstated field step of apparently several mT, against an expected interference period near 0.1 mT, they may be undersampled interference or vortex effects in the leads (B-08, D-01, D-03). No measurement connects transport to domains. The magnetization is from 4.55-5.81 mg flakes at 80-150 K, not the device flake at 1.4 K (E-08). There is no domain imaging, no field-training test, no second device and no control junction. The cited theory concerns Fermi arcs at walls in Mn3Sn/Ge (C-002), chiral edge modes at sample boundaries in gapped kagome Chern antiferromagnets (C-004), and altermagnetic walls (C-003), none of them Ti2MnAl (E-03). Ref 39 also predicts a Josephson diode effect, which the paper does not look for. *Resolves it:* a reproducible change of Ic(B) when the device's domain state is deliberately reset, with domain imaging of the contacted face, and Ic(B) for junctions of different widths on one flake.

### 3.2 Major

- **Fluctuation reproducibility and field sampling (B-07, B-08, D-03, E-06).** "Perfectly stable" and "negligible" are not quantified; no error bars, no sweep-direction comparison, no field step. Ref 66 (C-007), cited to exclude lead effects, documents irregular flux penetration in Nb films instead. *Resolves it:* error bars from the 10 sweeps; up/down traces; a sub-0.1 mT scan.
- **Smoothing-dependent analysis (C-01, B-10, C-03; Topic 3).** All periods, the Fraunhofer identification and the zero-field feature come from an unstated smoothing of data that scatter by about half of Ic. In parallel field the central lobe (about ±0.85 T) is inconsistent with the 0.25 T "period", the minima are far from zero, and for the nm-thin layer inferred the paper's own ref 63 predicts monotonic decay, not Fraunhofer lobes (C-009). The in-plane field direction is not stated. *Resolves it:* Fourier analysis of the raw data with uncertainties, robustness to the smoothing window, field direction stated.
- **Lead geometry not excluded (D-01, D-05).** Equal suppression fields do not exclude flux focusing or vortices in the 10 µm wide leads shaping the perpendicular-field pattern.
- **Domain-size number (C-05).** Ref 70 (C-006) gives no ~10 nm AFM domain size; its examples are mostly micron-scale; ref 43 (C-002) estimates walls of ~110 nm in Mn3Sn/Ge.
- **Magnetic characterization (A-02, A-04, E-08).** Compensation is not quantified (no net-moment bound) and is measured only at 80-150 K. The inverted loop is a few µemu, near the noise, with no protocol dependence. Ref 49 (C-005) shows the domain-wall mechanism in one pyrochlore antiferromagnet.
- **Bulk supercurrent dismissed without numbers (D-04).**
- **Imported theory (E-03).** As in 3.1.

## 4. Minor and cosmetic points

- Effective areas are low by about a factor of two: Φ0/0.25 T = 0.83 × 10^-10 cm² (stated 0.4), Φ0/0.09 T = 2.3 × 10^-10 cm² (stated 1); the "about 10 nm" spacing matches the corrected value (C-02, C-04).
- "Critical current minimum at zero applied field" (p. 6): Fig. 6 shows a local maximum at B = 0 flanked by minima (E-05).
- Text says devices are stable over cooling cycles, yet Ic roughly halves and resistive dV/dI roughly doubles between Fig. 3a (1.2 K) and Fig. 3b (1.4 K), from different cryostats (B-01).
- The MAR assignment is not tested against 2Δ/n (B-03); the Nb-lead critical current is not shown (B-02).
- The arguments given for excluding a Nb short (field independence, asymmetry) are weak; the T dependence of Fig. 3b is the better argument (D-02).
- "Known for AFMs" generalizes one material (F-03); ref 37 interprets rather than demonstrates surface states (F-02); the E-04 argument for a Fraunhofer form in parallel field is blocked by B-10.
- "Nb-CrSb-Nb junctions" (p. 6) should read Nb-Ti2MnAl-Nb (F-05). The abstract's "small Ti2MnAl flakes" are 4.55-5.81 mg, far larger than the device flake.
- No composition numbers, site-disorder analysis, device images, junction count, Rn, or data availability statement (Topics 1, 7, 8).
- Reference 34's record lists a different first author ("Jang", two authors) from the paper's "Joo Yull Rhee" (background).

## 5. Concerns raised at intake

Standard review; no concerns were given.

## 6. References

Ten references were read in this run (nine full text, one abstract). Ref 35 (C-001) supports the Weyl-semimetal prediction as cited. Refs 38, 39, 43 (C-003, C-004, C-002) support only in part the statement that chiral states along domain walls carry supercurrent: each concerns a different material and a different kind of state. Ref 49 (C-005) supports in part, for one pyrochlore. Ref 70 (C-006) does not support the ~10 nm domain size. Ref 66 (C-007, abstract) does not support the exclusion of lead effects. Ref 63 (C-009) supports Fraunhofer patterns only for wide junctions and predicts monotonic decay for the thin layer the paper infers. Ref 69 (C-010) shows that long diffusive junctions do carry supercurrent, so ξ << L alone does not exclude it. Ref 37 (C-008) interprets rather than demonstrates surface states. Ref 24 (C-012, abstract) is a valid edge-supercurrent analogue, with channel positions known from device edges. Refs 40-42 (domain-wall chiral states) and 28, 67 (Nb-short arguments) were not opened. Record checks: 35 of 40 references with identifiers matched. Four arXiv entries were flagged only for a missing year. Ref 34 lists a different first author from its arXiv record. Ref 62 carries an erratum.

## 7. Methods

Sound: four-point lock-in measurement with frequency checks, 10-sweep averaging of Ic, dilution-refrigerator data showing temperature independence, holder background in VSM, superstructure reflections in XRD. Gaps: no device image, junction count or Rn (Topic 1); field step, error bars and sweep protocol for Ic(B) not given (Topic 2); unstated smoothing drives the quantitative analysis (Topic 3); area arithmetic and geometry (penetration depth, flux focusing, field direction) (Topic 4); IcRn not discussed against the long-junction scale (Topic 5); magnetization only at 80-150 K on other flakes, loop near noise (Topic 6); no composition numbers or site order (Topic 7); no control device and no data availability (Topic 8).

## 8. What would settle the open questions

1. **(Critical set)** Ic(B) measured before and after deliberately resetting the domain state of the device flake (field training beyond the magnetization's hysteresis range), showing a reproducible change; together with domain imaging (MFM or NV) of the contacted face.
2. **(Critical set)** Ic and Ic(B) for several junctions of different widths and lengths on the same flake, plus a control junction made identically with a non-magnetic metal flake.
3. Ic(B) with error bars, swept up and down, including a fine-step (≤0.05 mT) scan near zero field.
4. Fourier analysis of the raw Ic(B) with period uncertainties and robustness to smoothing; in-plane field direction stated, and both in-plane directions measured.
5. Rn, IcRn, and Ti2MnAl resistivity and carrier density (hence D and Thouless energy).
6. Magnetization down to 2 K with a net-moment bound and protocol-dependent minor loops, on the device flake.
7. Corrected effective-area arithmetic and material label.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: well-developed Josephson effect over 2 µm | established |
| B-09: strong anisotropy of Ic(B) | established |
| B-10: standard Fraunhofer-like pattern in parallel field | established in part |
| B-11: slow decrease to ±0.4 T, abrupt drop, in normal field | established |
| E-01: non-trivial in-plane current distribution, several channels | established in part |
| B-06: fast aperiodic fluctuations in Ic(B) | established |
| C-03: supercurrent concentrated near the surface | established in part |
| E-07: Josephson current carried by chiral states along domain walls | not established |
| E-08: domain-wall conclusion supported by magnetization | established in part |
| A-02: full ferrimagnetic compensation confirmed | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-phase F-43m by XRD | 1 | Supported | none | Medium |
| A-02 | Full ferrimagnetic compensation | 2 | Partially Supported | Major | Medium |
| A-03 | Inverted low-field hysteresis at M(α) minimum | 2 | Supported | none | Medium |
| A-04 | Inverted hysteresis reveals domain walls | 2 | Unsupported | Major | Medium |
| A-05 | Hysteresis T-independent below 150 K | 1 | Supported | none | Medium |
| B-01 | Josephson effect across 2 µm | 2 | Supported | none | Medium |
| B-02 | Nb lead Ic 1.5-2 mA | 1 | Cannot Evaluate | Minor | Low |
| B-03 | Resonances are MAR | 1 | Partially Supported | Minor | Medium |
| B-04 | Same curves 30 mK-1.2 K | 1 | Supported | none | High |
| B-05 | Zero resistance lost at 1 T both orientations | 1 | Supported | none | High |
| B-06 | Fast aperiodic Ic(B) fluctuations | 2 | Supported | none | High |
| B-07 | Ic perfectly stable at fixed field | 2 | Unsupported | Major | Medium |
| B-08 | Fluctuations controlled by field | 2 | Unsupported | Major | Medium |
| B-09 | Strong Ic(B) anisotropy | 2 | Supported | none | Medium |
| B-10 | Fraunhofer-like in parallel field | 2 | Partially Supported | Major | Medium |
| B-11 | Plateau to ±0.4 T in normal field | 2 | Supported | none | High |
| C-01 | Periods 0.25 T and 0.09 T | 2 | Partially Supported | Major | Medium |
| C-02 | S ≈ 0.4e-10 cm² | 1 | Contradicted | Minor | High |
| C-03 | Current near the surface | 2 | Partially Supported | Major | Medium |
| C-04 | S ≈ 1e-10 cm² | 1 | Contradicted | Minor | High |
| C-05 | 10 nm spacing ~ domain size | 3 | Unsupported | Major | Medium |
| D-01 | Lead geometry insignificant | 2 | Unsupported | Major | Medium |
| D-02 | Nb short excluded | 2 | Partially Supported | Minor | Medium |
| D-03 | Fluctuations not from Nb leads | 2 | Unsupported | Major | Medium |
| D-04 | No bulk supercurrent (ξ << L) | 2 | Unsupported | Major | Medium |
| D-05 | Effects from Ti2MnAl surface | 2 | Partially Supported | Major | Medium |
| E-01 | Several channels, squid-like | 2 | Partially Supported | Major | Medium |
| E-02 | 2D surface states cannot explain | 1 | Supported | none | Medium |
| E-03 | Chiral wall states carry supercurrent | 3 | Partially Supported | Major | Medium |
| E-04 | No phase shift in parallel field | 2 | Unsupported | Minor | Medium |
| E-05 | Ic minimum at zero field, 0/π | 2 | Contradicted | Minor | Medium |
| E-06 | Domain-wall dynamics cause variations | 2 | Unsupported | Minor | Medium |
| E-07 | Supercurrent along domain-wall chiral states | 3 | Unsupported | Critical | Medium |
| E-08 | Magnetization supports domain walls | 2 | Partially Supported | Major | Medium |
| F-01 | Ti2MnAl predicted magnetic WSM | 1 | Supported | none | High |
| F-02 | Surface states demonstrated (ref 37) | 2 | Partially Supported | Minor | High |
| F-03 | Inverted hysteresis known for AFMs | 2 | Partially Supported | Minor | High |
| F-04 | Domain-wall states central | 3 | Unsupported | Major | Medium |
| F-05 | Nb-CrSb-Nb label | 1 | Contradicted | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | W. Shi et al., Prediction of a magnetic Weyl semimetal without spin-orbit coupling and strong anomalous Hall effect in the Heusler compensated ferrimagnet Ti2MnAl, Phys. Rev. B 97, 060406(R) (2018) | full text | confirmed |
| C-002 | J. Liu and L. Balents, Anomalous Hall effect and topological defects in antiferromagnetic Weyl semimetals: Mn3Sn/Ge, Phys. Rev. Lett. 119, 087202 (2017) | full text | confirmed |
| C-003 | Y. Dar, M. S. Scheurer and C. Schrade, Altermagnetic spin textures coupled to superconductors: Domain wall spin-triplet superconductivity and supercurrent-induced torques, arXiv:2607.15249 (2026) | full text | confirmed |
| C-004 | J.-X. Hou, Y.-S. Song, J. J. He and S.-B. Zhang, Nonreciprocal Superconducting Transport from Chiral Edge States, arXiv:2607.18159 (2026) | full text | confirmed |
| C-005 | L. Opherden et al., Inverted hysteresis and negative remanence in a homogeneous antiferromagnet, Phys. Rev. B 98, 180403(R) (2018) | full text | confirmed |
| C-006 | S.-W. Cheong, M. Fiebig, W. Wu, L. Chapon and V. Kiryukhin, Seeing is believing: visualization of antiferromagnetic domains, npj Quantum Mater. 5, 3 (2020) | full text | confirmed |
| C-007 | J. Brisbois et al., Magnetic flux penetration in Nb superconducting films with lithographically defined microindentations, Phys. Rev. B 93, 054521 (2016) | abstract | confirmed |
| C-008 | V. D. Esin et al., Spin-dependent transport through a Weyl semimetal surface, Phys. Rev. B 101, 155309 (2020) | full text | confirmed |
| C-009 | J. C. Cuevas and F. S. Bergeret, Magnetic interference patterns and vortices in diffusive SNS junctions, Phys. Rev. Lett. 99, 217002 (2007) | full text | confirmed |
| C-010 | P. Dubos et al., Josephson critical current in a long mesoscopic S-N-S junction, Phys. Rev. B 63, 064502 (2001) | full text | confirmed |
| C-011 | K.-R. Jeon et al., Long-range supercurrents through a chiral non-collinear antiferromagnet in lateral Josephson junctions, Nat. Mater. 20, 1358 (2021) | metadata | unverified |
| C-012 | S. Hart et al., Induced superconductivity in the quantum spin Hall edge, Nat. Phys. 10, 638 (2014) | abstract | confirmed |
| C-013 | M. Tinkham, Introduction to Superconductivity, 2nd ed. (McGraw-Hill, New York, 1996) | none | unverified |

## Appendix C: Limits of this review

- Run by a single agent: no sub-agent tool was available, so Phase 7 was not done in a fresh context (07_verification.md).
- No supplementary material exists; the Nb-lead critical-current measurement (B-02) is not shown, and no raw data are available. All values read from figures are by eye from rendered pages (100-220 dpi).
- Unverified sources: ref 28 (C-011, record only) and Tinkham's textbook (C-013, not opened); no verdict rests on either. Ref 66 (C-007) was read as abstract only, because the open-access copy was on a host this session could not reach. Refs 40-42, 60-62, 64, 65, 67, 68 and 17-23 were not opened. Statements about them are limited to how the paper uses them.
- The field step of Fig. 5 and the in-plane field direction are unknown, so the undersampling and effective-area arguments are conditional.
- The run was interrupted by a usage limit after Phase 0 and resumed; see 07_verification.md.
