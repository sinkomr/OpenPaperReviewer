# Scrutiny, group A: Devices and Hall-bar transport

### A-01: NO2 adsorption and fabrication yield

**Claim (verbatim).** "to stabilize the rhombohedral polytype relative to its Bernal counterpart and to enhance the fabrication yield, we developed a method by adsorbing NO2 molecules onto the surface of the rhombohedral graphene" (Main, 'mRG antidot devices', p. 2; Methods, p. 7)

**Internal evidence.** The recipe is described (1% NO2, about 3 min, removal above 200 °C). No count of stacks with and without NO2, no Raman map before and after, no yield figure.

**Literature.** Ref. 34 reports that doping and field can drive the stacking transition [C-014, abstract]; it does not test NO2 adsorption or fabrication yield.

**Alternatives.** Survival of the rhombohedral domain may come from the AFM isolation cut or from chance over three devices.

**Standard practice.** A yield claim needs counts of attempted and surviving stacks with and without treatment (P-6).

**Strongest reading.** NO2 hole doping is a plausible, literature-motivated step that was used in making these devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 7, no yield or stacking statistics; C-014
- **Would settle it:** A table of transfers with and without NO2 and the fraction remaining rhombohedral (Raman).
- **Summary:** No yield, stacking-survival or control-device numbers are given.

### A-02: Moiré period and density

**Claim (verbatim).** "forming a moiré lattice with period aM ≈ 12.7nm (see Extended Data Fig. 2 for calibrations)" (Main, p. 2; ED Fig. 2)

**Internal evidence.** ED Fig. 2: 4eB/h = 2.90e11 cm^-2 at 3 T, Δν = 0.40, so n_M = 0.73e12 cm^-2 (recomputed: 0.725e12). With n_M = 2/(√3 a²), a = 12.7 nm gives 0.716e12 cm^-2 and n_M = 0.73e12 gives a = 12.58 nm. The devices 2 and 3 pairs (13.2, 0.66; 13.1, 0.67) are self-consistent.

**Literature.** Standard Landau-fan calibration.

**Alternatives.** Rounding of Δν = 0.40 covers about 1%, not the direction of the quoted period.

**Standard practice.** An uncertainty on Δν would settle which figure is meant (P-9).

**Strongest reading.** n_M of about 0.72-0.73e12 cm^-2 is established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 2 and ED Fig. 2
- **Would settle it:** State Δν with its uncertainty and recompute aM.
- **Summary:** The stated density 0.73e12 cm^-2 implies a period of 12.6 nm, not 12.7 nm.

### A-03: Integer QAH near ν = 1

**Check.** Fig. 1i,j: Rxx is indistinguishable from zero and Rxy from h/e² at ν ≈ 0.98-1.0 from 12 to 404 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1i,j
- **Summary:** Fig. 1i,j show Rxx near zero and Rxy near h/e2 at ν = 1 at all temperatures.

### A-04: FCI features at 400 mK and their field dispersion

**Claim (verbatim).** "Rxx dips and Rxy peaks are also observed at ν = 1/3, 2/5, 3/5 and 2/3 for the partially developed FCIs. (The emergence of FCIs is further confirmed by the magnetic field dispersion of the states in Extended Data Fig. 5.)" (Main, p. 3; Fig. 1e,f; ED Fig. 5)

**Internal evidence.** Fig. 1i,j show 3/5 and 2/3 features clearly. 1/3 and 2/5 are marked by arrows in Fig. 1e,f, where line cuts are not given. ED Fig. 5 covers ν = 0.61-0.81, so it bears on 2/3 only.

**Literature.** Lu et al. 2024 report fractional states at these fillings in the same material family [C-026].

**Alternatives.** Colour-map features can be shoulders of the insulating region at low ν.

**Standard practice.** Line cuts down to ν = 0.3 and a Středa plot per state.

**Strongest reading.** Partially developed FCI-like features at 3/5 and 2/3, with field dispersion shown for 2/3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 5 shows only the 2/3 feature; C-026
- **Would settle it:** Line cuts and field dispersion for 1/3, 2/5 and 3/5.
- **Summary:** Dispersion is shown for 2/3 only; 1/3 and 2/5 appear only as arrows on colour maps.

### A-05: Extended QAH plateau at 12 mK

**Check.** Read from Fig. 1j: 0.92-1.05 h/e² (±0.02) over 0.52 ≲ ν ≲ 1.0, consistent with 'nearly quantized'; Rxx remains finite (about 0.125 h/e² at 2/3, Fig. 1i). Consistent with Lu et al. [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1j; C-003
- **Summary:** The 12 mK curve stays between about 0.92 and 1.05 h/e2 from ν ≈ 0.52 to 1.0.

### A-06: Cause of imperfect fractional quantization

**Claim (verbatim).** "the imperfect fractional quantization of Rxy = h/νe2 at ν = 3/5 and 2/3 and at elevated temperatures is likely caused by the combined effects of thermal excitations in the bulk for T ≳ 300mK and the presence of competing ground states for T ≲ 100mK" (Main, p. 3-4)

**Internal evidence.** Fig. 1j: at 2/3 Rxy ≈ 1.30 h/e² between about 200 and 400 mK against 1.5 expected; near 3/5 it is about 1.29 against 1.67. The curves saturate rather than pass through a quantized value between the two quoted temperature limits.

**Literature.** Edge non-equilibration and disorder also give non-quantized values [C-008].

**Alternatives.** Disorder or twist-angle inhomogeneity, contact non-equilibration, or phase coexistence [C-024]; none is excluded.

**Standard practice.** An activation analysis of Rxx(T) above 200 mK (P-13).

**Strongest reading.** Both temperature and the competing low-temperature state affect Rxy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1j
- **Would settle it:** Activation fits and the same curves for device 3, where the values are closer to quantized.
- **Summary:** No temperature window approaches quantization and disorder or inhomogeneity is not addressed.

### A-07: Device dependence of quantization

**Claim (verbatim).** "The degree of quantization is also device dependent (likely due to variations in the twist angle), with some devices showing more robust quantization (see Ref. 8 and Extended Data Fig. 9)." (Main, p. 4; ED Fig. 9)

**Internal evidence.** ED Fig. 9d: Rxy reaches about 1.43 h/e² at 2/3 and 1.48 near 0.6, against about 1.30 in Fig. 1j.

**Literature.** Lu et al. report sharper states in their devices [C-003].

**Alternatives.** Disorder, contacts, and top versus bottom hBN alignment (devices 2 and 3 are top aligned) differ too.

**Standard practice.** Several twist angles with other factors held fixed.

**Strongest reading.** Quantization differs between devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 9d versus Fig. 1j
- **Would settle it:** Correlate twist angle with quantization over more devices.
- **Summary:** Device dependence is shown; the twist-angle cause is not tested.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
