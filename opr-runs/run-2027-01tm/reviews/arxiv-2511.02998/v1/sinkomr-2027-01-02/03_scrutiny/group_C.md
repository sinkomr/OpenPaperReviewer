# Group C: Resistance versus temperature

### C-01: Eq. (1) fits the data

**Claim (verbatim).** "This model fits the experimental data reasonably well (see Fig. 5S Supplementary Material)." (p.9)

**Internal evidence.** Fig. 5S shows close fits for STO, LSAT and NdGaO3. Putting Table 3 into Eq. (1) as printed does not reproduce them (ohms, at 5 K / 300 K, reviewer's calculation, against Fig. 4a): STO 82/35 (data 60/74); NdGaO3 300/234 (275/285); LSAT 264/202 (208/223); LaAlO3 157/138 (150/155); PMN-PT 59/56 (57/57). Predicted R falls from 5 to 200 K for all films, opposite to the data for STO, LSAT and NdGaO3. With c ln(T/T3) instead of c ln(T3/T): STO 60/74, NdGaO3 274/288, LaAlO3 151/155, PMN-PT 57/57 agree, but LSAT gives 250/228 with its minimum near 100 K instead of 20 K. Using TK² in the Kondo numerator does not restore agreement. The numerator TK/(T²+TK²) is also dimensionally inconsistent. q, T1; p, T2; and c, T3, R0 enter only as combinations, so T1–T3 are not determined.

**Literature.** Ref. [28] uses TK′² in the numerator, with TK′ = TK/(2^(1/s)−1)^(1/2), and −ρ3 log T [C-001]; ref. [24] uses a similar form with −q ln T [C-002].

**Alternatives.** A misprint in Eq. (1) explains most of the mismatch: p.9 and Sec. 4 write the term as c ln(T/T0), the reverse of Eq. (1). In that form four rows reproduce; the LSAT row (250 Ω predicted at 5 K, 208 measured) still does not.

**Standard practice.** The equation as used, and parameters with uncertainties, must reproduce the curve (P-13).

**Strongest reading.** Curves drawn in Figs. 4b and 5S follow the data; the printed equation and table do not generate them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Table 3, Figs. 4a, 5S; C-001
- **Would settle it:** The fitting code or the equation actually used, with uncertainties.
- **Summary:** Table 3 in Eq. (1) does not reproduce the measured R(T).

### C-02: Kondo scattering observed

**Claim (verbatim).** "The contribution of Kondo scattering on temperature dependence of SrIrO3 films resistance was observed." (Abstract)

**Internal evidence.** STO, NdGaO3 and LSAT films show a low-temperature upturn (Fig. 5S). A Kondo-type term is one way to describe it. The quoted parameters do not reproduce the curves (C-01). No field dependence of the upturn is measured.

**Literature.** Kondo behaviour in SrIrO3 films has been reported from fits of this kind, with weak antilocalization also present [C-002, C-001].

**Alternatives.** Electron–electron interaction or weak localization give ln T upturns; the paper mentions them but does not separate them from the Kondo term.

**Standard practice.** Field and temperature dependence of the resistance to separate Kondo from quantum-interference corrections (P-4).

**Strongest reading.** Some films have a low-temperature upturn that can be parameterised with a Kondo term.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 5S, Table 3; C-001
- **Would settle it:** Magnetoresistance against field and temperature across the upturn, and a fit comparison without the Kondo term.
- **Summary:** An upturn is observed; its Kondo origin is a fit assumption not tested independently.

### C-03: TK = 135 K on PMN-PT

**Claim (verbatim).** "The strongest effect of magnetic impurities (maximum value TK = 135 K) is observed in films for SrIrO3/PMN–PT" (p.9–10)

**Internal evidence.** The PMN-PT curve is nearly flat with a broad maximum near 50 K and no clear upturn (Fig. 4a), so there is little for a Kondo term to fit. No uncertainty on TK is given. The text says TK ranges "from 135 K ... to 4.8 K" (p.9) while Table 3 and p.10 give 1.4 K as the smallest.

**Literature.** Refs. [29, 30] are the general theory; not needed to judge the fit.

**Alternatives.** Any weakly temperature-dependent background absorbs into R0, RK and TK with nine parameters.

**Standard practice.** Parameter uncertainties and correlation (P-2, P-13).

**Strongest reading.** The fit returns a large TK for this film.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 4a, Table 3
- **Would settle it:** Fits with uncertainties over a stated range, and a field-dependence test.
- **Summary:** TK from a flat curve in a nine-parameter fit is not a determined quantity.

### C-04: strain and defect chemistry control transport

**Claim (verbatim).** "These trends indicate that epitaxial strain and the associated defect chemistry modulate the electronic structure and control charge transport in SrIrO3 films." (p.10)

**Internal evidence.** The films differ in sheet resistance and curve shape. One film per substrate; thickness not stated; substrate orientation changes with substrate (LaAlO3 and PMN-PT are (110)); roughness varies 0.31–6.1 nm.

**Literature.** Ref. [28] varies strain at fixed 5 nm thickness [C-001].

**Alternatives.** Thickness, roughness, grain structure, orientation, composition (Table 2).

**Standard practice.** Series at fixed thickness and composition, replicated (P-3, P-10).

**Strongest reading.** Films grown on different substrates have different transport.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Table 1, Table 3, Fig. 4; C-001
- **Would settle it:** Films of equal, stated thickness and composition, with measured strain.
- **Summary:** Strain and defects are not isolated from other differences between the films.

### C-05: qT² and pT⁵ negligible

**Claim (verbatim).** "the electron–phonon contribution pT5 and the electron–electron contribution qT2 in Eq. (1) are negligible compared with the other terms" (p.10)

**Internal evidence.** Table 3 values at 300 K: q(300/T1)² = 6.5 Ω (STO), 12.7 Ω (LSAT), −4.1 Ω (LaAlO3); p(300/T2)⁵ = 14.5 Ω (NdGaO3), 4.9 Ω (LaAlO3). The measured rise from the minimum to 300 K is about 5–20 Ω. Negative q (LaAlO3) and p (PMN-PT) are unphysical for the scattering mechanisms named.

**Literature.** Not needed.

**Alternatives.** The sentence may mean low temperature: the next sentence (p.10) concerns low-temperature resistivity, and Sec. 4 (p.14) says these terms are small for the upturn. Below 20 K both are under 0.1 Ω (reviewer's calculation), so that reading holds.

**Standard practice.** Quote each term's size in ohms (P-8).

**Strongest reading.** At low temperature (below about 20 K) both terms are negligible; over the full fit range they are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Table 3, Fig. 5S
- **Would settle it:** A plot of each fitted term.
- **Summary:** The two terms are negligible below 20 K but match the measured rise at high temperature.

### C-06: upturn from Kondo plus e–e disorder

**Claim (verbatim).** "At low temperatures the upturn is governed primarily by Kondo scattering and weak electron-electron disorder" (Sec. 4, p.14)

**Internal evidence.** As printed, c ln(T3/T) with c > 0 rises on cooling but the parameters then fail (C-01). With the sign that reproduces four films, c ln(T/T3) falls on cooling, so it opposes the upturn and cannot be part of its cause (p.9 and Sec. 4 themselves write ln(T/T0)). Either way the stated split is not obtained from Table 3.

**Literature.** Ref. [28] carries a −ρ3 log T term for weak antilocalization [C-001].

**Alternatives.** Quantum-interference corrections fitted alone could describe the upturn.

**Standard practice.** Fit with and without each term; field dependence (P-4, P-13).

**Strongest reading.** A low-temperature upturn exists and the Kondo term supplies it in the working parameter set.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Eq. (1), Table 3, Sec. 4
- **Would settle it:** The corrected equation and parameters.
- **Summary:** In the sign that fits the data the logarithmic term reduces the upturn.

### C-07: upturn below 20 K in all three structures

**Check.** Fig. 6 shows R rising on cooling for SrIrO3 films and, by about 0.1%, for the LSMO film and bilayer below about 10 K. The upturn is observed; the named causes ("Coulomb scattering and localization") are not tested for the bilayer or LSMO.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b,c
- **Would settle it:** Field dependence of the upturn.
- **Summary:** The upturn is shown; its cause is not.

### C-08: T^5/2 law cited to [46]

**Check.** Ref. [46] is an optical study of SrIrO3 dynamics and was found to say nothing about La0.7Sr0.3MnO3 transport [C-005]. The listed ref. [37] gives T^1.5 or T^2 from its model and mentions T^2.5 as an empirical fit from earlier work [C-006]. The dashed curve in Fig. 6a does follow the LSMO data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.11; C-005; C-006
- **Would settle it:** Cite the empirical source.
- **Summary:** The cited source does not contain the law, and it is an empirical fit rather than an inherent property.

### C-09: sheet resistance of the five films

**Claim (verbatim).** "Fig. 4 presents the temperature dependence of the sheet resistance R(T) for SrIrO3 films grown on five different substrates." (p.9)

**Internal evidence.** Fig. 4a: NdGaO3 ≈ 275 Ω and STO ≈ 60 Ω at low temperature. Fig. 6a,b give "R□" for SrIrO3 on NdGaO3 ≈ 1300–1360 Ω and on STO ≈ 960–1040 Ω: factors of about 5 and 16. With 35 nm films (Fig. 6) and a stated range of 10–50 nm, thickness alone could give at most 50/35 if resistivity were the same. Fig. 6 also shows dR/dT < 0 up to about 200 K where Fig. 4 shows a metal-like rise.

**Literature.** Montgomery analysis [27] (not opened) needs a geometry factor; Hall bars use W/L.

**Alternatives.** Different samples are likely: Sec. 3.2 (p.10–11) uses patterned Hall bars with 35 nm SrIrO3, Sec. 3.1 a Montgomery geometry, and Sec. 2.1 allows 10–50 nm. That range does not cover a factor of 5–16 at equal resistivity, so either resistivity differs strongly between films on one substrate or a value is wrong. The paper does not say.

**Standard practice.** State which films and thickness each figure shows (P-7).

**Strongest reading.** Each figure shows R(T) of some film on the named substrate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a vs Fig. 6a,b
- **Would settle it:** Thickness and measurement geometry for every curve, and a cross-check of one film by both methods.
- **Summary:** Two figures give sheet resistances 5–16 times apart for the same substrates, so the Fig. 4 values are not established.

### C-10: CaMnO3 ab initio support cited to [24, 25]

**Check.** Ref. [24] main text contains no ab initio CaMnO3 calculation [C-002]; the CaMnO3 study in the list is ref. [31]. Ref. [28] cites it for vacancy formation energy [C-001].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9; C-002
- **Would settle it:** Cite ref. [31].
- **Summary:** The citation numbers do not point to the CaMnO3 calculation.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
