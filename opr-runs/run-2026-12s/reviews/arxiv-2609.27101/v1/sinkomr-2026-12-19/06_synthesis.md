# Review of "Resonantly Enhanced Phonon Transport by Magnon Pumping in a Ferromagnetic/Piezoelectric Bilayer"

| | |
|---|---|
| Paper | arXiv:2609.27101, version v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-18); no ancillary files |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: five outside sources were read in full (C-001 to C-005) and eight were checked at record level only (C-006 to C-013); statements that rest on the latter are marked unverified below.

## 1. Summary

The paper reports one Co/LiNbO3 SAW delay-line device in which the gated transmission S21 at the 11th harmonic (3.52 GHz) rises by about 3.8 dB in a narrow window around 220 Oe, the field at which an independent FMR measurement on the Co film puts the film's resonance; a bare substrate shows no such feature, and the 7th and 9th harmonics show none. The authors conclude that magnon pumping enhances phonon transport, by an efficient magnon-to-phonon energy transfer, for the first time. What holds is the observation itself: a localised rise at 3.52 GHz, centred within about 3 Oe of the Kittel field, absent on the bare substrate. The interpretation does not hold as written. The harmonic-selectivity test is contradicted by the paper's own Kittel formula (I-1); no energy transfer or efficiency is measured (I-2); the device's stated gate and geometry do not agree with its acoustic delay (and its stated wavelength does not agree with its harmonic spectrum), so the gated signal is not shown to be acoustic (I-3); the feature is about ten times narrower than the film's FMR line and no angular dependence is shown, so its identification with SAW-driven FMR is not established (I-4); and the priority claim is contradicted by the paper's own reference [12] (I-5). The most important single reason is I-1 together with I-4: the one control that could tie the feature to the resonance fails on the paper's own numbers.

**In plain language.** The authors sent sound waves along a crystal coated with a cobalt film and saw the transmitted signal rise slightly when a magnetic field matched the film's natural magnetic resonance, but only for one of the three sound frequencies they tried. They say this shows magnetic waves pumping energy into sound. But the other two frequencies should also have matched, by the authors' own formula, and did not show the effect; the bump is about ten times narrower than the film's own resonance; the time window used to pick out the sound signal does not fit the device's size; and a similar increase had already been reported by others. The data show an interesting feature, not yet an explained effect.

## 2. What the paper establishes

- A localised gated-S21 peak of 3.8 ± 0.2 dB at 220 ± 3 Oe on the 11th harmonic of one Co/LiNbO3 device, with width about 8-12 Oe (C-05, Supported); it is within 3 Oe of the field that the paper's Kittel formula gives for the harmonic frequency (222 ± 2 Oe), and of the independently measured FMR field of 218 ± 6 Oe (Fig. 2a).
- The bare-substrate map is flat (C-02) and the 7th and 9th harmonic traces are flat at 0.0 ± 0.1 dB (C-04). A field-dependent modulation near resonance appears in the bilayer map (C-01).
- The Kittel formula with γ = 2.8 GHz/kOe and 4πMeff = 6900 G reproduces five conventional FMR points between 3.5 and 8 GHz to within about 0.12 GHz (B-02, in part), and the paper's reference field at 3.52 GHz is one of its own measured points (Fig. 2a, 2b), not an extrapolation.
- Methods that are sound in concept: an independent FMR measurement as the position reference; a film-free reference device; several harmonics scanned over windows around their predicted fields (the design is good even though its reading is contradicted); conversion to linear units before subtraction (A-06, stated).

## 3. Main problems

### 3.1 Critical

#### I-1: The harmonic-selectivity test is contradicted by the paper's own Kittel formula (D-05, D-06)

The abstract says that "only the harmonic satisfying the FMR condition produces a measurable enhancement", and p. 9 that "only the eleventh harmonic intersects the resonance curve, whereas the lower-order harmonics remain outside". The Kittel formula of p. 5 with the paper's parameters gives resonance fields of 92, 150 and 222 Oe for the 7th (2.25 GHz), 9th (2.88 GHz) and 11th (3.52 GHz) harmonics, the frequencies read from Fig. 1b. The three windows of Fig. 4 (about 30-120, 120-200 and 170-290 Oe) each contain the respective field, and the arrows drawn in Fig. 4 stand at 92, 150 and 220 Oe. The paper itself says (p. 8) that these harmonics were chosen because the dispersion of Fig. 2b "predicts distinct resonance conditions" for them, and the curve it draws in Fig. 2b reaches zero field, passing 2.25 GHz at 92 Oe and 2.89 GHz at 150 Oe. So all three harmonics meet the paper's FMR condition and one shows a peak; the null at the other two is a failure of the resonance condition to predict an effect, not a confirmation. The reading that the 7th and 9th are not valid tests (the Kittel curve was measured only down to 3.5 GHz, the film may be unsaturated at 92-150 Oe; the paper makes neither argument) removes the control altogether; either way the selectivity is not shown. This leaves the one observation (11th harmonic peak) without a resonance-specific control. What would resolve it: FMR down to about 2 GHz, an in-plane M(H) loop at the SAW geometry, and a frequency series on the dispersion. The calculation is in the Phase 3 file for group D.

#### I-2: No energy transfer, efficiency or magnon source is shown; the significance claims depend on it (D-07, E-03)

The abstract's "efficient mechanism for transferring energy from magnons to propagating phonons" and the conclusion's "direct experimental evidence of an efficient magnon-to-phonon energy conversion process" rest on one measured quantity, a gated S21 difference. There is no power balance, no estimate of the magnon energy or of the efficiency, and no source of magnons other than the SAW itself, so "magnon pumping" has no pump. The reference theory (C-002, C-003) gives absorption and phase shift of the transmitted wave from SAW-driven FMR, with absorbed power equal to power dissipated; a measured rise of 3.8 dB over a film-free reference (a factor 2.4 in power if ΔS21 is a power ratio; its definition is not given, A-06), with zero extra loss from the film off resonance, has no accounting. Reference [12] (C-001) also finds increases, and models them within a theory of attenuation and generation tied to the line shape; it does not claim a net gain from magnons either. "A new paradigm" (E-03) depends on D-07 and on the priority claim (I-5). What would resolve it: a calculation of the expected ΔS21 from measured magnetoelastic constants and damping, and a power balance for the device.

### 3.2 Major

#### I-3: The gated signal is not shown to be acoustic: gate and geometry disagree with the acoustic delay (A-05, D-08)

The gate is centred at 145 ns with a 45 ns width (p. 3). For a 4.2 mm line the acoustic delay is 4.2 mm / 5.13 km/s = 819 ns at the velocity implied by the harmonics, and 4.2 mm / 3.9 km/s = 1.07 μs at a Rayleigh velocity; even the 2.2 mm left by the stated film and gap sizes needs 429 ns. The upper gate edge, 167.5 ns, is a path of 0.86 mm (0.97 mm if the 45 ns is a half-width), less than the stated 1 mm from IDT to film. The reference [12] (C-001) used the same gate values on a 438 μm line (112 ns). The harmonics of Fig. 1b sit at n × 0.3205 GHz, which for λ = 16 μm is 5.13 km/s, against 3.91 km/s for Rayleigh waves on this cut in C-001 (A-03, Minor, in section 4: the velocity mismatch does not change the delay problem, since any velocity from 3.9 to 5.1 km/s gives 0.43-1.07 μs), and the film, line and gap sizes (4 mm, 4.2 mm, 1 mm) cannot all hold (A-02, Minor, in section 4). Because the control, the bare substrate, has no film, it cannot exclude crosstalk that passes through the Co; the paper's defence against crosstalk is the gate (D-08). If the gate is as written, nothing acoustic is isolated; an undisclosed time offset or typographical error would remove the problem. What would resolve it: the ungated time-domain trace with the gate marked, and the measured velocity.

#### I-4: The feature is not shown to be SAW-driven FMR (D-01, D-02, D-03, D-04)

The evidence that the peak is a resonance of the Co magnetization is one coincidence of position at one frequency (within 3 Oe over a 120 Oe window, a chance level of about 5% if uniformly random). Against it: the feature is about 8-12 Oe wide and the film's FMR line at the same frequency about 120 ± 15 Oe, a ratio of about 10, whereas the SAW-transmission features in C-001 are about 1.7 times broader than the waveguide FMR; no angular dependence is shown (the angle θ is not even stated), whereas C-001 shows that its dips and peaks vanish at θ = 90° where the driving field is zero, and C-002 fits SAW-FMR over three field planes; the bare control cannot separate Co-mediated alternatives (direct electromagnetic coupling, loading changes); "exclusively" and "solely" need an extended field-frequency map and a Co-present control. What holds is the narrower statement that a 3.8 dB peak coincides with the Kittel field at 3.52 GHz in the Co device and not in the bare device. What would resolve it: field-angle series including the null angle, linewidths of the SAW feature and of the FMR at several frequencies on the same device, and a thickness or non-magnetic-metal control.

#### I-5: The priority claim is contradicted by the paper's own reference list (E-01, E-02)

"first experimental observation" and "has not yet been experimentally established" are contradicted by [12] (C-001), which reports "the SAW transmission intensity increases near the FMR field" along with dips at the FMR field, in Ni/LiNbO3 delay lines, with angular dependence (peaks near the FMR field in the as-grown device and above it in the annealed one; colour maps at the 5th, 7th and 11th harmonics). [2] and [4] (C-002, C-003) treat the effect of SAW-driven FMR on transmitted SAW power and phase. [12] is cited in the paper for a different statement (p. 1). I did not search for earlier Co/LiNbO3 work, so a first for Co is not assessed. What would resolve it: placing the result relative to [2], [4] and [12], and removing "first".

## 4. Minor and cosmetic points

- A-02: the film (4 × 4 mm²), the delay line (4.2 mm) and the "approximately 1 mm" gaps cannot all hold (6 mm needed); Fig. 1a labels 4.2 mm under the film. Contradicted, Minor.
- A-03: the stated 16 μm wavelength with the harmonics of Fig. 1b (n × 0.3205 GHz) implies 5.13 km/s, 31% above the 3.91 km/s of Rayleigh waves on this cut in C-001; no result uses λ, so the finding is a correction. Contradicted, Minor.
- A-06: ΔS21 in dB is not defined; the baseline is at 0 dB with symmetric scatter (the form a ratio in dB gives, not a logarithm of a difference); the peak is about 1.8-3 dB in Fig. 3 and 3.8 dB in Fig. 4; Fig. 1b gives 7.7 dB for the 11th harmonic and Fig. 3 about 10.4 dB. S21 is plotted as positive dB without a reference level.
- B-01 to B-05: the FMR data are a single noisy spectrum and five points with no uncertainties; "relatively narrow linewidth", "uniform precessional mode" and "homogeneous magnetic response" are not tested at 120 Oe linewidth; 4πMeff = 6900 G is cited to [27-30] but [28] (permalloy) and [29] (IrMn3/Pt) do not measure Co (C-004, C-005), [27] and [30] were not opened, and the value is below half the usual Co saturation (unverified recollection); Fig. 2b's y-axis reads "FMR Signal (a. u.)" and should read frequency; no data below 3.5 GHz although two harmonics lie there.
- C-05: the 11th-harmonic trace of Fig. 4 is far smoother (scatter below 0.01 dB away from the peak) than the 7th and 9th traces (about ±0.05 dB); the paper does not say whether it is smoothed, averaged or a fit, which matters for the peak width. Verdict unchanged.
- C-03: Fig. 3 is a 3D surface without a colour scale; positions and amplitudes cannot be read to better than about ±15 Oe and ±0.7 dB.
- E-04: the application statement for quantum acoustics is untested.
- Reference list: [16] and [17], and [23] and [29], are identical entries; [23]/[29] carry volume "1" (record: volume 10); [25]'s title reads "thin Ni films" (record: "thick"); several citations carry statements on subjects not matching their record titles ([20], [21], [22], [26], [27]: C-008 to C-011, C-006; record level only, unverified).
- No text addressed to a reviewer or an AI system was found in the paper.

## 5. Concerns raised at intake

None (standard review; the intake question was not asked because the run is automated).

## 6. References

- [12] Zhao et al. (C-001, read in full): contradicts the priority claims (E-01, E-02); shows the same device class, a gate of 145/45 ns on a 438 μm line, a Rayleigh velocity of 3912 m/s at λ = 12 μm and the angular dependence missing here.
- [2] Dreher et al. (C-002, full): supports SAW-driven FMR in general, with absorption and orientation dependence; an erratum exists (not read).
- [4] Gowtham et al. (C-003, full): supports attenuation by FMR with energy conservation.
- [28] Mosendz et al. (C-004, full) and [23]/[29] Silva et al. (C-005, full): do not report 4πMeff of Co, though cited for it.
- [27] McCurrie (C-006) and [30] Hoffmann (C-007): could not be opened (paywalled; metadata only).
- Other statements in the paper rest on references whose record titles do not match (C-008 to C-013, not opened).

## 7. Methods

Six topics (Phase 5): (1) delay-line geometry, harmonics and gate: gap (I-3); (2) reference device and differential processing: sound in concept, gap in definition and baseline (A-06, D-04); (3) conventional FMR: sound at 3.52 GHz, gaps in uncertainties, provenance and low-frequency coverage; (4) consistency between techniques: position agrees, widths and harmonics do not (I-1, I-4); (5) statistics: one device, one sweep, flat-part noise about ±0.05 dB is small against the 3.8 dB peak; (6) availability: "on reasonable request". No verdict changed in Phase 5.

## 8. What would settle the open questions

1. The ungated time-domain trace with the gate drawn, the acoustic arrival time and the measured velocity; a dimensioned drawing of the device (settles I-3).
2. FMR on the same film from about 2 GHz to 8 GHz with linewidths and uncertainties, an in-plane M(H) loop, and the 7th and 9th harmonic data placed on the measured dispersion (settles I-1).
3. S21 versus field at several angles θ including the null angle of the magnetoelastic driving field, and the SAW-feature and FMR widths measured on the same device at several frequencies (settles I-4, and the narrowest set that resolves the Critical findings together with item 2).
4. A calculation of the expected ΔS21 from measured magnetoelastic constants and damping, and a power balance (SAW in, transmitted, absorbed), with a Co-present control (non-magnetic metal film of equal thickness) (settles I-2, I-4).
5. Raw S21 of both devices, a definition of ΔS21, repeats and more than one device (settles A-06 and replication).
6. Placing the work relative to [2], [4] and [12] (settles I-5).

The smallest set for the Critical findings is items 2 and 4 (I-1 and I-2); item 1 decides whether any of it is acoustic.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: SAWs resonantly excite magnetization dynamics in the Co film | established in part (compatible with SAW-driven FMR at one frequency; not demonstrated) |
| D-02: enhancement occurs exclusively at the Kittel condition | established in part (one peak at the Kittel field; "exclusively" untested) |
| D-03: a direct fingerprint of resonant magnon-phonon coupling | established in part (position coincidence at one frequency; width is 10 times narrower than FMR) |
| D-04: the bare-substrate comparison shows origin solely in phonon-magnetization interaction | established in part (the feature needs the Co device; "solely" not shown) |
| D-05: only the harmonic satisfying FMR produces an enhancement | contradicted |
| D-07: an efficient magnon-to-phonon energy-transfer mechanism is established | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Co film deposition conditions | 1 | Supported | none | Medium |
| A-02 | Delay line 4.2 mm, film centred, 1 mm gaps | 1 | Contradicted | Minor | Medium |
| A-03 | Effective wavelength 16 μm | 1 | Contradicted | Minor | Medium |
| A-04 | 128° Y-X LiNbO3 for Rayleigh waves | 1 | Supported | none | Medium |
| A-05 | 145 ns gate isolates the acoustic signal | 2 | Contradicted | Major | Medium |
| A-06 | Linear subtraction gives ΔS21 | 1 | Partially Supported | Minor | Medium |
| B-01 | Single resonance, homogeneous response | 1 | Partially Supported | Minor | Medium |
| B-02 | Kittel fit, γ fixed, 4πMeff = 6900 G | 1 | Partially Supported | Minor | Medium |
| B-03 | Uniform mode confirmed | 1 | Partially Supported | Minor | Medium |
| B-04 | Narrow linewidth, good film quality | 1 | Unsupported | Minor | Medium |
| B-05 | Kittel dispersion is the reference for the SAW | 2 | Partially Supported | Minor | Medium |
| C-01 | Field-dependent modulation in the bilayer | 1 | Supported | none | Medium |
| C-02 | No field dependence on the bare substrate | 1 | Supported | none | Medium |
| C-03 | Localised enhancement in Fig. 3c | 2 | Partially Supported | Minor | Medium |
| C-04 | 7th and 9th harmonics flat | 1 | Supported | none | Medium |
| C-05 | 11th harmonic peak at the Kittel field | 2 | Supported | none | Medium |
| D-01 | SAWs resonantly excite magnetization dynamics | 2 | Partially Supported | Major | Medium |
| D-02 | Enhancement exclusively at the Kittel condition | 3 | Partially Supported | Major | Medium |
| D-03 | Direct fingerprint of magnon-phonon coupling | 3 | Partially Supported | Major | Medium |
| D-04 | Bilayer-bare comparison shows a sole origin | 3 | Partially Supported | Major | Medium |
| D-05 | Only the FMR-satisfying harmonic gives enhancement | 2 | Contradicted | Critical | Medium |
| D-06 | Only the 11th harmonic intersects the resonance curve | 2 | Contradicted | Critical | Medium |
| D-07 | Efficient energy transfer from magnons to phonons | 3 | Unsupported | Critical | Medium |
| D-08 | Comparison excludes artifacts and crosstalk | 2 | Unsupported | Major | Medium |
| E-01 | First experimental observation | 3 | Contradicted | Major | Medium |
| E-02 | Not yet experimentally established | 2 | Contradicted | Major | High |
| E-03 | A new paradigm | 3 | Unsupported | Major | Medium |
| E-04 | May enable quantum acoustic functionalities | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao et al., Phonon transport controlled by ferromagnetic resonance, Phys. Rev. Applied 13, 054032 (2020) (arXiv:1910.08148) | full_text | confirmed |
| C-002 | Dreher et al., Surface acoustic wave driven ferromagnetic resonance in nickel thin films: Theory and experiment, Phys. Rev. B 86, 134415 (2012) (arXiv:1208.0001) | full_text | confirmed |
| C-003 | Gowtham et al., Mechanical back-action of a spin-wave resonance in a magnetoelastic thin film on a surface acoustic wave, Phys. Rev. B 94, 014436 (2016) (arXiv:1605.09475) | full_text | confirmed |
| C-004 | Mosendz et al., Quantifying spin Hall angles from spin pumping, Phys. Rev. Lett. 104, 046601 (2010) (arXiv:0911.2725) | full_text | confirmed |
| C-005 | Silva et al., Experimental observation of a magnetic interfacial effect, Adv. Mater. Interfaces (2023) (arXiv:2211.08130) | full_text | confirmed |
| C-006 | McCurrie, Permanent magnet properties of platinum-cobalt alloys, Nature 216, 149 (1967) | metadata | unverified |
| C-007 | Hoffmann, Spin Hall effects in metals, IEEE Trans. Magn. 49, 5172 (2013) | metadata | unverified |
| C-008 | Mendes et al., Rashba-Edelstein magnetoresistance in two-dimensional materials at room temperature, Phys. Rev. B 104, 014408 (2021) | metadata | unverified |
| C-009 | Holanda et al., Spin-to-charge conversion and interface-induced spin Hall magnetoresistance in YIG/metallic bilayers, J. Phys.: Condens. Matter 33, 435803 (2021) | metadata | unverified |
| C-010 | Arana et al., Unraveling intricate properties of exchange-coupled bilayers, Phys. Rev. B 102, 104405 (2020) | metadata | unverified |
| C-011 | Laplanche et al., Elastic moduli and thermal expansion coefficients of medium-entropy subsystems of the CrMnFeCoNi high-entropy alloy, J. Alloys Compd. 746, 244 (2018) | metadata | unverified |
| C-012 | Cunha et al., Nonlinear dynamics of three-magnon process driven by ferromagnetic resonance in YIG, Appl. Phys. Lett. 106, 192403 (2015) | metadata | unverified |
| C-013 | Holanda et al., Effective surface anisotropy in polycrystalline ferromagnetic nanowires, J. Alloys Compd. 617, 639 (2014) | metadata | unverified |

## Appendix C: Limits of this review

- The figures are low-resolution bitmaps (190-230 ppi); values read from them carry the stated uncertainties, and the 3D surfaces of Fig. 3 cannot be read better than about ±15 Oe, ±0.05 GHz and ±0.7 dB.
- The prior-work papers C-001 to C-003 were read in their arXiv versions, not in the published versions; the erratum to [2] was not read.
- References [27] and [30] were not opened, nor those cited as C-008 to C-013; statements about them rest on record titles only.
- The saturation magnetization of Co and the Rayleigh velocity of 128° Y-X LiNbO3 other than as given in C-001 are not verified in this run; the 4πMeff plausibility remark rests on recollection and is Minor.
- No earlier SAW work on Co/LiNbO3 was searched for; a first for Co is not assessed.
- The paper has no supplementary material, no data and no code; the raw S21 traces, the time-domain response and the device drawing, which would settle I-3, are not available.
