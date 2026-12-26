# Phase 3: Group C: Superconducting and transport properties

### C-01: Tc across the temperature series

**Claim (verbatim).** "For samples treated at 130 and 150 °C, Tc remained approximately 9.17 K, close to 9.18 K for the untreated reference. It decreased to 9.00 K at 180 °C and 8.88 K at 200 °C, then fell to 7.39 K at 250 °C." (Sec. 3.3, Fig. 4, Table S2)

**Internal evidence.** Table S2 and Fig. 4 agree; ΔTc 0.03–0.06 K to 200 °C, against a shift of 0.18 K at 180 °C.

**Literature.** Not needed.

**Alternatives.** Film-to-film variation: samples share a parent wafer. Thermometry offsets are not discussed, but 0.18 K is several transition widths.

**Standard practice.** One film per condition and no stated temperature accuracy; neither changes the reading.

**Strongest reading.** As written for these films.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2; paper: Fig. 4
- **Summary:** Text, figure and table agree; transitions are sharp. One film per temperature.

### C-02: RRR across the temperature series

**Check.** Matches Table S2 and Fig. 4c. The ratio does not depend on film thickness or contact geometry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2
- **Summary:** Matches the table; a geometry-independent ratio.

### C-03: Room-temperature resistivity

**Claim (verbatim).** "Room-temperature resistivity varied nonmonotonically from 22.29 to 27.18 µΩ·cm among the treated samples in the temperature series, compared with 19.03 µΩ·cm for the untreated film." (Sec. 3.3, Table S2)

**Internal evidence.** With ρ(10 K) = ρ(300 K)/RRR, the difference ρ(300)−ρ(10) is 16.0 (untreated), 21.8, 19.1, 20.1, 17.6, 14.9 and 13.0 µΩ·cm (130 °C to long 250 °C). The 130 °C film has higher RRR than the reference but 35% higher ρ(300 K).

**Literature.** Impurity scattering adds nearly a constant to ρ(T) (Matthiessen), so this difference should be nearly the same in all pieces of one film.

**Alternatives.** Thickness variation, coupon geometry, current path or oxidised or etched thickness. No uncertainty on d is given.

**Standard practice.** State d, how measured, and the geometry factor uncertainty.

**Strongest reading.** The listed values were obtained; they do not show a treatment effect on ρ(300 K).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S2
- **Would settle it:** Measure thickness and geometry of each coupon, or compare the same coupon before and after treatment.
- **Summary:** The implied temperature-dependent part varies from 13 to 22 µΩ·cm, so the differences in absolute ρ are not reliable.

### C-04: 180 °C as best balance

**Claim (verbatim).** "Among the conditions tested, 180 °C offered the most favorable balance between these two objectives." (Sec. 3.3)

**Internal evidence.** 130 and 150 °C leave more than half the signal as pentoxide; 200 and 250 °C give similar chemistry with lower Tc and RRR.

**Literature.** Not needed.

**Alternatives.** Another temperature between 150 and 180 °C, or other pulse numbers, might do better; the wording is limited to conditions tested.

**Standard practice.** The two objectives are those the sentence names; Cl and microwave loss are outside it.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Table S2
- **Summary:** Among the five temperatures, 180 °C combines metal-dominated spectra with a higher Tc and RRR than 200 °C.

### C-05: Tc and microwave loss

**Check.** [C-006] reports Tc 9.28 to 8.49 K with a factor of four lower TLS loss after nitrogen passivation. A different treatment, which is enough for "not necessarily".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006
- **Summary:** The cited resonators had lower Tc and about four times lower TLS loss.

### C-06: Similar spectra at 10, 25, 50 pulses

**Claim (verbatim).** "The Nb 3d XPS spectra showed broadly similar features across the three samples" (Sec. S5.1, Figs. 1c–e)

**Internal evidence.** Figs. 1c–e and 2a: metal about 41, 66, 73% and NbO about 43, 31, 22% for 10, 25, 50 pulses. Section 3.1 itself describes 10 pulses and 25–70 pulses differently.

**Literature.** Not needed.

**Alternatives.** None; this is a reading of the paper's own values.

**Standard practice.** Not applicable.

**Strongest reading.** All three show the same components and little pentoxide; the metal and NbO shares differ strongly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c-e; paper: Fig. 2a
- **Would settle it:** Reword to say only that the pentoxide is low in all three.
- **Summary:** All three have little pentoxide, but metal and NbO differ: about 40% each at 10 pulses, 73% and 22% at 50.

### C-07: Etching facilitates impurity uptake

**Claim (verbatim).** "Etching it with NbCl₅ may facilitate the uptake of species at the exposed Nb surface and their subsequent diffusion into the film." (Sec. S5.1)

**Internal evidence.** Tc and RRR fall with pulse number at 250 °C, but no 0-pulse film was measured and time at temperature also changes.

**Literature.** Heating dissolves native Nb oxide and its oxygen diffuses into the metal [C-004, C-005]. With D from [C-001], √(Dt) at 250 °C for the roughly 90 min or more of the pulse-series protocol is about 210 nm, comparable to the 200 nm film.

**Alternatives.** Thermal dissolution of the oxide, which needs no etching.

**Standard practice.** A thermal-only transport control is the basic test (P-3).

**Strongest reading.** Transport degrades at 250 °C; the role of NbCl₅ is open. The 1 K difference between 10 and 50 pulses for 7 extra minutes hints at one, from single films.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. S5.1; C-001; C-004; C-005
- **Would settle it:** Tc and RRR of a film given the same 250 °C thermal history and cap with no NbCl₅.
- **Summary:** No NbCl₅-free transport control; heating alone moves the native oxide's oxygen into Nb.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
