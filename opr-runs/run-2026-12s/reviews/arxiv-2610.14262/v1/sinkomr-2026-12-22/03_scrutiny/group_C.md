# Phase 3: Group C, Excitation spectra and absorption

### C-01: red shift

**Claim (verbatim).** "The shift was already detectable at the lowest [Mn] in the ZAO4 series and above 0.16% Mn in the ZAO32 series." (Sec. II.C, Fig. 6a,b, Table S3)

**Internal evidence.** Table S3 E1: 0.04 %Cr 26670 to 26113 cm-1 at 0.08 %Mn (shift 557); 0.32 %Cr 26389 at 0.08 %Mn (shift 281, already detectable) and 26045 at 0.16 %. So the second half disagrees with the table.

**Literature.** Not needed.

**Alternatives.** Fit dependence of the Gaussian decomposition.

**Standard practice.** No fit uncertainties.

**Strongest reading.** The Cr excitation band shifts to the red by about 8 nm on Mn co-doping in both series, already at 0.08 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3; Fig. 6a,b
- **Would settle it:** Uncertainties from the decomposition.
- **Summary:** The shift is real but appears at 0.08 % in the high-Cr series too.

### C-02: Racah B drop

**Claim (verbatim).** "B of the absorbing ensemble falls by 10–17%" (Sec. III, Table S3)

**Internal evidence.** Recomputing Eq. S5 from the tabulated E1, E2: the 0 %Mn B is 833.6 cm-1, not 816.5, and the 0.28 %Mn B (0.04 %Cr) is 708.6, not 679.5 (a repeat of other rows; its Dq/B column matches 708.6). With 833.6 the falls are about 12-18 % (0.04 %Cr) and 8-15 % (0.32 %Cr). The 0 %Mn rows of the two series are identical to all digits although they are different samples.

**Literature.** Standard Tanabe-Sugano relations.

**Alternatives.** Decomposition choice.

**Standard practice.** No uncertainties (P-2).

**Strongest reading.** B falls by roughly a tenth on Mn co-doping.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3; Eq. S5
- **Would settle it:** Corrected table with the separate 0 %Mn fits of both series.
- **Summary:** B does fall, but the table has arithmetic errors and duplicated rows.

### C-03: shift from covalency of the associate

**Claim (verbatim).** "The shift in 4𝐴2 → 4𝑇1 is due to a change in the interelectronic repulsion, represented by the Racah parameter 𝐵, which reflects the Cr–O bond covalency (nephelauxetic effect)." (Sec. II.C; Sec. III)

**Internal evidence.** E1 falls while E2 barely moves (Table S3), which in the standard relations is a fall of B, so that part holds for the ensemble. Attribution to the associate (Sec. III) does not follow: in ZAO32 the full shift is present at 0.16 %Mn, where Mn is at most half the Cr count (a quarter on the Sec. V.A basis), yet no unshifted component is shown.

**Literature.** Nephelauxetic parametrisation is standard; it does not by itself say why covalency changes.

**Alternatives.** A lattice-wide or charge-compensation change from Mn doping; fitting a changed band shape; a different 0 %Mn reference sample.

**Standard practice.** Two-component fit of pair and isolated Cr would be needed.

**Strongest reading.** The fitted B of the Cr ensemble falls on Mn doping; that pairs cause it is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S3; Fig. 6b; Sec. III
- **Would settle it:** Fit the PLE with paired and unpaired Cr components scaled by composition.
- **Summary:** B of the ensemble falls, but the shift cannot be assigned to Mn neighbours.

### C-04: no Mn features in Cr PLE

**Claim (verbatim).** "The PLE spectra of the Cr emission, however, exhibit no feature attributable to Mn absorption, nor is the emission selectively enhanced at any wavelength at which Mn absorbs." (Sec. II.C, Fig. 6, Fig. S6)

**Internal evidence.** No sharp 427 nm tetrahedral-Mn2+ line appears in the Cr PLE. However, the same section says Mn4+ excitation bands contribute to the PLE recorded at the Cr emission and account for the 310 nm band. Fig. 6c labels the broad curve Cr_PLE and the sharp 427 nm curve Mn_PL; its peaks (about 272, 330, 442 nm) do not match the Cr PLE of Fig. 6a, so its legend appears wrong.

**Literature.** Not needed.

**Alternatives.** Overlapping octahedral-Mn bands.

**Standard practice.** Unnormalized spectra would be needed to judge selective enhancement.

**Strongest reading.** Tetrahedral Mn2+ features are absent from the Cr excitation spectrum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a-d; Sec. II.C
- **Would settle it:** Corrected Fig. 6c and unnormalized PLE.
- **Summary:** True for tetrahedral Mn2+ lines; the paper itself attributes one Cr-PLE band to Mn4+.

### C-05: enhancement without energy transfer

**Claim (verbatim).** "enhancing the Cr3+ emission without energy transfer" (Abstract)

**Internal evidence.** Only steady-state PLE is offered. The paper says the octahedral Mn transitions overlap those of Cr and that Mn4+ bands contribute to the Cr PLE, so absence of distinct Mn peaks cannot exclude excitation of Mn followed by transfer. No lifetimes or decay curves. Transfer within a pair at 2.86 Å would itself be energy transfer.

**Literature.** Su et al. used Mn2+ lifetimes to argue on transfer versus coupling in ZnGa2O4:Mn,Cr [C-003].

**Alternatives.** Transfer from octahedral Mn2+/Mn4+; Mn2+ to Cr3+ radiative or resonant transfer.

**Standard practice.** Donor and acceptor decay measurements are the standard test (P-15).

**Strongest reading.** No sign of transfer from tetrahedral Mn2+ in the excitation spectra.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III; Sec. II.C; C-003
- **Would settle it:** Time-resolved Mn and Cr decays versus composition.
- **Summary:** Only transfer from tetrahedral Mn2+ is disfavoured; other transfer is not tested.

### C-06: symmetry breaking strengthens absorption

**Claim (verbatim).** "The octahedral Mn lifts the inversion symmetry of the Cr3+ site and strengthens its parity-forbidden absorption" (Abstract; Sec. III)

**Internal evidence.** No absorption, diffuse reflectance, oscillator strength, lifetime or calculation is reported; the PLE spectra are normalized, so no strength can be read from them. The symmetry argument shows that a neighbour can lower the symmetry, not that it did or how much.

**Literature.** Parity-rule reasoning is textbook (recall).

**Alternatives.** More Cr3+ incorporated or less quenching; sample-to-sample intensity differences (B-01); changed scattering with particle size. The paper's indirect support (excitation dependence, a slight ZPL/PSB rise) does not measure absorption, and Sec. II.C says ZPL/PSB does not follow the UV-excited intensity.

**Standard practice.** Absorption or Kubelka-Munk spectra are the direct measurement.

**Strongest reading.** A neighbouring defect would be expected to relax the parity rule; whether this happened is not measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6 (normalized); Sec. V (no absorption measurement)
- **Would settle it:** Quantitative diffuse-reflectance and radiative-lifetime measurements.
- **Summary:** Absorption strength was never measured.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
