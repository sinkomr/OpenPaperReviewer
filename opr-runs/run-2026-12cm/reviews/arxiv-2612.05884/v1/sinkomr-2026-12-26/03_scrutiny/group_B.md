# Group B: spin temperature

Common calculation. From Eq. (18), with BN = Σ bN,k <I_k>, the Table 2 θf values are reproduced when the Overhauser field at full polarization is that of bulk GaAs (about 5.3 T, g ≈ −0.44): using hyperfine constants measured for similar dots in [C-004] (43.5, 43.1 and 54.8 μeV for 75As, 69Ga, 71Ga), I get 54.6 and 32.8 μK for BN = 710 and 1180 G at Bx = 19 G (paper: 53, 32). The paper takes ge = −0.1 for these dots (p. 9, [C-006]). The same hyperfine constants and g = 0.1 give a full-polarization field near 24 T and θf = 240 and 145 μK: every Table 2 temperature scales by about 4.4. The paper states no bN values.

### B-01: spin temperature established in the dots

**Claim (verbatim).** "The three-stage experiment, including optical pumping in a longitudinal magnetic field, adiabatic demagnetization to zero field and re-magnetization of nuclear spins in a transverse magnetic field, evidences establishing of the spin temperature in the nuclear spin system within quantum dots." (abstract)

**Internal evidence.** Fig. 4: BN grows linearly with Bx at low field and saturates, as Bx/(Bx² + B²)^½ with B ≈ 14–16 G, for two pump polarizations. BN of both signs follows the cooling field (Fig. 5). This is the form a spin-temperature system gives.

**Literature.** The same protocol is used for bulk n-GaAs in [C-001]. In strong fields, spin temperature in similar dots was tested by mapping level populations [C-004].

**Alternatives.** A polarization left frozen along the growth axis would not give a nuclear field along the transverse Bx. Its appearance after the field has passed through zero, with a sign set by the cooling field, is the signature the protocol is designed to test. The time spent at zero field is not varied (P-4, P-10).

**Standard practice.** The three-stage protocol, as used in [C-001]. A dwell-time series at zero field would be a further, optional control.

**Strongest reading.** As written: the protocol and Figs. 4 and 5 give the evidence expected for a spin temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 4–5, Figs. 4, 5; C-001
- **Would settle it:** Optional: a dwell-time series at zero field.
- **Summary:** A nuclear field reappears along a new, transverse axis after demagnetization to zero, as a spin temperature predicts.

### B-02: 15 μK reached

**Claim (verbatim).** "The spin temperature as low as 15 μK is reached." (abstract)

**Internal evidence.** (1) Not measured: it is θmin, the value computed for demagnetization to zero external field; the measurements use Bx ≥ 4 G. (2) 15 μK equals θi BL/((Bz + Be)² + BL²)^½ = 136 × 14/122.8 = 15.5 μK, which assumes the Knight field vanishes at zero field. With Be kept, Eq. (1) gives about 26 μK from θf = 32 μK; the paper does not say which case it means. θi itself appears to omit BL² in the denominator of Eq. (1) (see B-03); Eq. (1) as printed gives θi ≈ 122 μK and θmin ≈ 14 μK. (3) The bN scale is inconsistent with ge = −0.1 (common calculation above): with it, θmin is about 60–110 μK.

**Literature.** ge = −0.11 for droplet-etched GaAs dots [C-006]; |ge| ≈ 0.05–0.1 in nanohole dots [C-005].

**Alternatives.** If |ge| of this sample were 0.44, the bN scale would be right, but then ge = −0.1 in the τc estimate would not be.

**Standard practice.** State bN, propagate uncertainties of BN, BL and g, and call an extrapolation an estimate (P-2, P-12).

**Strongest reading.** The optical protocol plausibly produces spin temperatures of order 10⁻⁴ K or below; the number depends on an unmeasured g factor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 9–10, Table 2; C-004; C-006; C-005
- **Would settle it:** A measured ge for this sample and a restated Table 2 with the bN values used.
- **Summary:** 15 μK is a model value, not a measurement, and its Overhauser scale does not match the g factor the paper assigns to these dots.

### B-03: Table 2 temperatures

**Claim (verbatim).** "we can estimate the maximum inverse nuclear spin temperatures 𝛽𝛽𝑖𝑖 and 𝛽𝛽𝑓𝑓 , reached under the conditions of the optical experiment." (p. 10)

**Internal evidence.** Eq. (1) includes Be² in the denominator. Row 1 (Bz + Be = 43 G, Be = 22 G, Bx = 19 G, BL = 14 G): θi/θf = 83/53 = 1.57, but Eq. (1) gives 1.40 (1.92 without Be²). Row 2: 136/32 = 4.25, where Eq. (1) gives 3.81 with Bz + Be = 122 G. Both ratios are matched within 1 % (1.56, 4.22) if BL² is left out of the denominator of Eq. (1), which points to an arithmetic slip. θmin: 15 μK follows from θi as θi BL/((Bz + Be)² + BL²)^½ (15.5); the same expression gives 26 for row 1, against 28 printed. The absolute scale uses bulk bN with a dot whose g is taken as −0.1 (common calculation). The table heading calls 43 G "Bz" where the text calls it Bz + Be.

**Literature.** As in B-02.

**Alternatives.** Rounding cannot explain 12 % in both ratios or a factor of 4.4 in scale. The authors may have used the bulk g factor on purpose, but then it conflicts with ge = −0.1 on p. 9.

**Standard practice.** One formula applied to both rows, constants stated (P-7).

**Strongest reading.** The method of estimate is standard; the numbers in the table do not follow from it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (1), (18), Table 2, p. 9 (ge); C-004
- **Would settle it:** A recomputation with stated bN, g, Be and one formula.
- **Summary:** Table 2 does not follow from Eq. (1) as printed, and its scale matches bulk g, not the ge = −0.1 the paper uses.

### B-04: microkelvin spin temperature at low or zero field

**Claim (verbatim).** "Our experiments demonstrate that spin temperature in the microkelvin range establishes as a result of optical pumping in droplet GaAs/AlGaAs quantum dots at low or zero external magnetic field." (p. 11)

**Internal evidence.** The temperatures are estimates from the measured BN (Table 2; p. 2 calls them estimates). The Table 2 cases cool in longitudinal fields of 43 and 100 G, which are low fields, and θmin refers to zero field. With ge = −0.1 the values are about 60–370 μK (common calculation): the figures of Table 2 change (B-03), the microkelvin range does not.

**Literature.** As in B-02.

**Alternatives.** As in B-01.

**Standard practice.** Spin temperature is normally inferred from the nuclear field through a model, as here (P-6).

**Strongest reading.** As written, read as an estimate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 10, Table 2
- **Would settle it:** Optional: uncertainties on the estimate.
- **Summary:** The estimated temperatures stay in the microkelvin range under the g-factor and formula problems of Table 2.

### B-05: further cooling by demagnetization

**Check.** BN/Bx, proportional to β in Fig. 4, rises as Bx falls from 100 G to 4 G, as Eq. (1) predicts if the spin-temperature reading of B-01 holds; this is textbook behaviour.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in the field dependence of Fig. 4.

### B-06: 0.35 μK for the dots of Ref. [8]

**Claim (verbatim).** "Assuming that the local field in those QDs was the same as in our sample, BL = 14 G, a formal estimate gives a temperature of about 0.35 μK after adiabatic demagnetization to zero external field." (p. 10)

**Internal evidence.** Arithmetic is right: 2 mK × 14/80 000 = 0.35 μK. The assumption is stated.

**Literature.** [C-004] reports for 75As in a typical dot of that study a quadrupole splitting νQ ≈ 65 kHz. A quadrupole local field of order νQ/(5^½ × 729 Hz/G) ≈ 40 G follows for 75As (calculation, uniaxial gradient, I = 3/2), about three times 14 G. The estimate would then be nearer 1 μK. The 2 mK at 8 T is consistent with the source's field-independent β, not quoted there as such (preprint).

**Alternatives.** Other dots of that sample may have smaller νQ.

**Standard practice.** Use the source's own splitting (P-7).

**Strongest reading.** Demagnetizing from 8 T could reach about a microkelvin, if spin temperature survives.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; C-004
- **Would settle it:** BL from the NMR splittings of those dots.
- **Summary:** The assumed local field is likely too small for the source's dots, which the paper only flags as an assumption.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
