# Group C: Device and the measured value

Values "read" from Fig. 4 were measured by this review on the panels rendered at 1200 dpi. The dashed line of Fig. 4a reads 1.7320 and the y = √3x line of Fig. 4b reads 0.6928 at 1/ν = 0.4, which checks both axis calibrations. Reading uncertainty is ±0.003 in the plotted quantity unless stated. h/e² is taken as 25 812.807 Ω.

### C-01: Quantised resistances as circuit elements with precisely defined rational values

**Claim (verbatim).** "The corresponding quantized resistances provide experimentally accessible circuit elements with precisely defined rational values when expressed in appropriate resistance units" (p. 3)

**Internal evidence.** True of the Hall resistance of a plateau, h/νe². The elements of the device are not Hall resistances: each is a segment of electron gas between two ohmic contacts (Fig. 3a, "Ohmic contact", "Ballistic transport"), a two-terminal resistance. The paper itself says that such a measurement includes the contacts: "the finite ohmic contact resistance contributes positively to the measured value" (p. 7).

**Literature.** Array standards built from quantum Hall elements avoid two-terminal elements for this reason: "In order to reject the effect of the inevitable contact and wiring resistances, the connection among QHE elements should be realized as multiterminal multiple-series, multiple-parallel [28] or multiple-bridge [29] connections" [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-23: the elements are connected as two-terminal elements, so each carries its contacts. P-25: the quantisation of the elements is shown by a plateau sweep at ν = 2 only.

**Strongest reading.** Hall plateaus have precisely defined rational values; a two-terminal element has that value plus contact terms, as the paper acknowledges four pages later.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; paper: p. 7; paper: Fig. 3a; C-001
- **Would settle it:** elements joined by multi-terminal multiple connections, or a measured contact resistance for each element.
- **Summary:** Precise for Hall resistance; the device's two-terminal elements include contact resistance, as the paper itself later says.

### C-02: An L = 4 network was implemented

**Check.** The device pattern in the Fig. 4b inset shows eleven ohmic contacts (one lead contact and five on each rail), five rungs, eight rail segments and one lead segment: fourteen elements, the L = 4 member of Eq. S14 (ideal value 362/209 R0, see B-09). The Fig. 4a inset is a photograph of a bonded chip. Dimensions, materials and fabrication steps are not given (P-2), and one device is shown (P-18); neither affects the statement that the network was built.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The drawn pattern has 14 elements and 11 contacts, matching the L = 4 ladder; a bonded chip is shown.

### C-03: High-precision geometric control

**Claim (verbatim).** "realize a finite approximation with high-precision geometric control" (Abstract)

**Internal evidence.** The phrase occurs only in the abstract. The paper reports no dimension, lithographic tolerance, alignment accuracy or geometric measurement of the device. The body gives a reason why none is needed: the resistance of a quantum Hall element is set by the filling factor, not by its shape (p. 1: "robustness against disorder and sample geometry").

**Literature.** None needed.

**Alternatives.** The phrase may mean control of the network topology (which contact joins which segment); that is shown by the pattern of Fig. 4b and is covered by C-02.

**Standard practice.** A statement about precision needs a number (P-2).

**Strongest reading.** The intended topology was fabricated (C-02). Nothing supports "high-precision".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract; paper: p. 6–8 (no geometric data)
- **Would settle it:** a statement of what was controlled and to what tolerance, or removal of the phrase.
- **Summary:** No geometric tolerance or measurement is reported anywhere; the phrase appears only in the abstract.

### C-04: The Hall bar establishes the accuracy of the measurement system

**Claim (verbatim).** "This establishes the accuracy of the measurement system and provides a reference for the network measurements under the same conditions." (p. 7)

**Internal evidence.** The text says "several well-developed IQH plateaus are observed, as shown in Fig. 4b"; Fig. 4b shows four points, not plateaus, and no Hall-bar sweep at integer filling appears anywhere (P-9). The points read R_H = 1.0007, 0.5010, 0.3342, 0.2508 for ν = 1, 2, 3, 4, that is 0.07 %, 0.20 %, 0.26 % and 0.32 % above h/νe², each within the ±0.003 reading uncertainty. No values, uncertainties or calibration are stated (P-5). The accuracy needed to support "1.735 ± 0.001" is 0.06 %; the figure can show agreement only to about 0.3 %.

**Literature.** None needed.

**Alternatives.** A Hall measurement is four-terminal and transverse: it checks the gain of the current and voltage chain, but it is blind to contact and lead resistances, which are the terms the network measurement is exposed to (C-06).

**Standard practice.** P-6: a control exists and is on the same wafer, which is sound. P-5: its numerical result is not given.

**Strongest reading.** A Hall bar on the same wafer gives Hall resistances within about 0.3 % of h/νe² at four fillings, as far as the figure can be read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; paper: Fig. 4b
- **Would settle it:** the Hall-bar plateau values with uncertainties, and the sweeps.
- **Summary:** A same-wafer control exists, but only plotted points are shown; they agree with h/νe² to about 0.3 %, not the 0.06 % the headline value needs.

### C-05: The measured value 1.735 ± 0.001 h/e² at ν = 1

**Claim (verbatim).** "The measured normalized resistance is 1.735 ± 0.001 h/e² for a fully occupied Landau level in the designed pattern." (Abstract; p. 7)

**Internal evidence.** The value appears in the figures only as the ν = 1 point of Fig. 4b, which reads 1.7355 ± 0.003: consistent. No field sweep through the ν = 1 plateau is shown (P-9); the only integer-filling sweep is ν = 2 (Fig. 4a). The paper does not say how the plateau value was taken (field window, averaging; P-8, P-10) or what the ±0.001 is: a statistical scatter, an instrument resolution or a combined uncertainty (P-3). The paper reports the 0.0029 excess over the prediction separately and attributes it to contacts (C-06); as the uncertainty of the resistance as measured, the ±0.001 need not cover that term, which bears on the agreement (C-08) and not on this number (P-4). One device is reported (P-18).

Two readings from the paper's figures bear on the size of the uncertainty. At ν = 2 the plateau of Fig. 4a reads 2R = 1.741 ± 0.003, an excess of 0.5 % over √3 against 0.17 % at ν = 1; and the three temperature traces differ by up to 0.004 on the plateau, comparable to the reading uncertainty but four times the quoted ±0.001 (P-20). Effects at the level of several parts in 10³ are therefore present in the same device.

Size check: the ideal L = 4 network at ν = 1 is 362/209 × 25 812.807 Ω = 44 709 Ω; 1.735 h/e² is 44 785 Ω, 76 Ω more. The geometry allows the value: a 14-element network of h/e² elements must give 1.73206 h/e² if its nodes are ideal.

**Literature.** None needed for the number.

**Alternatives.** For the value itself, none: it is a reported reading. For the uncertainty: it may be the scatter of readings on one plateau in one cool-down, which would not capture device or systematic terms.

**Standard practice.** A headline quantity carries an uncertainty with its components (P-3, P-4) and its raw data (P-9). Both are missing here, and the conclusion drawn from the number (C-08) depends on that precision.

**Strongest reading.** One device gave a ν = 1 network resistance of about 1.735 h/e², within 0.2 % of √3. The ±0.001 has no stated basis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; paper: p. 7; paper: Fig. 4b; paper: Fig. 4a
- **Would settle it:** the ν = 1 field sweep, the rule used to extract the plateau value, and an uncertainty budget with its statistical and calibration terms.
- **Summary:** The value matches the one plotted point, but no ν = 1 sweep is shown and the ±0.001 has no stated origin.

### C-06: The excess is due to contact resistance

**Claim (verbatim).** "The measured value is slightly higher than the theoretical value, as expected because the finite ohmic contact resistance contributes positively to the measured value." (p. 7; conclusion, p. 9)

**Internal evidence.** The value is higher (1.735 > 1.73205); the cause is asserted, and no contact resistance is measured or estimated (P-22). The figures allow one test. If every element carried a fixed extra series resistance δ, the network would read √3(h/νe² + δ): an excess that is the same in ohms at every filling. Read from Fig. 4b, the excess is 0.0034, 0.0053, 0.0119 and 0.0172 h/e² at ν = 1, 2, 3, 4, that is 89, 136, 308 and 444 Ω, each ±77 Ω. It rises about fivefold, so a fixed contact resistance does not describe it. The 76 Ω excess at ν = 1, spread evenly, is about 44 Ω per element.

**Literature.** For metrology devices, "The resistance of good ohmic contacts is usually less than 1 Ω", and contacts are characterised by a three-terminal measurement [C-004]. The test of the attribution is routine.

**Alternatives.** Each gives a positive excess and none is excluded by a measurement (P-7): dissipation in the electron gas (non-zero longitudinal resistance); incomplete equilibration of edge channels where three segments meet; lead resistance if two leads are used (not stated); a gain error (the Hall-bar points read 0.07–0.32 % high, within reading uncertainty).

**Standard practice.** Measure the contacts (P-22), or connect the elements so that contacts drop out (P-23) [C-001].

**Strongest reading.** The value exceeds the ideal one by 0.17 % at ν = 1. Contact resistance is a reasonable, untested candidate whose simplest form does not match Fig. 4b.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; paper: p. 9; paper: Fig. 4b; C-004
- **Would settle it:** three-terminal contact-resistance and longitudinal-resistance measurements on the device at each plateau, compared with the excess.
- **Summary:** No contact resistance was measured; the excess read from Fig. 4b grows fivefold from ν = 1 to 4, unlike a fixed series term.

### C-07: The deviation is not due to the finite size of the network

**Check.** The finite-size term is 3.8×10⁻⁶ in relative terms (B-09), 6.6×10⁻⁶ h/e²; the observed excess is 2.9×10⁻³ h/e² and the quoted uncertainty 1×10⁻³ h/e². The finite-size term is smaller than either by more than two orders of magnitude, so the comparison holds whatever the excess is due to. What the "experimental factors" are is C-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The finite-size term, 3.8×10⁻⁶, is over 400 times smaller than the observed 1.7×10⁻³ excess.

### C-08: Consistency with the predicted limiting value

**Claim (verbatim).** "The measured quantized resistance is consistent with the predicted limiting value with experimental accuracy." (p. 2; conclusion, p. 9: "the experimental result agrees with the predicted behavior")

**Internal evidence.** By the paper's own numbers the measured value is 1.735 − 1.7320508 = 0.0029 h/e² above the prediction, 2.9 times the stated uncertainty of 0.001. Taken at face value, the stated value and uncertainty do not include the prediction. The paper reconciles them through contact resistance (C-06), which is not measured, so its size is not available to enlarge the uncertainty (P-4). The other integer fillings do not tighten the agreement: the ν = 2 plateau reads 0.5 % above √3 (Fig. 4a), and ν = 3 and 4 read 2 % and 4 % above (Fig. 4b; D-02).

The comparison is the same whether the prediction is √3 or the device's own ideal value 362/209 = 1.7320574: the two differ by 6.6×10⁻⁶.

**Literature.** None needed.

**Alternatives.** That the excess is an unmodelled property of the device and not a small correction to an otherwise exact value is not excluded: nothing bounds it from above except the data themselves.

**Standard practice.** A claim of agreement rests on an uncertainty that includes the systematic terms invoked (P-3, P-4), and on a test of the explanation offered for the difference (P-7).

**Strongest reading.** The ν = 1 value agrees with √3·h/e² to 0.17 %, with a positive offset about three times the quoted uncertainty; agreement "with experimental accuracy" holds only if an unmeasured systematic term of that size is granted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7 (1.735 ± 0.001 against √3); paper: Fig. 4a; paper: Fig. 4b
- **Would settle it:** a measured upper bound on the contact and dissipative terms, folded into the uncertainty, or a contact-insensitive connection of the elements.
- **Summary:** The stated value lies 2.9 stated uncertainties above √3; agreement at 0.17 % is shown, consistency within uncertainty needs an unmeasured contact term.

### C-09: The network resistance is essentially unchanged from 300 mK to 1.2 K

**Check.** Fig. 4a: on the ν = 2 plateau (3.10–3.40 T) the three traces overlap; their centres read between 1.737 and 1.743 in 2R, a spread of at most 0.004 (0.25 %), comparable to the ±0.003 reading uncertainty set by the overlapping line widths. Outside the plateau the traces separate in the expected order (the plateau narrows as temperature rises), so they are three distinct measurements (P-17 complies). "Essentially unchanged" holds at the 0.3 % level; the figure cannot show stability at the ±0.001 level quoted for ν = 1 (P-20). The plateau itself sits about 0.5 % above the dashed √3 line, which bears on C-08, not on this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three temperature traces coincide on the ν = 2 plateau to within about 0.3 %, the limit of what the figure resolves.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05 and C-08 (E-01, E-02); C-06 (C-08)
- Registry changes made in this phase: none
