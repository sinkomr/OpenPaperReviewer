# Phase 3, Group G: Framing and significance

Re-read for this group: the Introduction (pp. 1-2), the Conclusions (p. 10), the abstract, Fig. 6 and Fig. S9(b),(c), and the texts of references [28] (C-001), [30] (C-002), [59] (C-003), with the abstracts of [29] (C-014), [31] (C-004) and [32] (C-023). Quantities recomputed: the share of the measured conductance carried by the fitted 2DEG, and the single-band Hall mobilities at 100 to 300 K.

### G-01: Limited prior work on STA epitaxy on STO and KTO

**Check.** The sentence cites [28] to [30]. [28] reports STA grown on STO (and on other substrates) and [29] STA on KTO [C-001, C-014]; [30] reports STA on LSAT, not on STO or KTO [C-002]. "A limited number of studies" is a judgement the cited works do not contradict, and I name no uncited study on STO or KTO. One of the three citations does not concern the substrates named, which is a small error of citation form (P-7).

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-001; C-014; C-002
- **Would settle it:** A citation to a study of STA on STO or KTO in place of [30], or a statement of what [30] covers.

### G-02: A metallic overlayer couples directly to the 2DEG, unlike capped LAO/STO

**Check.** A metal film in direct contact with the interface is a real design difference from a capped LAO/STO [C-004]. Three qualifications. "Interfacial 2DEG" presupposes D-09. The paper puts nearly all the conduction in the film at 100 to 300 K (D-03), and at 2 K its own fitted 2DEG carries about 0.05 % of the measured conductance (D-09), so the rest of the stack, above all the metallic film, shunts the interface rather than giving access to it. And the cited abstracts [31, 32] do not discuss access to the interface: [32] describes 2DEGs formed "by the simple deposition of Al metal onto KTaO3" [C-023], a metal-on-oxide route of its own, and capped 2DEGs are contacted and gated routinely (P-13).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-09
- **Basis:** C-004; C-023; paper: Sec. III.B, p. 5
- **Would settle it:** Evidence that the interface, not the film, carries the current (see D-09), and a comparison with metal-on-oxide cases such as [32].

### G-03: Promising platform for spin-charge interconversion and non-linear magnetotransport

**Check.** The paper reports no spin-charge conversion (no spin pumping, spin-orbit torque or Edelstein measurement) and no non-reciprocal transport. If "non-linear magnetotransport" means the non-linear Hall curve of Fig. 6, that is shown, but it signals multi-band transport in general (D-04). "Promising" and "efficient" rest on the Rashba value (F-02), and the metallic film, which carries nearly all the current at high temperature (D-03) and presumably also at 2 K, since the fitted 2DEG and substrate carry under 1 % of the measured conductance (D-06, D-09), would short out an interface signal. As written the sentence is too vague to test; it becomes testable with a defined measurement and figure of merit, for example a spin-orbit-torque efficiency or a unidirectional magnetoresistance (P-11, P-13).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Sec. III (no spin-charge conversion or non-linear transport measured)
- **Would settle it:** A spin-pumping, spin-orbit-torque or unidirectional-magnetoresistance measurement on the structure.

### G-04: STA/STO established as a high-mobility, strong-SOC platform

**Claim (verbatim).** "These results establish STA/STO as a high-mobility platform with exceptionally strong spin-orbit coupling, offering new pathways for oxide-based spin-orbitronic devices." (Abstract (last sentence); Conclusions)

**Internal evidence.** The sentence rests on two results. (1) High mobility: the 2DEG mobility of about 3000 cm² V⁻¹ s⁻¹ comes from a three-carrier fit with three of six parameters fixed (D-04, D-09), for a channel that carries 0.03 to 0.05 % of the measured conductance (F-07). The mobilities obtained without that model are single-band Hall values of 25 cm² V⁻¹ s⁻¹ at 300 K and about 740 cm² V⁻¹ s⁻¹ at 100 K for the 11.4 nm film (Fig. S9(b)). The paper's own comparison is with "canonical" LAO/STO, for which [31] reports mobilities above 10,000 cm² V⁻¹ s⁻¹ (D-11). (2) Strong spin-orbit coupling: α_R = 1.2e-12 eV m is not established (F-02), is not shown to belong to the interface (F-07), and ranks fifth of seven oxide systems in the paper's own Fig. 5(d) (F-05), which does not support "exceptionally strong". No device-relevant quantity (spin-charge conversion, gate control, non-reciprocal transport) is measured (G-03), and the metallic film that carries nearly all the current shunts any interface signal (G-02).

**Literature.** [31] reports LAO/STO mobilities above 10,000 cm² V⁻¹ s⁻¹ in its abstract [C-004]. [28] reached a three-carrier description of STA/STO only with independent measurements fixing parameters, and calls it semi-qualitative [C-001]. [30] and [59] report Rashba parameters of the same order for films on insulating LSAT, where no STO interface exists [C-002, C-003].

**Alternatives.** The high-mobility carriers may sit in the film, in the reduced STO below it, or in an interface layer; [28] reports that STA on insulating GdScO3 is orders of magnitude more resistive than STA on STO, so the low resistivity is not a property of the STA slab alone [C-001]. The strong spin-orbit coupling of a 5d metal is also a bulk property of the film. The paper's data do not distinguish these.

**Standard practice.** A "platform" conclusion needs the two properties shown in the same isolated interfacial channel, and at least one device-relevant measurement; the paper shows neither (P-11, P-12, P-13).

**Strongest reading.** STA/STO samples show a very low low-temperature resistivity (B-01), a very large magnetoresistance (C-01) and a low-field cusp that is fitted with a Rashba-like parameter of order 1e-12 eV m. "Establish ... a high-mobility platform with exceptionally strong spin-orbit coupling" goes beyond that.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-09, F-02
- **Basis:** paper: Sec. III.B, pp. 5-10; Fig. 6, p. 11; Fig. 5(d), Fig. 6(c)
- **Would settle it:** The settling items of D-09, F-02 and F-07, plus one device-level measurement.

### G-05: High mobility with giant spin-orbit coupling said to be a major challenge

**Check.** The abstract opens with a motivation sentence; neither it nor the Introduction gives a source or a measure for the "major experimental challenge". The paper's own Fig. 5(d) lists 5d-oxide interfaces (Al/KTO, EuO/KTO) with larger Rashba values than STA, and [29] reports weak antilocalization at STA/KTO with a mobility of 430 cm² V⁻¹ s⁻¹ [C-014], so strong coupling together with sizeable mobility is not evidently absent from the literature. "highly promising", "high carrier mobility" and "major experimental challenge" are undefined, so the sentence cannot be tested as written. It becomes testable as a comparison of mobility and Rashba coupling across named 5d-oxide interfaces (P-13).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract, p. 1 (no source or measure of the challenge is given)
- **Would settle it:** A cited comparison of mobility and Rashba coupling across named 5d-oxide interfaces that shows the gap, or rewording as motivation.

## Group G summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: G-05 was added (the first sentence of the abstract, a motivation statement), because the coverage check showed that no claim covered it. It is in `02_claims_registry.md` and in the coverage table.
