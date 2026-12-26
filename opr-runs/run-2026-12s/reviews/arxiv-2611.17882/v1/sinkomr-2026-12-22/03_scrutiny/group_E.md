# Scrutiny, group E: Microscopic model

### E-01: Andreev-dissipative Bose-Hubbard picture captures the data

**Claim (verbatim).** "can be captured by taking into account the Andreev dissipation in the Bose-Hubbard model" (Sec. II D, p8; Fig. 4)

**Internal evidence.** Fig. 4c is plotted against energy (+/-1 meV), Fig. 4b against current (+/-250 nA), with no mapping given. Zero-bias values agree within 0.2 kOhm up to 0.4 T and diverge above (E-02). No parameter values appear; the fit is in the supplement. The incoherent channel is taken from the normal-grain theory [C-001]. The charging-energy formula matches the exponent -G_A/2 of Feigel'man and Larkin [C-008] if G_A is measured in e^2/hbar, a unit the paper does not state.

**Literature.** [C-008].

**Authors' own qualification.** Page 8 claims only "a qualitative agreement with the experimental data", which is the narrower statement that holds; what the mechanism is said to show is judged in E-04.

**Alternatives.** Any model with a coherent dip plus an incoherent logarithmic peak can draw these shapes.

**Standard practice.** P-2: parameters, their number, and residuals.

**Strongest reading.** A two-channel phenomenology can mimic the evolution from dip to peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b-c; C-001; C-008
- **Would settle it:** The parameter table and the simulation overlaid on the data on a common bias axis.
- **Summary:** The simulation reproduces dip-to-peak shapes qualitatively; parameters, bias-energy mapping and magnitudes at high field are not.

### E-02: High-field spectra well fitted by the insulating channel

**Claim (verbatim).** "In the high-field insulating regime, the spectra are well fitted by the insulating channel 𝐺inc alone" (Sec. II D, p8)

**Internal evidence.** Extracted after removing the 1 kOhm offsets, zero bias, measured / simulated (kOhm): 0.5 T 5.35 / 6.50; 1 T 6.72 / 9.56. Above the 3.9-4.0 kOhm background the simulated 1 T peak (5.6) is twice the measured one (2.8) and is a sharp cusp where the data are rounded. Finite-temperature or bias rounding could cure the cusp, and the supplement may show other fits, hence Medium.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-23.

**Strongest reading.** Peaks appear in both and grow with field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c, 3a
- **Would settle it:** The fits themselves overlaid on the measured traces, including thermal rounding.
- **Summary:** In Fig. 4c the simulated zero-bias value at 1 T is 9.6 kOhm against 6.7 kOhm measured.

### E-03: Fitted anomaly strength C* grows with field

**Claim (verbatim).** "the increase of the zero-bias anomaly strength coefficient 𝐶 ∗ (defined in Supplemental Material [47]) with magnetic field" (Sec. II D, p8)

**Internal evidence.** Peak heights do grow with field up to 0.8 T (Fig. 4b); C* itself cannot be checked.

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** P-3.

**Strongest reading.** Unknown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p8
- **Would settle it:** Supplementary fit table.
- **Summary:** C* and its values are only in the missing supplement.

### E-04: Field collapses the Josephson network and restores charging energy

**Claim (verbatim).** "increasing magnetic field collapses a coherent Josephson network by weakening inter-puddle coherence and Andreev dissipation, thereby restoring the effective charging energy" (Conclusions, p9)

**Internal evidence.** The statement restates the model assumption as a finding.

**Literature.** The theory cited concerns islands on a metal film [C-008].

**Alternatives.** Vortex motion or pair breaking without any network.

**Standard practice.** P-13.

**Strongest reading.** A network picture is one possible description.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p8-9; C-008
- **Would settle it:** Extracted E_C, J and G_A against field with uncertainties and an independent check of one of them.
- **Summary:** No quantity in the chain (coupling, Andreev conductance, charging energy) is measured or shown as fitted.

### E-05: Emergent moiré network of paired puddles

**Claim (verbatim).** "the system should not be viewed as a structurally granular film, but as an emergent moiré network of local paired puddles embedded in a conducting background" (Sec. II D, p8)

**Internal evidence.** No imaging, interference or size dependence is presented. The sentence sits in what Sec. II D introduces as "a phenomenological model" (p7-8), drawn as a schematic in Fig. 4a; what the paper concludes from that model is judged in E-04.

**Literature.** None.

**Alternatives.** Twist-angle or charge disorder puddles; a homogeneous film.

**Standard practice.** P-12.

**Strongest reading.** The hypothesis is compatible with the transport.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p8
- **Would settle it:** Scanning SQUID/SET imaging or interference periodicity revealing puddles.
- **Summary:** No spatially resolved or size-sensitive measurement shows puddles.

### E-06: Intermediate coupling U/t about 1

**Claim (verbatim).** "Being a flatband system in the intermediate coupling regime with U/t ~1" (Introduction, p3)

**Internal evidence.** No derivation or citation accompanies it.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-3.

**Strongest reading.** Unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p3
- **Would settle it:** An estimate of U and bandwidth at this angle and D.
- **Summary:** U/t is given no estimate or source.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
