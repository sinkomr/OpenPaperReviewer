# Group F: Structure–transport correlation, mechanism and significance

Passages re-read: Abstract, Introduction (last paragraph, p. 2), §2.3 (p. 3), §3.4.1 (p. 9), §3.5–3.7 (pp. 9–11), Conclusions (pp. 11–12), Highlights.

Shared facts used below:
- Transport (b, EIS) was measured for three films only: FeHCF, CoHCF and NiHCF, all deposited from KCl and measured in 1 M KCl (§2.3; Figs. 6–8 captions). The paper says: "Electrolyte-specific kinetic effects therefore remain outside the scope of the present study" (§3.4.1, p. 9).
- KCl series, from the paper's tables. Lattice parameter: Fe 10.12, Co 10.01, Ni 9.99 Å (Table 1). ν2 FWHM: 13.4, 33.6, 55.5 cm⁻¹; ν1 FWHM: 20.0, 18.8, 33.3 cm⁻¹ (Table 2). n: 0.80, 0.72, 0.60 (Table 6). R: 1.3 × 10², 5.0 × 10³, 8.9 × 10³ Ω (Table 6).
- From the paper's own Fig. 8, the NiHCF n must be ≥ 0.74 (E-07). The NiHCF b in Fig. 6c is ≈0.9–1.2, not 0.29 (D-07).

### F-01: CPE exponent falls with Raman broadening: a strong disorder–dispersion correlation

**Claim (verbatim).** "Importantly, the constant phase element (CPE) exponent decreases systematically with increasing Raman band broadening, revealing a strong correlation between structural disorder and transport dispersion." (Abstract, p. 1)

**Internal evidence.** The correlation rests on three points, one per metal, all from KCl. As tabulated, n falls as ν2 width rises (0.80/13.4, 0.72/33.6, 0.60/55.5). ν1 width is not monotonic (Co is narrower than Fe). The NiHCF point does not survive: in the circuit used, the measured 67° phase at 0.1 Hz requires n ≥ 0.74 (E-07), which is above CoHCF's 0.72. With that bound the order of n is no longer Fe > Co > Ni. The fits that produce n do not reproduce the spectra (E-05). Neither n nor the widths carry uncertainties, and no correlation statistic is given; with three points none would mean much. The Raman widths are measured on thick films, n on ∼200 nm films (D-11). Different metals also differ in redox chemistry and loading (D-10), so a metal-to-metal trend cannot be assigned to disorder.

**Literature.** C-001 (Hirschorn, abstract): CPE behaviour "may be attributed to the distribution of physical properties in films", so a low n does not by itself identify structural disorder. The paper's own §3.5 uses n only as "an empirical descriptor" (E-08).

**Alternatives.** Metal identity (redox couple, electronic conductivity), loading, cracking (KCl NiHCF is cracked, Fig. 3c) and fit artefacts can each order n.

**Standard practice.** n with confidence intervals for replicate films, varied within one compound by electrolyte, with Raman on the same films (P-13, P-20, P-21).

**Strongest reading.** For three KCl films, the tabulated n falls as ν2 width rises; the NiHCF n is incompatible with its own spectrum.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Depends on:** E-07, E-05, B-01
- **Basis:** paper: Fig. 8a; Tables 2, 6
- **Would settle it:** n with confidence intervals from fits that reproduce the spectra, for replicate films of one compound deposited from different electrolytes, with Raman on the same films.
- **Summary:** The three-point trend fails at NiHCF, whose spectrum requires n ≥ 0.74, and it compares metals, not electrolytes.

### F-02: Electrolyte identity induces disorder, which correlates with transport dispersion

**Claim (verbatim).** "Here, we demonstrate that electrolyte identity induces structural disorder, which correlates with transport dispersion measured under identical electrochemical conditions." (Abstract, p. 1)

**Internal evidence.** The first half rests on single films per condition (B-02, B-06), with no defect measurement (B-03). The second half needs transport data for films from different electrolytes. None exist: all b and EIS data are for KCl films (shared facts). The paper itself puts electrolyte-specific kinetics "outside the scope". The only transport correlation shown is across metals (F-01), and it does not hold at NiHCF (D-07, E-07). The deposition-bath CVs (Fig. 5) are not transport measurements under identical conditions (D-04).

**Alternatives.** Not applicable: the claimed correlation is not measured.

**Standard practice.** b and EIS for films from each electrolyte, measured in a common electrolyte (P-8, P-13).

**Strongest reading.** Electrolyte identity changes the XRD, Raman, SEM and EDS of the films. Separately, three KCl films of different metals differ in transport.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Depends on:** B-02, F-01, D-08
- **Basis:** paper: §2.3 p. 3; §3.4.1 p. 9; Figs. 6–8 captions
- **Would settle it:** Scan-rate CV and EIS on films from each of the four electrolytes, measured in 1 M KCl, with Raman on the same films.
- **Summary:** No transport measurement was made on films from any electrolyte other than KCl, so the claimed correlation is untested.

### F-03: Broader Raman distribution accompanied by more dispersed electrochemistry

**Claim (verbatim).** "Raman spectroscopy reveals that increasing structural disorder broadens the distribution of local coordination environments, which is accompanied by increasingly dispersed electrochemical behavior." (Abstract, p. 1)

**Internal evidence.** The Raman half holds in the qualitative sense of B-01. The pairing with electrochemistry rests on the KCl metal series. There, impedance does rise with ν2 width (E-03: ≈15-fold in |Z|). But the b trend is contradicted (D-08) and the n trend fails at NiHCF (F-01). The electrolyte series has no "dispersed electrochemical behavior" measurement other than deposition-bath CVs (D-04, D-05).

**Strongest reading.** Across three KCl films, the broader the ν2 band, the larger the low-frequency impedance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-08, F-01
- **Basis:** paper: Table 2; Fig. 8a; Fig. 6c
- **Would settle it:** As F-01 and D-08, with replicates.
- **Summary:** Impedance rises with Raman width across three KCl films, but the b and n parts of "dispersed" behaviour do not hold.

### F-04: Charge storage governed by coupled ion–electron transport

**Claim (verbatim).** "Electrochemical impedance spectroscopy reveals that charge storage is governed by coupled ion-electron transport processes" (Abstract, p. 1)

**Internal evidence.** The spectra show distributed, non-Fickian behaviour (E-01, E-09), and insertion in PBAs couples ions and electrons in any case. But nothing in the paper isolates the electronic part or shows that it governs storage: no transmission-line model, no thickness or potential series, no conductivity measurement (E-02). The circuit used, Rs + (R‖CPE) + W, contains no separate electronic element.

**Strongest reading.** The impedance is not described by a single charge-transfer arc; ionic transport through the film contributes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-02
- **Basis:** paper: Fig. 8; Table 6 circuit
- **Would settle it:** A transmission-line fit with separate ionic and electronic rails, or spectra at several thicknesses and potentials.
- **Summary:** The impedance shows distributed transport, but no measurement separates or weighs the electronic part.

### F-05: Electrolyte controls organization and connectivity of defect networks

**Claim (verbatim).** "These results demonstrate that electrolyte identity controls not only lattice dimensions but, more importantly, the organization and connectivity of defect networks." (Abstract, p. 1)

**Internal evidence.** No measurement in the paper addresses defects, still less their organization or connectivity. That would take, for example, vacancy fractions from TGA or ICP, PDF analysis, diffuse scattering, or Mössbauer spectroscopy. The vacancy and microstrain claims are unmeasured (A-07), and the body says defect concentration was not measured (B-03). The indirect indicators (XRD widths, Raman widths, O content, cracking) are each open to other causes (A-06, B-07, B-08, C-04). The defect-network picture is a hypothesis.

**Literature.** Correlated vacancy networks in PBAs have been characterized directly by diffuse scattering (Simonov et al. 2020, C-011; record only). No such measurement is applied to these films.

**Standard practice.** Composition-based vacancy fractions and structural refinement (P-12, P-13, P-14).

**Strongest reading.** The electrolyte changes the lattice parameter, Raman spectra, O content and morphology.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Depends on:** A-07, B-03
- **Basis:** paper: §3.1–3.3 (no defect measurement); B-03
- **Would settle it:** Vacancy fraction (ICP-OES plus TGA), and diffuse-scattering or PDF measurement of correlated vacancies, for films from each electrolyte.
- **Summary:** No measurement of defects, their organization or their connectivity is made.

### F-06: Performance from coherence and pathways rather than lattice expansion

**Claim (verbatim).** "Consequently, optimal electrochemical performance arises from a balance between structural coherence and accessible transport pathways rather than from lattice expansion alone." (Abstract, p. 1)

**Internal evidence.** Telling coherence apart from lattice expansion needs a case where the two vary independently, and transport measured there. In the only transport series (KCl Fe/Co/Ni), lattice parameter and transport co-vary. The largest lattice (FeHCF, 10.12 Å) has the lowest impedance, and the smallest (NiHCF, 9.99 Å) the highest. That ordering is just what "lattice expansion" would predict. The expanded NaCl CoHCF (10.22 Å) was never measured for transport (F-02). §3.6's assertion that larger lattices "here" come with more disorder rests on the electrolyte series, which has no transport data. No measure of "electrochemical performance" (capacity, rate capability) is reported.

**Alternatives.** Lattice size, metal redox chemistry or loading could each account for the KCl series ordering.

**Strongest reading.** Untested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Depends on:** F-02
- **Basis:** paper: Tables 1, 5, 6; §3.6 p. 11
- **Would settle it:** Transport on films where the lattice parameter and Raman width vary independently, e.g. NaCl vs KCl CoHCF.
- **Summary:** In the only transport series, lattice parameter and transport co-vary, so expansion is not excluded; performance is not measured.

### F-07: KCl promotes the most structurally coherent frameworks

**Claim (verbatim).** "Combined XRD, Raman spectroscopy, SEM, EDS, cyclic voltammetry, and electrochemical impedance spectroscopy reveal that KCl promotes the formation of the most structurally coherent frameworks" (Conclusions, pp. 11–12)

**Internal evidence.** Against NaCl and LiCl, KCl films have narrower Raman bands (B-04), lower O (C-07) and no NaCl-type cracking (C-01, though KCl NiHCF is cracked). Against NH4Cl the claim fails. NH4Cl FeHCF bands are narrower than KCl FeHCF (10.1/11.1 vs 20.0/13.4 cm⁻¹). NH4Cl CoHCF ν2 is narrower (21.1 vs 33.6), and the NiHCF bands are equal within reading (Table 2; B-04). The XRD peaks of KCl CoHCF and NiHCF are not sharper than those of NH4Cl films (A-08). The KCl CoHCF (111) is wider (≈0.47°) than NaCl CoHCF's (≈0.28°, A-06). CV and EIS were measured on KCl films only, so they cannot rank the electrolytes (F-02).

**Strongest reading.** KCl and NH4Cl films are more coherent than NaCl and LiCl films; KCl is not distinguished from NH4Cl.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; Fig. 1; Table 4; Fig. 3
- **Would settle it:** Replicate XRD and Raman widths with uncertainties for KCl and NH4Cl films.
- **Summary:** True against NaCl and LiCl; NH4Cl films are at least as coherent, and CV and EIS do not compare electrolytes.

### F-08: Disorder accompanied by higher impedance, lower b, distributed transport; governed by defects

**Claim (verbatim).** "Increasing structural disorder is accompanied by higher impedance, lower apparent kinetic exponents, and increasingly distributed transport behavior, indicating that transport limitations are governed primarily by defect-induced disruption of ion-transport pathways rather than by lattice expansion alone." (Conclusions, p. 12)

**Internal evidence.** "Higher impedance" holds across the KCl metal series (E-03). "Lower apparent kinetic exponents" is contradicted at NiHCF (D-07, D-08). "Increasingly distributed" (n) fails at NiHCF (F-01). The inference to "defect-induced disruption" needs defect measurements, which are absent (F-05). "Rather than lattice expansion" is not separable in the data (F-06).

**Strongest reading.** Across three KCl films of different metals, impedance increases with Raman ν2 width.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-08, E-03, F-01
- **Basis:** paper: Fig. 8a; Fig. 6c; Tables 2, 6
- **Would settle it:** As F-01, F-05 and F-06.
- **Summary:** Only the impedance part holds; the b and n parts fail at NiHCF, and the defect mechanism is not measured.

### F-09: K+ gives the best balance; KCl films have the lowest transport resistance

**Claim (verbatim).** "Among the investigated electrolytes, K+ provides the most favorable balance between desolvation, electrostatic stabilization, and structural accommodation. Consequently, KCl-derived films exhibit the highest crystallographic coherence together with the lowest transport resistance" (§3.7, p. 11)

**Internal evidence.** Transport resistance was measured only for KCl films, so "lowest" among electrolytes has no comparison (F-02). "Highest crystallographic coherence" does not hold against NH4Cl (F-07, A-08). The terms of Eq. 2 "were not quantified experimentally" (§3.7). The paper's own Fig. 5 shows larger FeHCF currents in KCl, but those are deposition-bath CVs (D-04).

**Literature.** [33] (Marcus 1994) could not be found as cited (ref_33, C-014). [83] has a published correction (C-012).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** F-07
- **Basis:** paper: §2.3 p. 3; §3.7 p. 11; Table 6
- **Would settle it:** Transport resistance of films from each electrolyte measured in a common electrolyte.
- **Summary:** No film from another electrolyte was measured for transport, so "lowest transport resistance" has no comparison.

### F-10: LiCl limits growth because of Li+ desolvation energy

**Claim (verbatim).** "LiCl limits framework growth because of the high desolvation energy of Li+" (Conclusions, p. 12)

**Internal evidence.** The observation holds: LiCl FeHCF is the thinnest FeHCF film (0.61 µm vs 0.98–1.57 µm, Table 3), and CoHCF and NiHCF could not be deposited from LiCl. The cause is not tested. Film growth in PBA electrodeposition is a reduction of the metal–ferricyanide precipitate, which incorporates cations. It also depends on ionic strength, solution pH and ion pairing, none of which is controlled. Since all films received 50 mC, a thinner film also implies a lower faradaic efficiency or a denser film (Q-24), and neither is measured. Two of the cited sources ([50], [68]) do not address Li+ desolvation, judging by their titles (C-016, C-017; records only).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 3; §3.3 p. 7; §3.7 p. 11
- **Would settle it:** Faradaic efficiency of deposition (mass by QCM or ICP vs charge) in each electrolyte.
- **Summary:** LiCl films are thinner, but the desolvation cause is asserted, and the cited sources do not address it.

### F-11: Electrolyte selection as defect engineering; a mechanistic framework

**Claim (verbatim).** "Overall, these findings demonstrate that electrolyte selection provides an effective strategy for defect engineering in electrodeposited PBA thin films and establish a mechanistic framework linking electrolyte chemistry, structural disorder, and electrochemical transport." (Conclusions, p. 12)

**Internal evidence.** That electrolyte selection changes film structure is shown (B-02, B-06, C-03). "Defect engineering" requires defects to be measured (F-05). An "effective strategy" requires a functional benefit to be shown (F-06). The link from electrolyte to transport is not measured (F-02).

**Strongest reading.** Electrolyte selection is a lever on the structure and morphology of electrodeposited PBA films; its effect on defects and transport remains to be measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** F-02, F-05
- **Basis:** paper: Tables 1–4; §3.4.1 p. 9
- **Would settle it:** As F-02 and F-05.
- **Summary:** Electrolyte changes structure, but defects and electrolyte-dependent transport are not measured, so no mechanistic framework is established.

## Group F summary

- Verdicts: 0 Supported, 5 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
