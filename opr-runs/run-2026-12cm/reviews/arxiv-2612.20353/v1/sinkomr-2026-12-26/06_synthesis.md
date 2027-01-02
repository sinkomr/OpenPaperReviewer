# Review of "Continuous Cosserat Composites with Helical Fibers Rotate Acoustic Waves"

| | |
|---|---|
| Paper | arXiv:2612.20353v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that soft PDMS pillars holding a twisted carbon-nanotube yarn rotate the polarization of kHz shear motion, in opposite senses for left- and right-handed yarns, and keep doing so in water. The opposite rotation for the two hands is shown across several sample series and three replicates, and is the paper's firmest result. Several statements go further than the figures: rotation above 90° occurs only in one series (10 mm, left-handed, near 10–12 kHz), not across 2–20 kHz; the plain-PDMS control is not aligned at 20 kHz (its caption reports an instability there); no Cosserat model or continuum limit is used; and simulations give 5–9 times less rotation than measured for matched typical cases. The most important gap is that nobody varied the input polarization angle, so how much of each measured angle is chiral activity and how much is ordinary anisotropy or resonance of a slender pillar is not known.

**In plain language.** Twisted black fibres set in clear rubber make a sideways vibration turn as it travels, one way for a right twist and the other for a left twist. That part is well shown. How large the turn is, and why it is so much larger than the computer model predicts, is not settled. The headline range "more than 90 degrees from 2 to 20 kHz" is not what the graphs show.

## 2. What the paper establishes

- Twisted yarns of both hands were embedded in PDMS (B-01), and a stroboscopic DIC set-up resolves nanometre-scale motion with about 2 nm noise (B-02, C-02).
- Rotation reverses with yarn handedness (C-04) and grows with frequency on average (C-05).
- Magnitude increases with yarn diameter (E-04) and is consistent with proportionality to height (E-06).
- One sample rotates almost the same in air and water, within about 5° (F-01).
- The idealized simulation produces a mirror-symmetric rotation of ±6.3° at 16 kHz (D-03); classical elasticity keeps the two circular modes degenerate (A-04).

Raw input and output trajectories are shown, individual samples are plotted beside averages, and the simulation shortfall is stated openly in the text.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The stated range and size of rotation exceed the data (C-01, C-03)

"Exceeding 90° across 2–20 kHz" (abstract, p. 3) is not borne out. Only the 10 mm left-handed series in Fig. 4g passes 90° (≈ −115° at 10 kHz, ≈ −132° at 12 kHz; the series ends there). Right-handed counterparts reach ≈ 74°. No panel shows rotation data at 20 kHz; Figs. 2e and 4d stop at 16 kHz, and at 18 kHz the Fig. 2a output has no polarization axis. The p. 16 wording ("at certain frequencies", tall samples) is the accurate one. Angles past 90° also depend on unwrapping, which is not described. **Resolution:** state the maximum with its sample and frequency and the measured band.

#### I-2: The achiral control is not null at 20 kHz and leaves a gap where the effect is largest (C-06)

In Fig. S4 the 20 kHz output lies roughly 40° from vertical while the input is about 6°. The caption says the two stay aligned at all frequencies and also that the sample becomes unstable at 20 kHz; p. 8 and the conclusion report no rotation over the whole range without that reservation. The 8–10 kHz clouds are broad, and no control is shown at 12–18 kHz. The control has no yarn, so it does not test the effect of an off-centre stiff inclusion.

![Fig. S4 control panels at 10 and 20 kHz](figures/figS4_control_10_20kHz.png)

*Compare the red (output) cloud with the black (input) at 20 kHz. From Fig. S4 of Wu et al., arXiv:2612.20353v1; cropped to two panels.*

**Resolution:** straight-yarn and PDMS controls at every measured frequency, with α and uncertainty.

#### I-3: Attribution of the measured angle to chiral mode splitting is incomplete (D-01, D-05)

The model reproduces the sign and part of the size. At 16 kHz it gives 6.3° where the typical sample shows 45–49°; for 10 mm at 12 kHz, 15° against 74–132°. The single geometry test (trapezoidal section, an unmeasured geometry) oscillates around zero in the measured band and does not explain the shortfall. Linear birefringence from off-centre yarn or a non-square cut, and flexural resonances of a 1 × 1 mm cantilever, could set the magnitude; left and right samples differing by up to 1.8× is consistent with such a contribution (hypothesis). **Falsifier:** if α is unchanged when the input polarization is rotated relative to the sample, and the output stays linear, linear birefringence is not the source [C-001].

#### I-4: "Cosserat composite continuum" is not tested (A-02)

One yarn, 15–50% of the pillar width, is not a homogenized continuum, and both the data and the classical-elasticity model describe a chiral rod or waveguide. No micropolar constant is fitted or predicted. **Resolution:** many-inclusion samples showing cross-section-independent rotary power, or a micropolar fit with predictive tests.

#### I-5: Rotation at one stated geometry differs by about 2× between figures (E-03, E-07)

At the same stated geometry (500 µm, 10 mm, p ≈ 2 mm, 12 kHz) measured values are 36° (Fig. 4a, p = 2.3 mm) and 74° (Fig. 4g), and simulated values 37° (Fig. 4b, p = 2.2 mm; about 31° interpolated to 2.0 mm) and 15° (Fig. 4h). Magnitude control is therefore shown as trends, not as predictable values. **Resolution:** a table of every sample and simulation geometry; repeat batches; overlays at matched parameters.

## 4. Minor and cosmetic points

- A-01: acoustical activity exists in natural α-quartz [C-003], so lattices are not required for it.
- A-03: refs 25 and 26 are not acoustic experiments [C-006, C-005].
- B-03: Fig. S2 gives Δx = −12.7 nm; the marked point is near −6 nm.
- B-04: the "measured transverse wave speed" used to set E is never reported.
- B-05: insensitivity to yarn modulus is not shown.
- C-07: "nonlinear effects or structural instability" is untested; strain is only about 1e-4.
- D-02: Eq. 4 has a sign error, offset by a second one in the sign of Δk.
- D-04: the measured pitch maximum is not reproduced.
- D-06: the trapezoidal model is closer only above about 18 kHz.
- D-07: no band crossing is visible in Fig. 3g.
- E-01: the fall from 4.2 to 6.4 mm is within errors.
- E-02: "excellent agreement" holds only roughly, at interpolated pitches up to 4.2 mm; no maximum is simulated and Fig. 3g predicts no angle.
- E-05: the computed splitting in Fig. 3f (at p = 1.2 mm) peaks near 400 µm and then falls, so it does not show the stated linear increase; Fig. 4e does show an increase. The Fig. 4j diameter points differ by 3–7° from Fig. 4d.
- F-02, F-03, F-04: the cause of water tolerance, the statement about lattices and the applications are asserted without test.
- Presentation: methods cite Ncorr as ref. 27 (it is 30); Fig. 4j pitch axis reads µm for mm; Fig. 3f/g colours reverse those of 3a/b; the 3b inset named in the caption is missing; the model is drawn with three strands but described as one inclusion.

## 6. References

Ref. 20 supports its use [C-001]. Ref. 29 supports its use in part [C-002]. Refs 25 and 26 do not support the sentence they are cited for, judged from abstracts [C-006, C-005]. Ref. 8, the source of the composite concept, could not be accessed [C-007]. Not cited: the prediction [C-004] and observation [C-003] of acoustical activity in crystals.

## 7. Methods

Imaging is sound in principle, with raw data shown and replicates for the main series. Gaps: α fitting, ellipticity and sign convention; input-angle scan and matched control; per-sample geometry; full simulation inputs; no data or code statement.

## 8. What would settle the open questions

The first two form the smallest set that would resolve most of the Major findings.

1. Input-polarization-angle scan on existing samples, with ellipticity (I-3).
2. Straight-yarn and PDMS controls at all frequencies (I-2).
3. Imaged geometry of each pillar, simulated as built, with resonance amplitude spectra (I-3, I-5).
4. Repeat batches at one geometry (I-5).
5. Length series on cut-back pillars at fixed frequency, to get dα/dz free of end effects.
6. Many-inclusion or varied-cross-section samples (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Cosserat composite continua realized | established in part |
| C-01: handedness-dependent rotation, 2–20 kHz | established in part |
| C-03: rotation above 90° across 2–20 kHz | established in part |
| C-04: direction reverses with handedness | established |
| C-06: no rotation in achiral controls | established in part |
| D-01: arises from circular-mode splitting | established in part |
| E-07: programmable through geometry | established in part |
| F-01: persists in water | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | circular polarization needs lattices | 1 | Contradicted | Minor | Medium |
| A-02 | Cosserat composite continua realized | 2 | Partially Supported | Major | Medium |
| A-03 | prior experiments cited | 1 | Partially Supported | Minor | Medium |
| A-04 | degeneracy in conventional elasticity | 1 | Supported |  | Medium |
| B-01 | handedness and yarn geometry prepared | 1 | Supported |  | High |
| B-02 | noise level | 1 | Supported |  | High |
| B-03 | worked example consistency | 1 | Contradicted | Minor | High |
| B-04 | PDMS modulus matched to wave speed | 1 | Cannot Evaluate | Minor | High |
| B-05 | insensitivity to yarn modulus | 1 | Unsupported | Minor | High |
| C-01 | handedness-dependent rotation observed | 2 | Partially Supported | Major | High |
| C-02 | nanometre imaging observes rotation | 1 | Supported |  | High |
| C-03 | rotation above 90° across 2–20 kHz | 2 | Partially Supported | Major | High |
| C-04 | direction reverses with helicity | 2 | Supported |  | High |
| C-05 | magnitude rises with frequency | 1 | Supported |  | High |
| C-06 | no rotation in achiral controls | 1 | Partially Supported | Major | High |
| C-07 | instability above 16 kHz | 2 | Unsupported | Minor | Medium |
| D-01 | rotation arises from circular-mode splitting | 2 | Partially Supported | Major | Medium |
| D-02 | polarization angle equation | 1 | Contradicted | Minor | High |
| D-03 | simulated 6.4° at 16 kHz | 1 | Supported |  | High |
| D-04 | simulation captures all trends | 2 | Partially Supported | Minor | High |
| D-05 | discrepancy due to waveguide geometry | 2 | Unsupported | Major | High |
| D-06 | trapezoid brings simulation closer | 2 | Partially Supported | Minor | High |
| D-07 | sign reversal and degeneracy at pitch extremes | 2 | Unsupported | Minor | Medium |
| E-01 | pitch maximum | 2 | Partially Supported | Minor | High |
| E-02 | excellent agreement for pitch | 2 | Partially Supported | Minor | Medium |
| E-03 | same-geometry simulations consistent | 2 | Contradicted | Major | High |
| E-04 | diameter increases rotation | 1 | Supported |  | Medium |
| E-05 | linear in diameter, agreeing with computed splitting | 2 | Contradicted | Minor | High |
| E-06 | linear in height | 1 | Supported |  | Medium |
| E-07 | geometry gives systematic control | 2 | Partially Supported | Major | High |
| F-01 | rotation persists in water | 2 | Supported |  | Medium |
| F-02 | non-porous architecture allows persistence | 2 | Partially Supported | Minor | Medium |
| F-03 | lattices altered by ambient media | 2 | Unsupported | Minor | Medium |
| F-04 | enables applications | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Frenzel et al. 2019 | full_text | confirmed |
| C-002 | Lee et al. 2024 | full_text | confirmed |
| C-003 | Pine 1970 | abstract | confirmed |
| C-004 | Portigal and Burstein 1968 | abstract | confirmed |
| C-005 | Cheung et al. 2026 | abstract | confirmed |
| C-006 | Zhang et al. 2025 | abstract | confirmed |
| C-007 | Lakes 2001 | metadata | unverified |

## Appendix C: Limits of this review

- Ref. 8 (Lakes 2001) was not readable: no open copy in OpenAlex or arXiv, and the author's pages were refused by the network settings. No verdict against the paper rests on it.
- Pine, Portigal–Burstein, Cheung and Zhang were read as abstracts only.
- Angles were read from plots (about ±2–3°, larger in crowded regions).
- No raw data, code or model files are available; simulations were not rerun.
- Other checklist-card benchmarks were used as general questions and not opened; they support no verdict.
