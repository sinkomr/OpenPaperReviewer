# Review of "Resonantly Enhanced Phonon Transport by Magnon Pumping in a Ferromagnetic/Piezoelectric Bilayer"

| | |
|---|---|
| Paper | arXiv:2609.27101, version v1 (submitted 22 Sep 2026) |
| Notices on the paper | none found (abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that, in a Co film on a 128° Y-X LiNbO3 SAW delay line, the gated transmission rises in a narrow window at the Co film's FMR field, at the 11th SAW harmonic (3.52 GHz, ≈ 221 Oe), and not at the 7th or 9th harmonics, nor in a bare substrate; it presents this as the first observation of phonon transport enhanced by "magnon pumping" and as an efficient magnon-to-phonon energy transfer. What holds: a field-localized feature is present only with the Co film, and its field agrees with the Kittel curve from independent conventional FMR (C-05, D-04). What does not: the paper's own Kittel parameters place the 7th- and 9th-harmonic resonances at 92 and 150 Oe, inside the scanned windows marked in Fig. 4, so the frequency-selectivity argument is contradicted (I-1); the paper's own ref. [12] reported increased SAW transmission at FMR in Ni/LiNbO3 in 2020 (I-2); and no energy transfer from magnons is measured (I-3). The single most important reason is that the stated time gate (145 ns) cannot contain the ≈ 1 µs acoustic transit across the stated 4.2 mm delay line, and nothing in the paper separates the acoustic route from direct electromagnetic excitation of the Co film (I-4, I-5).

**In plain language.** The authors send sound waves along a crystal, through a thin magnetic cobalt film, and see the received signal rise at one particular magnetic field. That field is where the cobalt's magnets naturally resonate, which is a real and interesting coincidence. But by the paper's own numbers two other sound frequencies should also have resonated within the fields they scanned, and nothing happened there; a very similar effect was published in 2020; and the timing window used to pick out the sound signal does not fit the stated length of the device. So the effect is present, but what causes it, and whether it is new, is not established.

## 2. What the paper establishes

- **A field-localized feature that needs the Co film.** The Co device's gated S21 shows a maximum at one field near 3.5 GHz (C-02); the bare substrate shows no field dependence (C-04); so the feature requires the magnetic film (C-05). It is narrow and on a flat, low-noise baseline (≈ ± 0.05 dB), so it is not a smooth background field dependence (D-05).
- **Coincidence with the Co FMR field.** At 3.52 GHz the feature sits at 220.7 ± 1 Oe against 221.9 Oe from the Kittel parameters fitted to conventional FMR (D-04). Using an independent FMR measurement to predict where a SAW feature should appear is sound design.
- **Conventional FMR characterization.** One FMR line (B-01), described by the in-plane Kittel relation within ± 0.1 GHz at five frequencies (B-04), identified as the uniform mode (B-06).
- **Routine elements.** Film preparation (A-01) and the odd-harmonic SAW spectrum (A-06) are as described; the statement that SAW-driven FMR links strain and spin dynamics is supported by refs. [1], [2] (F-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The harmonic comparison contradicts its own explanation (D-02, D-03, E-09, E-04, D-06)

The paper explains the absence of a feature at the 7th and 9th harmonics by saying their frequencies "do not satisfy the ferromagnetic resonance condition" within the field window (p. 8–9, Fig. 4 caption). The in-plane Kittel relation it fits (Fig. 2(b); γ = 2.8 GHz/kOe, 4πM_eff = 6900 G) gives a resonance field for every frequency: 91.5 Oe at 2.24 GHz (7th), 150.1 Oe at 2.88 GHz (9th) and 221.9 Oe at 3.52 GHz (11th). Fig. 4 plots the 7th harmonic over ≈ 30–122 Oe and the 9th over ≈ 120–198 Oe, and its dashed arrows for the 7th and 9th sit at 92.7 and 150.2 Oe (read at 300 dpi, ± 1 Oe), the computed resonance fields. All three harmonics therefore meet the FMR condition inside their scanned ranges; only the 11th shows a feature. The abstract's statement that "only the harmonic satisfying the FMR condition produces a measurable enhancement" is contradicted (E-09), the claim that the effect "requires" both conditions holds only in the narrower sense that, at the 11th harmonic, the feature appears only where both are met; both were met three times and the feature appeared once, so they do not decide where it occurs (D-06), and coincidence with the Kittel curve at one point is not a fingerprint (E-04). What the data do show is that, of three harmonics swept through their Kittel fields, only the 11th gave a feature. Resolving this needs the authors' resonance fields for each harmonic and a reason why no feature appears at the 7th and 9th, or new sweeps showing one.

#### I-2: The priority claim is contradicted by the paper's own reference [12] (E-01, E-02)

Zhao et al., Phys. Rev. Applied 13, 054032 (2020) [C-001], cited by the paper only for spin pumping, studied SAW transmission through Ni films on 127.86° Y-X LiNbO3 at several harmonics, with time gating, and wrote: "peaks for transmission power near the FMR field are also observed … These peaks indicate that the SAW transmission intensity increases near the FMR field", concluding that "both attenuation and amplification of the phonon transport is possible due to the magnon-phonon interaction". SAW-driven FMR as a change in SAW transmission has been studied since Weiler et al. 2011 [C-003]. The abstract's "first experimental observation" (E-01) and the introduction's "remains elusive" (E-02) therefore do not stand. Whether the observation is new for Co was not checked. A discussion of [12] stating what the present work adds would resolve this.

#### I-3: No energy transfer from magnons is measured; the mechanism of a net increase is not given (E-06, C-07, E-08)

No efficiency is defined or measured, and in the SAW experiment the magnetization is driven only by the SAW, so any energy it holds came from the phonons. In a passive, SAW-driven system FMR is an absorption channel, observed as transmission dips of up to ≈ 16 dB in Ni [C-003] and modelled as resonantly absorbed power [C-002]; a net increase needs a further ingredient, such as the phonon-generation term with which [C-001] fits its line shapes. The paper gives no model, sign or magnitude estimate (C-07), and "magnon pumping" is not defined (E-08). The headline that the work "establish[es] an efficient mechanism for transferring energy from magnons to propagating phonons" (E-06) has no measurement behind it. A measurement with magnons driven independently, absolute acoustic powers, and a line-shape model would be needed.

### 3.2 Major

#### I-4: The stated time gate and geometry do not fit an acoustic transit through the film (A-05, C-06)

The acoustic transit across the stated 4.2 mm delay line takes L/v = 4.2 mm / 3912 m/s ≈ 1.07 µs (Rayleigh velocity on this cut from [C-001]); the stated gate, 122.5–167.5 ns, corresponds to 0.48–0.66 mm of acoustic path (A-05). No time-domain trace is shown. Separately, the stated wavelength does not fit the harmonic frequencies (A-03, Minor) and a 4 mm film 1 mm from each IDT does not fit in 4.2 mm (A-04, Minor). The localized increase is shown in the gated S21 (C-06), but that it is an increase of the transmitted acoustic wave through the Co film is not established. The time-domain response with the acoustic pulse and the gate marked would settle this.

#### I-5: The acoustic, magnetoelastic route is not separated from direct electromagnetic excitation of the Co film (C-08, C-09, E-03, E-05)

The bare-substrate comparison excludes the substrate (C-05) but not crosstalk or direct FMR that involves the Co film, since the bare device has no film (C-08). The paper argues that localization "would not be expected from purely electromagnetic coupling" (p. 8), but its own Fig. 2(a) shows electromagnetically driven FMR of the same film at the same frequency localized at ≈ 217 Oe, so localization excludes only non-resonant crosstalk and artifacts (C-09). The accepted test is the field-orientation dependence, which "can be used as a fingerprint to distinguish acoustically driven FMR from conventional FMR" [C-003], with the drive vanishing at particular angles ([C-002] Eq. (11); [C-001]); the angle θ is not even stated (A-07). So SAW excitation of the Co magnetization through magnetoelastic coupling (E-03) and an origin "solely" in phonon–precession interaction (E-05) are plausible but untested. ΔS21 vs θ would settle it.

#### I-6: The SAW feature is ten times narrower than the FMR line it is attributed to (C-03)

At 3.52 GHz the ΔS21 peak has a FWHM of 11.4 ± 2 Oe (Fig. 4), while the conventional FMR line of the same film at the same frequency is ≈ 120 ± 15 Oe wide (Fig. 2(a)). A response set by the film's susceptibility should be at least as wide as its FMR line; [C-001] reports SAW-FMR linewidths "very similar to those from waveguide FMR". Tracking of the feature along the Kittel curve across frequency is also not shown (Fig. 3(a) is a 3D perspective). The feature's position supports a connection with FMR; that it is the FMR response is not shown. Field position and width vs frequency, against H_res(f) and ΔH(f), would settle it.

## 4. Minor and cosmetic points

- C-01: ΔS21 is described as a logarithm of a linear difference, which cannot give the 0 dB "no change" baselines of Fig. 4; S21 is plotted in positive dB (to +16 dB) with no stated reference, although a passive delay line has S21 ≤ 0 dB.
- A-03: λ = 16 µm with the harmonic spacing of Fig. 1(b) (f₁ ≈ 0.32 GHz) implies ≈ 5.1 km/s, ≈ 30 % above the Rayleigh velocity on this cut (3912 m/s, [C-001]); w, g or λ is probably misstated (f₁ with λ = 12 µm gives 3840 m/s). No conclusion uses λ (rated Minor in Phase 7).
- A-04: the stated delay-line length, film length and film–IDT separation are mutually inconsistent.
- A-02, B-03: improved crystallinity and a "relatively narrow" linewidth are asserted without structural data, a linewidth value or a benchmark.
- A-07: the field angle θ is never given, so "this geometry maximizes the dynamic magnetoelastic interaction" cannot be checked.
- B-02: the Lorentzian fit the Fig. 2(a) caption describes is not shown; no fit values are given.
- B-05: 4πM_eff = 6900 G comes with γ fixed and no uncertainty (a 10 % change in γ moves it by ≈ 20 %); of the references cited for it, [28] concerns permalloy [C-008].
- B-07 (Cosmetic): Fig. 2(b)'s vertical axis is labelled "FMR Signal (a.u.)" but shows frequency in GHz.
- E-07: field control of SAW transmission via FMR is not a new strategy ([C-003], [C-001]).
- F-01: spin pumping and phonon pumping increase damping ([C-005], [C-006]); the paper says spin pumping "reduces damping".
- Reference list: [16] and [17] are the same paper, as are [23] and [29]; several references are cited for statements their titles do not concern (e.g. [20] for the Einstein–de Haas effect, [26], an elastic-moduli study of a high-entropy alloy, for spin-current–phonon interconversion; judged from titles and records only); [8], [11], [23], [25] have errors in names, volume or title; "[1-12]" is cited for the definition P = 10^(dB/10).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given (the intake question was not asked because the run was automated).

## 6. References

- [12] Zhao et al. 2020 (full text): reports the same phenomenon in Ni/LiNbO3; it does not support the statement it is cited for (spin pumping in paramagnetic/ferromagnetic heterostructures) and it contradicts the priority claim. It also supplies the Rayleigh velocity (3912 m/s) and the linewidth benchmark used here.
- [1] Weiler et al. 2011 (full text) and [2] Dreher et al. 2012 (full text, arXiv version): support the background use; both treat SAW-FMR as resonant absorption and give the standard practices (gating, same-device normalization, orientation fingerprint) the paper does not follow. [2] carries an erratum (Phys. Rev. B 98, 099901 (2018)) whose content was not read.
- [4] Gowtham et al. 2016 (abstract): supports its background use.
- [13] Kapelrud & Brataas 2013 (full text) and [14] Streib et al. 2018 (abstract): contradict the statement that spin pumping reduces damping. [13] has a Publisher's Note (record only).
- [28] Mosendz et al. 2010 (abstract): concerns permalloy; does not support a Co-film M_eff value.
- Not read: [15], [16]/[17], [27], [30] and the low-priority background references (records checked only).

## 7. Methods

- Device design (Topic 1): substrate choice is sound; the wavelength, harmonic frequencies and dimensions are mutually inconsistent.
- Time gating (Topic 2): the stated gate does not match the acoustic transit; no time-domain data.
- Normalization (Topic 3): ΔS21 is ill-defined and cross-device; raw maps of both devices are usefully shown beside it.
- Controls (Topic 4): the bare-substrate null is sound for the substrate; no angle dependence, θ not stated.
- Conventional FMR (Topic 5): Kittel description sound; fit details, linewidth and uncertainties missing; γ fixed.
- FMR–SAW consistency (Topic 6): positions agree at 3.52 GHz; widths differ tenfold; 7th/9th Kittel points scanned without features.
- Replication (Topic 7): one device each, one sweep per harmonic; low baseline noise.
- Availability (Topic 8): data on request only.

## 8. What would settle the open questions

1. **(Resolves I-1 and part of I-6.)** The resonance fields the authors computed for each harmonic, and field sweeps through each Kittel point at the 7th, 9th and 11th harmonics (and at several frequencies within the 11th passband), with the field position and width of any feature compared with H_res(f) and ΔH(f).
2. **(Resolves I-4.)** The time-domain S21 with the prompt crosstalk, the acoustic pulse and the gate marked; the measured fundamental frequency and velocity; the device dimensions.
3. **(Resolves I-5.)** The ΔS21 peak height vs field angle θ, compared with the magnetoelastic driving-field symmetry, and a field-reversal sweep.
4. **(Resolves I-2.)** A discussion of Zhao et al. 2020 [12] stating what the present work adds.
5. **(Resolves I-3.)** A line-shape model giving the sign, height and width of the feature, and, for any magnon-to-phonon claim, a measurement with magnons driven independently and absolute acoustic powers.
6. The exact definition of ΔS21 and the S21 reference level, with a same-device normalization S21(H)/S21(H_off) (C-01).

The smallest set that would resolve the Critical findings: items 1, 4 and 5.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: first experimental observation | contradicted |
| E-03: SAWs excite Co magnetization dynamics via magnetoelastic coupling | established in part |
| C-06: localized enhancement of the transmitted acoustic signal at FMR | established in part |
| D-04: 11th-harmonic peak at the Kittel field | established |
| E-04: enhancement exclusively at the Kittel condition; fingerprint of coupling | established in part |
| E-05: bilayer vs substrate shows origin solely in phonon–precession interaction | established in part |
| E-09: only the harmonic satisfying the FMR condition shows enhancement | contradicted |
| E-06: efficient magnon-to-phonon energy transfer | not established |
| E-08: resonant magnon pumping is the mechanism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Co film preparation | 1 | Supported | — | High |
| A-02 | 600 K deposition improves quality and narrows the linewidth | 1 | Unsupported | Minor | High |
| A-03 | λ_SAW = 16 µm | 1 | Contradicted | Minor | Medium |
| A-04 | Delay-line geometry | 1 | Contradicted | Minor | High |
| A-05 | Time gate isolates the acoustic signal | 1 | Contradicted | Major | High |
| A-06 | Odd-order harmonics in Fig. 1(b) | 1 | Supported | — | High |
| A-07 | The geometry maximizes the magnetoelastic interaction | 1 | Unsupported | Minor | High |
| B-01 | Single FMR line | 1 | Supported | — | Medium |
| B-02 | Resonance field from a Lorentzian fit | 1 | Partially Supported | Minor | High |
| B-03 | Narrow linewidth confirms film quality | 1 | Unsupported | Minor | High |
| B-04 | Kittel equation describes the data | 1 | Supported | — | High |
| B-05 | 4πM_eff = 6900 G | 1 | Partially Supported | Minor | Medium |
| B-06 | Uniform precessional mode | 1 | Supported | — | Medium |
| B-07 | Fig. 2(b) labelling | 1 | Partially Supported | Cosmetic | High |
| C-01 | Construction of ΔS21 | 1 | Contradicted | Minor | High |
| C-02 | Field-dependent modulation in the Co device | 2 | Supported | — | Medium |
| C-03 | Kittel agreement shows association with resonant magnetization dynamics | 2 | Partially Supported | Major | Medium |
| C-04 | No field dependence in the bare substrate | 1 | Supported | — | High |
| C-05 | The effect requires the ferromagnetic layer | 1 | Supported | — | Medium |
| C-06 | Localized enhancement at the FMR condition | 2 | Partially Supported | Major | Medium |
| C-07 | Precessing magnetization returns energy to the SAW | 3 | Unsupported | Major | Medium |
| C-08 | Comparison of Figs. 3(a) and 3(b) excludes artifacts and crosstalk | 2 | Unsupported | Major | High |
| C-09 | Localization would not be expected from electromagnetic coupling | 2 | Partially Supported | Major | Medium |
| D-01 | No feature at the 7th and 9th harmonics | 1 | Supported | — | High |
| D-02 | The 7th (and 9th) harmonic frequency does not satisfy the FMR condition | 2 | Contradicted | Critical | High |
| D-03 | Only the 11th harmonic intersects the resonance curve within the field window | 2 | Contradicted | Critical | High |
| D-04 | 11th-harmonic peak at the Kittel field | 2 | Supported | — | High |
| D-05 | Not a trivial field dependence | 1 | Supported | — | Medium |
| D-06 | Enhancement requires both the acoustic and the FMR condition | 2 | Partially Supported | Major | Medium |
| E-01 | First experimental observation | 3 | Contradicted | Critical | High |
| E-02 | The effect "remains elusive" | 2 | Contradicted | Major | High |
| E-03 | SAWs excite magnetization dynamics in Co through magnetoelastic coupling | 2 | Partially Supported | Major | Medium |
| E-04 | Exclusively at the Kittel condition; a fingerprint of magnon–phonon coupling | 2 | Partially Supported | Major | High |
| E-05 | The comparison shows the enhancement originates solely from phonon–precession interaction | 2 | Partially Supported | Major | High |
| E-06 | An efficient mechanism for transferring energy from magnons to phonons | 3 | Unsupported | Critical | High |
| E-07 | A new strategy for active control of acoustic transport | 2 | Partially Supported | Minor | Medium |
| E-08 | Resonant magnon pumping identified as the mechanism | 3 | Partially Supported | Major | High |
| E-09 | Only the harmonic satisfying the FMR condition produces an enhancement | 2 | Contradicted | Critical | High |
| F-01 | Spin pumping reduces damping | 1 | Contradicted | Minor | High |
| F-02 | Phonon-induced FMR | 1 | Supported | — | Medium |

Counts: 12 Supported, 12 Partially Supported, 6 Unsupported, 10 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao et al., Phonon transport controlled by ferromagnetic resonance, Phys. Rev. Applied 13, 054032 (2020); arXiv:1910.08148 | full_text | corrected |
| C-002 | Dreher et al., Surface acoustic wave driven ferromagnetic resonance in nickel thin films: theory and experiment, Phys. Rev. B 86, 134415 (2012); arXiv:1208.0001 | full_text | confirmed |
| C-003 | Weiler et al., Elastically driven ferromagnetic resonance in nickel thin films, Phys. Rev. Lett. 106, 117601 (2011); arXiv:1009.5798 | full_text | confirmed |
| C-004 | Gowtham et al., Mechanical back-action of a spin-wave resonance in a magnetoelastic thin film on a surface acoustic wave, Phys. Rev. B 94, 014436 (2016); arXiv:1605.09475 | abstract | confirmed |
| C-005 | Kapelrud & Brataas, Spin pumping and enhanced Gilbert damping in thin magnetic insulator films, Phys. Rev. Lett. 111, 097602 (2013); arXiv:1303.4922 | full_text | confirmed |
| C-006 | Streib, Keshtgar & Bauer, Damping of magnetization dynamics by phonon pumping, Phys. Rev. Lett. 121, 027202 (2018); arXiv:1804.07080 | abstract | confirmed |
| C-008 | Mosendz et al., Quantifying spin Hall angles from spin pumping: experiments and theory, Phys. Rev. Lett. 104, 046601 (2010); arXiv:0911.2725 | abstract | confirmed |
| C-009 | Erratum to Dreher et al., Phys. Rev. B 98, 099901 (2018) | metadata | unverified |
| C-010 | Publisher's Note on Kapelrud & Brataas, Phys. Rev. Lett. 111, 119902 (2013) | metadata | unverified |

(C-007 was not assigned. C-001 is corrected: one sentence of the review, in the E-06 block, had misdescribed its model; see `07_verification.md`.)

## Appendix C: Limits of this review

- No supplementary material exists; no raw data are available ("on reasonable request"), so the time-domain response, the gate and the ΔS21 construction could not be checked directly.
- Values were read from figure images; Fig. 3 is a 3D perspective that allows only coarse readings (± 20 Oe, ± 0.05 GHz). Fig. 4 and Fig. 2(a) readings are given with their uncertainties.
- The erratum to ref. [2] (Phys. Rev. B 98, 099901; C-009) was seen as a record only; the arXiv text of [2] predates it. The Publisher's Note on ref. [13] (C-010) was seen as a record only; the publisher's pages for both returned 403 in Phase 7. No verdict rests on either.
- References [15], [16]/[17], [27], [30] and the low-priority background references were checked as bibliographic records only; remarks on their relevance rest on titles.
- Whether the observation is the first for Co films specifically was not searched.
- The energy-conservation argument in C-07 and E-06 is the reviewer's reasoning about a passive, SAW-driven system, not a quotation from a source.
