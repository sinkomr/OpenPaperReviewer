# Group C: Electrical transport

### C-01: Metallic resistivity values

**Check.** The values match the curves; no uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** The values match the curves; no uncertainties are given.

### C-02: Thin wires versus the thick wire

**Check.** "Seven times" at 2 K comes from the 125 nm wire alone; the other four are about 1.4-1.5 times below the 620 nm wire.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Summary:** "Seven times" at 2 K comes from the 125 nm wire alone; the other four are about 1.4-1.5 times below the 620 nm wire.

### C-03: 4 to 11 times below bulk analogues

**Claim (verbatim).** "4 to 11 times lower room-temperature resistivity than the closest bulk analogues" (Abstract, p. 1; Results, p. 14; Fig. 4h)

**Internal evidence.** ρ300K of the five thin wires is about 101-132 µΩ cm (Fig. 4d,h). Ratios: to NbSiAs (410) 3.1-4.1; to NbSiSb (460) 3.5-4.6; to NbGeSb (1100) 8.3-10.9. The 620 nm wire (311) gives 1.3-3.5.

**Literature.** Guo et al. [C-001], preprint: NbSiSb about 500 µΩ cm and NbGeSb about 1100 µΩ cm at 300 K, so 460 is about 8 % low or was changed in the published version. The same figure gives NbSiSb about 60 µΩ cm at low temperature, close to the 49-54 µΩ cm of four of the thin wires. The NbSiAs value [43] could not be checked (paywalled).

**Reply considered.** p. 14 words the factors as "up to" 4, 5 and 11 and says bulk TaSiAs data are not available. The abstract drops "up to", so the range reads as one for the thin wires, which it is not (3.1 for some against NbSiAs).

**Alternatives.** Different elements, carrier densities and defect levels change ρ without any surface channel.

**Standard practice.** The control is bulk TaSiAs, whose powder the authors synthesized (p. 10) (P-5).

**Strongest reading.** Thin TaSiAs wires have lower 300 K resistivity than the quoted values for three Nb analogues, by about 3 to 11.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,h; C-001
- **Would settle it:** ρ(T) of a bulk TaSiAs crystal or dense polycrystal.
- **Summary:** The quoted factors are those of the best wire; the five thin wires span about 3 to 11, and the comparison is with other compounds.

### C-04: Resistivity against cross-section

**Claim (verbatim).** "A general trend where a higher A leads to higher resistivity in these structures can be noted at both 300 K and 2 K (Figures 4f and 4g)." (Results, p. 14; Fig. 4f,g)

**Internal evidence.** At 2 K: 75-90 nm wires 49-54, 125 nm 10, 620 nm 74, NB01 (A = 0.53 µm²) 25, NB02 78 µΩ cm. The 125 nm wire and NB01, both larger than the four thinnest wires, are 2-5 times less resistive.

**Literature.** Surface-dominated scaling in NbAs was shown over a diameter series with error bars [C-009].

**Alternatives.** Sample-to-sample disorder, stoichiometry, grain structure and geometry errors produce this scatter.

**Standard practice.** Several devices per size and a fit of conductance against perimeter over area (P-12).

**Strongest reading.** The thickest wire and belt measured are the most resistive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d-g
- **Would settle it:** Conductance against perimeter/area for many devices with error bars.
- **Summary:** The two largest samples are most resistive, but below them there is no monotonic dependence.

### C-05: Belt at low temperature

**Check.** 74/25 = 3.0 and 49/25 = 2.0; the exception is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d,e
- **Summary:** 74/25 = 3.0 and 49/25 = 2.0; the exception is stated.

### C-06: Fermi-liquid behaviour

**Claim (verbatim).** "This suggests a Fermi-liquid behavior of electrical transport due to electron-electron scattering,44, 45 which can be attributed to interband scattering caused by the small electron pockets near Ef (Figure 3c).45" (Results, p. 15; Conclusions, p. 19; Fig. S21)

**Internal evidence.** Fig. S21 shows fits labelled n≈2 for two samples; no n, uncertainty, coefficient A or range test. Reviewer calculation: a Bloch-Grüneisen law, ρ ∝ (T/Θ)^5 J5(Θ/T), fitted with ρ0 + AT^n over 10-100 K gives n = 1.9 (Θ = 250 K) and 2.2 (Θ = 300 K) with R² > 0.996. Θ of TaSiAs is not known.

**Literature.** Ref. [45] reports T² resistivity in Bi2O2Se with a single small Fermi pocket, where it states interband scattering has no place [C-003].

**Alternatives.** Electron-phonon crossover from T^5 to T.

**Standard practice.** Electron-electron scattering needs a T² range well below Θ, the coefficient A, and preferably a Kadowaki-Woods or heat-capacity check (P-7).

**Strongest reading.** ρ(T) rises roughly quadratically between 10 and 100 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S21; C-003
- **Would settle it:** Fits below 30 K with uncertainties, against a Bloch-Grüneisen alternative with measured Θ.
- **Summary:** An exponent near 2 over 10-100 K also follows from electron-phonon scattering, and the cited source does not support the interband attribution.

### C-07: Gapless surface states in the devices

**Claim (verbatim).** "The band structure of TaSiAs with topologically protected bulk Dirac cones, shown in Figure 3c, and the presence of gapless surface states (Figure 3e) are suggestive of such topological surface states in our NWs and NBs." (Results, p. 15)

**Internal evidence.** Fig. 3e: surface-weighted bands cross E_F, overlapping bulk states (p. 12 says so).

**Literature.** None tests TaSiAs surfaces.

**Alternatives.** Ordinary dangling-bond or termination states cross E_F too; only one termination and facet computed.

**Standard practice.** Topological character needs an invariant or connectivity argument (P-15).

**Strongest reading.** (001) surface states exist at E_F in the calculation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Would settle it:** Invariant or surface-state connectivity analysis for (001) and (101), or ARPES on crystals.
- **Summary:** The calculation shows (001) surface bands at E_F; it does not show they are topological or that they carry the measured current.

### C-08: Topological coherent surface transport

**Claim (verbatim).** "non-saturating linear magnetoresistance, revealing topologically protected coherent surface transport." (Abstract, p. 1; title; Results, p. 15; Conclusions, p. 19)

**Internal evidence.** The support is low resistivity relative to other compounds (C-03), a size trend that is not monotonic (C-04) and linear MR (D-01). The 125 nm wire, not the thinnest, is by far the most conductive.

**Literature.** Surface-dominant transport in NbAs wires was argued with a size series, carrier-density checks from quantum oscillations and calculations [C-009]; two-dimensional surface transport in Bi2Se3 ribbons with angle dependence [C-007].

The Aharonov-Bohm evidence the paper cites from the authors' TaAs2 wires [C-014] concerns a different compound.

**Alternatives.** Cleaner or less defective individual wires; a higher bulk carrier density; geometry errors; open-orbit or disorder magnetotransport. None is excluded. With a carrier density of 1e27 m^-3, typical of the analogues' order, ρ = 49 µΩ cm gives a mean free path near 26 nm (reviewer estimate, one isotropic band), far below micrometre channels, so "quasi-ballistic" is not shown.

**Standard practice.** No Aharonov-Bohm or quantum oscillations, weak antilocalization, angle dependence, gating, length dependence or non-local signal (P-6, P-8, P-12, P-13).

**Strongest reading.** Thin wires are metallic with modest resistivity and linear MR; the origin of the conduction is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5; C-007; C-009; C-014
- **Would settle it:** Angle-dependent MR and quantum oscillations, plus conductance against perimeter/area on many wires.
- **Summary:** No measurement isolates a surface channel, tests coherence or links it to topology.

### C-09: Low phonon scattering from surface transport

**Claim (verbatim).** "the superior electrical conductivity of thin NWs and NBs with respect to their thicker analogues at higher temperatures (T ≥ 100 K) can be attributed to the low electron-phonon scattering in the former owing to their high surface-to-volume ratio" (Results, p. 15)

**Internal evidence.** (ρ300 - ρ2)/298: about 0.30 (125 nm), 0.28 (90 nm), 0.80 (620 nm), 0.43 (NB01), 1.07 µΩ cm/K (NB02). The 125 nm and 90 nm wires have similar slopes but 2 K values differing fivefold.

**Literature.** None. The argument appears only on p. 15; the Conclusions (pp. 19-20) do not repeat it, and the surface-transport conclusion it feeds is judged in C-08.

**Alternatives.** Geometry errors and parallel channels change slopes; one sample per size.

**Standard practice.** Replicates and measured cross-sections (P-3, P-11).

**Strongest reading.** The largest samples have steeper ρ(T).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e
- **Would settle it:** dρ/dT on a size series with measured cross-sections.
- **Summary:** The slopes differ between samples, but nothing ties that to surface-to-volume ratio or to surface states.

### C-10: Grain boundaries harmless or helpful

**Claim (verbatim).** "The grain boundaries in thinner polycrystalline NBs are not detrimental to electrical transport; on the contrary, they are likely to enrich topological surface states" (Conclusions, p. 19; Results, p. 16)

**Internal evidence.** Only NB01 is conductive; NB02 (398 µΩ cm at 300 K) is the most resistive sample. No belt with controlled grain size is compared.

**Literature.** Lanzillo et al. calculated surface-state transport through grain boundaries in CoSi and CoGe films [C-010], different materials and no measurement. The backscattering argument from Hasan and Kane [26] applies to topological-insulator surfaces [C-011], not shown for TaSiAs.

**Alternatives.** NB01 may simply have higher carrier density or fewer point defects.

**Standard practice.** Grain-resolved or grain-size-series data.

**Strongest reading.** One polycrystalline belt is as conductive as the thin wires.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; C-010
- **Would settle it:** Resistivity against measured grain size at fixed cross-section.
- **Summary:** One low-resistivity belt does not show an effect of grain boundaries; the thicker belt is among the most resistive.

### C-11: Agreement with bulk TaSiAs behaviour

**Claim (verbatim).** "This temperature dependence of electrical transport is typical of metallic behavior, consistent with the electronic band structure shown in Figure 3, and aligns with the documented bulk analogue.33" (Results, p. 13)

**Internal evidence.** Metallic ρ(T) is shown (Fig. 4d). p. 14: "data for bulk TaSiAs are not available".

**Literature.** Hulliger 1973 [33] not reached.

**Alternatives.** Not applicable.

**Standard practice.** Quote the bulk property meant.

**Strongest reading.** The wires are metallic.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 13-14
- **Would settle it:** The text of ref. 33.
- **Summary:** Ref. 33 could not be opened, and p. 14 says data for bulk TaSiAs are not available.

### C-12: No superconductivity

**Check.** No drop is seen down to about 2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** No drop is seen down to about 2 K.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
