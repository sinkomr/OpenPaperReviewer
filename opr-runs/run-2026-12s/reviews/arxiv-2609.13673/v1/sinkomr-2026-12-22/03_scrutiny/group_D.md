# Group D: Microwave loss

### D-01: Lithography is not a variable

**Claim (verbatim).** "Any differences in the measured Qi can therefore be attributed to the sulfur-treated surface rather than to changes in the lithography process." (App. E.3)

**Internal evidence.** The order differs (Fig. S8, App. E.3): passivated chips are treated first and then baked at 110 °C, coated, exposed and developed in TMAH before Nb. The passivated chips also get an extra 2-minute dehydration bake. So the interface that enters the resonator is a passivated surface after resist contact and alkaline developer, not the surface of App. E.2 loaded within 10 minutes. Developer also acts on the other chips' native oxide. The same recipe does not mean the same effect on different surfaces. The characterized films are not stated to have gone through lithography (App. C, E.2 "patterned or unpatterned").

**Alternatives.** Developer removing or oxidizing the S layer; resist residue; chip-to-chip variation; packaging.

**Standard practice.** Surface analysis of a processed witness in the exposed window (P-16), replicate chips (P-12).

**Strongest reading.** The nominal resist, dose and developer were the same. That Qi differences isolate the sulfur treatment does not follow, and nothing shows that the resonator interfaces are those characterized.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. E.2, E.3, Fig. S8, App. C.1
- **Would settle it:** SIMS or STEM on the Nb–InP interface of a measured resonator chip.
- **Summary:** Passivated resonator surfaces saw bake, resist and developer before Nb; the interface was not characterized.

### D-02: Single-photon Qi values

**Check.** Fig. 6b at ⟨n⟩ ≈ 1 reads 1.29e5, 9.7e4, 8.4e4 (±5 %). They are the best of three per chip; the milled 8.4e4 is the only milled resonator measured near one photon (see D-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plot.

### D-03: Passivated resonators

**Check.** Fig. 6b: 9.3e4, 9.7e4, 5.6e4. Agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plot.

### D-04: Milled resonators at lowest power

**Claim (verbatim).** See registry. (Sec. II, p.9)

**Internal evidence.** At 900 dpi (Fig. 6b), only milled resonator A has data near ⟨n⟩ = 1. Resonator C starts near ⟨n⟩ = 25 with a large error bar; resonator B (the 4.0e4 one) starts near ⟨n⟩ = 250. The other six resonators reach ⟨n⟩ ≈ 1. The paper does not say so.

**Strongest reading.** At each resonator's lowest measured power the values are as stated; they are not a single-photon comparison.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Would settle it:** Low-power data for milled B and C, or a statement of why they are absent.
- **Summary:** Two of three milled resonators were not measured near single-photon power.

### D-05: Comparable microwave response

**Claim (verbatim).** "Despite these materials improvements, the microwave response is comparable across the three preparations." (Abstract)

**Internal evidence.** At low power the as-received resonator is highest in every position: A 129/93/84, B 122/97/40, C 108/56/80 (thousands; as-received/passivated/milled). The ranges are 108–129, 56–97, 40–84. There is one chip per condition, so chip-to-chip scatter is unknown.

**Literature.** Resonators processed identically on one chip can span a range of Qi, and a single resonator measurement can carry large uncertainty [C-011].

**Alternatives.** "Comparable" may reflect a common floor, or noise larger than any treatment effect.

**Standard practice.** Several chips per condition and a stated criterion for equivalence (P-10, P-12).

**Strongest reading.** Neither treatment improved Qi on these chips. Equivalence within a stated margin is not shown; the values differ by up to about three times.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b; C-011
- **Would settle it:** Several chips per preparation, fabricated and measured in matched batches.
- **Summary:** "No improvement" is shown; "comparable" is not defined and one chip each cannot set it.

### D-06: No simple improvement

**Check.** Fig. 6b supports the null as worded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** As-received is highest in each position.

### D-07: Not primarily limited by the buried interface

**Claim (verbatim).** "These results suggest that the present devices are not primarily limited by dielectric loss at the buried Nb–InP interface." (Abstract)

**Internal evidence.** Loss as 1/Qi at ⟨n⟩ ≈ 1, resonator A: as-received 7.8e-6, passivated 10.8e-6, milled 11.9e-6. The three chips therefore differ in total loss by up to about half of the as-received value, the treated ones being worse; with one chip each, preparation is not separated from chip-to-chip scatter [C-011]. For the milled chip most of the excess over as-received disappears at high power (excess 4.1e-6 at low, 1.4e-6 at high), as expected for added TLS-like loss. No participation-ratio estimate is given. The passivated resonator interface is uncharacterized (D-01).

**Alternatives.** Each preparation may add loss while removing other loss; a floor common to all chips may hide interface changes.

**Standard practice.** Participation analysis, TLS extraction and replicates (P-11, P-12).

**Strongest reading.** The as-received native oxide is not shown to be the main limit, since removing it did not raise Qi; the loss differs noticeably between the chips, for reasons not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 6b, App. E.3; C-011
- **Would settle it:** Geometry series varying interface participation, with TLS loss extracted, on verified interfaces.
- **Summary:** No treatment helped, but the chips differ in loss and the interface share is not quantified.

### D-08: Weak power dependence, not strongly TLS-limited

**Claim (verbatim).** See registry. (Sec. II, p.10)

**Internal evidence.** (1/Qi,low − 1/Qi,high) / (1/Qi,low): as-received A (1.29e5 → 1.8e5) 28 %; passivated A (9.3e4 → 1.17e5) 20 %; passivated C (5.6e4 → 6.6e4) 15 %; milled A (8.4e4 → 1.43e5) 41 %. These are lower limits on the saturable part, since Qi is still rising at the top power. No TLS fit is made.

**Strongest reading.** Power-independent loss is the larger part (up to about 60–85 %), with a non-negligible saturable part, largest for the milled chip.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Would settle it:** Fit of 1/Qi(n) with a TLS saturation model and temperature sweep.
- **Summary:** A 15–40 % saturable share is a minority, not negligible.

### D-09: Dominant loss is substrate, quasiparticle or package

**Claim (verbatim).** "while the dominant microwave loss is likely associated with other channels such as substrate, quasiparticle, or package-related losses." (Abstract)

**Internal evidence.** No reference device, second substrate, second package, temperature sweep or frequency study tests any of the three. The only support is elimination, which rests on D-07. The power dependence (D-08) does show that most low-power loss is not saturable over this range.

**Literature.** Phononic (substrate) loss in GaAs resonators shows Qi rising with frequency and weak power dependence [C-001]. Here the as-received Qi falls from A to C, whose simulated frequencies rise 4.52 → 5.74 GHz (Table S2, assuming the labels correspond); too few points and too narrow a range to decide.

**Alternatives.** Interface or surface loss that does not saturate; film-related loss (the films contain O and have Tc 8.1 K); stray light; vortices.

**Standard practice.** P-13.

**Strongest reading.** Most of the measured loss is power-independent; its origin is not identified. The three named channels are candidates.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Fig. 6b, Sec. III, Table S2; C-001
- **Would settle it:** The same Nb process on a low-loss non-piezoelectric substrate in the same package, and Qi(T).
- **Summary:** No measurement tests any of the named channels.

### D-10: Aggressive oxide removal degrades performance

**Claim (verbatim).** "aggressive oxide-removal processes can introduce additional damage and degrade performance" (Abstract)

**Internal evidence.** Damage from milling is well shown (A-02). On performance: milled A is 35 % below as-received A at one photon on one chip; milled B (4.0e4) has a strongly asymmetric line shape that the paper attributes to parasitic reflections from discontinuities (App. G.2), so it cannot be assigned to the interface; passivated C (5.6e4) is lower than milled C. In the authors' favour, the milled chip is below the control at all three positions (84/129, 40/122, 80/108), though B and C are read at different photon numbers.

**Alternatives.** Chip-to-chip variation, the B resonance's microwave environment, and resist being ion-milled before lift-off (Fig. S8).

**Standard practice.** Replicate chips and a milling-dose series (P-5, P-10).

**Strongest reading.** Milling introduced structural damage, and the one milled chip did worse than the one control chip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, App. G.2, Fig. S8
- **Would settle it:** Qi against milling dose on several chips.
- **Summary:** Damage is shown; its effect on Qi rests on one chip with a confounded resonator.

### D-11: Power calibration

**Check.** −76 dB fixed plus −23 dB datasheet loss gives −99 dB; the photon-number formula is dimensionally correct. No uncertainty or cold calibration is given, which affects the ⟨n⟩ axis by some dB, not Qi.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic consistent; uncalibrated to the chip.

### D-12: CPZM fit of the asymmetric resonance

**Check.** Published method [C-008]; Fig. S10d–f shows an acceptable fit. The same method is not applied to other resonances as a cross-check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reasonable, disclosed choice.

## Group D summary

- Verdicts: 5 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
