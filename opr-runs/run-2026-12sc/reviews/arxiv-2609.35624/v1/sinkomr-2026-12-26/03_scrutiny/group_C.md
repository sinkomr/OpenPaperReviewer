# Group C: Coefficient benchmarks and mechanism

### C-01: Tabulated mismatch coefficients

**Claim (verbatim).** "For TiN on SiO2 , Ref. 18 tabulates ideal thermal-boundary coefficients of 243 W/(m2 K4 ) for the acoustic-mismatch model22 and 164 W/(m2 K4 ) for the diffuse-mismatch model." (p. 4)

**Internal evidence.** Fig. 4 draws the two values.

**Literature.** Ref. 18's main text (preprint) says such tables exist [C-001]; the supplement was not reachable (publisher host blocked; other routes failed). This review's own diffuse-mismatch estimate, sigma0 A1 A2/(A1+A2) with A = 1/cL^2 + 2/cT^2, recalled sound speeds of TiN (9.5, 5.8 km/s) and SiO2 (6.0, 3.8 km/s), gives about 130 W/(m^2 K^4), the same order.

**Alternatives.** None.

**Standard practice.** Quote the table number.

**Strongest reading.** Ideal single-interface values of order 10^2 W/(m^2 K^4) are plausible.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Supplementary Tables 2 and 5 of Ref. 18.
- **Summary:** The source's supplementary tables could not be reached.

### C-02: Deficit against single-interface mismatch models

**Claim (verbatim).** "31(21)× below the acoustic- (diffuse-) mismatch value for a single clean interface" (Abstract; p. 4; Fig. 4)

**Internal evidence.** 243/7.9 = 30.8 and 164/7.9 = 20.8. Not marked headline: the abstract's conclusions rest on the measured coefficient, not on the exact factor. The paper itself says the single interface is not the fair comparison and gives 8.0 (6.5) for a series stack (C-03).

**Literature.** Benchmarks unverified (C-01).

**Alternatives.** If the film's electron-phonon coupling limits heat flow (C-07), the coefficient is not a boundary conductance and the ratio does not measure an interface deficit.

**Standard practice.** P-15.

**Strongest reading.** The measured coefficient is more than an order of magnitude below a rough ideal single-interface estimate.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: p. 4; C-001
- **Would settle it:** The source table, and a measurement that separates electron-phonon from boundary resistance.
- **Summary:** The ratios are right for the quoted benchmarks, which could not be checked.

### C-03: Ideal buried-stack benchmark

**Claim (verbatim).** "combining the thermal resistances of the layers and interfaces in series gives ideal effective coefficients of 62.8 W/(m2 K4 ) (acoustic-mismatch) and 51.4 W/(m2 K4 ) (diffuse-mismatch)" (p. 4)

**Internal evidence.** The calculation cannot be repeated: interfaces counted, layer thicknesses and the treatment of bulk amorphous conduction are absent. 62.8/7.9 = 7.9, quoted as 8.0.

**Literature.** Not checkable.

**Alternatives.** Other stack assumptions change the number by factors.

**Standard practice.** State the inputs (P-2, P-9).

**Strongest reading.** A series of several boundaries gives a lower ideal value than one boundary.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** A table of the assumed layers and the series formula.
- **Summary:** No layers, thicknesses, material constants or formula are given.

### C-04: Factor 12 below lowest comparable nanowire

**Claim (verbatim).** "The buried CMOS TiN film measured here lies a factor of 12 below the lowest effective cooling coefficient among those 15 directly comparable wires." (p. 4; Abstract)

**Internal evidence.** 12 x 7.9 = 95 W/(m^2 K^4) would be the lowest of the 15 wires. No value is quoted.

**Literature.** In Fig. 2b of Ref. 18's preprint v1 the NbN-on-Si wire has slope about 80 +/- 5 W/(m^2 K^4), a ratio of about 10; its 15 single-layer wires also include one on PET that was not shown in that panel [C-001]. The published supplement, which could not be reached, may give revised values. The bilayer Ti-NbN wire near 18 is excluded as alloyed. Not marked headline: no conclusion depends on the factor.

**Alternatives.** Revised values in the published version.

**Standard practice.** Quote the value and device compared with (P-16).

**Strongest reading.** About an order of magnitude below the lowest single-layer NbN wire.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Supplementary Table 6 of Ref. 18 with the lowest value named.
- **Summary:** The source preprint's figure shows an NbN wire near 80, a factor of about 10.

### C-05: Dane NbN results

**Check.** Ref. 18 (preprint v1): 17 wires on 6 substrates, two bilayers excluded from the histograms, ratios to the acoustic-mismatch value about 0.5 to 1.1 [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The preprint reports 17 wires, two of them bilayers, on six substrates, close to acoustic-mismatch values.

### C-06: Vertical phonon cooling into the stack sets long-wire retrapping

**Claim (verbatim).** "Retrapping in the long wires is governed by vertical phonon-mediated cooling into the surrounding stack rather than by longitudinal conduction to the contacts." (Summary, p. 5; p. 4)

**Internal evidence.** Two results are solid: Ir is flat from 20 to 50 um (Fig. 5), and it scales with W, so heat leaves in proportion to footprint and not through the contacts. Neither tells phonon escape into the stack from electron-to-phonon transfer within the film: both scale with W l. The fitted exponent 4.8-5.0 is what electron-phonon limitation in the clean-limit form would give.

**Literature.** Measured electron-phonon constants of metal films are 0.04 to 4 x 10^9 W m^-3 K^-5 [C-004]. The paper's own data bound the constant from below: about 23 W/m^2 must pass from electrons to phonons, and with Te near the fitted Ths of 1.3 K and t = 3 nm this needs at least 2 x 10^9 (less only if a larger volume than the TiN takes part). A constant near that bound, an ordinary metal value, would make electron-phonon transfer the whole bottleneck with no contradiction with the data. Ref. 18's simulations show the extracted coefficient depends on that coupling [C-001].

**Alternatives.** (a) Electron-phonon bottleneck: not excluded (C-07). (b) Phonon transport through amorphous dielectric: the paper folds it into the effective coefficient. (c) Contact cooling: excluded at 50 um by the length series.

**Standard practice.** Separate the two series resistances by thickness variation, electron noise thermometry or an independent electron-phonon measurement (P-8, P-13, P-25).

**Authors' best reply.** The length series excludes the contacts, p. 3 says the exponent does not identify the bottleneck, p. 3 calls SigmaK an effective stack-level coefficient, and p. 5 estimates near equilibrium. The first holds. The effective coefficient as described folds in interfaces, dielectric and heat sinking, not electron-phonon transfer, and the estimate rests on an unsupported constant (C-07).

**Strongest reading.** At l of 20 um and above, Ir is set by heat removal proportional to the wire area, with a temperature law T^n, n about 4-5, and not by conduction to the contacts. Which step limits that removal is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5; C-004; C-003; C-001
- **Would settle it:** Noise thermometry of the electron temperature in the resistive state, or the same wires with a different TiN thickness.
- **Summary:** Contact cooling is excluded at 50 um, but an electron-phonon bottleneck inside the film is not.

### C-07: Electron-phonon estimate

**Claim (verbatim).** "gives Te −Tph ≈ 31 mK and a differential electron-phonon conductance approximately ten times the film-to-bath conductance." (p. 5)

**Internal evidence.** The flux is t Sigma (Te^5 - Tph^5); no Sigma is given. Back-calculation: film-to-bath conductance 4 SigmaK Ths^3 = 71 W/(m^2 K); ten times that needs Sigma = 710/(5 x 3 nm x 1.309^4) = 1.6 x 10^10 W m^-3 K^-5. The exact two-temperature form then gives Te - Tph = 31 mK, as stated.

**Literature.** Table I of a standard review lists 0.04 to 4 x 10^9 for metals and doped silicon [C-004]; 1.6 x 10^10 is 4 times the top. The data require at least about 2 x 10^9 (C-06), where electron-phonon transfer would be the whole resistance; at 4 x 10^9 the film phonons would sit near 1.14 K and the interface coefficient near 14, not 7.9. TiN times from thicker films [C-003] convert (Sigma = gamma/(5 tau T^3), gamma = pi^2 kB^2 N0/3; this review's conversion) to about 1 x 10^8, below what the data allow, so they are evidence for neither side.

**Alternatives.** This film may couple more strongly than those measured; no source for that is given.

**Standard practice.** State Sigma, its source and the sensitivity of the conclusion (P-25).

**Authors' best reply.** p. 5 calls this an order-of-magnitude consistency check and notes that published TiN times vary. But an order of magnitude lower reverses the conclusion, and the summary states the mechanism without reservation.

**Strongest reading.** With a coupling near 1.6 x 10^10, electrons and phonons would be nearly equilibrated. Nothing shown here or in the values examined establishes a coupling that strong.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-003; C-004
- **Would settle it:** The Sigma value and its derivation, or a measured electron-phonon rate for this film near 1.3 K.
- **Summary:** The coupling constant is not given; the implied value is four times the highest listed metal value, and a tenfold smaller one would reverse the conclusion.

### C-08: Hot-spot-temperature convention

**Claim (verbatim).** "the same retrapping data yield ΣK = 7.9 or approximately 12 W/(m2 K4 ), depending on the hot-spot-temperature convention, reflecting modeling uncertainty rather than distinct physical cooling coefficients." (p. 5)

**Internal evidence.** At 0.15 K alone, Ths = 1.2 K gives 11.2 W/(m^2 K^4). But the n = 4 law with Ths = 1.2 K fits Fig. 3 with 7.9-8.3 % rms (against 1.3-1.6 %) and predicts Ir/Ir(0.15 K) = 0.26 at 1.18 K where 0.55-0.57 is measured. The statement that the extraction relation constrains only the product SigmaK (Ths^4 - Tb^4) holds for one temperature, not for the whole Tb series, which fixes Ths.

**Literature.** Ref. 18 fits Ths as a free parameter [C-001].

**Alternatives.** A temperature-dependent Ths(Tb), which Ref. 18 notes the SBT model predicts, is a fairer convention to test.

**Standard practice.** Compare fit quality when a convention is changed (P-11).

**Strongest reading.** The low-temperature value depends on the assumed Ths; the data themselves prefer about 1.3 K under n = 4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; p. 5
- **Would settle it:** Report the fit residuals for Ths = Tc.
- **Summary:** With Ths fixed at Tc the n = 4 law misses the data by up to 30 %, so 12 is not an equally good description.

### C-09: Width sensitivity

**Check.** SigmaK scales as W^-2, so 1/0.9^2 = 1.235. The drawn widths are used and no measured electrical width is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 1/0.81 = 1.235.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
