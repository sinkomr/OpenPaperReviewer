# Reference [24]: Weitzel et al., Phys. Rev. Lett. 131, 186002 (2023)

**Why it is on the reading list.** Main outside support for claim G-02 (WAL/WL-to-SF crossover in NbN) and, with [41], for the I-V/BKT interpretation behind B-07 and B-08.

## 1. Record

Record check: matches (Crossref, doi:10.1103/PhysRevLett.131.186002: "Sharpness of the Berezinskii-Kosterlitz-Thouless Transition in Disordered NbN Films", Weitzel, Pfaffinger, Maccari, Kronfeldner, Huber, Fuchs, Mallord, Linzen, Il'ichev, Paradiso, Strunk, Phys. Rev. Lett. 131, 186002, Nov 2023). No update or correction entry in the record.
Notices on the source: none found.

## 2. Access

Level reached: full text, of the arXiv version including the supplementary material. Read at: https://arxiv.org/pdf/2303.10639 (v3, 26 Jul 2023). The typeset PRL article was not opened; the arXiv v3 title differs slightly from the arXiv listing title ("ultrathin NbN films").

## 3. What the source reports

- System, material or population: 3.5 nm thick, strongly disordered NbN films grown by atomic layer deposition, 10-200 um wide meanders of 82-200 squares; kF·l about 2, RN about 4 kOhm per square, Tc0 = 5.18-5.20 K, TBKT = 4.49 K.
- Method: R(T) from four-terminal V(I) linear fits; V(I) with fast (1-7 s) and slow sweeps; superfluid stiffness Js(T) from kinetic inductance in an RLC resonator; magnetoresistance up to 9 T and low-field scaling. All on one device.
- Conditions or regime: below 6 K. V(I) power laws analysed over 0.92 TBKT < T < 1.01 TBKT. The R(T) fit above Tc0 (R > 0.6 RN) includes AL and MT fluctuation terms plus weak-localization and interaction corrections (SI Eq. S.11-S.16, Fig. S7), the last two producing the resistance maximum near 12 K.
- Main results: a sharp BKT transition: Js drops to zero within 50 mK at the universal line πJs = 2T; TBKT from R(T), V(I), Js(T) and magnetoresistance agree within about 1 percent, while the resistive transition is smeared over several kelvin. TBKT (4.49 K) lies below Tc0 (5.18 K); the film obeys TBKT = Tc0(1 − 4Gi) with Gi = 0.042 computed from RN (predicted 4.32 K, within 4 percent). In V(I), α = πJs/T + 1; the linear regime above TBKT exists only at the lowest currents; at higher current, current-induced dissociation gives power laws with α < 3, and above about 10 uA and T ≳ TBKT heating makes V(I) "very complex" and sweep-speed dependent; above 1 mV V(I) bends upward from electron heating. The authors state that power-law exponents obtained in the high-power regime above TBKT "are unrelated to BKT-physics".
- Limitations its authors state: V(I) alone makes it "very hard to judge whether values for Js(T) and even TBKT are correct" because of heating and noise; ∆(0)/kBTc0 = 2.52 exceeds the BCS value; results come from one film family (ALD NbN); the source does not report a WAL magnetoconductance cusp or a magnetoconductance crossover.

Supporting quotation: "Our work shows that power-law exponents obtained in this regime are unrelated to BKT-physics." (Discussion, p. 4)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2, Introduction: "A crossover from WAL/WL-like feature to a rapidly growing SFs contribution has been reported in ultra-thin conventional s-wave superconductors such as NbN [24], TiN [5] and Sn1-xInxTe [7]." | that a crossover from a WAL/WL-like feature to growing superconducting fluctuations was reported for NbN | G-02 |
| p. 4: "Near TBKT, the current-voltage (I-V) characteristics provide critical insights into the superconducting-to-normal-metal transition mechanism [41, 24]." | that I-V power laws diagnose the BKT transition | B-07, B-08 |
| p. 4: "In the high-current regime, Ohmic dissipation, dominated by Joule heating, results in a linear I-V response with finite resistance ... corresponding to α ≈ 1 for T > 77 K [24]." | that the high-current regime above the transition is linear (α ≈ 1), through Joule heating | B-07, B-08 |

## 5. Alignment

- Same system, material or population? No for G-02 and the I-V use in the sense of material: the source is ultrathin disordered NbN (conventional s-wave, Tc about 5 K), the paper is BSCCO films with Tc about 76 K. For G-02 the paper itself frames the NbN reference as a conventional-superconductor precedent, so material difference is intended.
- Same regime (temperature, scale, geometry, dose, population)? For the I-V use, the source's α values are measured in 0.92-1.01 TBKT at picowatt power levels, with fast-sweep control. The "77 K" in the paper is the paper's own temperature (about 1.15 TBKT); the source cannot supply a temperature for BSCCO. The paper's α falls from 3 (about 66 K) to 1 (above 77 K), a window about as wide as the whole TBKT-to-Tc range. The source warns that such a 1 ≤ α ≤ 3 window "should be much smaller than the total width of the fluctuation regime between TBKT and the temperatures where R(T) approaches RN".
- Same quantity? G-02: the source's R(T) fit includes WL and interaction terms and AL/MT terms, so a resistance maximum at about 12 K (WL/interaction upturn on cooling) gives way to a fluctuation-driven drop. It is not described as a "crossover" and no WAL magnetoconductance feature is measured. I-V: the source's linear V(I) above TBKT is the low-current regime. The paper assigns linearity to the high-current regime and to Joule heating; the source says high current and heating give non-linear, sweep-speed-dependent V(I), not Ohmic α ≈ 1.
- Experiment or theory, and does the paper treat it as the right one? Experiment (with RG theory). The paper uses it correctly as support for the general idea α = 3 at TBKT, and incorrectly (as written) for the physics of the high-current regime above TBKT.
- Does the source report the opposite, or a null result? Partly. On the I-V use, it cautions that the heating-affected high-power regime above TBKT is unrelated to BKT physics and that V(I) alone cannot fix TBKT. On the relation to mean-field Tc, it reports TBKT below Tc0 by about 13 percent in a film whose resistive transition is smeared over several kelvin, with TBKT = Tc0(1 − 4Gi) as the check; the paper's TBKT/Tc of about 0.88 (66.85 K/76.19 K) is a similar ratio, but the source ties the ratio to RN through Gi, which the paper does not do.

## 6. Citation verdict

Supports in part. [24] supports the use of V ∝ I^α with the α = 3 criterion and the existence of a fluctuation-broadened regime in a disordered conventional film. It does not report a WAL/WL-to-SF crossover as such (only WL and interaction terms inside an R(T) fit), and it does not say that the high-current regime above TBKT is Ohmic with α ≈ 1 through Joule heating; it says the opposite kind of caution (heating makes V(I) complex).

## 7. Consequence

G-02: the NbN part of the citation supports only a narrower statement (R(T) of a disordered NbN film combines WL/interaction corrections with AL/MT fluctuation terms), not a reported WAL/WL-to-SF crossover; this belongs in the G-02 verdict (Partially Supported at most for the NbN item, citation-only claim). B-07, B-08: [24] does not support the Joule-heating, α ≈ 1 description, and its warning about heating, power-level control and the width of the 1-3 window applies to the paper's I-V data; the review should state that the paper gives no sweep speed, power level or heating check. No Phase 3 file was edited by this deep-dive.

Citation id in the citations table: C-016
