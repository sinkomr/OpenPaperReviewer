# Phase 3, Group C: Heat capacity and entropy

Constants used: R = 8.314 J mol⁻¹ K⁻¹; R ln 2 = 5.763 J mol⁻¹ K⁻¹. "mol" is per formula unit, which holds one Co.

### C-01: Two-Debye lattice fit

**Check.** Eq. (1) evaluated with the quoted parameters gives 198.6 J mol⁻¹ K⁻¹ at 200 K and 114 at 100 K, matching the data of Fig. 3(a) (about 199 and 114), and N1 + N2 = 11.27 as stated, against 12 atoms. The fit over 30–200 K is as described. Two notes: the parameters are given to five figures with no uncertainties (P-3), and a fit that stops at 30 K does not constrain the lattice term at 2–10 K, where it is later used; that is taken up under C-07 and in the methods review, and does not affect this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted Debye parameters reproduce the 30–200 K data of Fig. 3(a) when Eq. (1) is evaluated.

### C-02: A heat-capacity maximum near 2.2 K

**Check.** The inset of Fig. 3(a) shows a maximum of about 6.0 J mol⁻¹ K⁻¹ at 2.2 ± 0.1 K, and Fig. 3(c) has Cmag/T peaking at 2.86 J mol⁻¹ K⁻² near 2.05 K; the two agree (2.86 × 2.05 = 5.9). The inset axis is labelled Cp although the caption calls it Cp/T; the values show the axis label is the right one. Only three points lie below the maximum, the lowest at about 1.9 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3(a) inset shows a maximum of about 6.0 J/mol/K at 2.2 K, consistent with Fig. 3(c).

### C-03: The anomaly is broad, not λ-type

**Claim (verbatim).** "the anomaly is broad rather than the sharp λ-type feature typically associated with a conventional long-range magnetic ordering transition" (Sec. III C, p. 4)

**Internal evidence.** The inset of Fig. 3(a) is the only evidence. The data start at about 1.9 K and the maximum is at 2.2 K: three points lie on the low-temperature side. Whether an anomaly is λ-shaped is a statement about both of its sides, and one is missing. On the measured side Cp falls from 6.0 to about 3.3 J mol⁻¹ K⁻¹ between 2.2 and 3.5 K and then decays slowly to 1.6 at 8 K; a λ anomaly also has a high-temperature tail.

The height is informative. The peak is 6.0 J mol⁻¹ K⁻¹ = 0.72 R per Co, almost entirely magnetic (lattice model: 0.005 J mol⁻¹ K⁻¹ at 2 K). That exceeds the two-level Schottky maximum (0.44 R = 3.65 J mol⁻¹ K⁻¹) and the maximum for isolated antiferromagnetic spin-1/2 pairs (0.51 R per spin = 4.25 J mol⁻¹ K⁻¹). The anomaly is cooperative.

**Literature.** In the compound the paper cites for similar behaviour, the specific-heat anomaly is called broad "in stark contrast to the sharp λ-like phase transition" of a sister compound, and the absence of long-range order was confirmed by neutron diffraction [C-007].

**Alternatives.** A λ anomaly whose lower side is unmeasured; a transition rounded by inhomogeneity (A-01); a broad short-range-order maximum. The data do not separate these.

**Standard practice.** Data to well below the anomaly (P-23, P-18). The claim needs this.

**Strongest reading.** Cp has a cooperative magnetic maximum of 0.72 R at 2.2 K whose shape is not determined because the measurement ends 0.3 K below it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a) inset; Fig. 3(c); C-007
- **Would settle it:** heat capacity to 0.4 K or below with fine temperature steps through 2.2 K.
- **Summary:** With three points below a 2.2 K maximum, the data cannot show whether the anomaly is broad or λ-shaped; its 0.72 R height shows it is cooperative.

### C-04: Short-range correlations rather than long-range order

**Claim (verbatim).** "This broad feature therefore more likely reflects the development of short-range magnetic correlations rather than the onset of long-range magnetic order." (Sec. III C, p. 4; Sec. III E: "even in the absence of long-range magnetic order")

**Internal evidence.** The inference rests on C-03, and no probe of order is reported: no data below 1.9 K, no neutron diffraction, μSR, NMR or ac susceptibility (P-23). The data show what an easy-axis antiferromagnet ordering at 2.2–3 K would:

1. Within 1 K below its maximum χ drops by 28 % for H ∥ a, 17 % for H ∥ c, 5 % for H ⊥ a,c (B-03).
2. For H ∥ a, dM/dH peaks at 1.1 T with hysteresis (B-02), as at a spin flop.
3. For H ⊥ a,c, dM/dH has a zero-field peak (B-02), as a canted moment gives.
4. The heat-capacity peak reaches 0.72 R (C-03).

None proves order; together they leave it as likely. The paper calls the 2.22 K anomaly one "whose microscopic origin remains to be clarified" (Sec. III E), yet states the absence of long-range order as fact. Entropy gained above the maximum (C-07) shows correlations above 2.2 K, not what forms below.

**Literature.** The comparison compound has a susceptibility peak near 3 K, metamagnetic steps at 1 and 3 T, a 0.05 μB moment, and neutron-confirmed order at 3.44 K [C-002]. The orthorhombic polymorph orders near 6.5 K [C-012]; short-range order in γ-BaCo2(PO4)2 was shown by neutron diffraction [C-007].

**Alternatives.** Order at 2.2–3 K; a disorder-broadened transition; spin freezing. None is tested.

**Standard practice.** A probe of static order, or sub-2 K thermodynamics (P-7).

**Strongest reading.** Correlations build up below about 10 K and give anomalies at 2.2–3.1 K; whether the state below is ordered is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), (d)–(f); Fig. 3(a) inset; C-002; C-007; C-012
- **Would settle it:** neutron diffraction or μSR below 2 K, or thermodynamics to 0.4 K.
- **Summary:** No measurement tests for order, and the susceptibility drop, spin-flop-like feature and 0.72 R peak are equally those of an antiferromagnet ordering near 2–3 K.

### C-05: Field raises Cmag above 4 K and lowers it below

**Check.** Fig. 3(b): at 2–3.5 K Cmag falls with field (5.45 to 2.57 J mol⁻¹ K⁻¹ at 2 K between 0.5 and 4.5 T); at 4 K it is flat near 2.9–3.0; at 4.5 and 5 K it rises (2.32 to 2.78 at 5 K). Fig. 3(c) shows the same crossing at 3.9 ± 0.2 K. The sentence says "magnetic entropy" for the low-temperature half where the panels show heat capacity; the observation is as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3(b), (c) shows Cmag falling with field below about 4 K and rising above it.

### C-06: The crossover coincides with the susceptibility maximum

**Claim (verbatim).** "This crossover temperature coincides with the temperature at which the … magnetic susceptibility reaches its maximum." (Sec. III C, pp. 4–5)

**Internal evidence.** The crossing of the Cmag/T curves in Fig. 3(c) is at 3.9 ± 0.2 K. The heat capacity was measured with H ∥ c, and for that direction the 0.1 T susceptibility maximum is at 2.85 ± 0.1 K (digitized, Fig. 2e); it moves lower with field and is gone above 2 K by 2 T. For the other directions it is at 3.07 and 2.41 K. The two temperatures differ by about 1 K, five times the reading uncertainty.

They are also not expected to coincide. From the Maxwell relation (∂S/∂H)T = (∂M/∂T)H, the field derivative of C/T is ∂²M/∂T², so C/T is field-independent where M(T) has an inflection point, not where it has a maximum. The digitized H ∥ c curve has its steepest negative slope between 4 and 5 K (−0.0148 emu mol⁻¹ Oe⁻¹ K⁻¹, against −0.0138 between 3.5 and 4 K and −0.0133 between 5 and 6 K), which is where the crossing is. The heat-capacity and magnetization data are thus consistent with each other; the sentence describing them is not.

**Literature.** None needed.

**Alternatives.** None: this is a comparison of two numbers in the paper.

**Standard practice.** P-14, P-16.

**Strongest reading.** The crossing at about 4 K matches the inflection of χ(T), roughly 1 K above the susceptibility maximum.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); Fig. 2(e)
- **Would settle it:** correcting the sentence; the two temperatures are 3.9 K and 2.85 K.
- **Summary:** The Cmag/T crossing is at 3.9 K, but the H ∥ c susceptibility maximum is at 2.85 K; thermodynamics ties the crossing to the inflection of χ(T).

### C-07: Entropy of 4.848 J/mol/K at 9.57 K, 84 % of R ln 2

**Check.** Fig. 3(d) reaches 4.85 at 9.57 K in zero field, and 4.848/5.763 = 84.1 %, as stated. The paper says plainly that the integral starts at the lowest measured temperature and is therefore a lower bound. Two notes on the number. At 9.57 K the modelled lattice term (0.52 J mol⁻¹ K⁻¹ from Eq. 1) is half the size of the magnetic term (0.10 × 9.57 = 0.96), and the model was fitted only above 30 K, so the upper part of the integral has an unquantified systematic uncertainty, probably a few per cent of R ln 2 (P-4, P-24). And the value is quoted to four figures with no uncertainty (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3(d) gives 4.85 J/mol/K between 1.93 and 9.57 K, which is 84 % of R ln 2 as stated.

### C-08: An effective doublet (spin-1/2) ground state

**Claim (verbatim).** "The recovered entropy approaching R ln 2 suggests that the low-temperature magnetic degrees of freedom are dominated by an effective doublet" (Sec. III C, p. 5; Title and Abstract: "effective S = 1/2")

**Internal evidence.** The entropy argument is weaker than the sentence suggests, but the conclusion has independent support in the paper.

Entropy. 84 % of R ln 2 is recovered between 1.93 and 9.57 K (C-07). The part below 1.93 K is not small: Cmag there is 2.82 × 1.93 = 5.4 J mol⁻¹ K⁻¹. If it fell as T³ below that point the missing entropy would be 5.4/3 = 1.8 J mol⁻¹ K⁻¹ and the total 6.7, or 116 % of R ln 2; as T², 131 %. For the total to stay at R ln 2 only 0.92 J mol⁻¹ K⁻¹ may lie below 1.93 K, which requires Cmag to fall at least as fast as T⁶, that is, an activated (gapped) form. A gap is plausible for an anisotropic Co2+ magnet, so this does not contradict a doublet, but it means the measured window cannot by itself distinguish "a doublet" from "somewhat more than a doublet", and Cmag/T is still 0.10 J mol⁻¹ K⁻² at the upper limit.

Magnetization. The 9 T moments (3.1, 2.5, 2.1 μB) equal g/2 with the g values obtained independently from the 10–20 K Curie constants assuming S = 1/2 (6.5, 4.8, 5.1; B-01, B-08). That agreement, in three directions, is what an effective spin-1/2 predicts, and it is a second line of evidence (P-11).

**Literature.** For Co2+ in octahedral coordination "the crystal field and spin-orbital coupling can lead to a Kramers doublet with the effective spin-1/2 as the ground state" [C-003]; this is the established expectation, and the paper's result fits it.

**Alternatives.** A low-lying second doublet contributing below 10 K would raise the entropy above R ln 2; the missing entropy below 1.93 K leaves room for this, but the magnetization check argues against it.

**Standard practice.** Entropy integrated from well below the anomaly, with the lattice term fixed by a non-magnetic reference (P-24); here both are missing, which limits the entropy argument but not the conclusion.

**Strongest reading.** The claim as written: the data suggest, and are consistent with, an effective doublet.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), (d); Fig. 2(a), (d)–(f); C-003
- **Summary:** An effective doublet is supported by the entropy lower bound and, independently, by saturation moments equal to g/2 from low-temperature Curie constants.

### C-09: Fields suppress the anomalies and reduce the recovered entropy

**Claim (verbatim).** "Applied magnetic fields suppress these anomalies and reduce the recovered magnetic entropy" (Abstract, p. 1)

**Internal evidence.** Both halves are shown. The susceptibility maximum leaves the measured range by 2 T (B-04); the low-temperature peak of Cmag/T falls from 2.86 to 1.31 J mol⁻¹ K⁻² at 4.5 T (Fig. 3c); and the entropy change between 1.93 and 9.57 K falls monotonically from 4.85 to 4.28 J mol⁻¹ K⁻¹ (Fig. 3d). "Recovered" must be read as the paper defines it: the entropy gained within that window, with every curve set to zero at 1.93 K, not the absolute entropy.

**Literature.** Not needed.

**Alternatives.** Not applicable to the observation.

**Standard practice.** Met for an observation; the window should be stated wherever the number is used.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)–(f); Fig. 3(c), (d)
- **Summary:** Fig. 3(c), (d) shows the low-temperature peak shrinking and the 1.93–9.57 K entropy change falling from 4.85 to 4.28 J/mol/K by 4.5 T.

### C-10: Reduced entropy indicates enhanced frustration

**Claim (verbatim).** "the applied magnetic field suppresses the magnetic entropy, indicating an enhancement of magnetic frustration" (Sec. III E, pp. 6–7; Abstract: "suggesting further enhancement of frustration under field")

**Internal evidence.** The observation is real (C-09). The inference does not follow from it, for three reasons that can be checked in the paper's own figures.

1. The quantity is a difference inside a window. Every curve of Fig. 3(d) is set to zero at 1.93 K. A smaller ΔS in a field means less entropy is gained between 1.93 and 9.57 K, not that entropy is missing.
2. The entropy moves out of the window. Fig. 3(c) shows Cmag/T at 9.57 K doubling with field, from 0.10 to 0.21 J mol⁻¹ K⁻², and rising with field everywhere above 4 K: the field shifts magnetic entropy to higher temperature, as a Zeeman splitting does in any magnet, and the integral is cut off while that weight is still arriving.
3. The size is what thermodynamics requires from the measured magnetization. From (∂S/∂H)T = (∂M/∂T)H with M = χH, the change of S at fixed T is ∫(∂χ/∂T) H dH. At 9.57 K the H ∥ c susceptibility has slope about −0.008 emu mol⁻¹ Oe⁻¹ K⁻¹ (digitized: 0.1461 at 8 K, 0.1146 at 12 K), giving −0.008 × (4.5 × 10⁴ Oe)²/2 = −8.1 × 10⁶ erg mol⁻¹ K⁻¹ = −0.8 J mol⁻¹ K⁻¹ at 4.5 T. At 2 K the slope is positive below about 2 T and negative above, and the same integral is 0 ± 0.3. The predicted change of the window entropy is −0.8 ± 0.4 J mol⁻¹ K⁻¹; the observed change is 4.28 − 4.85 = −0.57. The reduction is accounted for by a susceptibility that decreases with temperature at 10 K, which every paramagnet and antiferromagnet has.

Nothing in this distinguishes a frustrated magnet from an unfrustrated one.

**Literature.** Of the two papers cited as precedent, one reports the same observation and reads it as "substantial fluctuations", not as enhanced frustration [C-005]; the other draws the inference the present paper draws, for an entropy integrated to 20 K that saturates below R ln 2 [C-006]. Neither tests the inference. In [C-005] the integral also starts at 2 K, but it runs across the 27 K transition to 40 K with a measured lattice reference; the text of [C-006] does not state its lower limit.

**Alternatives.** Ordinary Zeeman redistribution of entropy (items 2 and 3). The paper does not consider it.

**Standard practice.** Absolute entropy from well below the anomaly to where Cmag vanishes, at each field (P-24); a frustration claim needs a measure of frustration (P-22), which a window entropy is not.

**Strongest reading.** The entropy gained between 1.93 and 9.57 K decreases with field. No narrower statement about frustration is supported.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), (d); Fig. 2(e); C-005; C-006
- **Would settle it:** entropy at each field integrated from below 0.5 K to above 30 K with a measured lattice reference; if the high-temperature totals agree, nothing is "suppressed".
- **Summary:** The entropy change is a window difference that the Maxwell relation reproduces from the measured χ(T, H); it shows Zeeman redistribution, not enhanced frustration.

### C-11: Similar behaviour reported in Na2Co2TeO6 and K2Co2TeO6

**Check.** Both sources were read. For Na2Co2TeO6 the entropy released from 2 to 40 K "amounts to only 70% of the expected molar value 2R ln 2 … and it further decreases with increasing field" [C-005]. For K2Co2TeO6, "applying field on K2Co2TeO6 enhances the residual entropy instead of reducing it, which implies that applying field on K2Co2TeO6 increases the level of frustration" [C-006]. The statement that similar behaviour has been reported is accurate. What the precedent is worth for the inference is judged under C-10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both cited papers report a field-reduced entropy release; one of them draws the same frustration inference.

## Group C summary

- Verdicts: 7 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (D-06, D-09, E-01, E-02, E-03); C-08 (E-10); C-02 and C-03 (E-01)
- Registry changes made in this phase: none
