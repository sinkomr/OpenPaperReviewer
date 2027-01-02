# Group C

### C-01: Penetration depth

**Check.** 13.47 µm is an input to the model (tabulated attenuation), not something a finite-element calculation can confirm. It agrees roughly with Fig. 3: exp(-40/13.47) = 0.05 and exp(-63/13.47) = 0.009, as first-shot normalized intensities of a few percent. Not treated as a headline claim: the headline is the temperature (C-02); this is its input.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract; Methods p. 8
- **Would settle it:** State it as a tabulated value with its source.
- **Summary:** The depth is a model input, not a finding confirmed by the simulation.

### C-02: Peak temperature and cooling

**Claim (verbatim).** "driving local temperatures above 1600 K with subsequent cooling between pulses." (Abstract)

**Internal evidence.** Fig. 7 shows surface temperatures far above 1600 K and return to near room temperature by 30 ms. Check: absorbed energy density at the surface = F/δ = 25.5 J/cm² / 13.47×10⁻⁴ cm = 1.9×10⁴ J/cm³, or 2.8 MJ/kg at 6800 kg/m³. Reaching 1600 K needs about 0.42 MJ/kg with the paper's values (0.19×687 + 131 + 0.26×620 kJ/kg), so there is a factor of 6 margin (about 2 at 29 % exposure). Diffusion time over 13 µm is δ²ρc/k ≈ 0.1 ms, far below 33 ms.

**Literature.** Ref. 18 [C-001] finds about 1600 K at its own, lower, fluence.

**Alternatives.** Spot-size inconsistency (A-04) changes the peak value, but a smaller spot only raises it.

**Standard practice.** The values are model outputs without uncertainty (P-21); that is adequate for a threshold statement.

**Strongest reading.** The claim as written, as a model result.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Methods p. 8
- **Summary:** An energy-density estimate with the paper's inputs confirms the threshold and cooling with margin.

### C-03: Vaporized and melted depths

**Check.** With the paper's inputs the depths follow from δ ln(u0/u_threshold) and are consistent with 16-20 µm and 30-35 µm. They depend on the fluence (A-04), on the melting and vaporization constants and on the absence of mass transport, which the text states. The same section then uses 12 µm to match data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4-5; Methods p. 8-9
- **Would settle it:** A sensitivity range over fluence and material properties.
- **Summary:** The depths are model estimates that depend on uncertain fluence and material constants.

### C-04: Energy budget for decomposition

**Check.** Methods lists decomposition of the molecule into atoms and quotes an 'enthalpy of formation of 213 kJ/kg'. A formation enthalpy is referred to the elements in their standard states (solid Bi and Se), not to free atoms, so it omits the energy to turn those elements into atomic gas. That omitted energy is, from recollection and not checked here, several times larger than 213 kJ/kg. The gas heat capacity is not stated. If so, the model overstates vapor temperature. This step follows vaporization in the listed sequence, so the 1600 K threshold (C-02) and the melted and vaporized depths (C-03) do not depend on it; no headline conclusion does.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 8-9
- **Would settle it:** Redo the model with the atomization (or actual vapor-species) enthalpy from a cited thermochemical source.
- **Summary:** A formation enthalpy is not the energy to atomize the solid; this affects vapor temperatures, not the thresholds or depths.

### C-05: Re-solidification between pulses

**Check.** Crystalline diffraction on every pulse shows that the material probed is crystalline after 33 ms. It does not show that this material had melted: never-melted material at the beam edge gives the same result.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c; p. 5
- **Would settle it:** Time-resolved diffraction within the 33 ms interval.
- **Summary:** Diffraction shows crystallinity at the next pulse, not that the probed volume melted and re-froze.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
