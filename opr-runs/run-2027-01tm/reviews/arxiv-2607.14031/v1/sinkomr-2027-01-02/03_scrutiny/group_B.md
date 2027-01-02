# Group B: Charge transport

### B-01: Resistivity against thickness

**Check.** Fig. 2B: at every temperature ρ(70) < ρ(15) < ρ(12) < ρ(5). The causes the text suggests (scattering, fewer carriers, disorder) are offered as suggestions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2B
- **Summary:** Fig. 2B shows it for all four thicknesses, 50–300 K.

### B-02: Weak localization as origin of 5 nm upturn

**Claim (verbatim).** "the combined transport and magnetoconductance analyses suggest that disorder-induced weak localization is the dominant origin of the low-temperature resistivity upturn in the ultrathin Bi2 Te3 film." (p.6)

**Internal evidence.** Calculation. Sheet resistance = ρ/t = 1.6×10⁻³ Ω·m / 5 nm = 3.2×10⁵ Ω at 50 K (12 h/e²), so the sheet conductance is about 0.08 e²/h, and lower at 2 K. Weak localization is a small correction to a conductance much larger than e²/h. The 5 nm magnetoconductance at 2 K is flat and the HLN fit gives α ≈ 0 (p.7): it shows no interference signature, so it cannot be the "excellent agreement" offered in support. Page 7 itself speaks of strong localization or a gap.

**Literature.** Published Fig. S3 fits ln ρ against T^-1/4 over part of the range and calls hopping a reasonable description [C-009].

**Alternatives.** Strong localization (hopping), or an activated gap, explains a rising ρ with this sheet resistance.

**Standard practice.** The data start at 50 K, so the 2 K regime where magnetoconductance was taken is not shown.

**Strongest reading.** The 5 nm film is strongly disordered and insulating-like. The paper itself points to "strong localization or gap opening" (p.7) and "enhanced disorder and possible gap opening" (p.13), and no abstract or conclusion statement rests on the weak-localization reading, so the correction is local.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2B, Fig. 2C (5 nm flat), p.7
- **Would settle it:** ρ(T) of the 5 nm film to 2 K with activation-energy analysis, and its magnetoresistance in absolute units.
- **Summary:** The 5 nm film has conductance far below e²/h and no magnetoconductance signal, so perturbative weak localization does not describe it.

### B-03: VRH rejected, Kondo form fits

**Claim (verbatim).** "While the VRH model failed to adequately describe the data, the Kondo-type logarithmic dependence provided a reasonable fit to the low-temperature upturn." (p.6, Fig. S3)

**Internal evidence.** Published Fig. S3A: ln T fit over about 50–120 K follows the data. S3B: a T^-1/4 fit covers only the lowest part, with curvature elsewhere.

**Literature.** The published supplement states both models give reasonable descriptions [C-009], unlike the preprint sentence. The preprint's own supplement was not supplied.

**Alternatives.** Over a factor 2.4 in temperature, several functional forms fit.

**Standard practice.** Fit ranges and residuals are not given.

**Strongest reading.** A ln T form describes 50–120 K; it does not discriminate mechanisms, as the paper also says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** Fit both forms over the same stated range and compare residuals.
- **Summary:** The ln T form fits 50–120 K; the published supplement calls the hopping fit reasonable too, so hopping is not rejected.

### B-04: n-type, density of order 10^15 cm^-2

**Check.** Published Fig. S7 [C-009]: linear negative Rxy. Calculation n = 1/(e·dRxy/dB): panel A gives about 1.5×10^15 (15 nm) and 3.4×10^15 cm⁻² (24 nm); panels C and F give 6.8–7.6×10^15 for 24 nm. The order of magnitude holds; the factor of two for 24 nm is unexplained.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009
- **Summary:** Published Hall data give 1.5–7.5×10^15 cm^-2 with negative slope.

### B-05: Density slightly higher than typical

**Claim (verbatim).** "slightly higher than the values typically reported for topological insulators (24, 25)." (p.7)

**Internal evidence.** The paper's density is of order 10^15 cm⁻².

**Literature.** He et al. [C-005] report 0.8–1.9×10^20 cm⁻³ at 5 nm and 1.3–1.6×10^19 cm⁻³ at 50 nm, that is 4–10×10^13 cm⁻² (calculation: n3D × t). The ratio is 10 to 190 across the paper's own values. Reference 25 was not opened.

**Alternatives.** Hall density in a multichannel conductor is mobility weighted; that does not turn a factor of tens into a slight excess.

**Standard practice.** P-15: a value far outside the quoted range should be stated as such. Calculation: one surface Dirac cone with kF ≤ 0.1 Å⁻¹ holds kF²/4π ≤ 8×10^12 cm⁻²; two surfaces ≤ 1.6×10^13, at most about 2% of 10^15. The kF bound is an assumption; doubling it gives 6%.

**Strongest reading.** The films are very heavily n-doped, and almost all carriers are bulk carriers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-005; paper: p.7, density
- **Would settle it:** Quote the reference values and state the ratio.
- **Summary:** The cited source reports about 4–10×10^13 cm^-2, so the measured density is tens of times higher.

### B-06: Quality retained on BiFeO3

**Claim (verbatim).** "The quality of Bi2Te3 remains the same or better after being deposited on BiFeO3" (p.7, Fig. S3C, D)

**Internal evidence.** Published Fig. S7B–F [C-009]: 24 nm films without and with BFO give densities of about 7.5 and 7.1×10^15 cm⁻².

**Literature.** No outside source is needed.

**Alternatives.** Equal density does not imply equal scattering.

**Standard practice.** One film each; no mobility.

**Strongest reading.** Carrier density is similar with and without BiFeO3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** Mobility of films with and without BiFeO3 grown in one run.
- **Summary:** Similar Hall density at 24 nm is shown; mobility or resistivity is not compared.

### B-07: Weak antilocalization cusp

**Check.** Fig. 2C shows cusps for 12, 15 and 70 nm, not 5 nm. WAL shows strong spin–orbit coupling and coherence; by itself it does not identify topological surface states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2C
- **Summary:** Negative magnetoconductance cusps are clear at 12, 15 and 70 nm.

### B-08: 70 nm: one channel

**Claim (verbatim).** "For 70nm, the α is -0.27, suggesting weak anti-localization dominated by a single 2D channel ( π1 ) coexisting with a finite bulk background" (p.7)

**Internal evidence.** The paper predicts 1/2π per channel (p.7) and labels 1/π dual and 1/2π single (p.13). This sentence calls 1/π a single channel. 0.27 is 1.7 channels.

**Literature.** One channel is 1/2π [C-006].

**Alternatives.** Partially coupled channels give intermediate values.

**Standard practice.** Fig. 4 draws an error bar on α (about ±0.03, not defined); L_φ and the fit range are not reported (P-9).

**Strongest reading.** α = 0.27 at 70 nm is closer to two channels than one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7 definition of the prefactor; Fig. 4 caption; C-006
- **Would settle it:** State α with fit uncertainty against 1/2π and 1/π consistently.
- **Summary:** By the paper's own definition 1/π is two channels; 0.27 lies between one (0.16) and two (0.32).

### B-09: 15 nm: two channels

**Claim (verbatim).** "the fitted prefactor decreases to α = -0.17. This indicates that the top and bottom channels ( 2π1 ) are both contributing to the charge transport (28)." (p.7)

**Internal evidence.** 0.17 × 2π = 1.07 channels (calculation). In Fig. 4 the dashed line labelled 1/2π is drawn at about −0.19, not −0.159 (reviewer's pixel measurement against the right-axis ticks; the 1/π line is at −0.32, as it should be), so the 15 nm point appears below the one-channel value when it is slightly above it.

**Literature.** Kim et al. [C-006] find the WAL of Bi2Se3 dominated by a single 2D channel from 5 to about 100 quintuple layers, explained by coupling of the surfaces through the bulk; it does not support two independent channels at α = 1/2π.

**Alternatives.** One coherently coupled bulk-plus-surface channel gives 1/2π.

**Standard practice.** As B-08.

**Strongest reading.** At 15 nm the data are consistent with one effective coherent channel, to which both surfaces may contribute through the conducting bulk; the value alone cannot show that they do.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7 definition of the prefactor; C-006
- **Would settle it:** Reconcile the channel count with the definition.
- **Summary:** 0.17 is one channel by the definition used; it cannot by itself show that both surfaces contribute.

### B-10: 5 nm: WAL quenched

**Check.** Fig. 2C: 5 nm is flat within about 0.02 e²/h. Since the film's whole conductance is about 0.1 e²/h or less, a flat trace is expected on this scale and says little about topology.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2C
- **Summary:** The 5 nm trace is flat on the plotted scale.

### B-11: Topological-insulator features preserved

**Claim (verbatim).** "These observations suggest that Bi2 Te3 /BiFeO3 interfaces preserve the key transport features characteristic of a topological insulator, such as WAL and thickness-dependent surface–bulk interplay" (p.9)

**Internal evidence.** WAL at 12–70 nm and thickness-dependent ρ.

**Literature.** Surface-state gap opening with thickness is established by ARPES, not by ρ(T) [C-004].

**Alternatives.** Any doped film with strong spin–orbit coupling shows WAL and thickness-dependent ρ.

**Standard practice.** No BiFeO3-free comparison of WAL; no surface-sensitive probe.

**Strongest reading.** Strong spin–orbit quantum corrections survive on BiFeO3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C, p.7; C-004
- **Would settle it:** Gating, angle-dependent magnetoresistance or ARPES on these films.
- **Summary:** WAL and a thickness dependence are seen; neither is specific to surface states.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-07
- Registry changes made in this phase: none
