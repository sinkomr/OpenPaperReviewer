# Phase 3: Group B

### B-01: Exchange bias at 300 K

**Claim (verbatim).** "The observation of exchange bias at 300 K implies that the blocking temperature is above room temperature, demonstrating that exchange bias can be stabilized at room temperature in the IrMn3(10 nm)/Py bilayer [20]." (Sec. II, p. 3; Fig. 1(d,e))

**Internal evidence.** Fig. 2(c) gives HEB of about 3 Oe at 300 K against coercive fields of about 28 Oe. In Fig. 1(d,e) the shift is not resolvable by eye. No field-reversal control is shown at 300 K.

**Literature.** Exchange bias of IrMn3/permalloy at room temperature is ordinary; reference [20] is by its abstract on Rashba-Edelstein magnetoresistance [C-018] and does not concern it.

**Alternatives.** The remanent field of a superconducting magnet after ±70 kOe can be of the order of this shift. This is recollection and was not verified against a vendor document; nothing in the paper excludes it at 300 K.

**Standard practice.** P-4, P-8.

**Strongest reading.** A robust exchange bias exists at 10 K (B-02); at 300 K a shift of a few oersted is reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d,e), Fig. 2(c)
- **Would settle it:** 300 K loops after +70 and -70 kOe with a field-calibration standard.
- **Summary:** A shift of a few oersted at 300 K is shown for one cooling polarity, with no uncertainty or field calibration.

### B-02: Bias sign follows the cooling field

**Check.** Zero crossings read from the embedded image: -229 and +106 Oe after +70 kOe (shift -62 Oe); -110 and +177 Oe after -70 kOe (shift +34 Oe), reading ±10 Oe. The sign reverses with the cooling field. The magnitudes differ by almost a factor of two, which the paper does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a,b)
- **Summary:** The 10 K loop shifts in opposite directions for opposite cooling fields.

### B-03: Monotonic decrease of exchange bias

**Claim (verbatim).** "A monotonic decrease of the exchange bias field is observed with increasing temperature." (Sec. II, p. 5; Fig. 2(c))

**Internal evidence.** Fig. 2(c): about 63, 29, 14, 10, 9, 8, 6, 5.5, 4.3 Oe up to 200 K, then about 4.8 Oe at 250 K (reading ±0.5 Oe).

**Alternatives.** The reversal at 250 K is within a plausible measurement error of a few oersted.

**Standard practice.** P-8.

**Strongest reading.** HEB decreases with temperature, monotonically within an unstated error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** Error bars on HEB.
- **Summary:** The overall fall is clear, but the 250 K point lies above the 200 K point and no error bars are given.

### B-04: Blocking temperature 380 K

**Check.** HEB is about 2 Oe at 350 K and 0 at 390 K, so TB lies in that interval; '380 K' carries no uncertainty (about ±20 K from the point spacing). Reference [20] does not concern exchange bias [C-018].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Summary:** HEB reaches zero between 350 and 390 K in Fig. 2(c).

### B-05: Coercivity value at 10 K

**Claim (verbatim).** "At 10 K, the coercivity reaches its maximum value within the measured temperature range, (HC = -H1+H2 = -125 Oe)." (Sec. II, p. 5; Fig. 2(c) inset)

**Internal evidence.** The paper defines HC = (H1 - H2)/2. Fig. 2(a) and the Fig. 2(c) inset give H1 = -229 Oe and H2 = +106 Oe, so |HC| = (229 + 106)/2 = 168 Oe. The quoted -125 Oe equals H1 + H2 = -123 Oe within reading error, which is -2 HEB, not a coercivity.

**Alternatives.** A typographical error in the formula; the plotted data are unaffected.

**Standard practice.** P-9.

**Strongest reading.** The coercivity is largest at 10 K, about 168 Oe.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II p. 3 (definition), Fig. 2(a), Fig. 2(c) inset
- **Would settle it:** A corrected definition and value.
- **Summary:** The expression -H1+H2 = -125 Oe disagrees with the paper definition and loops, which give HC of about 168 Oe.

### B-06: Interfacial ordering below 100 K

**Claim (verbatim).** "Below 100 K, the uncompensated Mn moments at the IrMn3 interface with the adjacent material become antiferromagnetically ordered [31]. This transition explains the pronounced increase of the exchange bias field observed below 100 K, as shown in Fig. 2(c)." (Sec. II, p. 5)

**Internal evidence.** The only evidence is the rise of HEB on cooling (Fig. 2(c)), which is continuous and has no feature at 100 K.

**Literature.** The arXiv preprint with the title of reference [31] is a model of roughness-enhanced magnetic spin Hall angle; it contains no Néel temperature, interfacial Mn ordering or 100 K transition [C-008]. The published version was not accessible. Bulk L12 IrMn3 orders near 1000 K [C-001], so a 100 K transition would be a distinct interface property needing its own evidence.

**Alternatives.** A rise of exchange bias at low temperature is commonly produced by progressive freezing of interfacial spins or thermally activated antiferromagnetic grains, without a sharp transition (recollection, not verified here).

**Standard practice.** P-18.

**Strongest reading.** HEB rises steeply below about 100 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-008; C-001; paper: Fig. 2(c)
- **Would settle it:** An element-specific or thermal-cycling measurement showing an onset near 100 K.
- **Summary:** No measurement shows an ordering transition, and the available preprint of the cited work contains no such result.

### B-07: Power-law fit with TN = 100 K

**Claim (verbatim).** "In the present case, using β = 2 [32] and TN = 100 K [31], the model provides a good fit to the experimental data in the temperature range close to 100 K." (Sec. II, pp. 5-6; Fig. 2(d))

**Internal evidence.** Stated law: M(T)/M(10 K) = (1 - T/TN)^β, β = 2. Then 1 - m = 1 - (1 - x)^2 = 2x - x^2 with x = T/TN. The legend and caption give 2x + x^2. With TN = 100 K that would be 1.25 at 50 K and 3 at 100 K. The drawn green curve does not match either form at TN = 100 K: it reads about 0.8 at 50 K, as 2x + x^2 would with TN near 150 K. The stated law with TN = 100 K gives 0.75 at 50 K and 1.0 at 100 K, against data of 0.62 and 0.81. The green line leaves the frame at about 65 K, so no fit near 100 K is shown.

**Alternatives.** None that rescues the statement: neither sign gives agreement at 100 K.

**Standard practice.** P-9, P-10.

**Strongest reading.** At low temperature the data rise steeply; the plotted curve tracks them only roughly below about 50 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), Sec. II p. 5
- **Would settle it:** A fit with free TN and β, plotted with residuals.
- **Summary:** The drawn curve leaves the frame by about 65 K, far above the data, and matches neither the stated sign nor TN = 100 K; the stated law also misses at 100 K.

### B-08: Stability energy and interfacial energy density

**Claim (verbatim).** "where the maximum stability energy is E(T=10K) = 28.7 X10-7 (erg/K) ... an interfacial energy density of Ein = 1.27x 10-2 erg/(Kcm2), is obtained." (Sec. II, p. 6)

**Internal evidence.** E/kB with E = 28.7e-7 erg is 2.1e10 K, and exp(-E/kBT) would vanish. The blue curve reads about 0.81 at 100 K, so E/kB = -100 ln 0.81 = 21 K, E = 1.38e-16 × 21 = 2.9e-15 erg. Then E/A = 2.9e-15/2.25e-13 = 1.29e-2 erg/cm2 (not per kelvin), which agrees with the printed 1.27e-2. Ek = 776 × 6e-7 × 62.6 = 2.91e-2 erg/cm2, as stated. The area 2.25e-13 cm2 (about 4.7 nm square) is not explained, so agreement with Ek depends on an unexplained choice.

**Alternatives.** A typographical error in exponent and units.

**Standard practice.** P-9.

**Strongest reading.** An activation scale of about 21 K describes the blue curve.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II p. 6, Fig. 2(d)
- **Would settle it:** Corrected units and the origin of the area.
- **Summary:** The printed energy 28.7e-7 erg/K is dimensionally impossible; the plotted curve implies 2.9e-15 erg, which reproduces the quoted 1.27e-2 erg/cm2 within reading error.

### B-09: Modified Bloch-law fit

**Claim (verbatim).** "Fitting the data in Fig. 2(d) over the temperature range 50 K < T < 390 K yields α = 0.62 Kn and n = 0.06, providing a good description of the experimental behavior. This overall analysis explains why the exchange interaction ... begins to increase significantly at temperatures around 100 K." (Sec. II, p. 6; Fig. 2(d))

**Internal evidence.** α T^n with α = 0.62, n = 0.06 gives 0.82 at 100 K and 0.89 at 390 K, matching the nearly flat points. The unit of α is K^-n, not K^n. The quantity 1 - m(T) reaches 0.87, although Fig. 2 shows only normalised loops and does not say which magnetisation M(T) is.

**Literature.** Permalloy follows a T^3/2 law with C = 7.6e-6 K^-3/2 up to 100 K [C-012]. Extrapolated to 390 K that is a 6% loss (7.6e-6 × 390^1.5 = 0.059), far from 87%. References [36, 37] do not support validity up to 85% of TC at the abstract level [C-012, C-020].

**Alternatives.** The plotted quantity may be derived from exchange-bias or coercive field rather than magnetisation; either would change the meaning of the fit.

**Standard practice.** P-10, P-12.

**Strongest reading.** The plotted points are nearly constant above 100 K and can be parametrised by a weak power law.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); C-012
- **Would settle it:** A statement of what M(T) is, with the data.
- **Summary:** n = 0.06 is not spin-wave behaviour, the fitted quantity is undefined, and fitting a curve explains no mechanism.

### B-10: Surface antiferromagnetic ordering from the fit

**Claim (verbatim).** "The fit using 1-m (T) = 2T/TN + (T/TN)2 indicates the onset of a new exchange coupling, providing evidence of antiferromagnetic ordering of Mn atoms at the IrMn3 surface." (Fig. 2 caption, p. 7)

**Internal evidence.** This rests on the fit of B-07, which fails, with TN taken from a citation rather than fitted.

**Alternatives.** Any monotonic low-temperature rise would be equally consistent.

**Standard practice.** P-3, P-9.

**Strongest reading.** None beyond the steep low-temperature variation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** paper: Fig. 2(d), Fig. 2 caption
- **Would settle it:** An independent probe of Mn surface order.
- **Summary:** The curve offered as evidence does not fit the data and uses an assumed TN.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
