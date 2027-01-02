# Phase 3: Group E, Thermal conductivity

### E-01: Room-temperature kappa agrees

**Claim (verbatim).** "At 297 K, our DFT-calculated lattice thermal conductivity agrees well with experimental measurements [53] and previous calculations [50, 51]" (Sec. III, p. 7; Fig. 6)

**Internal evidence.** Calculated 10 and 17 W/mK against 13.5 measured. The caption attributes earlier calculations to [54, 55]; [50] is a band-structure and thermal-expansion study and [51] the ShengBTE code by their titles.

**Literature.** The TDTR value of 13.5 W/mK is in ref. [53] [C-004]. A bulk crystal measured along a (ref. [35], Fig. 2b) reads about 18 W/mK at 300 K, above the [100] value of 10 [C-003].

**Alternatives.** None.

**Standard practice.** Correct citation (P-14).

**Strongest reading.** Agreement with measurement and with [54, 55].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 6 caption; C-004; C-003
- **Would settle it:** Fix the citation numbers.
- **Summary:** Agreement holds within error; the earlier calculations are refs. [54, 55].

### E-02: Electronic kappa small

**Claim (verbatim).** "the electronic contribution to thermal conductivity is more than 5 times smaller than the lattice contribution at 300K [52]" (Sec. III, p. 7)

**Internal evidence.** None.

**Literature.** Ref. [52] Fig. 8 gives, at 300 K for a pressed polycrystalline sample, kappa_el about 0.19 and kappa_lat about 0.77 W/mK (ratio about 4), with total about 1 W/mK, over ten times below the single-crystal values here [C-005]. A Wiedemann-Franz estimate from the single-crystal resistivity of ref. [35] (about 550 microohm cm at 300 K, read +/- 30%) gives kappa_el about 1.3 W/mK, roughly a tenth of the lattice value [C-003]. So the paper's factor of five is borne out by single-crystal data, though not by the source it cites.

**Alternatives.** Not applicable.

**Standard practice.** Cite single-crystal data (P-12).

**Strongest reading.** Electrons are a minor part at 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-003
- **Would settle it:** Wiedemann-Franz estimate for single crystals.
- **Summary:** The cited data are for a polycrystalline pellet and give a ratio near four.

### E-03: Overestimate below 160 K

**Claim (verbatim).** "Our thermal conductivity calculations, which only consider phonon-phonon scattering, significantly overestimate the experimental values below the Lifshitz transition temperature" (Abstract)

**Internal evidence.** Fig. 6 read values (+/- 1 W/mK): at 150 K, [100] 20 and [010] 36 against 16.5 +/- 7; at 100 K, 32 and 59 against 21 +/- 7. The average of the two calculated directions exceeds the in-plane measurement by more than its error bar at these temperatures; [100] alone does not at 125-150 K.

**Literature.** The measured data are TDTR in-plane values for one CVT sample [C-004]. A bulk single crystal measured along a in ref. [35] has total kappa about 42 W/mK at 100 K and 30 W/mK at 150 K (Fig. 2b, log plot, +/- 15%) [C-003], above the [100] calculation (32 and 20); its electronic part is only about 3 W/mK.

**Alternatives.** Sample-dependent defect and boundary scattering.

**Standard practice.** Measure kappa on the same crystals, or compare with several (P-12).

**Strongest reading.** The calculation exceeds the TDTR sample's in-plane values below 160 K; this does not carry over to the bulk crystal along a.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-003; C-004
- **Would settle it:** kappa(T) along a and b on the IXS crystals.
- **Summary:** It holds against the one TDTR sample, but a bulk crystal measured along a lies above the [100] calculation at 100-150 K.

### E-04: Evidence for EPC scattering

**Claim (verbatim).** "providing additional evidence that strong EPC acts as an important phonon-scattering mechanism at low temperatures" (Abstract)

**Internal evidence.** The calculation omits EPC, and also isotope, defect and boundary scattering; any of them lowers kappa. No calculation including EPC or the measured widths is compared.

**Literature.** Ref. [35] attributes the short phonon mean free path at cryogenic temperatures to mobile electrons [C-003]. Ref. [53] suggests its own calculation-measurement differences may involve electronic heat transport and computational error [C-004].

**Alternatives.** Defects, boundaries, isotopes, four-phonon terms, supercell error: none excluded. For the bulk crystal of ref. [35] there is no overestimate along a at 100-150 K, so the gap depends on the sample compared [C-003].

**Standard practice.** Show that adding the EPC rate closes the gap (P-7).

**Strongest reading.** EPC limits phonon heat transport in WTe2 at cryogenic temperatures (from [35]); Fig. 6 is consistent with some extra scattering but does not name it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-003
- **Would settle it:** kappa recomputed with isotope and EPC rates against same-crystal data.
- **Summary:** Electron scattering of phonons is documented at cryogenic temperatures, but this comparison does not identify it.

### E-05: Validation of linewidths

**Claim (verbatim).** "This observation provides independent validation of our IXS-measured linewidths" (Sec. III, p. 7)

**Internal evidence.** Fig. 6 compares a phonon-phonon-only calculation with another group's measurement. No IXS width is used.

**Literature.** None.

**Alternatives.** Any extra scattering would produce the same gap.

**Standard practice.** Compute kappa using Gamma_EPC and compare (P-12).

**Strongest reading.** Extra scattering is qualitatively compatible with large widths.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, Sec. III
- **Would settle it:** A BTE calculation using the measured widths.
- **Summary:** The measured linewidths do not enter the thermal conductivity comparison.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: 
- Registry changes made in this phase: none
