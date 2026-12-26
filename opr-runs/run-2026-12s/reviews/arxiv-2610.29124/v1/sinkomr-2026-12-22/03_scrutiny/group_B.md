# Group B: Diode effect and its field dependence

### B-01: Zero-applied-field switching asymmetry

**Claim (verbatim).** "The switching currents are asymmetric with respect to the current direction, with |𝐼𝐼c+ | = 35.2 μA and |𝐼𝐼c− | = 28.9 μA" (p. 7, Fig. 2a)

**Internal evidence.** Fig. 2a shows the two switching steps. Recomputed: ΔIc = 35.2 - 28.9 = 6.3 µA and η = 6.3/64.1 = 9.8 %, as stated. Supp. Fig. 2b histograms (about 35.0-35.5 µA and 28.8-29.6 µA) do not overlap, so the asymmetry is far larger than switching scatter.

**Literature.** No outside source is needed for the measurement itself.

**Alternatives.** Stochastic switching is excluded by the histograms. Offsets in the current source would shift both thresholds, but Fig. 2d changes sign with field, which a fixed offset does not do.

**Standard practice.** Sweep count and threshold are stated (P-8). This is one trace at zero applied field; what "zero field" means is judged under B-03 and B-04.

**Strongest reading.** At zero applied field, after zero-field cooling, this junction switched asymmetrically by about 10 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Supp. Fig. 2b
- **Summary:** Histograms of 100 sweeps are fully separated; the quoted efficiency recomputes.

### B-02: Rectification is stable

**Check.** Fig. 2b and Supp. Fig. 1a (5,000 cycles) show voltage in one polarity only at 32.5 µA, between the two switching currents. This excludes stochastic switching as the origin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Supp. Fig. 1a
- **Summary:** Half-wave rectification persists over 5,000 cycles.

### B-03: Robust zero-field diode in "our devices"

**Claim (verbatim).** "Our devices exhibit a robust zero-field diode response with asymmetric switching currents." (Abstract)

**Internal evidence.** All transport figures come from one junction (p. 7 "the same junction"; Supp. Fig. 4 "the same FTS vdW Josephson junction shown in Fig. 4"). Robustness is shown as 5,000 square-wave cycles (Supp. Fig. 1a) and a temperature series of η(B - B0) (Supp. Fig. 1b). No second device, second cooldown or field history at zero field is shown.

**Literature.** Qiu et al. [C-002], the paper's Ref. 19, report a field-free diode effect up to about 10 % in stacked Fe(Te,Se) junctions whose polarity switches stochastically between thermal cycles. That makes a zero-field response plausible and makes repeatability across thermal cycles the relevant test.

**Alternatives.** A response set by one trapped-flux or remanent state would also be stable over 5,000 cycles. Nothing shown separates that from a property of the junction.

**Standard practice.** P-3, P-8: the number of devices is not stated.

**Strongest reading.** One junction shows a current-direction asymmetry at zero applied field that is stable over repeated sweeps within one history.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2, Supp. Figs. 1-4; C-002
- **Would settle it:** Zero-field η on further devices and after warming above Tc and cooling with the magnet demagnetized, with both field histories.
- **Summary:** One junction, one history; stability is over repeated sweeps, not over field history, cooldowns or devices.

### B-04: Zero-field diode assigned to the interface

**Claim (verbatim).** "Instead, this effect arises from inversion-symmetry-breaking and time-reversal-symmetry-breaking at the vdW interface." (p. 7)

**Internal evidence.** The argument is that bulk FTS is centrosymmetric. It does not address the measurement field or the device geometry. Digitizing Fig. 2d (±1 G, ±1 %): η = +10 % at Bx = 0, crosses zero at -3.5 G, and the curve is most nearly antisymmetric about -4 G. Supp. Fig. 1b, plotted against B - B0, puts η = 0 at B0 and the 12 % maximum at +4 G. So the zero-applied-field value is what an ordinary antisymmetric η(B) gives a few gauss from its centre, with slope near 3 %/G. Fig. 3a shows the pattern centre moving from -6 G to +22 G with sweep direction, so a few-gauss offset is well within the history dependence of this device.

**Literature.** Golod and Krasnov [C-001] obtain zero-field diodes in non-magnetic Nb junctions from self-field of a nonuniform bias combined with flux from a trapped vortex. Their modelling also shows that vortex stray field alone shifts Ic(B) without making it nonreciprocal; the self-field or nonuniformity is needed too. Qiu et al. [C-002] held their magnet persistent and cycled the field to zero to limit remanence and trapped flux.

**Alternatives.** (1) Remanent field of the vector magnet. (2) Flux trapped in the thick type-II flakes. (3) Self-field with side current injection and nonuniform Jc, visible as the non-ideal shape of Fig. 2c. (4) Interfacial magnetization, the paper's reading. Zero-field cooling (p. 7) reduces (2) but no control shows its size.

**Standard practice.** P-9, P-10 are not met.

**Strongest reading.** Inversion and time-reversal symmetry must be broken by something for B-01 to hold; the data do not show that it is the interface itself rather than field and geometry.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c-d, Fig. 3a, Supp. Fig. 1b; C-001; C-002
- **Would settle it:** Determine the true field zero (demagnetized magnet, warmed junction), map η at the symmetry point of Ic(B) for both histories, and repeat with current and voltage contacts exchanged.
- **Summary:** A residual field, trapped flux or self-field are not excluded, and the data are centred away from zero applied field.

### B-05: Stated symmetry field and maxima

**Claim (verbatim).** "their maxima occur at slightly different field, around 𝐵𝐵x = −6 G and −10 G, respectively … 𝜂𝜂 shows an antisymmetric dependence about 𝐵𝐵x = −8 G" (p. 7-8, Fig. 2c-d)

**Internal evidence.** Read from the 300-900 dpi panels (±1 G): the maxima of Ic+ and Ic- in Fig. 2c are near -2 G and -5 G (Supp. Fig. 3a, dashed, agrees). In Fig. 2d, η(-8 G) = -10 %, near a minimum; a function antisymmetric about -8 G must vanish there. The digitized curve has a root-mean-square antisymmetry residual of 1.7 % about -4 G and 6.8 % about -8 G.

**Literature.** None needed.

**Alternatives.** A different data set or a field offset correction applied to the text but not the figure would explain the numbers; neither is mentioned.

**Standard practice.** No field uncertainty is given (P-2).

**Strongest reading.** The pattern is approximately symmetric about -4 G, with maxima near -2 and -5 G. The correction to the numbers changes no conclusion the paper draws from them: the two envelopes are still offset and η is still roughly antisymmetric about a field a few gauss below zero (Fig. 2c-d). What the offset of zero applied field from that centre means is judged under B-04.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. 2d, Supp. Fig. 3a
- **Would settle it:** The numerical Ic±(B) data with the field calibration.
- **Summary:** The figures put the maxima near -2 and -5 G and the centre near -4 G; η at -8 G is -10 %.

### B-06: Range of diode efficiency

**Claim (verbatim).** "varying from about -20 % to +20 % over the measured range" (p. 8, Fig. 2d)

**Internal evidence.** Fig. 2d extrema read ±1 %: -15 % near +68 G and +18 % near -73 G, both near the Fraunhofer minima where Ic is about 3-5 µA and relative differences are large.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** P-7.

**Strongest reading.** η ranges from about -15 % to +18 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** Quote the extrema from the data.
- **Summary:** Fig. 2d spans about -15 % to +18 %.

### B-07: Envelope offset assigned to magnetoelectric coupling

**Claim (verbatim).** "The resulting magnetization-dependent phase shift produces an offset in 𝐵𝐵x between the Fraunhofer envelopes of 〈|𝐼𝐼c+ |〉 and 〈|𝐼𝐼c− |〉, giving rise to the field-dependent diode efficiency." (p. 8)

**Internal evidence.** Fig. 2c shows Ic+ and Ic- shifted by a few gauss near the centre. The offset itself is measured. Its assignment rests on the model of Supp. Note 3, whose parameters α and Γ are chosen.

**Literature.** Current-induced self-field in junctions with nonuniform bias or Jc produces Ic+(B) ≠ |Ic-(B)| while keeping Ic+(B) = |Ic-(-B)| [C-001], the symmetry seen here about the pattern centre.

**Alternatives.** Self-field; nonuniform Jc; trapped flux changing the effective centre. None is tested.

**Standard practice.** P-4 not met.

**Strongest reading.** The two envelopes are offset in field by a few gauss; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Supp. Fig. 3; C-001
- **Would settle it:** Dependence of the Ic+/Ic- offset on current-injection configuration, and a magnetization-reversal or warm-up control.
- **Summary:** An offset between Ic+ and Ic- envelopes also follows from self-field or nonuniform current; no test separates them.

### B-08: The 11 G oscillation is set aside

**Claim (verbatim).** "As its microscopic origin is not directly relevant to the JDE that is the focus of this work, we do not discuss this component further in the main text." (p. 8)

**Internal evidence.** Supp. Fig. 3a shows Ic± with the 10-15 G component removed. At Bx = 0 the raw curves are about 35 and 29 µA (η about 10 %). The filtered curves are about 31.0 and 29.6 µA (η about 2 ± 1 %, read from the 900 dpi panel). The central structure of Fig. 2d, extrema at -24, -8, +1, +16 G, has roughly the period of the removed component. So most of the zero-field asymmetry is carried by the component the text calls not relevant. The paper does not discuss this.

**Literature.** None needed: this is the paper's own decomposition.

**Authors' best reply.** The filtered Ic+ and Ic- envelopes remain offset in field (Supp. Fig. 3a, solid curves), so the offset the paper interprets does not depend on the fast component; that component only turns the offset into a larger η where it is steep. The reply holds for the existence of the offset, not for the size of the zero-field value.

**Alternatives.** The FFT window may remove part of the diode signal that is not from a parallel channel; then the decomposition is not physical, and the conclusion that the component is separate fails the other way.

**Standard practice.** P-5: η after filtering is not shown; the filter window is chosen by hand.

**Strongest reading.** The fast component is not needed for a field offset between the Ic+ and Ic- envelopes, but it sets most of the zero-field diode value. It is therefore relevant to the size of the effect in focus, and a model that omits it cannot be said to explain that value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Supp. Fig. 3a
- **Would settle it:** Show η(B) computed from the filtered curves, and explain the component.
- **Summary:** Removing the 11 G component with the paper's own filter takes the zero-field η from about 10 % to about 2 %, although the envelope offset remains.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-08
- Registry changes made in this phase: none
