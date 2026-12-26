# Group C: Controls and localisation

### C-01: Orthogonal geometry

**Check.** Fig. S6c-f show nearly coincident curves in the rotated geometry; S6 states a small residual. A near-null is what a shift depending on the relative angle predicts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The orthogonal configuration gives a near-null, with the residual the paper states.

### C-02: Shift vanishes at 12 nm

**Claim (verbatim).** "increasing the Nb thickness to 12 nm, above ξ0 (~11.35 nm), also suppresses ΔTc to zero" (p5, Fig. S8)

**Internal evidence.** Fig. S8 at 12 nm does not show zero. Read from the embedded image (about +-0.8 mK): Tc(+) - Tc(-) = +2.3 mK (FC +9 T) and -1.5 mK (FC -9 T) at 0 mT, and +1.5 and -1.0 mK at 50 mT. The sign pattern is that of the 9.3 nm sample, at about a fifth of its size. S8 itself says "strongly suppressed", not zero.

**Literature.** No outside source needed.

**Alternatives.** The residual may be weakened exchange or an offset: the GdN/Nb control (Fig. S9a,b) reads about +1.6 and -1.5 mK with the same sign pattern. With the S12 model and interface terms scaled as 1/d, a 12 nm film would show about 4 mK.

**Standard practice.** P-9: main text and SI differ.

**Strongest reading.** At 12 nm the shift is reduced to about 2.5 mK or less, as S8 puts it ("strongly suppressed").

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; p5; S8
- **Would settle it:** Quote dTc with uncertainty for the 12 nm device and intermediate thicknesses.
- **Summary:** Fig. S8 shows a small residual, not exactly zero, at the floor of the controls.

### C-03: Thickness rules out other mechanisms

**Claim (verbatim).** "This thickness dependence rules out alternative mechanisms based on stray fields57,58 or spin-polarised quasiparticles59,60" (p5)

**Internal evidence.** The inference uses one other thickness. That film has Tc about 5.9 K, close to bare Nb (6.0 K, Fig. S12), against 3.18 K at 9.3 nm. Scaling the S12 interface terms by 9.3/12 predicts about 3.9 K. So the interfaces of the two devices differ in more than Nb thickness. 12/11.35 = 1.06 is no sharp boundary, and a residual shift remains (C-02).

**Literature.** The coherence length is not a step at which a thickness-averaged exchange field stops acting; the paper's own Eqs. S4-S7 give a smooth dependence.

**Alternatives.** A weaker or different GdN/Nb or Nb/RuO2 interface in the 12 nm device would reduce any mechanism, including a stray-field one.

**Standard practice.** P-5: stray fields are not measured or modelled.

**Strongest reading.** The thickness comparison alone does not rule these out; the GdN/Nb control (Fig. S9a,b) and the ZFC trace (Fig. 2f) limit a GdN-only stray-field or quasiparticle contribution to about 2 mK, against 8 mK.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S8, S12; Eqs. S4-S7
- **Would settle it:** A thickness series with matched interfaces (Tc following the model), or a thin insulating spacer at one interface.
- **Summary:** One dissimilar device with a residual signal cannot rule out other mechanisms.

### C-04: GdN/Nb control

**Claim (verbatim).** "shows no dependence of Tc on the GdN magnetisation direction and, decisively, the same 9 T FC protocol produces no evidence of a hard magnetic subsystem" (p5, Fig. S9a,b)

**Internal evidence.** Fig. S9a,b (GdN/Nb on SiO2) look overlapping at the printed scale. Read from the embedded image: Tc(+0) - Tc(-0) = about +1.7 mK (FC +9 T) and -1.9 mK (FC -9 T), about +-1 mK. No number or limit is given. The substrate differs from the main sample.

**Literature.** No outside source needed.

**Alternatives.** A set-up or GdN-related offset of about 2 mK with the same sign pattern as the main effect is not excluded.

**Standard practice.** P-4: no stated detection limit.

**Strongest reading.** Without RuO2 any shift is at most about 2 mK, a quarter of the 9 mK seen with it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9a,b
- **Would settle it:** Zoomed control curves with dTc and repeat scatter.
- **Summary:** The control bounds the shift near 2 mK rather than showing none.

### C-05: Nb/RuO2 control

**Check.** Fig. S9c,d: the +-50 mT curves nearly coincide, and the small offset (about 2 mK) does not change sign with the FC direction. A shift from a field of 0.004 meV against a 50 mT Zeeman term would be well below this, so the null does not test for the hard layer, as S9 partly says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No reversal with cooling direction is resolved.

### C-06: 50 nm RuO2 keeps polarity

**Check.** Fig. S10 shows the same polarity with 50 nm RuO2. The shift there is about 50 mK, several times the 8 mK of the 10 nm sample, at Tc about 1.05 K, with coarse temperature steps; the paper calls the two similar and does not note the size.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The polarity is preserved at 50 nm RuO2; the size differs greatly and is not discussed.

### C-07: Not bulk altermagnetism

**Check.** The shift is set by a cooling field, reverses between 400 and 500 mT and is present for three directions. A compensated order that follows crystal axes would not be expected to do this [C-003]. A net moment from defects or interfaces is not excluded and is what the paper proposes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The field-settable, direction-independent response argues against bulk altermagnetic order as the source.

### C-08: Subsystem at Nb/RuO2 interface

**Check.** The GdN/Nb stack shows at most about 2 mK (Fig. S9a,b), the 50 nm RuO2 stack keeps the polarity (Fig. S10) and the orthogonal geometry nulls (Fig. S6). Together they place the hard subsystem on the RuO2 side near Nb. They do not say which material there carries it (E-02). A spacer test [C-004] was not done.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The controls place the hard subsystem on the RuO2 side, near the Nb interface.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04, C-06, C-08
- Registry changes made in this phase: splits or merges, or none: none
