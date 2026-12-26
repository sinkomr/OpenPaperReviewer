# Group D: Magnetoresistance, IrMn3/Au

### D-01: directional field sweeps (Au)

**Claim (verbatim).** "The [001] response is negative and approaches approximately −0.7% at high field. The [011] trace evolves from values close to zero toward approximately −0.35%, while the [010] trace remains positive and decreases toward values close to zero" (Sec. 3.4)

**Internal evidence.** Fig. 4b at 40 kOe: [010] −0.05, [011] −0.37, [001] −0.75 (± 0.05%). The numbers agree; [010] ends marginally below zero. All three traces drift down by 0.2–0.3% between 10 and 40 kOe, a direction-independent slope that is not discussed and could be thermal drift or an isotropic MR. Fig. 4b does not agree with Fig. 4c (see D-02).

**Literature.** None cited.

**Alternatives.** Temperature drift during a long sweep; not excluded.

**Standard practice.** Up and down sweeps, temperature log (P-10).

**Defence.** The text reads Fig. 4b correctly. But the claim assigns traces to field directions, and Fig. 4c, with θ = 0 stated to be [010] (Sec. 2), orders them the other way (D-02): the same conflict as for Py (C-02).

**Strongest reading.** The plotted sweeps differ as described; which direction each belongs to is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 4c, Sec. 2 angle convention
- **Would settle it:** Angle scan and field sweeps on one device in one run, with θ = 0 verified.
- **Summary:** Fig. 4b is described correctly, but its direction assignments conflict with the angle scan of Fig. 4c.

### D-02: twofold angular MR without a ferromagnet

**Claim (verbatim).** "The angular magnetoresistance in Fig. 4(c), measured at 10, 20, and 40 kOe, exhibits a twofold symmetry similar to that of Fig. 3(c)." (Sec. 3.4)

**Internal evidence.** Fig. 4c is twofold. It is not consistent with Fig. 4b: at θ = 0 (field along [010]) it reads −0.20% (10 kOe) and −0.36% (40 kOe), while the [010] sweep reads +0.25% and −0.05%. At θ = 90° and 40 kOe it reads +0.38%, while none of the three sweeps is positive at 40 kOe.

Size (calculation, assumptions stated): take equal strip width, σ(IrMn3) = 8.2×10³ Ω⁻¹cm⁻¹ as reported in [33] [C-003], and ρ(Au, 10 nm) = 4–10 µΩ·cm (assumed; not given). Sheet conductances: Au 1×10⁻⁶ cm / ρ = 0.25–0.10 S; IrMn3 8.2×10³ × 2×10⁻⁶ cm = 0.016 S. IrMn3 then carries 0.016/(0.016 + 0.25…0.10) = 6–14% of the current. A 0.75% peak-to-peak signal in the stack would need about 0.75/(0.06…0.14) = 5–12% MR inside IrMn3. For scale, one study found about 0.15% AMR in a 2 nm metallic IrMn layer driven by a ferromagnetic insulator, and ten times less in a bare film [C-006]. An interface or Au-layer origin would avoid this factor but has no identified mechanism without a magnetic layer on the Au side. Ordinary (Lorentz) MR at 4 T in such films is expected near (µB)² ~ 10⁻⁴ (µ ≈ 3×10⁻³ m²/Vs assumed), about 50 times too small.

The same estimate predicts R(Au stack) several times smaller than R(Py stack) (sheet conductance of Py/IrMn3 ≈ 0.036 S, so 3–7 times); measured 150 Ω against 220 Ω, a ratio of 1.5. The geometry (width, patterning, continuity of Au) is not given, so this is a question, not a finding.

**Literature.** [C-006] as above; [C-001] for the IrMn3 spin structure.

**Alternatives.** Contact misalignment picking up a Hall-type signal (would differ in period for some geometries), temperature variation with rotator position, torque or motion of the sample, magnetic contamination. None tested; no bare-Au, bare-IrMn3 or bare-substrate control.

**Standard practice.** Controls (P-3), repeat devices (P-8), agreement with field sweeps (P-9), shunting analysis (P-11).

**Strongest reading.** A twofold angular variation of resistance was recorded on the Au stack. That it is a magnetoresistance of this structure, with the stated angle reference, is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 4c; C-006; C-003
- **Would settle it:** Repeat angle scans and sweeps on a second device with bare-IrMn3, bare-Au and bare-MgO controls at a logged temperature.
- **Summary:** Twofold variation is plotted, but it disagrees with the field sweeps and no control supports its origin.

### D-03: amplitudes (Au)

**Claim (verbatim).** "The modulation increases with applied field. At 10 kOe, the response is approximately between −0.2% and +0.2%; at 20 kOe, it reaches roughly −0.4% and +0.35%; and at 40 kOe, it approaches −0.45% and +0.4%." (Sec. 3.4)

**Internal evidence.** Read at 0°/90°: 10 kOe −0.20/+0.17; 20 kOe −0.43/+0.35; 40 kOe −0.36/+0.38 (± 0.05%). At 40 kOe the minimum is shallower than at 20 kOe, not −0.45%. Peak-to-peak is about 0.75% at both fields, not 0.85% (Sec. 3.5).

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Quote values from the data (P-2).

**Strongest reading.** Amplitude roughly doubles from 10 to 20 kOe and does not increase further at 40 kOe.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Tabulated extrema from the raw data.
- **Summary:** Fig. 4c does not show the quoted increase from 20 to 40 kOe or the −0.45% minimum.

### D-04: symmetry not exclusive to Py

**Claim (verbatim).** "The persistence of a twofold angular pattern in the Au-based configuration shows that this symmetry is not exclusive to the presence of the ferromagnetic Py layer." (Sec. 3.4)

**Internal evidence.** Rests on Fig. 4c alone.

**Literature.** Twofold AMR in metallic IrMn exists at the 0.15% level when driven by a neighbouring ferromagnet [C-006].

**Alternatives.** Magnetic contamination or an angle-dependent instrumental or thermal background would give the same period; none excluded (P-3, P-4).

**Standard practice.** Controls without IrMn3 and without any film.

**Defence.** The sentence claims only that a stack without Py also shows the pattern, and Fig. 4c (Sec. 3.4) shows that directly. It stands in that form; that the pattern is a magnetoresistance of the stack needs the controls and agreement with Fig. 4b.

**Strongest reading.** A stack without Py also gave a twofold trace, of unconfirmed origin and angle reference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Figs. 4b, 4c; C-006
- **Would settle it:** The same scan on MgO/Au and on bare MgO, and on a second Au-capped device.
- **Summary:** A Py-free stack gave a twofold trace, but without controls its origin in the stack is not shown.

## Group D summary
- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
