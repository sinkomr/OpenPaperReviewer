# Group B: Junction transport

### B-01: Device geometry

**Check.** The SEM (0.5 um bar) shows four Nb strips on a CrSb bar about 1.1 um wide, with gaps of order 0.15 um. Edges are rough and the gap has no uncertainty; lithography and interface cleaning are not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The SEM image shows a four-electrode planar geometry consistent with the stated gap.

### B-02: Supercurrent across 150 nm

**Claim (verbatim).** "We observe a dissipationless supercurrent across a lateral spacer distance of 150 nm in a CrSb-based Josephson junction" (Abstract; p. 3)

**Internal evidence.** Fig. 3(c) shows a zero-voltage branch up to about 43 uA at 250 mK and Fig. 3(b) zero resistance within about 0.02 ohm. Normal resistance is 0.27 ohm in 3(b) and about 0.40 ohm from the slope in 3(c). With width 1.1 um, thickness 10 nm and length 150 nm, rho = R w t / L = 0.27 x 1.1e-6 x 1e-8 / 1.5e-7 = 2.0e-8 ohm m = 2 uohm cm (uniform current assumed). That equals the residual resistivity of bulk single crystals (2.08 uohm cm) [C-001] and is unexpected for a 10 nm film. The pristine junction is 2.4-9 ohm (18-66 uohm cm).

**Literature.** Sputtered CrSb(0001) films have residual resistance ratios near 1.7 [C-011], unlike clean crystals.

**Alternatives.** A metallic bridge (Nb lift-off residue or redeposition), Nb or Sb-rich shunt, or a locally short gap would give a large supercurrent and low resistance. Nothing shown excludes these for this device; see B-06.

**Standard practice.** Cross-section of the gap, several devices and lengths (P-7, P-9).

**Strongest reading.** One Nb/CrSb device with a nominal 150 nm gap has a zero-voltage state at 250 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c; Fig. 4; p. 3; C-011
- **Would settle it:** A length series with R_N scaling with L, plus cross-sectional microscopy of the measured gap.
- **Summary:** One device shows zero voltage; that the current crosses 150 nm of CrSb, rather than a shunt or short, is not established.

### B-03: R(T) of the two junctions

**Check.** Strained: 0.27 ohm falls to zero between 0.61 and 0.55 K. Pristine: stays at 2.4-3 ohm, with its own drop of about 1 ohm near 0.55 K that the text does not mention; this suggests some proximity effect in the pristine junction too.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Fig. 3b shows zero resistance for one junction and a finite resistance for the other.

### B-04: Complete superconductivity at 0.55 K

**Claim (verbatim).** "The device becomes completely superconducting at the temperature T ≈ 0.55 K." (Fig. 3 caption)

**Internal evidence.** Fig. 3(c), reading the 11 colours as 50 mK steps: switching currents about 30 uA at 600 mK, 22 uA at 650 mK, 11 uA at 700 mK. Fig. 3(b) is at its normal value by 0.61 K.

**Literature.** None needed.

**Alternatives.** An R(T) excitation of order 30 uA would reconcile the two (I_c near 0.55 K is about 32 uA). The excitation is not stated. Different cooldowns or devices would also explain it.

**Standard practice.** State the excitation; take R(T) well below I_c (P-9).

**Strongest reading.** At the excitation used for Fig. 3(b), resistance vanishes below 0.55 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Fig. 3c
- **Would settle it:** State the lock-in excitation current, or repeat R(T) at about 100 nA.
- **Summary:** Fig. 3c has zero-voltage branches up to about 700 mK, so 0.55 K holds only for the unstated R(T) excitation.

### B-05: I-V curves and I_c(T)

**Check.** Switching current falls from about 43 uA (250 mK) to zero at 750 mK. The zero branch is offset by about -1 to -2 uV; sweep direction is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Zero-voltage branches with a switching current falling with temperature are plainly visible.

### B-06: Pristine control excludes short or pinhole

**Claim (verbatim).** "The absence of supercurrent in pristine CrSb with the same junction geometry rules out conventional metallic conduction or pinhole-mediated transport" (p. 3)

**Internal evidence.** One device of each kind. Normal resistances 0.27 ohm and about 3-9 ohm in nominally the same geometry: the pair differs in more than the supercurrent. A bridge or short in the strained device alone reproduces both observations.

**Literature.** None needed: this is logic.

**Alternatives.** Random short or shunt in one device; better or worse interface; different film resistivity.

**Standard practice.** Several devices of each kind and lengths (P-7).

**Strongest reading.** The pristine junction measured shows no zero-resistance state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; p. 3
- **Would settle it:** Multiple devices of each film type with R_N against length, and cross-sections.
- **Summary:** Shorts are device-specific, and the two single devices differ 10 to 30 fold in resistance.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-05, B-06
- Registry changes made in this phase: none
