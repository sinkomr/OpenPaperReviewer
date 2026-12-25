# Phase 3: Group E, Association model and mechanism

### E-01: the exchange-coupled Cr-Mn complex

**Claim (verbatim).** "the two ions can form an exchange-coupled, edge-sharing Cr–Mn defect complex, with Mn2+/4+ entering an octahedral site next to Cr3+" (Abstract)

**Internal evidence.** No signature specific to a Cr-Mn pair is observed: no pair EPR, no pair optical line, no magnetometry, no local-structure probe or calculation. The argument is that narrow-line EPR intensity drops on Mn doping. In the 0.32 %Cr series the Cr line falls to 0.36 of its Mn-free value at 0.08 %Mn (0.627/1.748), where Mn/Cr is at most 0.25, so with one Mn per Cr at least 75 % of the signal should survive (E-11).

**Literature.** Coupling of Mn2+ with neighbouring Cr3+ has been proposed in ZnGa2O4 from lifetimes, EPR relaxation and calculations [C-003].

**Alternatives.** Line broadening, altered Cr zero-field splitting, different 0 %Mn reference, unintentional Mn (a sextet is visible in Mn-free ZAO32, Fig. 7a), errors in intensity normalisation.

**Standard practice.** A new complex would normally show a spectroscopic signature of its own, or structural/theoretical support.

**Strongest reading.** Mn co-doping changes the Cr and Mn signals; a neighbouring Cr-Mn species is one hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table S4; Fig. 7a; C-003
- **Would settle it:** Pair-specific EPR or ODMR, or EXAFS at Mn and Cr edges, with DFT energetics.
- **Summary:** No pair-specific signature is observed, and the high-Cr data contradict the counting.

### E-02: law of mass action

**Claim (verbatim).** "The population of the defect complex follows the law of mass action" (Abstract)

**Internal evidence.** Table S4 ratios at y = 0.08-0.20 % (0.28, 0.22, 0.26, 0.19) with one Mn per Cr give Kd = 2.0, 2.4, 4.6, 4.0 x 10^-4, which reproduces the paper's (2-5) x 10^-4. It varies 2.3-fold, more than the stated intensity errors allow (1.7-2.4 at 0.08 % against 3.5-5.8 at 0.16 %), no single-Kd fit is shown, and free Mn is obtained by subtraction, not measured. In ZAO32 the same counting needs more paired Cr than there is Mn at 0.08 and 0.16 % (64 and 67 % of 0.32 % Cr), so free Mn is negative.

**Literature.** Mass-action treatment of defect pairs is classic (refs 47, 48; not opened).

**Alternatives.** A part of the Cr signal lost for reasons unrelated to pairing; the authors could reply that a factor of 2.5 is within single-powder scatter and that the model is applied to ZAO4 only, but then ZAO32 shows that lost intensity does not count pairs.

**Standard practice.** A mass-action test shows one constant describing all compositions, with error propagation (P-16).

**Strongest reading.** In ZAO4 between 0.08 and 0.20 % Mn the numbers give Kd of order 10^-4, constant only to a factor of about 2.3.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (1); Table S4; Sec. III
- **Would settle it:** Absolute spin counts over a composition grid fitted with a single Kd.
- **Summary:** Kd varies 2.3-fold over a short range, and the same counting is impossible in ZAO32.

### E-03: association free energy

**Claim (verbatim).** "association free energy Δ𝐺a = 𝑘B𝑇 ln(1/𝐾d) ≈ 8 𝑘B𝑇 at the temperature at which the equilibrium was last established" (Sec. IV)

**Internal evidence.** ln(1/Kd) = 7.7-8.5 for Kd = 2.0-4.6e-4. The pair has six neighbour configurations; with that degeneracy the binding energy is kT ln(1/(6 Kd)), about 0.15 eV lower at 950 K. It rests on a mass-action description that is not established (E-02).

**Literature.** Not needed.

**Alternatives.** No equilibrium at all.

**Standard practice.** Uncertainty and degeneracy factor missing.

**Strongest reading.** If pairs formed at the assumed fraction, the binding energy would be of order 0.5 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Eq. (1); Sec. III
- **Would settle it:** A constant Kd from absolute counts, with the site degeneracy.
- **Summary:** Derived from a mass-action constant that the data do not establish.

### E-04: independent affinity values

**Claim (verbatim).** "the formation of MnCr2O4 from MnO and Cr2O3 is favored by 44 kJ/mol (0.46 eV) at 1573 K" (Sec. IV)

**Internal evidence.** Offered as independent support for the size of ΔGa.

**Literature.** The abstract of ref 92 reports activities in MnO-NiO-Al2O3 and the free energy of MnAl2O4 (about -25 to -27 kJ/mol); no chromium compound is in the system studied [C-001].

**Alternatives.** The value may come from another work by the same group.

**Standard practice.** Cite the source of the number.

**Strongest reading.** The number is not traceable to the cited abstract.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, refs 92, 93; C-001
- **Would settle it:** Cite the measurement of MnCr2O4.
- **Summary:** The cited study concerns Ni and Mn aluminates, not MnCr2O4.

### E-05: tetrahedral coupling weaker

**Claim (verbatim).** "The tetrahedral site, in contrast, couples to the octahedra only through a single ∼125◦ corner-sharing bridge at ≈ 3.35 Å, weaker by roughly an order of magnitude." (Sec. III)

**Internal evidence.** The geometry is right (a sqrt(11)/8 = 3.35 Å). The strength is the point at issue.

**Literature.** For MnCr2O4 and CoCr2O4 neutron fits give u = 4 J_BB S_B/(3 J_AB S_A) of about 1.6 and 2.0, i.e. J_BB/J_AB of about 2.0 and 1.5, and calculations find the two of the same order [C-002]. Ref 53, the cited source, was read in abstract only [C-004]. In these compounds J_AB is Mn/Co-Cr but J_BB is Cr-Cr, so no Mn-Cr edge-sharing value is given.

**Alternatives.** The authors could reply that edge-sharing Mn-Cr differs from Cr-Cr; then the chromite data do not give the claimed ratio either.

**Standard practice.** Cite a measured or computed Mn-Cr value for this pair.

**Strongest reading.** The A-B Mn-Cr coupling is not small in chromite spinels; its ratio to an octahedral Mn-Cr coupling is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-002
- **Would settle it:** Exchange constants computed for both Mn positions in ZnAl2O4.
- **Summary:** No Mn-Cr ratio is given; chromite data show A-B exchange is not negligible.

### E-06: octahedral neighbours

**Check.** a sqrt(2)/4 = 8.088 x 0.35355 = 2.860 Å; six B neighbours of a B site is standard spinel geometry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III; Table S1
- **Summary:** Recomputed from the lattice constant.

### E-07: oxidation state set by compensation

**Claim (verbatim).** "Since the negatively charged antisite binds preferentially65 to Cr3+, the number of acceptor states available around the Cr centers is large in ZAO4, allowing oxidation of the associated Mn to Mn4+." (Sec. III)

**Internal evidence.** No antisite, vacancy or valence measurement is made. The argument also asserts that divalent and tetravalent associates perturb Cr identically.

**Literature.** Ref 65 is a calculation for ZnGa2O4 (title; not opened).

**Alternatives.** Mn2+/Mn4+ partition set by anneal atmosphere independent of Cr.

**Standard practice.** Antisite or valence quantification (XANES).

**Strongest reading.** A possible charge-balance scheme.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Mn K-edge XANES across both series and defect formation energies.
- **Summary:** A hypothesis with no measurement of the defects invoked.

### E-08: re-partition and quenching

**Claim (verbatim).** "above a threshold Mn concentration, Mn re-partitions into EPR-silent octahedral configurations that quench both emissions" (Abstract)

**Internal evidence.** The body says "We speculate"; the abstract states it as a result. No silent species is detected (the 850 nm XEOL is offered only as a possible hint). The emissions fall at high Mn, which ordinary concentration or defect quenching also gives.

**Literature.** Not needed.

**Alternatives.** Concentration quenching, secondary Mn oxide phases below XRD detection, sample-preparation scatter.

**Standard practice.** Direct valence or site measurement needed.

**Strongest reading.** Above an intermediate Mn content the EPR-visible Mn2+ falls although nominal Mn rises (Fig. 7c), and emissions fall: a narrower statement that the data support.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III ("We speculate"); Abstract
- **Would settle it:** XANES or magnetometry of total Mn valence above and below the threshold.
- **Summary:** The fall of visible Mn is shown; octahedral silent configurations and quenching by them are not.

### E-09: coincidence of maxima

**Claim (verbatim).** "The coincidence of the two maxima points to a second mechanism: a collapse of the bright configuration at a given Mn content, or [Mn]/[Cr] ratio." (Sec. III)

**Internal evidence.** Low-Cr maxima: Cr PL 0.12 %, Mn2+ EPR 0.16 %; high-Cr: Cr PL 0.24 %, Mn2+ EPR 0.32 %, each one composition step apart (Fig. 5a, 7c). Mn 510 nm PL peaks at 0.24 % (Fig. 5d) but at 0.12 % under 380 nm (Fig. 4a). Mn/Cr at these points differs severalfold between series. The case for a second mechanism rests on the decreases themselves (Sec. III), which are seen.

**Literature.** Not needed.

**Alternatives.** Independent concentration quenching of each channel.

**Standard practice.** Uncertainties on the maxima.

**Strongest reading.** The maxima lie close together, within one step of a coarse grid, and both channels decrease at high Mn.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a,d; Fig. 7c
- **Would settle it:** Finer Mn grid with replicates.
- **Summary:** The maxima are near, not coincident; the decreases that call for a second mechanism are seen.

### E-10: level ordering

**Check.** Above the Cr 2E at 14550 cm-1: 850 cm-1 = 4.1 kT and 200 cm-1 = 1.0 kT at 300 K (kT = 208 cm-1).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Quote the two separately.
- **Summary:** The Mn4+ level is only about 1 kT higher, not 4.

### E-11: three quarters paired

**Claim (verbatim).** "the sharp low-field line of Cr3+ retains about a quarter of its Mn-free intensity in every co-doped ZAO4 sample, so roughly three quarters of the chromium is paired." (Sec. III)

**Internal evidence.** Attributing all lost intensity to pairing fails in the other series: at 0.08 %Mn in ZAO32 the line is at 0.36 (0.627/1.748), implying 64 % paired, while Mn/Cr is 0.25 on the paper's same-basis counting (0.125 on the Sec. V.A basis). The paper states one Mn per Cr. It applies the count only to ZAO4; nothing in it says why the same inference should fail in ZAO32.

**Literature.** Not needed.

**Alternatives.** Any mechanism that removes low-field Cr intensity without a partner per Cr, e.g. changes of zero-field splitting from disorder.

**Standard practice.** Absolute counting and a Mn-free control for disorder.

**Strongest reading.** The narrow Cr line is reduced on Mn co-doping.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table S4; Sec. III; Sec. V.A
- **Would settle it:** Absolute Cr spin counts at Mn/Cr well below one.
- **Summary:** The same inference in ZAO32 would need more Mn than exists.

### E-12: lowest Mn twice Cr

**Check.** Sec. V.A: Cr percent is of Al sites and Mn percent of Zn sites, with two Al per Zn. Per formula unit ZnAl2O4: Cr = 2 x 0.0004 = 0.0008, Mn (y = 0.08) = 0.0008, ratio 1, not 2. On this basis, in the same units, Kd at y = 0.08-0.20 becomes 0.9-3.5e-4 (from 2.0-4.6e-4), a change of about 1 kT or less in ln(1/Kd). Three quarters of the Cr (6e-4 per formula unit) is still fewer than the Mn (8e-4), so 'limited by chromium' and 'majority' survive (Sec. III).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V.A; Sec. III
- **Would settle it:** State the basis of both percentages and measure the contents.
- **Summary:** Under the stated basis Mn equals Cr at the lowest content; Kd shifts but the conclusion holds.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 7 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-08
- Registry changes made in this phase: none
