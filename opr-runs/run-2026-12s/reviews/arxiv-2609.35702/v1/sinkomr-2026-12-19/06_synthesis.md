# Review of "A Si-on-SiC Platform for Interfacing with Vanadium Dopants in the Telecom O-Band"

| | |
|---|---|
| Paper | arXiv:2609.35702, version v1 (28 Sep 2026) |
| Notices on the paper | none found (arXiv listing opened in this run; no correction, withdrawal or ancillary files) |
| Review | standard; started 2026-12-18, finished 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper stamps pre-fabricated silicon nanobeam cavities onto the edge of SiC pedestals and couples them to vanadium (V⁴⁺) dopants. In an as-grown ensemble it shows cavity-enhanced ZPL emission with a shortened ZPL decay time (≈ 160 → 122 ns) and a 50 MHz spectral-hole width; in an implanted sample it isolates two single emitters, one of which (SE1) has g⁽²⁾(0) = 0.018 ± 0.008 and a 109 ns decay time, and it recovers the charge state of SE1 with a 905 nm fibre-delivered repump at about 95 %. These measurements hold up: the ensemble Purcell effect, the single-emitter purity and the charge-recovery protocol are well documented. What does not follow from the evidence is (i) the attribution of SE1's 109 ns to the Purcell effect, which is made against a literature lifetime and not against the same emitter with the cavity detuned; (ii) the conclusion that spectral diffusion dominates the 675 MHz linewidth, and that integration leaves optical coherence unchanged, which do not consider the hyperfine broadening that the paper's own benchmark references describe; and (iii) the closing claim that the work establishes a scalable, foundry-compatible spin-photon platform, for which no yield statistics or spin measurements are shown. The single most important reason is the absence of a control that separates the cavity from everything else in the single-emitter results.

**In plain language.** The authors place tiny silicon resonators on a silicon carbide chip so that light from vanadium atoms embedded in the chip is collected into an optical fibre much more efficiently. They show this works for a cloud of atoms and then for one atom at a time, and they show a way of resetting the atom's electric charge with infrared light through the same fibre. The evidence for each of these is good. The claim that the atom's emission is sped up by the resonator is plausible but they did not do the simplest check, tuning the resonator away from that same atom. Their statements about what limits the sharpness of the emission, and about the platform being ready to scale up, go further than the data.

## 2. What the paper establishes

- A stamped Si cavity on a SiC pedestal edge, with Q = 12 340 ± 130 (Sample A) and fibre coupling measured by reflection, couples to V dopants in commercial 4H-SiC (A-01, A-02, A-03, A-04).
- In the as-grown ensemble the ZPL counts, ZPL decay time and ZPL branching all follow the cavity detuning, with an off-resonance baseline near the literature lifetime: this is a Purcell enhancement of the ensemble, with a count-ratio upper bound on F_P of about 38 (B-01, B-02, B-03, B-04, B-05) and a power series of spectral-hole widths down to a 50 MHz hole FWHM on a 60 µs scan (B-06, B-08, B-09).
- SE1 is a single emitter: g⁽²⁾(0) = 0.0184 ± 0.0082, uncorrected, against a dead-time-corrected two-emitter threshold of 0.346 that the SI derives and that recomputes to 0.3465 (D-02, D-06, D-04, D-01, D-03). The statistical treatment is thorough, and a pulse-based, resonant, ZPL-only single-V measurement is new relative to the cited bulk work (G-05).
- The 905 nm repump through the same fibre restores the bright state of SE1 in about 95 % of charge checks, with the efficiency scaling with pulse energy, and SE1 turns off without it (C-01, C-02, C-03, C-04, C-05). The post-repump shift of the line (≈ 140 MHz, recovering over 0.18 s) is measured and consistent across four repump powers (E-06).
- The link factors measured directly (η_CW = 0.35 and 0.67 waveguide–fibre coupling) bound the per-photon efficiency at 0.235 and the paper's estimate approaches it; a bulk confocal collection limit of about 1.9 % is correctly computed (F-01, F-05).
- Background statements on spin relaxation, O-band coexistence and PSB-only detection in earlier work are supported by the sources opened (G-04, G-05, G-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The single-emitter lifetime is attributed to the cavity without a same-emitter control (D-05)

The abstract states "a Purcell-enhanced lifetime of 109 ns". The evidence is that 109 ± 1 ns (Fig. 4b) is 35 % shorter than the literature bulk lifetime, 167 ns, and consistent with a simulated F_P of about 30 (SI p.16). The paper does not report SE1's decay time with the cavity detuned, nor that of any unstamped emitter in the implanted sample, although it tunes cavities by nanometres (SI p.7) and the line is 25 times narrower than the cavity. The ensemble in Sample A does have this control (Fig. S5), and bulk single implanted V in [15] has a lifetime identical to the ensemble (C-001), both of which make the attribution likely. But the estimates the paper calls three agreeing values of F_P are not independent, and the Purcell-derived quantities F-02 and F-03 inherit the assumption. Alternatives not excluded by measurement: non-radiative coupling to the Si layer or interface, strain from stamping, and damage specific to this anneal. What would resolve it: SE1's lifetime with the cavity moved off resonance, and the lifetime of unstamped emitters on Sample B.

#### I-2: Spectral diffusion is taken to dominate the linewidth, and integration is said not to degrade coherence, without excluding hyperfine broadening (E-03, E-05)

The paper writes that a single-emitter linewidth of 675–750 MHz, 465 times the 1.46 MHz lifetime limit, indicates that "spectral diffusion on timescales up to seconds dominates", and that agreement with bulk values of [15, 16] confirms that integration "does not measurably degrade the optical coherence". Both cited works, which the review opened, attribute widths of this size to unresolved electron-spin and nuclear-spin (⁵¹V, I = 7/2) structure, in [15] in addition to strain and spectral diffusion: "likely broadened by the many unresolved electron and nuclear spin states" [15] (C-001) and "broadened ... by the presence of 16 hyperfine levels" with a hyperfine interaction of about 200 MHz and a width that falls with applied field [16] (C-002). The paper states no applied field and never discusses the hyperfine structure. Its ensemble hole-burning spectra (Fig. S7a, 0.1–400 MHz) show a single hole without side structure, which argues against a resolved hyperfine comb within that range in Sample A but does not exclude the unresolved multiplet of a single emitter. The comparison therefore cannot reveal added dephasing of tens of MHz, and the attribution of the width to impurity charge noise and implantation damage (E-04) is an untested hypothesis in the outlook. Spectral diffusion is nonetheless present (bunching, post-repump shifts) and the need to narrow the line is not in doubt. What would resolve it: the single-emitter linewidth against applied magnetic field and temperature, and unstamped single emitters on the same sample.

#### I-3: The platform conclusion exceeds the demonstration (G-01)

"These results establish Si-on-SiC as a scalable, foundry-compatible platform for telecom-wavelength spin-photon interfaces." Shown: fibre-coupled, cavity-enhanced optical access to an ensemble and two single emitters. Not shown: yield or Q/wavelength statistics on the implanted, annealed substrate that carries the single-emitter result (the SI states that the assembly yield depends critically on roughness and gives 95 % only for smooth, non-implanted chips, SI p.5); device-to-device uniformity (cavities are tuned individually by N₂ condensation); a foundry process (the cavities are written by e-beam in a user facility, and the wafer-scale route in [33] is bonding, which this paper does not use); or any spin measurement (the paper lists spin control and field operation as remaining milestones, p.8). What would resolve it: yield and uniformity data on implanted substrates, and optically addressed spin readout on a cavity-coupled emitter.

## 4. Minor and cosmetic points

- A-05: the implant fluence is 1 × 10¹¹ cm⁻² in the text and 1.9 × 10¹¹ cm⁻² in SI Table 1.
- A-06: roughness as the cause of the Sample B Q is plausible, but the smooth Sample A is also a factor 3 below simulation. The SI text gives the plateau Q as 7 × 10⁵; Fig. S3a and the main text give 7 × 10⁴ (Q-2).
- B-07: 50 MHz is the fitted hole FWHM, an upper bound on the homogeneous plus spectral-diffusion width; "homogeneous linewidth" is too strong. The main text cites the wrong panel ("Figure 2d").
- C-06: the ± 0.08 on the ionization exponent looks small for the scatter of Fig. 3c.
- C-07: the advantage of 905 nm over visible or UV repump (absorption, heating) is argued but not measured in these devices.
- C-08: the benefit of triggered repump is inferred from the measured post-repump shift.
- D-07: SE2 (138 ns, g⁽²⁾(0) ≈ 0.15 read off the figure, not quoted) is not "similar" to SE1.
- D-08: the bunching and its disappearance at 6 K are equally consistent with spin shelving, which was reported for single V in [15].
- E-01: the 675 MHz linewidth is plotted in SI Fig. S8 for the dataset taken without repump, but the text gives it as a drift-free selection of the repumped scans; the 750 MHz fit has no value or uncertainty.
- E-04: the attribution to substrate impurities and implantation damage is a hypothesis.
- F-02, F-03: "at least 21 %" is an estimate of 0.20–0.23 under stated assumptions; η_QE is theoretical (not an experiment, as SI p.15 says) and spans a decade; with the values of [14] F_P is 6.6 and the efficiency 0.204.
- F-04: the efficiencies of SI Table 3 multiply to 0.0595, not the 0.0108 stated (a factor of 5.5); only an inferred excitation-times-emission probability (≈ 0.25) depends on it.
- G-02: indistinguishability and spin addressing, which the paper lists as open, are among the "optical front-end requirements".
- G-03: the paper's own F_P values (980 at the interface, 135 at 150 nm, 75 nm decay length) give a factor of about 6, not about 20, for moving the dopants from 150 nm to 15 nm (even at the interface the gain over 150 nm is 7.3).
- Cosmetic: "radiative lifetime" is used for the total decay time (B-02); SI p.12 cites Fig. 3c for the repump efficiency (it is 3b); the site labels (k for 1278.8 nm) follow [14] and are the opposite of [15], which is not mentioned; the roughness of Sample B is given as 0.7–2, 1–2 and about 1 nm in different places.

## 5. Concerns raised at intake

Not applicable: standard review; the run was not interactive and no concerns were given.

## 6. References

Opened in full text: [15] Wolfowicz et al. (supports in part: lifetime, DW and linewidth as cited; no η_QE there; labels 1278.8 nm as the h site; ascribes the linewidth to unresolved spin structure in addition to strain and spectral diffusion; wording corrected in Phase 7), [16] Cilibrizzi et al. (supports in part: linewidth and PSB detection as cited; attributes the width to 16 hyperfine levels), [14] Spindlberger et al. (supports in part: theoretical η_rad 15–23 %, not "2–20 %"; supports the k label), [38] Weiss et al. (supports; reports the width as an upper bound), [22] Crook et al. (supports its cited use; also the benchmark for the on/off-resonance lifetime test), [17] Ahn et al. and [18] Astner et al. (support the spin relaxation times; the k label is not stated in [18]), [20] Thomas et al. (supports; full text opened in Phase 7) and [40] van de Stolpe et al. (supports; it concerns V2 centres in bulk-grown SiC and is the only support for E-04). Abstract only: [33] DeVault et al., SI [9] Mitchel et al. (both support). Unverified: Brouri et al. 2000 (abstract only, used for a checklist item), Dibos et al. 2018 and 2022 (abstracts only; cited by the paper for methods) and the Mandelshtam and Taylor correction notice (record only); Koller et al. [21] was opened and does not report the 28 s the Phase 1 triage row attributed to it. All 47 reference records with identifiers matched on first author and year; one SI reference carries a correction notice that no claim depends on.

## 7. Methods

Sound: cavity characterisation and simulation with the measured geometry (Topic 1); the ensemble detuning series with an off-resonance baseline (Topic 3); the pulsed g⁽²⁾ analysis, including the derivation of the dead-time-corrected threshold (Topic 5); the charge-repump histograms and power series (Topic 8). Gaps: a photon budget whose components do not multiply to its total and power reference planes not stated (Topic 2); the hole-width convention in TSHB (Topic 4); no same-emitter off-resonance lifetime (Topic 6); no field or hyperfine analysis of the linewidth (Topic 7); one cavity and one emitter per result, no device statistics and no data availability statement (Topic 9).

## 8. What would settle the open questions

1. The SE1 (and SE2) lifetime with the cavity tuned away by several linewidths, and of unstamped emitters on Sample B (resolves I-1; smallest set for I-1).
2. The SE1 PLE linewidth against applied magnetic field up to about 0.1 T and against temperature, with the unstamped-emitter control (resolves I-2).
3. Assembly yield, Q and wavelength statistics for cavities on implanted, annealed substrates; an optically addressed spin measurement (resolves I-3).
4. A corrected SI Table 3 and fluence entry; a zero-power TSHB extrapolation with the stated convention; the error bars on the ionization rates; the SE2 g⁽²⁾(0) with its uncertainty; the measured cavity drift and temperature under 905 nm and visible repumps.

No Critical finding was made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Si-on-SiC platform with Si cavities coupled to shallow V dopants | established |
| B-03: Purcell-enhanced photoluminescence in as-grown ensembles | established |
| B-06: TSHB linewidths of 50 MHz on microsecond timescales | established (as a hole width; B-07 qualifies "homogeneous") |
| C-01: 905 nm repump recovers the charge state with 95 % efficiency | established (one emitter, threshold-based definition) |
| C-02: entire optical interface through a single lensed fibre | established |
| D-02: individual V centres with high-purity single-photon emission | established |
| D-05: Purcell-enhanced lifetime of 109 ns | established in part (shorter lifetime shown; cause not tested on the emitter) |
| F-01: efficient ZPL collection under resonant excitation | established (estimated efficiency about 0.2, ceiling 0.235) |
| G-01: scalable, foundry-compatible platform for spin-photon interfaces | established in part (optical interface shown; scalability and spin function not) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Si-on-SiC platform coupling Si cavities to shallow V dopants | 2 | Supported | none | High |
| A-02 | Sample A cavity Q and coupling | 1 | Supported | none | High |
| A-03 | Waveguide-to-fibre coupling 67 % for Sample B | 1 | Supported | none | Medium |
| A-04 | Simulated Purcell factors 980 and 135 | 1 | Supported | none | Medium |
| A-05 | Implant fluence of Sample B | 1 | Partially Supported | Minor | Medium |
| A-06 | Roughness limits Sample B cavity Q | 1 | Partially Supported | Minor | Medium |
| B-01 | ZPL up to 121× on resonance, PSB 4.1× | 1 | Supported | none | High |
| B-02 | Lifetime 167 → 121 ns (ZPL), 140 ns (PSB) | 1 | Supported | none | High |
| B-03 | Purcell-enhanced photoluminescence in ensembles | 2 | Supported | none | High |
| B-04 | Upper bound F_P ≤ 38 | 2 | Supported | none | Medium |
| B-05 | 99.4 % of ZPL light in GS1–ES1 | 1 | Supported | none | Medium |
| B-06 | TSHB linewidth of 50 MHz on microsecond timescales | 2 | Supported | none | High |
| B-07 | "homogeneous linewidth of 50 MHz" | 1 | Partially Supported | Minor | Medium |
| B-08 | Bad cavity limit | 1 | Supported | none | High |
| B-09 | Spectral diffusion on 60 µs | 1 | Supported | none | Medium |
| C-01 | 905 nm repump recovers the charge state with 95 % efficiency | 2 | Supported | none | Medium |
| C-02 | Whole optical interface through one lensed fibre | 2 | Supported | none | High |
| C-03 | SE1 turns off without repump | 1 | Supported | none | High |
| C-04 | Repump depends only on total energy | 1 | Supported | none | Medium |
| C-05 | The dark state "may be V³⁺" | 1 | Supported | none | Medium |
| C-06 | Ionization rate scales with exponent 1.73 ± 0.08 | 1 | Partially Supported | Minor | Medium |
| C-07 | 905 nm reduces parasitic absorption and heating compared with visible or UV | 1 | Unsupported | Minor | Medium |
| C-08 | Triggered repump reduces repump-induced spectral diffusion | 1 | Partially Supported | Minor | Medium |
| D-01 | Two isolated, stable peaks on the red edge | 1 | Supported | none | Medium |
| D-02 | Individual V centres with high-purity single-photon emission | 2 | Supported | none | High |
| D-03 | The emitter is an implanted V⁴⁺ centre | 1 | Supported | none | Medium |
| D-04 | SE1 lifetime of 109 ns | 1 | Supported | none | High |
| D-05 | The lifetime reduction is a Purcell enhancement | 2 | Partially Supported | Major | Medium |
| D-06 | Dead-time-corrected threshold 0.346 | 1 | Supported | none | High |
| D-07 | SE2 gives similar lifetime and antibunching | 1 | Partially Supported | Minor | Medium |
| D-08 | Bunching caused by spectral diffusion | 1 | Partially Supported | Minor | Medium |
| E-01 | Linewidths of 750 MHz and 675 MHz | 1 | Partially Supported | Minor | Medium |
| E-02 | Transform limit 1.45 MHz | 1 | Supported | none | High |
| E-03 | Spectral diffusion dominates the single-emitter linewidth | 2 | Unsupported | Major | Medium |
| E-04 | Attribution to substrate impurities and implantation damage | 1 | Unsupported | Minor | Medium |
| E-05 | 675 MHz agrees with bulk, so integration does not degrade coherence | 2 | Partially Supported | Major | Medium |
| E-06 | Post-repump shift of 140 MHz recovering in 21 ms (182 ms) | 1 | Supported | none | High |
| F-01 | Efficient ZPL collection under resonant excitation | 2 | Supported | none | Medium |
| F-02 | Dopant-to-fibre efficiency of at least 21 % | 2 | Partially Supported | Minor | Medium |
| F-03 | Purcell factor of SE1 in the range 12–118 | 2 | Partially Supported | Minor | Medium |
| F-04 | Detection efficiency of 0.0108 | 1 | Contradicted | Minor | High |
| F-05 | Order-of-magnitude improvement over confocal collection | 1 | Supported | none | Medium |
| G-01 | Si-on-SiC is established as a scalable, foundry-compatible platform for spin-photon interfaces | 2 | Partially Supported | Major | Medium |
| G-02 | Most optical front-end requirements already satisfied | 2 | Partially Supported | Minor | Medium |
| G-03 | A 20-fold increase in Purcell factor from moving the dopants from 150 nm to 15 nm | 1 | Contradicted | Minor | High |
| G-04 | O-band quantum signals coexist with classical C-band traffic | 1 | Supported | none | High |
| G-05 | Previous single-V measurements collected only PSB photons | 1 | Supported | none | Medium |
| G-06 | Spin relaxation times up to 28 s at millikelvin temperatures | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wolfowicz et al., Sci. Adv. 6, eaaz1192 (2020) (arXiv:1908.09817) | full_text | corrected |
| C-002 | Cilibrizzi et al., Nat. Commun. 14, 8448 (2023) (arXiv:2305.01757) | full_text | confirmed |
| C-003 | Spindlberger et al., Phys. Rev. Appl. 12, 014015 (2019) (arXiv:1901.05371) | full_text | confirmed |
| C-004 | Weiss et al., Optica 8, 40 (2021) (arXiv:2005.01775) | full_text | confirmed |
| C-005 | Crook et al., Nano Lett. 20, 3427 (2020) (arXiv:2003.00042) | full_text | confirmed |
| C-006 | Astner et al., Quantum Sci. Technol. 9, 035038 (2024) (arXiv:2206.06240) | full_text | confirmed |
| C-007 | Mitchel et al., J. Appl. Phys. 101, 013707 (2007) | abstract | confirmed |
| C-008 | Ahn et al., Phys. Rev. Appl. 22, 044078 (2024) (arXiv:2405.16303) | full_text | confirmed |
| C-009 | Brouri et al., Opt. Lett. 25, 1294 (2000) | abstract | unverified |
| C-010 | DeVault et al., Adv. Opt. Mater. 12, 2401101 (2024) | abstract | confirmed |
| C-011 | Thomas et al., Optica 11, 1700 (2024) (arXiv:2404.10738) | full_text | confirmed |
| C-012 | van de Stolpe et al., npj Quantum Inf. (2025) (arXiv:2409.13018) | full_text | confirmed |
| C-013 | Koller et al., Phys. Rev. Mater. 9, L043201 (2025) (arXiv:2501.05896) | full_text | corrected |
| C-014 | Dibos et al., Phys. Rev. Lett. 120, 243601 (2018) | abstract | unverified |
| C-015 | Dibos et al., Nano Lett. 22, 6530 (2022) | abstract | unverified |
| C-016 | Mandelshtam and Taylor, J. Chem. Phys. 107, 6756 (1997) | metadata | unverified |

## Appendix C: Limits of this review

- The journal versions of the cited works were not opened; arXiv preprints were read for C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-011, C-012 and C-013, and their wording may differ in print.
- Mitchel et al. (C-007) and DeVault et al. (C-010) were read at abstract level only. Brouri et al. (C-009) and the two Dibos papers (C-014, C-015) were read at abstract level (an OpenAlex copy) and could not be confirmed against what the review says of them; the Mandelshtam and Taylor correction notice (C-016) rests on the Crossref record. C-009 is used only as the named benchmark of one checklist item; C-014 to C-016 only in the Phase 1 triage. No verdict rests on them.
- The supplementary material was complete (it is part of the PDF). Raw data and code are not available, so no value was re-derived from the raw data. Values read off figures carry the reading uncertainties given in the claim blocks (Fig. 2d, 2e, 3c, S5, S7, S12).
- The objective transmission of 0.68 used in SI Sec. 6.2 and the hyperfine splitting at zero field in this particular sample were not independently checked.
- The review did not search for other uncited work beyond the sources named above.
- Phase 7 was done by a separate agent; see 07_verification.md.
