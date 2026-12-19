# Group B: Quasiparticle signal in the Nb wire

Re-read before this group: Sec. III (second paragraph), Fig. 2(b) at 220 dpi, Fig. 2(a), Fig. 9; reference [20] (04_references/ref_20.md).

### B-01: Angle-dependent Nb voltage only on YIG/Nb

**Check.** Fig. 2(b) shows sinusoidal Vth(α) on the Nb wire of the YIG/Nb sample at 2 K and 3 K (amplitude about 0.5 µV and about 1-1.5 µV against a 2.0 µV scale bar), weak or absent at 4-5 K, and flat traces for YIG/AlOx/Nb at all four temperatures. The comparison is between one device of each kind (P-30). As an observation the claim matches the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Inverse spin Hall effect of magnon-induced quasiparticles

**Claim (verbatim).** "which originates from the inverse spin Hall effect of quasiparticles in the superconductor induced by magnons [20,21]." (Sec. III, p. 3)

**Internal evidence.** The voltage is angle dependent with the period of the magnetization, appears only with direct YIG/Nb contact, and is the even-in-current part [V(+I)+V(−I)]/2 of the injector current, as expected for a thermally driven magnon signal. These features point to a magnon spin current entering the Nb. The paper does not show the field-sign or geometry checks that tie the voltage to the inverse spin Hall effect specifically (for example, a sign reversal with the field, a dependence on the Nb voltage-contact separation, or the Nb thickness dependence used in [20]). The Nb is well below Tc during this measurement (Tc ≈ 6.5 K, base temperature 2-3 K), and the voltage is measured along a superconducting wire; how a dc voltage builds up there (charge imbalance near the normal Ti/Cu/Au contacts) is not discussed (Q-10).

**Literature.** Jeon et al. [20] (C-002, full text) report the same kind of signal in Nb on YIG, but as a transition-state effect: it "appears immediately below Tc (Tbase/Tc ≈ 0.96) and then it decays towards zero deep in the superconducting state." Here the signal is present at 2-3 K and negligible at 4-5 K, the opposite temperature trend. With the injector heating of App. E (about 1 K at these temperatures, for a different current), the Nb is at about T/Tc ≈ 0.5-0.6, still deep in the superconducting state. [21] was not opened.

**Alternatives.** (1) A thermoelectric voltage from the injector heating in the normal-metal contact leads: excluded in so far as it would not depend on the magnetization angle, and it is absent in the control. (2) A spin Seebeck or anomalous-Nernst-like voltage in a normal region of the Nb or its contacts that touches YIG: the control removes direct Nb/YIG contact for the whole wire, so it does not separate the superconducting wire from normal regions at its ends. (3) Quasiparticle inverse spin Hall effect, as claimed. Nothing in the paper separates (2) from (3).

**Standard practice.** The source study used thickness, current-density and contact-spacing dependences to identify the quasiparticle inverse spin Hall effect (P-24). None is shown here.

**Strongest reading.** A magnetization-angle-dependent voltage on the Nb, driven by the thermal magnon current and requiring direct YIG/Nb contact, shows that magnon spin current enters the Nb at 2-3 K. That it is the inverse spin Hall effect of quasiparticles is plausible but not shown, and its temperature dependence differs from the cited work.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 2(b); C-002
- **Would settle it:** The Nb voltage as a function of field sign, Nb voltage-contact separation and temperature through Tc on the same device, compared with the transition-state behaviour of [20].

### B-03: Largest at 3 K, negligible at 4-5 K

**Check.** In Fig. 2(b) the 3 K trace has the largest modulation (about 1-1.5 µV), 2 K smaller (about 0.5 µV), and 4 K and 5 K show at most a faint modulation at the scale of the noise. The claim matches the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: Governed by the gap and the magnon chemical potential, consistent with earlier work

**Claim (verbatim).** "These results indicate that the quasiparticle excitation originates from magnons and is governed by the interplay between the superconducting gap Δ and the magnon chemical potential δμ, consistent with previous studies [20,21]." (Sec. III, p. 3)

**Internal evidence.** That the excitation originates from magnons follows from B-01. That it is "governed by the interplay" between Δ and δμ is not tested: neither Δ nor δμ is varied or measured, and four temperatures with one injector current do not separate the two. The paper's own model (Eq. (3)) predicts that magnon-induced quasiparticle excitation at Is = 0 grows with temperature from 2 K to 5 K (see D-12: the reviewer's evaluation of Eq. (3) gives J(0)/J_N ≈ 1.98, 2.69, 3.31, 3.37 at 2, 3, 4, 5 K), while the measured Nb voltage falls to almost zero at 4-5 K. So the model the paper uses does not account for this temperature dependence either.

**Literature.** [20] (C-002) finds the largest signal right below Tc where "its interface superconducting gap matches the magnon spin accumulation", and a decay deep in the superconducting state. The present temperature trend is the reverse. "Consistent with previous studies" is therefore not supported by [20]. [21] was not opened.

**Alternatives.** The temperature dependence could be set by quasiparticle charge-imbalance relaxation, by heating of the injector, or by the Nb contacts, none of which are discussed.

**Standard practice.** A claim that a signal is governed by Δ against δμ would normally vary one of them (temperature through Tc, injector power, or field) and compare with a model (P-12).

**Strongest reading.** The Nb voltage is magnon driven and depends on temperature; what governs its temperature dependence is not established, and it differs from [20].

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 2(b), Eq. (3); C-002
- **Would settle it:** The Nb voltage measured through Tc and as a function of injector power, compared with the model's predicted quasiparticle excitation.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
