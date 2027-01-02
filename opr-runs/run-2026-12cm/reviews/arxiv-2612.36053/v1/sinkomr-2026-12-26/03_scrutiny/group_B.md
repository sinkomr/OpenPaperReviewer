# Group B: Fast component

### B-01: Two components

**Claim (verbatim).** "distinct timescales and temperature dependences" (Abstract)

**Internal evidence.** Fig. 2 shows a sub-picosecond feature whose window average falls from 0.103 mrad at 5.8 K to 0.005 mrad at 172 K. Fig. 3 shows a signal growing over hundreds of picoseconds whose 400-600 ps average peaks at 0.108 mrad at 172 K. The two differ in both respects.

**Literature.** Not needed for the observation.

**Alternatives.** Whether each component is magnetic is judged separately (B-03, C-01).

**Standard practice.** Raw traces are shown for both time ranges (P-5).

**Strongest reading.** The claim as written, about two parts of the transient Kerr signal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 2 and 3 show two signal components with opposite temperature trends.

### B-02: Recovery time of 0.3 ps

**Claim (verbatim).** "a fast demagnetization followed by recovery on a timescale of approximately 0.3 ps" (p. 1)

**Internal evidence.** In Fig. S1 the normalized signal reaches -1 near 0 ps and returns only to about -0.55, where it stays to 4 ps; Fig. S2(a) shows the same plateau at 77 K. No fit gives the 0.3 ps. The E-squared pulse in Fig. 2(a) has weight over a comparable time.

**Literature.** Not needed.

**Alternatives.** A feature that follows the pump intensity profile would give the same apparent time (P-14).

**Standard practice.** A fit with the instrument response, with an uncertainty (P-9, P-10).

**Strongest reading.** Part of the sub-picosecond feature (about 40% of the peak) decays within a few tenths of a picosecond; the rest persists.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1; paper: Fig. S2(a)
- **Would settle it:** A fit of the sub-ps traces convolved with the pump intensity and probe duration, with a plateau term.
- **Summary:** Recovery is partial, unfitted, and comparable to the pump duration.

### B-03: The fast signal is demagnetization

**Claim (verbatim).** "both signals exhibit nearly identical dynamics, indicating that the observed signals predominantly originate from ultrafast demagnetization." (p. 2)

**Internal evidence.** Fig. S1 overlays normalized rotation and ellipticity at one temperature, 5.8 K. They agree within noise. Above Tc the window signal is down to 0.002-0.005 mrad (Fig. 2(b)), which ties much of its size to the ordered, low-temperature state. No trace with the field reversed, no separation into parts odd and even in magnetization, and no pump- or probe-polarization dependence is shown, although p. 2 says the 0 and 45 degree angles were used "In most measurements".

**Literature.** Ref. [27] (Chekhov et al.) is cited for the warning that coefficient changes can enter. In that work the THz-pump signals were first separated by reversing the magnetization and the THz field; a separate non-magnetic response even in both was found, and even the odd-in-magnetization part showed different rotation and ellipticity dynamics [C-001]. So the two checks are distinct: agreement of rotation and ellipticity does not replace reversal. Intense THz pulses also produce a polarization change proportional to the field squared in non-magnetic media [C-002] (liquids; cited here for the form of the effect, not its size in this metal).

**Alternatives.**
1. A transient optical anisotropy proportional to E^2 (THz Kerr effect, or anisotropy from field-driven carriers). It follows the pump intensity, appears in rotation and in ellipticity alike, and is largest near a 45 degree angle between pump and probe polarizations, which is the geometry used (established for isotropic media; for this trigonal c face it is the reviewer's symmetry argument). Nothing in the paper excludes it. Its falling with temperature could follow the falling carrier scattering time, though this is a hypothesis.
2. A change of the magneto-optical coefficient. The rotation/ellipticity overlay argues against it at 5.8 K.

Against alternative 1: the plateau that persists to 4 ps after the pulse (Fig. S1) cannot be an instantaneous field effect, so a part of the window signal is very probably not of that kind.

**Standard practice.** Odd/even separation in magnetization (P-7, P-12), pump-polarization dependence (P-14), and the signal as a fraction of the static Kerr angle (P-15).

**Strongest reading.** A sub-ps-onset change in both rotation and ellipticity, part of which persists after the pulse and is plausibly demagnetization; the share of the -0.1 to 0.2 ps signal that is magnetic is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; paper: Methods p. 2; C-001
- **Would settle it:** The same traces at +0.1 T and -0.1 T (field cooled), keeping the odd part; then its pump-polarization dependence.
- **Summary:** One normalized rotation/ellipticity overlay does not exclude a non-magnetic E-squared signal; no field reversal is shown.

### B-04: Quadratic field dependence

**Claim (verbatim).** "the amplitude of the fast component scales quadratically with the peak THz E-field" (p. 2)

**Internal evidence.** Marker values were read from the vector graphics of Fig. S2. At 77 K, data divided by the paper's quadratic curve (about 0.050 mrad at E0) are 3.9, 2.0, 1.9, 1.5, 0.89, 0.95, 1.01 for E/E0 = 0.14 to 1. Example: at E/E0 = 0.50 the curve gives 0.0125 mrad, the point is 0.0192. A log-log fit of all seven points gives an exponent of 1.3 (1.4 without the lowest); a least-squares power law gives 1.5. Fig. S2(d) (172 K, slow window) behaves the same way (exponent about 1.4), which concerns C-03 and D-03 rather than this claim.

**Literature.** Not needed.

**Alternatives.** A constant offset of about 0.004 mrad added to an E^2 law fits the 77 K points at least as well as any pure power (rms 0.0025 against 0.0029 mrad for exponent 1.5). A pump-induced signal should vanish at zero field, and no offset is stated; the traces of Fig. S2(a) start from a baseline near zero. But the same window average in Fig. 2(b) stays at 0.002-0.005 mrad above Tc, and neighbouring temperatures there differ by up to 0.010 mrad, so a floor or scatter as large as the low-field excess cannot be ruled out. A mixture of linear and quadratic terms would also fit.

**Standard practice.** Error bars and a stated exponent (P-11).

**Strongest reading.** The fast-window signal grows faster than linearly with field and does not saturate up to 1.72 MV/cm. The three highest fields are consistent with a square law.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(b); paper: Fig. 2(b)
- **Would settle it:** Error bars on Fig. S2(b) and a free-exponent fit, with the pre-time-zero baseline as the zero-field point.
- **Summary:** Low-field points lie 1.5 to 4 times above the quadratic curve; no error bars or offset are given.

### B-05: Joule-heating mechanism

**Claim (verbatim).** "consistent with spin relaxation following Joule heating of conduction electrons" (p. 2)

**Internal evidence.** The only support offered is the quadratic scaling (B-04), which is not established.

**Literature.** Ref. [27] reports THz demagnetization of iron explained by spin-flip scattering driven by excess electron energy [C-001]; it does not bear on the scaling measured here.

**Alternatives.** Any response of second order in the field, magnetic or not, also goes as E^2, so E^2 alone would not select Joule heating (C-002).

**Standard practice.** An estimate of the electron temperature rise and demagnetized fraction against the signal (P-15).

**Strongest reading.** A metal absorbs the pulse, so heating-driven demagnetization is a plausible mechanism; the data do not select it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. S2(b); C-001
- **Would settle it:** The magnetization-odd signal against absorbed energy, compared with a calculated demagnetized fraction.
- **Summary:** The scaling offered is not established and would not discriminate if it were.

### B-06: Fast component falls with temperature

**Claim (verbatim).** "The fast component monotonically decreases in amplitude with increasing temperature and vanishes near the Curie temperature" (p. 1)

**Internal evidence.** Fig. 2(b) falls from 0.103 to 0.005 mrad between 5.8 and 172 K. There are small reversals (for example 130 against 117 K, 155 against 151 K), and neighbouring temperatures differ by up to 0.010 mrad (100 and 101 K), which indicates the point-to-point reproducibility. A residual 0.002-0.005 mrad remains at 170-200 K, at the level of that scatter.

**Literature.** Not needed.

**Alternatives.** The observation does not depend on the origin.

**Standard practice.** Error bars (P-11); their absence does not change the trend.

**Strongest reading.** The claim as written, within scatter.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The trend is large compared with the scatter.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
