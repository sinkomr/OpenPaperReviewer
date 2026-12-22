# Group C: voltage measurement

### C-01: Symmetric voltage with and without spacer

**Claim (verbatim).** "we observe a finite symmetric dc voltage across the Pt layer over the temperature range 1.6 to 300 K for α-Fe2O3 thicknesses of 0, 30, 40, and 100 nm." (abstract; Figs. 3–5)

**Internal evidence.** Fig. 3 shows resonant line shapes for all four stacks over 1.6–300 K, weak in the traces nearest 300 K; Fig. 4 shows fits at 1.6 K; Fig. 5 gives non-zero Ks for all four from 1.6 to 280 K. No 300 K value of Ks is plotted, and Fig. 3 has an unnumbered voltage axis.

**Literature.** No outside source is needed for the observation.

**Alternatives.** What produces the voltage is judged under C-07.

**Standard practice.** Frequency, power and number of devices are not stated (P-6, P-7).

**Strongest reading.** A resonant dc voltage with a symmetric component is seen across the Pt in every stack over the measured range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3–5
- **Summary:** The voltage is directly shown for all four stacks.

### C-02: Kittel fit parameters

**Check.** A least-squares fit to the 12 points digitized from Fig. 2b gives g = 2.02 and μ0Meff = 1.04 T, within the quoted uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Refit reproduces the values.

### C-03: Agreement with permalloy

**Claim (verbatim).** "Meff = 1.02 ± 0.05 T, consistent with permalloy thin films" (p. 5)

**Internal evidence.** μ0Meff = 1.02 T matches literature permalloy; g = 2.03 ± 0.04 is 0.08 below the value in [33].

**Literature.** [33] reports g = 2.109 ± 0.003 and μ0Meff = 1.019 ± 0.003 T for Ni80Fe20 from 4–60 GHz data, and tabulates earlier values from 2.0 to 2.20 [C-004]. [32] concerns damping; its abstract gives no g [C-016].

**Alternatives.** A fit over 5–16 GHz can bias g; [33] shows exactly this effect.

**Standard practice.** A comparison would quote the reference value.

**Strongest reading.** Meff agrees with permalloy and g is within the spread of older reports, about two quoted uncertainties below the precise value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; C-004; C-016
- **Would settle it:** Quote the reference g and fit over a wider frequency range.
- **Summary:** Meff agrees; g is low against the cited precise value.

### C-04: Contacts on Pt to limit rectification

**Claim (verbatim).** "To minimize the latter effect, the voltage contacts were made only on the Pt layer" (p. 5)

**Internal evidence.** The inset of Fig. 1d places contacts on Pt. In the 0 nm sample Py lies directly on Pt, so the two are electrically in parallel.

**Literature.** Rectification in metallic bilayers is separated by angle and field symmetry [C-015], and contact placement is no substitute; [34] used a Py/MgO/Pt control [C-005].

**Alternatives.** Rectified voltage from Py appears across a Pt layer in contact with it wherever the contacts are.

**Standard practice.** Angle or field-reversal analysis (P-9).

**Strongest reading.** Contact placement avoids probing Py directly; it does not remove rectification where the layers conduct to each other.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d; C-005; C-015
- **Would settle it:** Angular dependence of both Lorentzian components.
- **Summary:** Contact position does not suppress rectification.

### C-05: No charge path through the hematite

**Claim (verbatim).** "Thus, the measured response cannot be attributed to direct charge conduction through α-Fe2O3 layer." (p. 6)

**Internal evidence.** No resistance between Py and Pt, leakage test or cross-section is reported. The argument assumes the sputtered oxide is continuous and insulating. Fig. 1a,b show deep trenches in 9 nm Pt, and Fig. 1c a granular oxide surface.

**Literature.** Bulk α-Fe2O3 is a good insulator; reactive sputtering of Fe could leave an Fe3O4 admixture (recollection, not checked); a spinel residue (maghemite or non-stoichiometric magnetite) was found in a 6 nm film grown by another route [C-003].

**Alternatives.** Pinholes, a conducting iron-oxide phase, or capacitive microwave coupling into Pt ([34] notes such coupling into its samples, C-005).

**Standard practice.** A two-terminal or cross-plane resistance measurement on the measured devices (P-3).

**Strongest reading.** If the oxide is continuous and stoichiometric it would block dc conduction; this is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-003; C-005
- **Would settle it:** Py-to-Pt resistance of each device from 1.6 to 300 K.
- **Summary:** Electrical isolation is assumed, not measured.

### C-06: Fit of Eq. 2

**Claim (verbatim).** "The black curves in Figs. 4(a) and 4(b) represent total fits" (p. 6, Eq. 2, Fig. 4)

**Internal evidence.** Eq. 2 has no constant or linear term, and both terms vanish far from resonance. Calculation from Fig. 4a (Ks ≈ 0.40 µV, Hr ≈ 119.5 mT): the fitted curve passes through about 0.03 µV at Hr, so an offset near -0.37 µV is needed. In Fig. 4b the offset is near +0.44 µV.

**Literature.** Offsets are routinely included in such fits; no source is needed.

**Alternatives.** A field-dependent background would also change the extracted Ks.

**Standard practice.** The full fit function and baseline should be given (P-6).

**Strongest reading.** The curves fit the data with Eq. 2 plus a background that the paper does not state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2, Fig. 4
- **Would settle it:** State the baseline and show its effect on Ks.
- **Summary:** The plotted fits need a background absent from Eq. 2.

### C-07: Symmetric voltage as proof of spin transmission

**Claim (verbatim).** "The observation of a symmetric dc voltage related to ISHE in Pt demonstrates spin-current transmission through the insulating α-Fe2O3 spacer over the temperature range 1.6 to 300 K." (p. 8, conclusion; abstract)

**Internal evidence.** The only support is that a symmetric resonant voltage survives insertion of the spacer. The paper states that rectification and thermoelectric voltages can contribute (p. 6), yet the conclusion says "demonstrates". No field reversal, angle or power dependence, frequency, spacer or detector control is reported. At 280 K the 30 and 40 nm samples give 0.153 and 0.145 µV against 0.154 µV without a spacer (an outlier point for the reference; at 260 K the ratios are 0.75 and 0.67), and 100 nm still passes 50–77% of the reference over the range.

**Literature.** [34] established ISHE in Py/Pt with a Py single-layer and an MgO-barrier control [C-005]; [28] separates spin pumping from rectification by angle and field symmetry [C-015]. In bulk hematite, electrically injected magnon signals were undetectable below 75 K [C-001], and Cr2O3 did not conduct spin current below TN with the polarization perpendicular to its Néel vector [C-014]; both differ in excitation or material.

**Alternatives.** Rectification or capacitive pickup through leaky regions; thermoelectric voltages from resonant heating (Nernst in Pt, spin Seebeck from the oxide, the latter not a transmitted spin current); spin pumping from hematite itself. Nothing measured excludes them. The paper's decomposition (p. 6) assigns the symmetric part to the inverse spin Hall effect, but rectification is not confined to the antisymmetric part; separating the two needs angle and field symmetry, not line shape [C-015]. Estimate (speculative inputs from recall: magnon velocity about 30 km/s, easy-axis gap about 170 GHz, neither checked): a drive near 10 GHz is far below the gap, the evanescent length is v/ω_gap ≈ 3e4 / 1.1e12 m ≈ 30 nm, and going from 30 to 100 nm would cut a coherent signal about tenfold. The measured 100 nm to 30 nm ratio at 1.6 K is 0.244/0.351 = 0.70. The estimate scales with v/gap and does not apply to incoherent thermal magnons.

**Standard practice.** This needs P-2, P-3, P-9, P-10 and P-11; none is met. A tier-3 claim needs at least one control that switches the channel off.

**Strongest reading.** A symmetric resonant voltage appears in Pt with the oxide inserted; its origin is undetermined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3–5, p. 6, p. 8; C-005; C-015; C-001; C-014
- **Would settle it:** Field-reversal and angular dependence on all stacks, plus controls with the Pt replaced by a low spin-orbit metal and with a non-magnetic insulating spacer.
- **Summary:** No measurement separates transmitted spin current from other resonant voltages.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-07
- Registry changes made in this phase: none
