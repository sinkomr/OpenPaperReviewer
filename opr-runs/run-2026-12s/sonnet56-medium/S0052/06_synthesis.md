# Review of "Resonantly Enhanced Phonon Transport by Magnon Pumping in a Ferromagnetic/Piezoelectric Bilayer"

| | |
|---|---|
| Paper | arXiv:2609.27101v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a 60 nm Co film on a 128° Y-cut LiNbO3 delay line raises SAW transmission at one harmonic (3.52 GHz) near the film's ferromagnetic resonance field, and reads this as magnons pumping energy into phonons. The reference FMR data and a plotted 3.8 dB feature near 220 Oe are the parts that stand as observations. The interpretation is not established. The stated 145 ns time gate cannot contain a wave that crosses at least 4 mm (it would arrive near 1 µs), so the data as described are not shown to be acoustic. The paper's own Kittel fit puts the 7th and 9th harmonic resonances at about 92 and 151 Oe, inside their sweeps, where nothing is seen, which is the reverse of the stated selectivity. No source of the extra transmitted energy is identified, and similar peaks were reported earlier in Ni/LiNbO3 (ref. [12]).

**In plain language.** The authors say a magnetic film can boost a sound wave running along a chip. The timing window they describe would not catch the sound wave at all. Two of their "nothing should happen" tests are cases where, by their own formula, something should have happened. The claim is therefore not yet shown.

## 2. What the paper establishes

- Fig. 2 shows an FMR dip near 220 Oe at 3.52 GHz (B-01), and the plotted resonance points follow a Kittel curve with the stated parameters (B-04, B-07).
- A bare LiNbO3 device shows no field dependence at the plotted scale (C-03), while the plotted Co device data show a field-dependent excess near 220 Oe (C-01, C-06).
- The 7th and 9th traces are flat (C-05).
- Using a bare substrate and several harmonics as controls is a sound design.

## 3. Main problems

### 3.1 Critical

#### I-1: The measured signal is not shown to be the SAW (A-05, A-01, D-04)

The gate is 122.5 to 167.5 ns. A Rayleigh wave at 3978 m/s [C-004] takes 1.06 µs over 4.2 mm; reaching the gate would need 29 km/s. The same 145 ns / 45 ns values appear in ref. [12] for a 438 µm line, where the transit is about 112 ns [C-001]. Either the gate or the device description is wrong. Without an established acoustic origin, SAW excitation of the Co magnetization (A-01) and the coupling fingerprint (D-04) are not shown; no absorption, phase or angle dependence is given [C-002, C-003]. A time-domain plot of S21 with the gate, and the true IDT spacing, would resolve it.

#### I-2: The 7th and 9th harmonics do meet the resonance condition (C-07, C-08, D-03)

Solving f = 2.8 sqrt(H(H+6.9)) (GHz, kOe) gives 92 Oe for 2.25 GHz and 151 Oe for 2.89 GHz. Fig. 4 sweeps both and marks both fields with arrows. The text says these harmonics do not meet the condition and only the 11th does. The data therefore show resonance-matched cases with no enhancement, so selectivity by resonance is contradicted. The two fields lie below the lowest measured Kittel point (220 Oe), but the paper's statement rests on that same curve. An estimate of why coupling should vanish there, or repeat measurements, would be needed.

#### I-3: No mechanism for enhanced transmission is established (D-01, D-02, E-03)

Fig. 4 gives 0 dB off resonance and +3.8 dB (2.4 times the power) on resonance relative to a bare substrate. Magnetization driven only by the SAW can return at most what it took, so a gain over the bare line needs a pump or another explanation. Established SAW-FMR work sees attenuation [C-002, C-003]; ref. [12] reports small peaks and reads them as phonon generation [C-001], but against its own off-resonance level. A bare-substrate control cannot separate acoustic effects from electromagnetic feedthrough through a metallic magnetic film near FMR. No efficiency or power budget is measured (E-03). A calibrated S11/S21/phase balance, a θ sweep and a non-magnetic metal-film control would settle it.

#### I-4: Priority and gap statements conflict with ref. [12] (E-01, E-02)

Ref. [12] studies Ni/LiNbO3 SAW devices and states that transmission peaks near the FMR field indicate increased intensity, with both attenuation and amplification possible [C-001]. The paper cites it only for spin pumping. The statements that this is the first observation and that such evidence "remains elusive" do not stand as written.

### 3.2 Major

#### I-5: The data panels do not hang together (C-04, C-09)

Fig. 3c is flat where Fig. 4 has a 3.8 dB peak; Fig. 3a's bump (roughly 70 Oe wide) is much wider than Fig. 4's (about 10 Oe) (C-04). The Fig. 4 peak is about ten times narrower than the film's own FMR dip (about 115 Oe), whereas SAW-driven linewidths are reported as equal or larger [C-001, C-003]; narrowness therefore does not exclude artifacts (C-09). Raw arrays and line cuts would resolve this.

#### I-6: The geometry and the link to Kittel dispersion are under-specified (A-07, C-02)

θ is never given although coupling vanishes at 0° and 90° [C-002, C-003]. One maximum at one frequency agrees in field with Kittel; no dispersion is traced.

## 4. Minor and cosmetic points

- A-03: a 16 µm wavelength with a 0.32 GHz harmonic spacing implies 5.1 km/s against 3.98 km/s for this cut [C-004]; the frequencies would fit 12.4 µm.
- A-04: a 4 mm film with 1 mm on each side does not fit a 4.2 mm delay line.
- A-06: |S21| is positive in dB for a passive device, with no stated normalization.
- A-08: the stated linear-unit subtraction does not give 0 dB off resonance, and Fig. 3 values match a dB difference (or ratio).
- A-09: 3.52 GHz does resonate near 220 Oe, but so does every harmonic at some field, and "maximizing" is not tested.
- A-02: no comparison shows that hot deposition narrows the linewidth.
- B-02: no linewidth is given; "relatively narrow" is untested (about 115 Oe read from Fig. 2a).
- B-03: the caption's Lorentzian curve is not visible in Fig. 2a.
- B-04: Fig. 2b's y axis is labelled "FMR Signal (a. u.)" though it is frequency.
- B-05, B-06: 4πMeff = 6900 G is low for sputtered Co (4πMs ≈ 16.8 kG [C-005]) and its cited sources do not concern it; γ = 2.8 GHz/kOe is the free-electron value (Co: about 3.0 [C-005]).
- E-04, E-05, E-06: several citations do not match their sentences ([20], [21]-[23], [26]); [18] could not be read.
- References [16]/[17] and [23]/[29] are duplicates; [25] has "thin" for "thick" in its title; [2] has an erratum.

## 6. References

[12] contradicts the priority statements. [28] does not support a Co magnetization. [16], [27], [29], [30] could not be judged from what was reached. [1] supports the SAW-FMR background. Phase 4 files are in `04_references/`.

## 7. Methods

SAW delay line and gating: the gate, frequencies and dimensions conflict. Controls: bare substrate and extra harmonics are sound in design, but no θ sweep, phase or metal-film control, and the harmonic test fails. Processing: stated procedure and figures disagree. Reference FMR: usable resonance fields, but no fit curve, linewidth or magnetometry. Replication: one device, no error bars, data on request.

## 8. What would settle the open questions

Smallest set for the Critical findings: the first four.

1. Time-domain S21 with the gate window and the true IDT spacing (I-1).
2. Calibrated |S21| and phase against field at several θ, including 0° and 90°, at the 7th, 9th and 11th at their resonance fields (I-1, I-2).
3. A power balance with S11 and a non-magnetic metal-film control (I-3).
4. Discussion of the difference from ref. [12] (I-4).
5. Formula and raw arrays for Figs. 3 and 4; repeats on a second device (I-5).
6. IDT pitch and film dimensions from the mask (A-03, A-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: first observation | contradicted |
| A-01: SAW excites Co magnetization | not established |
| C-02: maximum follows Kittel curve | established in part |
| C-04: localized enhancement | established in part |
| D-01: magnetization returns energy to the SAW | not established |
| D-02: originates solely from precession | not established |
| D-03: only the FMR-matched harmonic responds | contradicted |
| D-04: fingerprint of magnon-phonon coupling | not established |
| E-03: efficient mechanism and strategy | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SAW excites Co magnetization | 2 | Unsupported | Critical | Medium |
| A-02 | Hot deposition narrows linewidth | 1 | Unsupported | Minor | High |
| A-03 | λ = 16 µm | 1 | Contradicted | Minor | Medium |
| A-04 | Delay-line geometry | 1 | Contradicted | Minor | High |
| A-05 | Gate isolates SAW | 2 | Contradicted | Critical | High |
| A-06 | Odd harmonics | 1 | Partially Supported | Minor | Medium |
| A-07 | Geometry maximizes coupling | 2 | Unsupported | Major | High |
| A-08 | Linear-unit subtraction | 2 | Contradicted | Minor | Medium |
| A-09 | 11th harmonic choice | 2 | Partially Supported | Minor | High |
| B-01 | Single FMR peak | 1 | Supported | none | Medium |
| B-02 | Narrow linewidth | 1 | Unsupported | Minor | High |
| B-03 | Lorentzian fit shown | 1 | Contradicted | Minor | High |
| B-04 | Kittel fit | 1 | Supported | none | Medium |
| B-05 | 4πMeff = 6900 G | 1 | Partially Supported | Minor | Medium |
| B-06 | γ fixed at 2.8 | 1 | Partially Supported | Minor | Medium |
| B-07 | Uniform mode | 1 | Supported | none | Medium |
| C-01 | Field-dependent modulation | 2 | Supported | none | Medium |
| C-02 | Maximum follows Kittel | 2 | Partially Supported | Major | Medium |
| C-03 | Bare substrate flat | 1 | Supported | none | Medium |
| C-04 | Localized enhancement | 3 | Partially Supported | Major | Medium |
| C-05 | 7th flat | 2 | Supported | none | Medium |
| C-06 | 11th peak at Kittel field | 2 | Supported | none | Medium |
| C-07 | 7th, 9th off resonance | 2 | Contradicted | Critical | High |
| C-08 | Only 11th intersects | 2 | Contradicted | Critical | High |
| C-09 | Localization excludes artifacts | 2 | Unsupported | Major | Medium |
| D-01 | Energy returned to SAW | 3 | Unsupported | Critical | Medium |
| D-02 | Sole origin is precession | 3 | Unsupported | Critical | Medium |
| D-03 | Frequency selectivity | 3 | Contradicted | Critical | High |
| D-04 | Fingerprint of coupling | 2 | Unsupported | Critical | Medium |
| E-01 | First observation | 3 | Contradicted | Critical | High |
| E-02 | Evidence elusive | 2 | Contradicted | Major | High |
| E-03 | Efficient mechanism | 3 | Unsupported | Critical | High |
| E-04 | Einstein-de Haas citation | 1 | Unsupported | Minor | Medium |
| E-05 | Interconversion citations | 1 | Partially Supported | Minor | Medium |
| E-06 | Transfer citation | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao et al. | full_text | confirmed |
| C-002 | Weiler et al. | full_text | confirmed |
| C-003 | Dreher et al. | full_text | confirmed |
| C-004 | Mueller et al. | full_text | confirmed |
| C-005 | Beaujour et al. | full_text | confirmed |
| C-006 | Cunha et al. | abstract | confirmed |
| C-007 | Mosendz et al. | full_text | confirmed |
| C-008 | Hoffmann | abstract | confirmed |
| C-009 | Silva et al. | abstract | confirmed |
| C-010 | McCurrie | metadata | unverified |
| C-011 | Mendes et al. | abstract | confirmed |
| C-012 | Holanda et al. | abstract | confirmed |
| C-013 | Arana et al. | abstract | confirmed |
| C-014 | Privorotskii et al. | abstract | confirmed |
| C-015 | Laplanche et al. | abstract | confirmed |
| C-016 | Holanda et al. | metadata | unverified |
| C-017 | Holanda et al. (ref. [24]) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; figure values were read from raster images (uncertainties in `00_extraction.md`); the 3D panels of Fig. 3 allow only coarse readings.
- Journal versions of sources were not opened where an arXiv version was read; C-010, C-016 and C-017 (ref. [24]) were not opened beyond their records.
- The Dreher erratum's content was not seen.
- The IDT harmonic-strength remark under A-06 is a flag only.
