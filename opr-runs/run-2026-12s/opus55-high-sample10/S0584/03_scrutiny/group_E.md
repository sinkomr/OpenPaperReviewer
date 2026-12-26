# Group E: The oscillation data (Fig. 6)

Passages re-read: pp. 12–14; Fig. 6 and caption, each panel cropped and enlarged from the embedded image (native resolution, about 0.03 Ω per pixel in panels a–c and 0.0003 Ω per pixel in panels d–f).

### E-01: A regular periodic ripple in R(H) of IrMn₃/Py at 300 K

**Claim (verbatim).** "Figs. 6(a), 6(b), and 6(c) present measurements performed on a representative (100) MgO/IrMn₃(10 nm)/Py(6 nm)/Ti(2 nm) sample. In these data, the oscillation behavior is well defined and exhibits regular periodicity." (p. 14)

**Internal evidence.** In all three panels the measured points, not only the offset line traces, show a ripple on the linearly decreasing R(H): period 4.5 ± 0.5 kOe, peak-to-peak 0.15–0.2 Ω (3–4 × 10⁻⁴ of R), about fifteen periods between 4 and 70 kOe, with constant period and no visible change of amplitude across that range. The ripple is several times the point-to-point scatter, so it is a real feature of these sweeps. It is a variation of the DC resistance as a function of field; the paper's own definition (p. 14) describes oscillations as spontaneous variations of the resistance under DC current, and no time- or frequency-domain measurement is shown. One sample, one current (0.1 mA), one temperature (300 K) and apparently one sweep per direction are shown; sweep rate, sweep direction and the processing of the line traces are not given (P-9, P-20).

**Literature.** Not needed for the observation.

**Alternatives.** These bear on what the ripple is (F-07), not on whether it is in the data.

**Standard practice.** Repeat sweeps, both sweep directions, sweep-rate dependence and a second sample (P-11, P-20). These are needed for the interpretation, optional for the observation.

**Strongest reading.** In one IrMn₃/Py sample at 300 K and 0.1 mA, R(H) carries a regular ripple of period ≈ 4.5 kOe and amplitude ≈ 0.2 Ω for all three field directions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6(a)–(c)
- **Summary:** The measured points show a regular field-periodic ripple (≈ 4.5 kOe, ≈ 0.2 Ω) in one Py sample at 300 K and 0.1 mA.

### E-02: Non-periodic oscillations in IrMn₃/Pt at 300 K

**Claim (verbatim).** "In contrast, Figs. 6(d), 6(e), and 6(f) show measurements obtained from a representative (100) MgO/IrMn3(10 nm)/Pt(6 nm)/Ti(2 nm) sample. In this case, the oscillations do not display well-defined periodic behavior." (p. 14)

**Internal evidence.** The Pt-sample R(H) rises by 0.03–0.13 Ω over 70 kOe with irregular excursions of 0.005–0.01 Ω spaced roughly 6–11 kOe apart, different in each direction. The sentence presupposes that these excursions are oscillations. Nothing in the paper establishes the noise and drift level at 300 K for this sample: the only noise estimate is the 10 K angular scan in Fig. 3(f), with point scatter of 0.0005–0.001 Ω, measured at another temperature. Irregular excursions of 2 × 10⁻⁵ of R over a sweep of tens of minutes are of the size that slow temperature drift of a metallic film can produce (for a temperature coefficient of order 10⁻³ K⁻¹, a drift of order 0.02 K; this is an estimate, sensitive linearly to the coefficient, which is not given). The excursions are also larger than the whole two-fold AMR of this sample (≈ 0.004 Ω, Fig. 3f), a point taken up under E-05.

**Literature.** Not needed.

**Alternatives.** Temperature drift, contact noise or instrument drift. Nothing in the paper excludes them.

**Standard practice.** Noise floor at 300 K with zero current or zero field sweep, repeat sweeps, and a reference film (P-6, P-23).

**Strongest reading.** The Pt-sample R(H) at 300 K shows irregular excursions of 0.005–0.01 Ω on a small positive MR; whether they exceed the noise and drift of the measurement is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6(d)–(f); Fig. 3(f)
- **Would settle it:** repeat 300 K sweeps of the Pt sample, with a noise floor at zero current, showing whether the excursions reproduce.
- **Summary:** Irregular 0.005–0.01 Ω excursions are seen, but they are not shown to differ from noise or drift.

### E-03: Ripple independent of field direction

**Check.** For the Py sample, the ripple period (4.5 ± 0.5 kOe) and amplitude (0.15–0.2 Ω) read the same for [001], [011] and [010] (Figs. 6a–c). For the Pt sample there is no period to compare, so "independent" can only mean that excursions occur in all three directions. The claim holds for Py.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** In the Py sample the ripple period and amplitude are the same for the three field directions.

### E-04: Direction independence shows the mechanism follows the field polarization

**Claim (verbatim).** "indicating that the underlying mechanisms follow the polarization of the applied magnetic field. This independence further implies that magnetocrystalline anisotropy does not play a dominant role in polarizing the spin current in this regime." (p. 13)

**Internal evidence.** The paper does not say what "follow the polarization of the applied magnetic field" predicts, so the claim is not testable as written. Two things can be said. First, the three directions also differ in their angle to the current (Fig. 3c implies I ∥ [010]): for a conventional spin Hall polarization σ, which lies in-plane perpendicular to the current, the antidamping torque on the magnetization vanishes when the field, and so the magnetization, is along the current ([010]), and is largest for [001]. A spin-Hall-driven oscillation should therefore depend strongly on field direction, not be independent of it (a derivation from standard spin-torque geometry; an unconventional σ from the MSHE could relax it for the Py sample but not for Pt). Second, a ripple that is the same for all directions is what an artefact independent of the sample's magnetic configuration would produce. Magnetocrystalline anisotropy fields of a few hundred Oe at most are negligible at 4.5–70 kOe whatever the mechanism, so the second sentence is uninformative.

**Literature.** For the spin-Hall geometry: the oscillators reviewed by Chen et al. [C-001] rely on the spin-Hall torque on an adjacent ferromagnet; the geometric statement above is a derivation, not a quotation.

**Alternatives.** An instrumental or thermal periodicity independent of field direction. Nothing in the paper excludes it.

**Standard practice.** A test whose outcome differs between the proposed mechanism and the alternatives, such as the dependence on the angle between field and current (P-8).

**Strongest reading.** The ripple's period and amplitude do not depend on field direction; this is not evidence for the proposed mechanism and is in tension with conventional spin-Hall torque.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(c), 6(a)–(c)
- **Would settle it:** the ripple amplitude as a function of the in-plane angle between field and current.
- **Summary:** The direction independence is untested against alternatives and conflicts with the angular selection rule of spin-Hall torque.

### E-05: The Pt ripple is irregular because its AMR amplitude is small

**Claim (verbatim).** "This difference arises from the significantly lower AMR amplitude, as the signal is generated primarily by interfacial effects involving IrMn3 and Pt atoms rather than by an ferromagnetic contribution." (p. 14)

**Internal evidence.** If the excursions were magnetization oscillations read out through AMR, their resistance change could not exceed the full AMR amplitude of the sample, which is reached only by a 90° rotation. The Pt sample's AMR amplitude is ≈ 0.004 Ω at 10 K (Fig. 3f); its 300 K excursions are 0.005–0.01 Ω (Fig. 6d–f), larger than that. The 300 K AMR of the Pt sample is not measured, so this is not a contradiction, but it means the paper's own explanation would need a 300 K AMR larger than at 10 K, the reverse of the usual trend for proximity-induced moments. A small AMR would make an AMR signal smaller, not irregular; the link from amplitude to periodicity is not explained.

**Literature.** None cited.

**Alternatives.** The excursions are noise or drift (E-02). Nothing excludes it.

**Standard practice.** The 300 K angular AMR of the Pt sample, measured with the same current (P-23).

**Strongest reading.** The Pt sample's AMR is ~1700 times smaller than the Py sample's; why its excursions are irregular is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Blocked by:** E-02
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(f), 6(d)–(f)
- **Would settle it:** the 300 K AMR amplitude of the Pt sample compared with its excursions.
- **Summary:** The Pt excursions exceed the sample's whole 10 K AMR, so the AMR-readout explanation is not shown and the amplitude–periodicity link is unexplained.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02 (F-01, F-02, F-05, F-06, F-07)
- Registry changes made in this phase: none
