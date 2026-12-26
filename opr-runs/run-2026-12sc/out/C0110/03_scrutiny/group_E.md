# Phase 3: Group E, Alternative explanations

### E-01: Not dielectric participation

**Claim (verbatim).** "we conclude that the results are not from changes to the energy participation ratio due to the neon filling the gaps" (Sec. V, p.5)

**Internal evidence.** The gain that survives removal cannot come from neon in the gaps. The larger with-neon gain is not covered by that argument.

**Literature.** [C-005] attributes a Qi rise with neon present, in NbTiN nanowire resonators, to reduced participation, and says the change was larger than the permittivity predicts.

**Alternatives.** An estimate (calculation, not from the paper): neon (permittivity 1.244) raises the CPW effective permittivity from about (11.7+1)/2 = 6.35 to 6.47, about 2%, so it is unlikely to explain factors of 3; the paper could say this.

**Standard practice.** Simulate interface participation with and without the film.

**Strongest reading.** The persistent part of the gain is not a participation effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-005
- **Would settle it:** Give the simulated participation change with neon.
- **Summary:** Persistence after removal rules it out for that step only.

### E-02: Not quasiparticle shielding

**Claim (verbatim).** "we conclude that neon does not significantly reduce the quasiparticle losses in the resonator by shielding the device from high energy radiation" (Sec. IV, p.4)

**Internal evidence.** Supp. G itself says thermal quasiparticle losses dominate at 4 K (Qi near 1e4, against 1e6 at base). A radiation-induced channel of order 1/Qi = 1e-6 would be about 1% of that and invisible. The neon-covered values are also 2-3 times lower than bare, which is unexplained.

**Literature.** [23] [C-003] saw its ~8% reduction from solid hydrogen at mK temperatures.

**Alternatives.** Neon could still reduce radiation-generated quasiparticles at 20 mK, which this test cannot see. The paper's other results cover the main gain: it persists with no film (Sec. III), and it grows with photon number (Fig. 3a), unlike a quasiparticle loss.

**Standard practice.** Test at base temperature, e.g. with a controlled radiation source or quasiparticle-sensitive measurement.

**Strongest reading.** The gains are not explained by shielding, on grounds other than the 4 K comparison, which says nothing about it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. G, Fig. S6; C-003
- **Would settle it:** Compare with and without neon at base temperature under controlled radiation.
- **Summary:** The 4 K test cannot see shielding; persistence after removal and power dependence still argue against shielding as the cause.

### E-03: Not cooling of the TLS bath

**Claim (verbatim).** "the improvement arises from a reduction in TLS dissipation caused by the redistribution or removal of fabrication residues from the device surface, rather than changes in dielectric participation, cooling of the TLS bath, or shielding" (Sec. I, p.2)

**Internal evidence.** No section, figure or table tests the TLS bath temperature. The gain that persists after removal (Sec. III) cannot come from cooling by a film that is gone. The further with-neon gain is not covered.

**Literature.** [24] [C-006] shows that a condensed noble gas (liquid 3He) changes TLS relaxation and saturation power without changing single-photon Qi.

**Alternatives.** For the with-neon states, a film could change the phonon environment and TLS saturation; after removal this cannot act.

**Standard practice.** Fit fr(T) or noise thermometry with and without the film (P-13).

**Strongest reading.** For the post-removal gain, cooling by the neon film is excluded; for the with-neon gain it is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, Sec. V, Table I; C-006
- **Would settle it:** Measure TLS saturation or bath temperature with and without the film, or restrict the exclusion to the post-removal state.
- **Summary:** Persistence after removal excludes film cooling for that part only; the larger with-neon gain is untested.

### E-04: Loss sits on the superconductor surface

**Claim (verbatim).** "As no systematic trend is seen for resonators with wide gaps (resonators 1-4) compared to narrow gaps (resonators 5-8), the dominant contribution of TLS is likely from those residing at the surface of the supperconductor, rather than the substrate." (Sec. V, p.5)

**Internal evidence.** Sec. II and Supp. A: resonators 1-4 are 6 um / 5 um (narrow), 5-8 are 10 um / 8 um (wide); the sentence has them reversed. Fig. 5a,b with neon: means of resonators 1-4 are 1.73 (n=1) and 5.8 (n=1e5); of 5-8, 0.99 and 1.5. After removal 1.48 against 0.84 and 2.21 against 0.99. So there is a trend toward larger gains in the narrow resonators.

**Literature.** Not needed.

**Alternatives.** Four resonators per group is small: the difference in means is not firm (resonator 3, narrow, is flat; resonator 6, wide, improves). A gap-width trend would not by itself separate metal from substrate surfaces, since narrowing raises participation of all interfaces together.

**Standard practice.** Participation simulations per interface and more resonators.

**Strongest reading.** No conclusion on where the TLS sit follows from these data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b, Supp. A, Fig. 5a,b
- **Would settle it:** Use simulated interface participation ratios and test the trend with them.
- **Summary:** The text swaps narrow and wide; four resonators per group cannot place the TLS on metal or substrate, and no conclusion uses this.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
