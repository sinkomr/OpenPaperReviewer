# Scrutiny, group A: Superconductivity, phase diagram and temperature scales

### A-01: Robust 2D superconductivity with BKT behaviour

**Check.** Fig. 1a-b show zero resistance over a range of filling and Fig. 1e a strongly nonlinear V-I with a V ~ I^3 guide. No mobility or disorder measure backs the word "clean", which no conclusion needs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, 1b, 1e
- **Summary:** Zero resistance and power-law V-I are shown; "clean" is not quantified.

### A-02: Zero resistance between v = 2 and 3

**Check.** Read from Fig. 1a and 1f (0 T): resistance is zero from nu about 1.9 to 3.0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a, 1f
- **Summary:** Fig. 1a and 1f show zero resistance from about 1.9 to 3.0 at 60 mK.

### A-03: BKT temperature of 1.05 K

**Claim (verbatim).** "The observed Tc agrees with the Berezinskii–Kosterlitz–Thouless (BKT) transition temperature [52,53] TBKT = 1.05 K in Fig. 1(e)" (Sec. II A, p3)

**Internal evidence.** Fig. 1e inset draws V ~ I^3 among isotherms whose temperatures are not labelled (only 0.06 K and 6.5 K are named). Tc from the 20% criterion, about 1.2 K (Fig. 1d), is consistent with T_BKT slightly below it.

**Literature.** [52,53] are the standard BKT references (not opened; no verdict rests on them).

**Alternatives.** A power law near I^3 can also come from heating or inhomogeneity; neither is examined.

**Standard practice.** Normally alpha(T) is plotted and T_BKT read where alpha = 3, with an uncertainty (P-3).

**Strongest reading.** A BKT-like crossover near 1 K is plausible; the value 1.05 K cannot be checked from the figure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, p15
- **Would settle it:** A plot of the V-I exponent against temperature with labelled isotherms.
- **Summary:** A V ~ I^3 guide is shown, but isotherms are unlabelled and no exponent-versus-temperature plot is given.

### A-04: Superconductivity optimal near half filling

**Claim (verbatim).** "Superconductivity is optimal near half-filling of the moiré flatband" (Abstract, p1)

**Internal evidence.** The Tc dome in Fig. 1d is flat from about nu = 2.2 to 2.5 with its maximum near 2.35 +/- 0.1, about 1.2 K. Half filling of the conduction flat band is nu = 2, so the optimum sits 0.35 above it.

**Literature.** Superconductivity between nu = 2 and 3 is the usual pattern reported for this family; no verdict rests on that recollection.

**Alternatives.** Charge taken by the Dirac band at finite D would shift the flat-band filling; the paper does not estimate it.

**Standard practice.** P-16: the same statement appears in stronger form elsewhere (A-05).

**Strongest reading.** The Tc maximum lies between half and three-quarter filling, nearer half: "near half filling" is acceptable loosely.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** Fig. 1d shows the Tc maximum near v = 2.35, which "near half filling" (v = 2) can carry.

### A-05: Highest Tc "at" half filling

**Claim (verbatim).** "superconductivity is observed optimally doped with the highest Tc at half filling of the flatband" (Introduction, p3)

**Internal evidence.** Fig. 1d: Tc at nu = 2.0 is about 0.7 K, against about 1.2 K at nu = 2.35. All later measurements are at nu = 2.5. Page 4 speaks of maximized Tc at nu = 2.5, which is not half filling either.

**Literature.** Not needed.

**Alternatives.** None: a filling read from the paper's own axis.

**Standard practice.** P-16.

**Strongest reading.** Tc is highest somewhat above half filling.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d; p4 text on v = 2.5
- **Would settle it:** Correct the wording, or show that the flat-band filling at nu = 2.5 and finite D is 2.
- **Summary:** The paper's own Tc dome peaks near v = 2.35 and it works at v = 2.5, not at half filling v = 2.

### A-06: Density-wave-like resistance peak at high temperature

**Claim (verbatim).** "gives way to a density-wave-like resistance peak at high temperatures" (Abstract, p1)

**Internal evidence.** Fig. 1a: the 2-7.5 K curves show a shoulder or broad low hump near nu = 2.5, of order 0.1-0.2 kOhm on about 4 kOhm, then rise monotonically above nu = 3. A distinct maximum appears under 2 and 4 T at 60 mK (Fig. 1f), not at high temperature.

**Literature.** Density-wave scenarios in twisted bilayer graphene are cited ([54] theory, [55] STM stripe charge order) [C-010, C-011]; neither measures this device.

**Alternatives.** A symmetry-broken reconstruction of the Fermi surface, a van Hove singularity or plain filling dependence of scattering would give a similar hump; none is tested.

**Standard practice.** Identifying a density wave needs a probe of periodicity or gap (STM, transport anisotropy, quantum oscillations).

**Strongest reading.** There is a weak resistance maximum near nu = 2.5 at high temperature that becomes a clear peak when superconductivity is suppressed by field. The wording "density-wave-like" describes its appearance; the attribution to a density wave is judged in A-07.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, 1b, 1f
- **Summary:** A maximum near v = 2.5 is shown, weak at zero field (Fig. 1a) and clear at 2-4 T (Fig. 1f); its density-wave origin is judged in A-07.

### A-07: Peak attributed to symmetry breaking or a density wave

**Claim (verbatim).** "The resistivity peak near ν = 2.5 can be attributed to symmetry breaking at half filling of the moiré conduction flatband [30], or equivalently to a metallic density wave" (Sec. II A, p4)

**Internal evidence.** No measurement addresses order. Half filling is nu = 2, the peak is at 2.5.

**Literature.** [30] is a transport study of bilayer graphene on WSe2 whose preprint title reports superconductivity without insulating states [C-009]; [54] is a theory of bilayer graphene at n = 2 [C-010]. Neither establishes that the two descriptions are equivalent here.

**Alternatives.** See A-06.

**Standard practice.** P-8.

**Strongest reading.** Such an origin is possible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p4; C-009; C-010
- **Would settle it:** As A-06.
- **Summary:** No measurement in the paper tests symmetry breaking or density-wave order.

### A-08: Fermi-liquid to superconductor in the underdoped regime

**Check.** Refit of the extracted nu = 1.6 curve (0.5-7.5 K): T^2 gives rms 0.035 kOhm (a = 0.027 kOhm/K^2), linear 0.084 kOhm. "Fermi liquid" rests on this exponent alone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** A T^2 law fits the lowest-filling curve to 0.03-0.04 kOhm rms, clearly better than a linear law.

### A-09: Optimal doping: metallic above 6 K, plateau below

**Check.** Values extracted from Fig. 1b at nu = 2.5 give a shallow minimum near 6 K (3.85 kOhm), a rise of about 3% to 3 K, then the transition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Extracted v = 2.5 curve: 4.11 kOhm at 7.5 K, 3.85 at 6 K, 3.96 at 3 K, zero below 1 K.

### A-10: Pairing temperature of about 6 K

**Claim (verbatim).** "in which we observe distinct temperature scales for the pairing (~6 K)" (Abstract, p1; p4, p7)

**Internal evidence.** T* is defined (Fig. 1b caption) as the onset of deviation from metallic behaviour. At nu = 2.5 the deviation is a shallow minimum: 3.85 kOhm at 6 K rising to 3.96 kOhm at 3 K, about 3%. Fig. 1d puts T* at 5.5 +/- 1 K. No tunnelling, Nernst, noise, or field-dependence measurement is shown at 2-6 K; in Fig. 2a the 0-1 T curves are nearly indistinguishable above about 3 K.

**Literature.** Sacépé et al. describe evidence for preformed pairs as coming from spectroscopy and related probes [C-006]; a resistance minimum is not among what establishes pairing.

**Alternatives.** The density-wave or symmetry-breaking reconstruction the paper itself invokes (A-07), an interaction correction, or a change in scattering would give the same upturn. Nothing excludes them. The near absence of field dependence at 3-6 K argues against, not for, superconducting correlations there.

**Standard practice.** A pseudogap or pairing scale needs a gap or fluctuation signal that depends on field or current as pairing should (P-27).

**Strongest reading.** The normal-state resistance has a shallow minimum near 6 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1b, 1d; Fig. 3e; C-006
- **Would settle it:** Tunnelling or point-contact spectroscopy, or Nernst/noise measurements, showing a pair gap or fluctuations between Tc and 6 K.
- **Summary:** The 6 K scale is where the normal-state resistance turns over; no measurement detects pairs or a gap there.

### A-11: Condensation scale of about 1 K

**Claim (verbatim).** "and the condensation (~1 K)" (Abstract, p1)

**Internal evidence.** Fig. 1b: zero resistance below about 0.9 K at nu = 2.5; Fig. 1d: Tc about 1.1-1.2 K with error bars; Fig. 1e: T_BKT about 1.05 K (see A-03).

**Literature.** Not needed.

**Alternatives.** Percolating superconductivity in an inhomogeneous sample would still give a scale near 1 K.

**Standard practice.** An uncertainty from the criterion is given for Tc.

**Strongest reading.** Global superconductivity sets in near 1 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b, 1d, 1e
- **Summary:** Zero resistance below about 1 K and Tc about 1.2 K are directly shown.

### A-12: Separation of T* and Tc as premise for preformed pairs

**Claim (verbatim).** "the fragile low-energy degree of freedom is the global phase coherence of preformed pairs, rather than the local pairing amplitude itself" (Sec. II A, p4)

**Internal evidence.** The only input is the difference between T* and Tc.

**Literature.** Analogy to cuprates and FeSe [59-61] does not transfer a measurement to this device.

**Alternatives.** Two unrelated scales: a normal-state reconstruction at T* and ordinary pairing near Tc.

**Standard practice.** P-27.

**Strongest reading.** Phase fluctuations are expected to matter near a BKT transition in 2D, but their reaching to 6 K is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-10
- **Basis:** paper: Fig. 1d
- **Would settle it:** As A-10.
- **Summary:** It rests on reading T* as a pairing temperature, which is not shown.

### A-13: Saturated 6.8 kOhm under field at v = 2.5

**Check.** Fig. 1f at nu = 2.5: about 7.1 kOhm (2 T) and 6.7 kOhm (4 T). Extracted Fig. 2b inset: 6.88-6.98 kOhm between 1 and 1.5 T. No uncertainty is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f, 2b inset
- **Summary:** Fig. 1f gives 6.7-7.1 kOhm at 2 and 4 T and Fig. 2b inset 6.9-7.0 kOhm at 1-1.5 T.

### A-14: Transport dominated by quantum fluctuations of paired bosons

**Claim (verbatim).** "the saturated ρxx is close to RQ = h/4e2, consistent with transport dominated by quantum fluctuations of paired bosons" (Sec. II A, p4)

**Internal evidence.** 6.8/6.45 = 1.05. The word "consistent" is literally weak; the sentence offers no discriminating test.

**Literature.** Resistances of order h/4e^2 occur without a universal value [C-006].

**Alternatives.** A fermionic state with sheet conductance of a few e^2/h gives the same number.

**Standard practice.** P-27.

**Strongest reading.** The value does not conflict with a bosonic picture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; C-006
- **Would settle it:** As B-11.
- **Summary:** Closeness to h/4e^2 within 5% at one filling does not identify the carriers.

### A-15: Similar peaks at D = 0 and in another device

**Claim (verbatim).** "Similar resistance peaks also appear at D = 0 and in a separate device" (Sec. II A, p4)

**Internal evidence.** Not shown in the main text.

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** P-20.

**Strongest reading.** Unknown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p4
- **Would settle it:** Supplementary Note 2.
- **Summary:** The evidence is in Supplementary Note 2, which is not available.

## Group A summary

- Verdicts: 8 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-10
- Registry changes made in this phase: none
