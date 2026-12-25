# Scrutiny, group D: Switching in the bilayer

### D-01: Bilayer switching ratio

**Check.** Loop height 0.69 Ω against a 1.0 Ω full step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b,c)
- **Summary:** Loop height 0.69 Ω against a 1.0 Ω full step.

### D-02: SOT switching in the SAF

**Claim (verbatim).** "Here, we demonstrate SOT-driven magnetization switching in a synthetic antiferromagnet (SAF) composed of a Co2MnGa(CMG)/MnGa bilayer." (Abstract)

**Internal evidence.** Fig. 3(c) shows loops at ±500, ±1000 and ±2000 Oe with opposite chirality for opposite field and no switching at 0 Oe.

**Literature.** Current-driven switching of MnGa/Co-Heusler antiparallel bilayers has been reported with heavy-metal caps [C-005] [C-006].

**Alternatives.** Joule-heating-assisted switching by the field alone would not reverse chirality with Hx as seen; heating helps but does not set the sign.

**Standard practice.** One device is shown; repeatability over devices is not stated (P-15).

**Strongest reading.** Current switches the antiparallel bilayer deterministically under an in-plane field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c)
- **Summary:** Current loops reverse with the sign of Hx and vanish at zero field, which heating alone cannot do.

### D-03: Same polarity, same mechanism

**Check.** Both stacks switch with the same chirality, as expected when MnGa dominates the moment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(d), 3(c)
- **Summary:** Both stacks switch with the same chirality, as expected when MnGa dominates the moment.

### D-04: Critical current densities

**Claim (verbatim).** "the magnetization switching current density in the coupled system increases from 2.4×107 A/cm2 to 3.5×107 A/cm2" (p. 7)

**Internal evidence.** With thresholds read as 24 and 16 mA and a 10 µm bar: 24 mA/(10 µm × 10 nm) = 2.4×10⁷ A/cm² for CMG/Al/MnGa (cap excluded, Al spacer included) and 16 mA/(10 µm × 4.5 nm) = 3.6×10⁷ A/cm² for the bilayer. Uniform current flow is assumed.

**Literature.** Not needed.

**Alternatives.** The comparison depends on how much current the Al layers carry; resistances differ (about 750 against 1540 Ω).

**Standard practice.** A stated criterion, a parallel-resistor estimate and an uncertainty.

**Strongest reading.** Current density in the stated thickness is about 1.5 times higher in the bilayer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(d), 3(c)
- **Would settle it:** State the criterion and the current shared by each layer.
- **Summary:** The values are reproducible only with an unstated choice of threshold and conducting thickness; the current in mA is lower in the bilayer.

### D-05: No zero-field switching

**Check.** The zero-field trace is flat.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c)
- **Summary:** The zero-field trace is flat.

### D-06: Device temperature

**Claim (verbatim).** "is approximately 389 K for CMG/Al/MnGa and 447 K for CMG/MnGa, both of which are below the Curie temperatures of the CMG and MnGa" (p. 7; S5)

**Internal evidence.** For the trilayer the 389 K uses a linear R(T) fit that lies about 4 Ω below the 300 K point; using that point and the rise from 750.5 to 758.8 Ω at 0.146 Ω/K gives about 357 K. The bilayer value extrapolates R(I) from 15.5 to 18 mA. The 500 µs pulses are longer than the 50 µs used, as the paper says, which makes the values upper-side estimates.

**Literature.** Not needed.

**Alternatives.** None that would push the temperature much higher.

**Standard practice.** Measured Curie temperatures of the device layers.

**Strongest reading.** Heating is substantial; the field-sign reversal shows switching is not purely thermal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Would settle it:** Measure M(T) of the bilayer.
- **Summary:** The estimates are rough and the Curie temperatures of the thin layers are not measured.

### D-07: Spin current must come from CMG

**Claim (verbatim).** "Since this bilayer contains no heavy metal layer or other spin current source, the spin current must originate from the CMG layer." (p. 7)

**Internal evidence.** The stack is GaAs/CMG/MnGa/Al. The argument assumes MnGa, the Al/MnGa interface and the GaAs/CMG interface produce no torque; none is measured. No MnGa-only reference exists. The authors can reply that the other materials are Al and GaAs; this favours CMG, but in the bilayer MnGa has unlike neighbours (CMG below, Al above).

**Literature.** Single Co2MnGa layers carry a self-induced damping-like torque [C-001]; this supports CMG as a candidate but not exclusivity.

**Alternatives.** Self-torque in MnGa from broken inversion symmetry between its two interfaces; interfacial spin–orbit torques at GaAs/CMG or MnGa/Al.

**Standard practice.** MnGa(3 nm)/Al on GaAs without CMG, or a reversed stacking order (P-17).

**Strongest reading.** The switching torque originates within the CMG/MnGa/Al stack on GaAs, with CMG a plausible source.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; paper: Fig. S6; C-001; C-005
- **Would settle it:** A CMG-free MnGa/Al reference and a harmonic measurement on it.
- **Summary:** The torque arises inside a heavy-metal-free stack, but elimination by stack listing does not show it is CMG.

### D-08: CMG/Mn control shows no switching

**Check.** The traces are flat over the range tested (±14 mA, 0 and ±200 Oe).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S6(b)
- **Summary:** The traces are flat over the range tested (±14 mA, 0 and ±200 Oe).

### D-09: Control excludes CMG self-switching

**Claim (verbatim).** "these results indicate that the switching does not originate from self-switching of the CMG layer." (S6, p. 22)

**Internal evidence.** Fig. S6(b) sweeps to ±14 mA at 0 and ±200 Oe, and S6 says no switching occurred before the breakdown current. With uniform flow and a 10 µm bar, 14 mA in 3.5 nm is 4.0×10⁷ A/cm², above the bilayer's 3.5×10⁷ A/cm², so the nominal current density was reached; the share carried by Mn is not given. The field was not matched: bilayer loops are shown only from ±500 Oe (Fig. 3c). The control's coercive field (about 2 kOe) also differs.

**Literature.** [C-001] reports self-induced torque in single Co2MnGa layers.

**Alternatives.** A CMG self-torque that switches only at the larger fields used for the bilayer.

**Standard practice.** A control matched in current density and in Hx (P-6).

**Strongest reading.** CMG/Mn does not switch up to its breakdown current at fields up to 200 Oe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S6, Fig. S6(b); paper: Fig. 3(c)
- **Would settle it:** Drive the control at 500–2000 Oe, or measure its damping-like efficiency.
- **Summary:** The control reached the bilayer's nominal current density, but only at 0 and ±200 Oe and in a different stack, so CMG self-switching at 500–2000 Oe is not excluded.

### D-10: Symmetry forbids CMG self-torque

**Claim (verbatim).** "such a spin current cannot produce a net SOT due to symmetry constraints." (S6, p. 22)

**Internal evidence.** The argument is stated for a system with mirror symmetry in the xy plane. The CMG in the paper has different materials above and below. The text cites a Fig. R1(c) that does not exist.

**Literature.** Aoki et al. agree that a centrosymmetric layer has no net torque, and measure a non-zero self-induced torque in CMG films, attributed to strain gradients [C-001].

**Alternatives.** Strain gradient and unequal interfaces.

**Standard practice.** Stating the condition and testing it.

**Strongest reading.** An ideal symmetric CMG slab has no net self-torque.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S6; C-001
- **Would settle it:** Measure the self-torque of the CMG film.
- **Summary:** True for an ideal mirror-symmetric layer; a film on a substrate or under MnGa lacks that mirror, and self-torque has been measured.

### D-11: SOT efficiency enhanced

**Claim (verbatim).** "the CMG/MnGa bilayer eliminates the need for an external spin current source, thereby enhancing the SOT efficiency." (p. 8)

**Internal evidence.** No SAF/heavy-metal device and no number for one is given. Removing a source layer does not by itself raise torque per unit current density.

**Literature.** Jono et al. found the SOT field about five times larger in MnGa/Co2MnSi/Ta than in MnGa/Ta, with the current halved [C-005]; a heavy-metal layer can be efficient.

**Alternatives.** Less shunting could lower total current while efficiency is unchanged or lower.

**Standard practice.** A like-for-like reference stack.

**Strongest reading.** The stack needs no heavy-metal layer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Compare χ and switching power against a Pt- or Ta-capped copy of the bilayer.
- **Summary:** No efficiency of a comparison stack with a heavy metal is measured or quoted.

### D-12: Lower current than Pt stacks

**Claim (verbatim).** "a lower critical switching current density is observed compared with Co-based Heusler alloy/MnGa/Pt heterostructures [36,37]." (p. 8)

**Internal evidence.** The paper gives no number, pulse width or field for [36] or [37].

**Literature.** [36] has a Pt cap [C-006]. The abstract of [37] describes MnGa/Co2MnSi/Ta and MnGa/Ta stacks, not Pt [C-005]. Neither abstract gives a current density.

**Alternatives.** Differences of pulse width, field and thickness.

**Standard practice.** A table of the compared values and conditions.

**Strongest reading.** [36] and [37] are related heavy-metal-capped devices.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006
- **Would settle it:** Quote the reference current densities with their conditions, and correct the material for [37].
- **Summary:** No reference values are quoted, the full texts were not reachable, and [37] uses Ta rather than Pt.

## Group D summary

- Verdicts: 5 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-07, D-11
- Registry changes made in this phase: none
