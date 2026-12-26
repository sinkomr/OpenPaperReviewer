# Review of "Vortex-mediated spin current injection into two-dimensional superconductor NbSe2"

| | |
|---|---|
| Paper | arXiv:2609.19727v1 |
| Notices on the paper | none found on arXiv or in Crossref |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

A published version exists (Science Advances 12, eaeh1582, doi:10.1126/sciadv.aeh1582 [C-017]). Its page refused automated access, so this review covers arXiv v1 only, without any supplementary material.

## 1. Summary

The paper reports that a NbSe2 flake on the insulating ferrimagnet LiAl2Fe3O8 (LAFO), heated from above in an in-plane field, gives a second-harmonic transverse voltage whose main lobe is opposite in sign to that of a NbSe2 flake on SiO2, and reads this as spin current driving superconducting vortices. The measurement is interesting: the voltage is large against noise, odd in field, confined to the resistive transition, and the two main lobes do differ in sign. The attribution to spin injection is not established by the material available. It rests on a sign comparison between two devices that differ in much more than the magnet; the paper's own Fig. 4 shows the two devices with the **same** sign at many temperatures and fields, against the statement that they are opposite over the entire temperature range; and the cited theories do not fix which sign to expect. Replication and gradient-reversal data are said to be in a supplement that was not available, and could change this picture.

**In plain language.** The authors heated thin superconducting devices and measured a small voltage. With a magnetic layer underneath, the main voltage pointed the other way than without it, and they conclude that the magnet pushes tiny magnetic whirlpools in the superconductor. But the two devices differ in several other ways, and at many settings their voltages point the same way. More controls are needed before that conclusion can be drawn.

## 2. What the paper establishes

- The LAFO device shows a field-odd voltage that appears with the onset of resistance, peaks near 8 T at 2.5 K, shifts to lower field on warming and vanishes above the transition (B-01, B-10, C-04).
- The peak is far above the LAFO switching field, so magnetization reversal does not produce it (B-02).
- In the one pair shown, the dominant extrema of the two devices have opposite sign (the narrower form of B-05).
- The design choice of an insulating magnet, which adds no anomalous Nernst voltage of its own, is sound (A-05), as is encapsulated transfer in inert atmosphere.
- Transition temperatures (A-06), the large theoretical spin Hall angle (E-04) and the quasiparticle Nernst effect of bulk NbSe2 (D-07) are correctly stated.

## 3. Main problems

### 3.1 Critical

#### I-1: The attribution to spin-driven vortex flow is not established (E-01, D-02, C-05, E-07)

The only diagnostic shown is that the LAFO main lobe has the opposite sign to the SiO2 main lobe (Figs. 2C, 2F, 3, 4). Both devices show both signs: SiO2 is positive below about 3.5 K at 4–6 T without any magnet, and LAFO is negative near the transition at 6–12 T (Fig. 4). A different weighting of two components present in both devices would produce the observed difference. No ∇T, spin current or efficiency is estimated, so the size cannot be tested either, and "efficient carriers" is not quantified. A related sign reversal has been reported in NbN/Fe and discussed with quasiparticle spin conversion as well as vortices [C-001], so a reversal is not unique to the proposed mechanism. **To resolve:** a spacer that blocks spin transfer, on the same LAFO film with flake pieces from one crystal; the reversed lobe must disappear.

![Fig. 4A of the paper: antisymmetrized voltage and resistance of the LAFO device](figures/fig4a.png)

![Fig. 4B of the paper: the same for the SiO2 device](figures/fig4b.png)

*What to look at: compare panel by panel, for example 6 T at 2–3 K (both positive) and 12 T at 3–3.5 K (both negative). The vertical scales differ. From Fig. 4 of M. Yang et al., arXiv:2609.19727v1; CC BY 4.0; cropped into two images.*

#### I-2: The phase map does not locate spin injection (C-06)

Fig. 3 shows where a vortex voltage is measurable. The reference device without magnet has its signal in the same kind of region. A vortex voltage cannot report spin injection into states where vortices do not move, so "exclusively in the vortex liquid" does not follow. **To resolve:** a probe of injected spin current that does not rely on vortex motion.

### 3.2 Major

#### I-3: The two devices have the same sign at many points (B-05, B-07)

Read from Fig. 4 (±0.02 µV), LAFO against SiO2: 6 T, 2.5 K +0.28 and +0.14; 8 T, 2 K +0.55 and +0.14; 8 T, 5 K −0.06 and −0.14; 12 T, 3 K −0.04 and −1.40 µV. The statement of opposite polarity "across the entire temperature range" is contradicted by the paper's own data (B-07). The sign reversal holds only for the dominant lobes in limited windows (B-05).

#### I-4: The reference device is not a matched control (A-08)

Normal resistance about 33 against 4.8 Ω, Tc 5.54 against 6.75 K, a two-step transition, different thickness and substrate. Estimated from R, heating raises the LAFO device by about 2 K at 2.5 K and the SiO2 device much less at 4.25 K; no temperature or ∇T calibration is given. Lead polarity and lock-in phase are not stated. **To resolve:** matched devices with calibrated thermometry and one wiring convention.

#### I-5: Opposite sign is assumed, not derived, and one symmetry statement is wrong (D-01, D-03, D-04, E-08)

Fig. 1 draws the spin-driven velocity opposite to the thermal one. In the cited theories the sign depends on coupling parameters and spin polarization, and none predicts it relative to the Nernst sign [C-002, C-003, C-004] (ref. 21 does read one published experiment as showing opposite signs); a sign comparison is therefore not a general method of identification. The paper states that both mechanisms reverse with the temperature gradient; its ref. 21 states that the inverse vortex spin Hall voltage goes as (ΔT)² and does **not** change sign, and offers that as the way to tell it from the Nernst effect [C-002]. The paper notes this mismatch (p. 8) but the abstract and summary still give that effect as consistent with the result. The inverted-gradient data (Supplementary Note 7) were not available; a response odd in ∇T is also what the ordinary Nernst effect gives.

#### I-6: Quasiparticles below Tc are not excluded (D-06)

Absence of signal above Tc bounds normal-state sources only. Spin-conversion by quasiparticles can be strongly enhanced just below Tc [C-005, C-008]; in NbN/YIG it has the sign opposite to the vortex Nernst signal [C-005]. The paper's thickness argument (p. 8) lowers the expected size but is not quantified for the superconducting state. **To resolve:** thickness series and spacer control.

#### I-7: Novelty statement omits closely related work (E-02)

Ref. 46, cited only for the anomalous Nernst effect, reports reversal of the vortex Nernst signal from spin Seebeck injection in a superconductor/ferromagnet bilayer in the same geometry, and claims a first report of that interaction [C-001]; ref. 21 reads it as an inverse vortex spin Hall signal [C-002]. Its magnet is a metal and its reversal is called apparent, so an insulator-based study can still be new, but the paper should say how.

#### I-8: Replication is only in the missing supplement (B-06)

"Robust and reproduced across multiple NbSe2 devices" cannot be judged; the number of devices is not given in the main text.

## 4. Minor and cosmetic points

- The peak (about 8 T) is not aligned with Hc2 at 80 % (about 11 T) (B-03).
- The SiO2 Hc2 dots in Fig. 3B sit near half of R_N (about 45–55 %), not 80 % (B-09).
- The reference peak is not shown to have the normal vortex Nernst sign, since wiring and phase are not stated (B-04).
- Long-range spin transport (p. 8) is an implication of theory; nothing here probes a length beyond the spin diffusion length (E-06) [C-003].
- Finite voltage is visible outside the Hmelt–Hc2 window in Figs. 2F and 3B (B-08).
- "Maximum near the midpoint of the transition" holds only at some fields (B-11).
- Hmelt is defined by the onset of the signal and then read as lattice melting (C-01); the Hc1 argument needs a parallel-field entry field for a 19 nm flake (C-02); the creep argument states a uniform polarity that Fig. 4A does not show (C-03).
- The Tc-thickness explanation cites a few-layer trend (A-07) [C-006].
- The quadratic-versus-linear reconciliation through μ1 dominance does not work in ref. 21, where both factors are required (D-05) [C-002].
- Ref. 19 does not describe orbital circulation as the angular-momentum carrier (E-03) [C-003].
- The 1–6 nm figure is a THz relaxation length, not a low-temperature spin diffusion length (D-09) [C-009]; low-field spin Seebeck absence is shown at one temperature (D-08).
- Unavailable supplement: A-01, A-02, A-03, D-10. Unsupported without characterization or data: A-04, E-05, E-09.
- Ref. 55 is listed but not cited; ref. 49 is misprinted ("H. Berger, H."). Ref. 41 carries a correction [C-016] whose content could not be read.

## 6. References

The ten deep-dived sources were read (Ref. 46 in its published version, the rest as arXiv versions). Refs. 22, 49 and 52 support their use. Refs. 19, 20, 36, 46, 51 and 53 support a narrower statement. Ref. 21 contradicts the gradient-reversal sentence. All 55 list entries resolve to records that match.

## 7. Methods

Sound: inert-atmosphere encapsulated transfer; field antisymmetrization; insulating magnet; heater-on resistance recorded with the signal. Gaps: no lock-in phase or polarity, no ∇T or sample-temperature calibration, no spacer control, one device of each type shown, no uncertainties, no numerical data.

## 8. What would settle the open questions

The smallest set that would resolve the Critical findings is items 1 and 2.

1. Spin-blocking spacer control on the same LAFO film, flake pieces from one crystal (I-1, I-4).
2. All devices with sign, wiring and phase stated, overlaid V2ω(T, H) (I-3, I-8).
3. Gradient inversion with calibrated ∇T and heater-power dependence, set against the (ΔT)² prediction (I-5).
4. NbSe2 thickness series to separate quasiparticle and vortex parts (I-6).
5. A probe of spin injection independent of vortex voltage (I-2), and a nonlocal device for the transport-length statement (E-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: vortex-mediated spin current injection | not established |
| B-05: peak of opposite sign to single-layer NbSe2 | established in part |
| D-02: sign reversal shows spin-driven flow | not established |
| C-05: spin-driven flow dominates | not established |
| C-06: injection only in the vortex liquid | not established |
| D-06: quasiparticles ruled out | established in part |
| E-02: direct evidence was lacking | established in part |
| E-07: vortices are efficient spin carriers | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LAFO film quality | 1 | Cannot Evaluate | Minor | High |
| A-02 | Gilbert damping | 1 | Cannot Evaluate | Minor | High |
| A-03 | Pt/LAFO spin Seebeck | 1 | Cannot Evaluate | Minor | High |
| A-04 | Cleaner interface | 1 | Unsupported | Minor | Medium |
| A-05 | Insulating magnet removes magnetic-layer Nernst | 1 | Supported | none | High |
| A-06 | Transition temperatures | 1 | Supported | none | High |
| A-07 | Thickness as origin of the Tc difference | 1 | Unsupported | Minor | High |
| A-08 | The SiO2 device as reference for conventional VNE | 2 | Partially Supported | Major | Medium |
| B-01 | Field profile of V2ω in LAFO | 2 | Supported | none | High |
| B-02 | Peak is not from LAFO switching | 1 | Supported | none | Medium |
| B-03 | Peak aligned with Hc2 | 1 | Contradicted | Minor | High |
| B-04 | Reference peak consistent with conventional VNE | 2 | Partially Supported | Minor | Medium |
| B-05 | Opposite sign of the thermoelectric peak | 2 | Partially Supported | Major | Medium |
| B-06 | Reproduced across devices | 2 | Cannot Evaluate | Major | High |
| B-07 | Opposite polarity over the entire temperature range | 2 | Contradicted | Major | High |
| B-08 | Signal only between Hmelt and Hc2 | 2 | Contradicted | Minor | Medium |
| B-09 | Hc2 from resistance at 80 % of R_N | 1 | Contradicted | Minor | Medium |
| B-10 | Shift with temperature and vanishing above Tc | 1 | Supported | none | High |
| B-11 | Maximum near the transition midpoint | 1 | Partially Supported | Minor | Medium |
| C-01 | Onset of V2ω as vortex-lattice melting | 2 | Unsupported | Minor | Medium |
| C-02 | Hc1 rules out the vortex solid | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | Creep cannot explain the sign | 2 | Unsupported | Minor | Medium |
| C-04 | The signal is vortex motion in the liquid regime | 2 | Supported | none | Medium |
| C-05 | Spin-driven flow dominates in LAFO | 3 | Unsupported | Critical | Medium |
| C-06 | Injection occurs only in the vortex liquid | 3 | Unsupported | Critical | High |
| D-01 | Spin-driven and thermal flow expected to oppose | 2 | Unsupported | Major | Medium |
| D-02 | Sign reversal shows spin-driven vortex flow | 3 | Unsupported | Critical | Medium |
| D-03 | Both scenarios change sign under gradient reversal | 2 | Contradicted | Major | High |
| D-04 | Inverted-gradient control | 2 | Cannot Evaluate | Major | High |
| D-05 | μ1 dominance reconciles linear and quadratic scaling | 2 | Contradicted | Minor | Medium |
| D-06 | No signal above Tc rules out quasiparticles | 3 | Partially Supported | Major | High |
| D-07 | Quasiparticle Nernst above Tc in NbSe2 and cuprates | 1 | Supported | none | Medium |
| D-08 | No low-field spin Seebeck step | 2 | Partially Supported | Minor | Medium |
| D-09 | Spin diffusion length of NbSe2 | 1 | Partially Supported | Minor | High |
| D-10 | Weak spin Seebeck at low T | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | Vortex-mediated spin current injection observed | 3 | Unsupported | Critical | Medium |
| E-02 | No direct experimental evidence yet | 2 | Partially Supported | Major | Medium |
| E-03 | Ways a vortex carries angular momentum | 1 | Partially Supported | Minor | High |
| E-04 | Large effective spin Hall angle | 1 | Supported | none | High |
| E-05 | More sensitive probe than spin-to-charge conversion | 3 | Unsupported | Minor | High |
| E-06 | Transport beyond the spin diffusion length | 3 | Unsupported | Minor | High |
| E-07 | Vortices established as efficient spin carriers | 3 | Unsupported | Critical | High |
| E-08 | A general approach to identify the effect | 2 | Unsupported | Major | Medium |
| E-09 | Broad applicability | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Sharma, Z. Wen, M. Mizuguchi, Spin Seebeck effect mediated reversal of vortex-Nernst effect in superconductor-ferromagnet bilayers, Sci. Rep. 13, 4425 (2023) | full_text | confirmed |
| C-002 | H. Adachi, Y. Kato, J. Ohe, M. Ichioka, Time-dependent Ginzburg-Landau theory of the vortex spin Hall effect, Phys. Rev. B 109, 174503 (2024) | full_text | confirmed |
| C-003 | S. K. Kim, R. Myers, Y. Tserkovnyak, Nonlocal spin transport mediated by a vortex liquid in superconductors, Phys. Rev. Lett. 121, 187203 (2018) | full_text | confirmed |
| C-004 | T. Taira, Y. Kato, M. Ichioka, H. Adachi, Spin Hall effect generated by fluctuating vortices in type-II superconductors, Phys. Rev. B 103, 134417 (2021) | full_text | confirmed |
| C-005 | M. Umeda et al., Spin-current coherence peak in superconductor/magnet junctions, Appl. Phys. Lett. 112, 232601 (2018) | full_text | confirmed |
| C-006 | X. Xi et al., Ising pairing in superconducting NbSe2 atomic layers, Nat. Phys. 12, 139 (2016) | full_text | confirmed |
| C-007 | R. Bel, K. Behnia, H. Berger, Ambipolar Nernst effect in NbSe2, Phys. Rev. Lett. 91, 066602 (2003) | full_text | confirmed |
| C-008 | K.-R. Jeon et al., Giant transition-state quasiparticle spin-Hall effect in an exchange-spin-split superconductor detected by nonlocal magnon spin transport, ACS Nano 14, 15874 (2020) | full_text | confirmed |
| C-009 | L. Nádvorník et al., Terahertz spin-to-charge current conversion in stacks of ferromagnets and the transition-metal dichalcogenide NbSe2, Adv. Mater. Interfaces 9, 2201675 (2022) | full_text | confirmed |
| C-010 | A. Vargunin, M. Silaev, Flux flow spin Hall effect in type-II superconductors with spin-splitting field, Sci. Rep. 9, 5914 (2019) | full_text | confirmed |
| C-011 | K. Behnia, H. Aubin, Nernst effect in metals and superconductors: a review of concepts and experiments, Rep. Prog. Phys. 79, 046502 (2016) | metadata | unverified |
| C-012 | G. Blatter et al., Vortices in high-temperature superconductors, Rev. Mod. Phys. 66, 1125 (1994) | metadata | unverified |
| C-013 | Y. Wang, L. Li, N. P. Ong, Nernst effect in high-Tc superconductors, Phys. Rev. B 73, 024510 (2006) | metadata | unverified |
| C-014 | R. Daou et al., Broken rotational symmetry in the pseudogap phase of a high-Tc superconductor, Nature 463, 519 (2010) | metadata | unverified |
| C-015 | Y. Shiomi, J. Lustikova, E. Saitoh, Oscillatory Nernst effect in Pt|ferrite|cuprate-superconductor trilayer films, Sci. Rep. 7, 5358 (2017) | metadata | unverified |
| C-016 | Author Correction to Zheng et al. (ref. 41), Nat. Commun. 15, 534 (2024) | metadata | unverified |
| C-017 | M. Yang et al., published version of the reviewed paper, Sci. Adv. 12, eaeh1582 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Notes 1, 2, 3, 5, 6, 7 were not available (not on arXiv; publisher page refused access). Seven claims are Cannot Evaluate as a result, and the Critical findings could change if Notes 5 and 7 hold matched controls or many devices.
- The published Science Advances version was not read and may differ from v1.
- Sources other than ref. 46 were read as arXiv versions. The HTML of two theory papers was partly truncated to one helper; the passages used were then read from the arXiv PDF text.
- Refs. 30, 31, 47, 48, 50 were not opened [C-011 to C-015]; no finding rests on them.
- Values are read from figures; no numerical data exist. Heating estimates are from R/R_N readings and are rough.
- No uncited prior work was searched for systematically; one extended web search was run.
