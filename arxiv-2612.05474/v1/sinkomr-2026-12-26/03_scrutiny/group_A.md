# Phase 3: Group A: Sample conditions and measurement method

### A-01: Stark-effect pump-probe measurement

**Check.** Figs. 1(b)-(d), 2(b), S7 and S8 show shifts centred on pump-probe overlap, and the setup is described on p. 10. MoS2 carries an added long-lived signal that is treated separately (E-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Delay traces show pump-overlap shifts in both materials.

### A-02: Charge neutrality at the measurement voltage

**Check.** Gate maps (Fig. S3) and pump-off versus negative-delay spectra (Fig. S6) support neutrality. The WS2 voltage (-5.5 V) lies outside the mapped range (-4 V and up), so it rests on the unpumped spectrum matching the one at -4 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Gate maps and pump-on/off spectra support neutrality within a stated bound.

### A-03: No real excitation

**Claim (verbatim).** "As a result, no real excitation of excitons can take place." (p. 1, Sample and setup)

**Internal evidence and literature.** The sentence is absolute. The paper's own results show otherwise: MoS2 has long-lived shift and broadening that the text calls residual absorption (p. 4, Fig. 4(a),(b), S8), PL excited by the red-detuned pump (p. 5, Fig. S12), and pump-induced doping in MoS2 D2 and WS2 (SM IV C, Fig. S5). Red detuning suppresses real excitation; it does not remove it, since a homogeneously broadened line (6-9 meV) absorbs in its wings.

**Alternatives.** None needed; the counter-evidence is in the paper.

**Standard practice.** Checklist items P-14; answers are in 05_methods.md.

**Strongest reading.** Real excitation is strongly suppressed, especially at large detuning.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 4; SM IV C, Fig. S5; SM VIII, Fig. S12
- **Would settle it:** Rewording to say that real excitation is suppressed, with the measured residual stated.
- **Summary:** The paper's own data show residual absorption and pump-induced doping despite red detuning.

### A-04: Stark shift gives pure interactions

**Claim (verbatim).** "The measured Stark shift therefore gives access to the pure exciton-exciton interactions." (p. 1, Introduction)

**Internal evidence and literature.** The argument uses the virtual lifetime hbar/delta (about 5-65 fs for 10-130 meV). The pump pulse is 300-1000 fs long (p. 10), so the virtual population is present for the whole pulse and can be scattered during it; the MoS2 data show that some is transferred to long-lived states (p. 5). The shift also contains an exciton-photon term of comparable size that is subtracted by a fit (Eq. 1).

**Alternatives.** Incoherent populations and the XP term both contribute to the raw shift.

**Standard practice.** Checklist items P-14, P-15; answers are in 05_methods.md.

**Strongest reading.** The coherent part of the shift, after subtracting the fitted XP term, measures the XX interaction, best where incoherent signals are negligible (WS2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1); Fig. 2(c), 4(d); p. 5
- **Would settle it:** Show that the extracted U is unchanged when pump duration is varied.
- **Summary:** Holds only after removing the photon term and incoherent signals, within a two-term model.

### A-05: Gold backgate thickness

**Claim (verbatim).** "The pre-patterned gold structures were fabricated via electron-beam lithography and thermal gold evaporation with a thin chromium layer between the gold and the substrate to improve the adhesion (5 nm chromium and 80 nm gold)." (SM II)

**Internal evidence and literature.** Table S1 gives gold layers of 97.0(2.0), 105.0(1.0) and 92.6(1.0) nm, measured by AFM (p. 9), against 80 nm gold on 5 nm chromium in SM II. The mirror is optically thick either way, so the field factors should hardly change.

**Alternatives.** The AFM step may include later contact metal.

**Standard practice.** Checklist items P-10; answers are in 05_methods.md.

**Strongest reading.** The backgate is an optically thick gold film.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: SM II; Table S1
- **Would settle it:** State which thickness is correct or why the two differ.
- **Summary:** Table S1 lists AFM gold thicknesses of 93-105 nm, not 80 nm plus 5 nm Cr.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
