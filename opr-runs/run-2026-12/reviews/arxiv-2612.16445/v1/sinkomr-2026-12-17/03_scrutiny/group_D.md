# Group D: Hall effect and the interfacial 2DEG

### D-01: Linear Hall response at 100-300 K

**Check.** Fig. 6(b) and Fig. S9(a): linear R_xy with negative slope, |R_xy| = 2.5 +/- 0.1 ohm at 9 T for 100 and 200 K, 2.0 ohm at 300 K (11.4 nm). A linear Hall signal shows that one carrier type dominates the Hall response; it does not by itself show a single band or "a single carrier species".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 100-300 K Hall resistance is linear with a negative slope.

### D-02: n ~ 2e21 cm^-3, temperature independent

**Check.** Fig. S9(c): 11.4 nm film 1.9-2.4e21 cm^-3 (nearly flat, 100-300 K); 32.5 nm film 0.7-0.8e21 cm^-3. The statement "n ~ 2e21" holds for the 11.4 nm film only; the two films differ by a factor of ~3 although nominally grown alike.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S9(c)
- **Summary:** n is flat in T but ~2e21 only for the 11.4 nm film; the 32.5 nm film is ~0.8e21.

### D-03: "Reasonable agreement" with 1.55e22 cm^-3

**Check.** 1/a^3 with a = 4.007 A is 1.55e22 cm^-3 (recomputed); the measured ~2e21 (or 0.8e21) is a factor of 8 (or 20) lower. If the Ta4+ fraction is the carrier source, 10.7% x 1.55e22 = 1.7e21 cm^-3, which would be a quantitative agreement, but the paper does not draw it. As written the agreement is a factor of ~8.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9(c); p. 8
- **Summary:** A factor of 8 to 20 is not "reasonable agreement"; the Ta4+ link that would explain it is not made.

### D-04: Bulk STA dominates at high temperature

**Check.** At 300 K, n = 2.4e21 and mu = 25 cm2/Vs give 1.0e-4 ohm cm (recomputed), equal to the measured 1.05e-4 ohm cm for the 11.4 nm film (Fig. 3d); so one band explains the room-temperature resistivity. But the 3x thickness-dependence of n (D-02) is hard to reconcile with a thickness-independent bulk, and a linear Hall slope does not exclude small parallel channels. [28] (C-003) is consistent with film-dominated conduction at 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d), Fig. S9
- **Summary:** One band reproduces rho(300 K), but the thickness dependence of n is left unexplained.

### D-05: Non-linear Hall effect shows multi-channel conduction

**Claim (verbatim).** "Non-linear Hall effect measurements at low temperatures reveal multi-channel conduction" (Abstract)

**Internal evidence.** Fig. 6(a): R_xy at 2 K is -7.5 +/- 0.3 ohm at 9 T, with a low-field slope of ~0.3-0.4 ohm/T and a high-field slope of ~1.0 ohm/T (read, +/- 0.1), whereas at 100-300 K the response is linear with ~0.27 ohm/T. A single Drude band gives a linear R_xy. For any set of same-sign Drude bands the Hall slope at high field cannot exceed that at low field (Cauchy-Schwarz), so a high-field slope 2.5-3.5 times the low-field one requires carriers of both signs (or effective hole-like behaviour of part of the Fermi surface). The non-linearity is clear in the data and the two-sign conclusion follows within the Drude picture.

**Literature.** [28] (C-003) reports the same non-linearity in STA/STO and attributes it to multiple carriers, noting that a hole-like response may arise "from portions of the Fermi surface with negative curvature".

**Alternatives.** Multi-band transport within the STA film itself (negative-curvature parts of the Fermi surface) or in the STO substrate; these are also multi-channel in the sense of the claim.

**Standard practice.** Hall at several fields and temperatures (done for one film, 2-20 K).

**Strongest reading.** The Hall response at low temperature is non-linear, which requires more than one conduction channel or band, of both signs in a Drude description.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), (b); C-003
- **Summary:** The low-temperature Hall curve is non-linear, which a single band cannot give.

### D-06: Fixing n_STA, mu_STA and mu_STO gives a "unique and physically meaningful" fit

**Claim (verbatim).** "we constrained three variables—nSTA , µSTA , and µSTO —to ensure a unique and physically meaningful convergence." (p. 10)

**Internal evidence.** n_STA and mu_STA are fixed to the room-temperature values (~2e21 cm^-3 and ~25 cm2/Vs) and applied at 2-20 K. Fig. S9(b) shows the single-band mobility of the same films rising to ~740 (11.4 nm) and ~1060 cm2/Vs (32.5 nm) by 100 K, thirty times the fixed value, and the resistivity falls by a factor of ~3900 between 300 and 2 K (Fig. 3a) while n is flat (Fig. S9c): if the STA carries the current, its mobility at 2 K is 1/(n e rho) = 7.9e4 cm2/Vs (recomputed for n = 2.4e21 cm^-3, rho = 3.3e-8 ohm cm), three orders above the fixed 25. A mobility fixed at the room-temperature value is therefore inconsistent with the paper's own data in the fitted range. The substrate layer thickness behind "n_STO ~ 1e16 cm^-3" is not stated, and mu_STO = 1000 cm2/Vs is fixed (doped STO reaches up to 22 000 cm2/Vs at 4.2 K, [63], C-009, abstract).

**Literature.** [28] (C-003) uses the same three-carrier framework and calls the SrTaO3 channel "low mobility"; its parameters are given in its supplement, which was not read.

**Alternatives.** None needed; the issue is internal.

**Standard practice.** Fixed parameters should be consistent with independent data at the fit temperature; fit uncertainties and the sensitivity to the fixed values are reported (P-29, P-30). Neither is given.

**Strongest reading.** The fit has three free parameters at each temperature given three values held at assumed values; the held values are contradicted by Fig. S9(b) and Fig. 3(a).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S9(b), Fig. 3(a), Fig. S9(c); C-009
- **Would settle it:** fits with mu_STA and n_STA free, with parameter uncertainties and a simultaneous fit of rho_xx(B).
- **Summary:** The fixed bulk mobility (25 cm2/Vs) is 30 times below the paper's own 100 K value and ~3000 times below the 2 K value implied by rho(T).

### D-07: A high-mobility hole-like interfacial 2DEG in parallel with STA and STO

**Claim (verbatim).** "uncovering the presence of a high-mobility hole-like interfacial two-dimensional gas (2DEG) ... conducting in parallel with the electron-like STA bulk and oxygen-deficient STO substrate." (Abstract)

**Internal evidence.** The three-carrier model assigns the hole-like channel to the interface by construction ("we set s2DEG = +1 to represent holelike transport at the interface"), the other two being electron-like. No alternative assignment (hole-like channel in the STA bulk, or in the substrate) is fitted, and nothing localizes the channel: the n_2DEG and mu_2DEG of the 11.4 and 32.5 nm films are similar (Fig. 6c, d), which is compatible with an interfacial channel but also with a channel that does not depend on film thickness for other reasons. The product n_2DEG x mu_2DEG varies by 1.0-1.5 x 1e17 (V s)^-1 while n varies by 3x (Fig. 6d), which indicates that the two parameters are strongly anti-correlated in the fit. No uncertainty is given. The fitted parameters also fail the consistency test given under D-08.

**Literature.** [28] (C-003) calls the hole-like assignment a choice: "The hole-like band is chosen to be the 2DEG, because bulk SrTiO3 ... is only known to exhibit electron-like Hall slopes" and lists Fermi-surface curvature as an alternative. [30] (C-001) finds the same-size SOC and linear, single-band Hall on an insulating substrate, i.e. without an interface.

**Alternatives.** (i) A multi-band Fermi surface of the STA film (hole-like parts); (ii) the STO substrate's oxygen-vacancy layer; (iii) the sign of the minor channel being set by the model; each gives a non-linear Hall curve.

**Standard practice.** Free sign in the fit, thickness series of sheet quantities, gating, or an insulating-substrate control (P-30, P-31).

**Strongest reading.** At least two conduction channels with carriers of both signs coexist (D-05); their location, sign assignment and mobilities are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: p. 10 (sign imposed), Fig. 6(c), (d); C-003; C-001
- **Would settle it:** a Hall fit with the sign free and the parameters not fixed, plus a control film on an insulating substrate.
- **Summary:** Multi-channel conduction stands; the hole-like interfacial assignment is imposed by the model.

### D-08: 2DEG mobility of ~3000 cm2/Vs

**Claim (verbatim).** "an exceptionally high carrier mobility of ∼ 3000 cm2 V−1 s−1" (Abstract)

**Internal evidence.** Fig. 6(c): 3050 (11.4 nm) and 2920 cm2/Vs (32.5 nm) at 2 K; no uncertainty. Three checks with the paper's own numbers for the 11.4 nm film at 2 K (rho = 3.3e-8 ohm cm from Fig. 3c, MR = 1220% from Fig. 4a, R_xy = -7.5 ohm at 9 T from Fig. 6a):
1. The sheet conductance of the film is t/rho = 34 S. The 2DEG as fitted (n = 0.32e14 cm^-2, mu = 3050 cm2/Vs) has e n mu = 0.016 S, 4.5e-4 of that. The STA channel fixed at 25 cm2/Vs adds ~0.009 S, and the STO channel as fitted (n = 1e16 cm^-3, mu = 1000 cm2/Vs, even over a 0.5 mm substrate) gives at most ~0.1 S. The fitted channels sum to a few hundred times less than the measured conductance.
2. A sum of Drude channels cannot have a Hall angle sigma_xy/sigma_xx larger than the largest channel value of mu B. The data give rho_xy/rho_xx = (7.5 ohm x 11.4 nm)/(3.3e-8 ohm cm x 13.2) = 20 at 9 T (and 8-17 at 2 T with MR read as 100-200%), which requires a channel of mobility of at least 2e4 cm2/Vs (9 T) to 6e4 cm2/Vs (2 T), against a largest fitted value of 3050 (mu B = 2.75 at 9 T). The inequality fails by a factor of 7 or more, beyond the reading uncertainty of ~30%.
3. The fit models R_xy only; the same parameters are not used to predict the MR of 1220%.
Whichever channel it is, a high-mobility channel (>= 2e4 cm2/Vs) exists in the sample; the fitted 3000 cm2/Vs interfacial value is not what the sample's own Hall angle and resistivity imply. (The MR, Hall and rho measurements may come from different pieces, "bar-shaped and square" samples; that adds uncertainty of order 2, not 7.)

**Literature.** [28] (C-003) obtains "several thousand" for the 2DEG with the same framework and argues that the sum of substrate and 2DEG channels gives effective film resistivities of 1e-8 to 1e-9 ohm cm at 2 K, i.e. the low-temperature conductance is carried by high-mobility substrate and interface channels, a consistency check this paper does not make. [63] (C-009, abstract) gives doped-STO mobilities up to 22 000 cm2/Vs at 4.2 K. [29] (C-007, abstract only) reports 430 cm2/Vs for STA/KTO.

**Alternatives.** The 3000 may be a fit artefact of imposing mu_STA = 25 (D-06); the dominant channel could be the STA film or the reduced STO substrate with a mobility of order 1e4-1e5 (a 0.5 mm substrate with n = 1e17 cm^-3 and 2e4 cm2/Vs would give ~16 S, of the size of the measured 34 S).

**Standard practice.** The same parameter set should reproduce rho_xx(0), rho_xx(B) and rho_xy(B) (P-28).

**Strongest reading.** Transport in the 11.4 nm film at 2 K involves a channel of mobility at least ~2e4 cm2/Vs; the interfacial 2DEG value of ~3000 cm2/Vs is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 3(c), Fig. 4(a), Fig. 6(a), (c) (Hall-angle inequality and conductance sum recomputed in this review)
- **Would settle it:** a simultaneous fit of rho_xx(B) and rho_xy(B) with all channels free and reported with uncertainties.
- **Summary:** The fitted channels carry <0.1% of the measured conductance and cannot give the measured Hall angle; the ~3000 value is not established.

### D-09: n_STO ~ 1e16 cm^-3 matches the literature

**Check.** The value is at the bottom of the quoted literature range. It is a 3D density that depends on the assumed thickness of the conducting substrate layer, not given. [63] (C-009, abstract) confirms doped STO over 1e15 to mid-1e20 cm^-3 with mobilities up to 22 000 cm2/Vs at 4.2 K (so mu_STO = 1000 fixed is low); [28] reports ~1e16.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-003
- **Summary:** The value lies in the cited range but depends on an unstated layer thickness.

### D-10: n_2DEG nearly temperature independent

**Check.** Fig. 6(d), 11.4 nm: 0.32, 0.42, 0.52, 0.78, 1.02, 0.58, 0.96 (x1e14 cm^-2) at 2, 5, 7, 10, 12, 15, 20 K; 32.5 nm: 0.25 to 1.14. A change of 3-4.5 times with a jump at 12-15 K is not "nearly temperature-independent".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(d)
- **Summary:** n_2DEG changes by a factor of 3-4.5 between 2 and 12-20 K.

### D-11: An order of magnitude above LAO/STO

**Claim (verbatim).** "this interfacial mobility is an order of magnitude higher than that of conventional oxide 2DEGs such as the LaAlO3 /SrTiO3 (LAO/STO) heterointerface [14, 30, 31]." (p. 10)

**Check.** No LAO/STO mobility is quoted. Refs. [14] (SrNbO3) and [30] (STA on LSAT, single-band Hall) do not concern LAO/STO mobility; [31] (C-011) was not opened (metadata only; an erratum is listed). Whatever the LAO/STO value, it rests on D-08.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-08
- **Basis:** paper: p. 10 (no comparison value); C-001
- **Would settle it:** quoted LAO/STO mobilities from the same temperature and density range.
- **Summary:** No comparison value is given and the cited works are on other systems.

### D-12: Deposition of STA generates a high-mobility 2DEG [28]

**Check.** [28] (C-003) predicts charge transfer from SrTaO3 into SrTiO3 by DFT and infers an interfacial 2DEG from transport ("point to the formation of an interfacial 2DEG"), with the hole-like band "chosen". The paper's statement is an inference stated as fact.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The cited work infers the 2DEG from DFT and transport; it does not observe it directly.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06, D-07, D-08
- Registry changes made in this phase: none
