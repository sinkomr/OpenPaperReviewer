# Phase 3: Group B, Kerr nonlinearity

### B-01: bare-resonator control

**Claim (verbatim).** "A power sweep of the bare resonator (i.e., with both junctions pinched-off) shows no power-induced frequency shift … we conclude that the Kerr data do not include any effects due to the kinetic inductance of the NbTiN or Al." (Supp. Sec. D, Fig. S4b)

**Internal evidence.** Fig. S4b shows no shift over the power range, which excludes a measurable NbTiN contribution.

**Alternatives.** With both junctions pinched off the loops carry no current through the nanowire, so the Al shell segments and the Ti/Al contacts in series with the junctions are not driven. The control cannot test their nonlinearity.

**Strongest reading.** The NbTiN resonator adds no measurable Kerr shift. For Al the argument needs an estimate (its kinetic inductance relative to the junction inductance), which would likely be small.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4b; Supp. Sec. D
- **Would settle it:** An estimate of the Kerr contribution of the Al shell and contacts in the conducting configuration.
- **Summary:** The control covers NbTiN; the Al in series with the junctions carries no current in it.

### B-02: flux dependence of K

**Claim (verbatim).** "The Kerr nonlinearity follows a trend opposite to that of δωr , remaining weakly negative around φ1 = 0, 2π, and reaching a maximum near φ1 = π." (p.5, Fig. 2d)

Fig. 2d, both rows: small negative values away from π (points within about 0.5 kHz of zero at exactly 0 and 2π) and a maximum at π for I and II; III is discontinuous, as the following sentence says. The vector marker positions left and right of π agree closely without being exact copies, as a φ → −φ symmetry predicts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.5, Fig. 2d
- **Summary:** Shown in the data for I and II.

### B-03: K tuned to zero with flux

**Claim (verbatim).** "We characterize the Kerr nonlinearity as a function of magnetic flux and gate bias, showing that it can be tuned to zero with either control parameter." (Abstract (flux part))

**Internal evidence.** At fixed gate voltage, K(φ) is negative over part of the range and positive near π, and passes through zero continuously in Datasets I and II (Fig. 2d, zoom row), near φ1 = 0.70π and 0.80π (read from the marker positions, ±0.03π). Figs. 3a and 3b show the same.

**Alternatives.** A sign change through the resonance pole (Dataset III near π) is not a zero; the I and II crossings are away from any pole.

**Standard practice.** The absolute scale of K is uncertain (F-01, F-02), but a zero crossing does not depend on the photon-number scale (P-3).

**Strongest reading.** The claim as written, for flux.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract (flux part)
- **Summary:** Continuous sign change of K with flux is shown.

### B-04: K tuned to zero with gate alone

**Claim (verbatim).** "Notably, K changes sign, and can therefore be tuned to zero, by either gate or flux control." (p.5, Abstract (gate part))

**Internal evidence.** No sweep of K against gate voltage is shown, but the three settings of V1 change the sign of K at a fixed phase. At φ1 ≈ 0.75π the marker positions in the zoom row of Fig. 2d give K/2π ≈ +0.5 kHz for Dataset I (V1 = 0.35 V), +2.4 kHz for III (1.25 V) and −1 to −2 kHz for II (2.2 V). Neighbouring points from about 0.72π to 0.77π agree in sign. At that phase the Andreev transition of each fit lies above the resonator, so III and II are on the same side of the resonance.

**Inference.** If K varies continuously with V1, a change of sign between two settings on the same side of the resonance implies an odd number of zeros between them (each passage of a level through the resonator flips the sign, and such passages come in pairs). The gate dependence is irregular (A-03), but nothing shown suggests it is discontinuous.

**Caveats.** No gate value with K = 0 was measured; the values are 1–3 kHz without error bars. The much larger sign change at φ1 = π (about +10 and +38 kHz for I and II, about −20 kHz for III) is different: there the transition has crossed the resonator and gc⁴/δ−³ of Eq. 3 passes through a divergence, so it does not by itself show a zero.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d (zoom row), Fig. 2a, Eq. 3
- **Would settle it:** K measured against V1 at a fixed phase near 0.75π, passing through zero.
- **Summary:** K changes sign between gate settings at fixed phase near 0.75π; the gate value of the zero is inferred, not measured.

### B-05: g3 at the Kerr zeros

**Claim (verbatim).** "for Datasets I and II we find K/2π ≈ 0 kHz around φ1 = 0.8π, 1.2π, where |g3 | reaches approximately 35 kHz and 70 kHz, respectively." (p.5)

**Internal evidence.** Read from the vector marker positions of Fig. 2d and 2e, with phases referred to the axis ticks. Dataset II: K crosses zero near 0.80π and 1.19π, where |g3| is about 75 kHz; the quoted 70 kHz agrees. Dataset I: K crosses zero near 0.70π and 1.25–1.31π, where |g3| is about 13–26 kHz; at 0.8π, K/2π is still below 1 kHz and |g3| is 28–29 kHz, which is also the largest data point. 35 kHz is the peak of the solid model curve, not a measured value.

**Strongest reading.** At small K, |g3| is finite: up to about 29 kHz (I) and about 75 kHz (II).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. 2e
- **Would settle it:** A table of the measured K and |g3| at the zero crossings, with uncertainties.
- **Summary:** The 70 kHz of Dataset II matches the data; Dataset I data reach about 29 kHz, not 35.

### B-06: amplitude of K across datasets

**Claim (verbatim).** "Its amplitude increases from Dataset I to II and develops a discontinuous pattern in III, following the corresponding avoided crossing in δωr ." (p.5, Fig. 2d)

Fig. 2d shows the growth of the peak and the jump in III at the same phases as the avoided crossing in Fig. 2a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.5, Fig. 2d
- **Summary:** Shown in Fig. 2d.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: the abstract sentence on tuning K was split into flux (B-03) and gate (B-04)
