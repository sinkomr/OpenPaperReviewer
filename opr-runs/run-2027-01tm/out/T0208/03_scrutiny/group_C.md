# Phase 3: Group C

### C-01: Features persist on cooling

**Check.** Fig. 3a at 100 K and 10 K show the same electron-like and steep features with changed intensity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both maps show the same features.

### C-02: Main-band energy nearly unchanged

**Check.** Fig. 3b,c: 100 K and 10 K positions at Γ differ by about 10-15 meV; Fig. 3c is flat to about 10 meV from 150 to 10 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Differences of about 10-20 meV on a 300 meV binding energy.

### C-03: A subband at 0.2 eV at low T

**Claim (verbatim).** "a weaker subband-like feature with a relatively flat dispersion becomes distinctly resolvable at low temperatures with a binding energy of ∼0.2 eV" (p. 3, Fig. 3b)

**Internal evidence.** No EDC or fit is shown. The fitted points scatter from -0.14 to -0.22 eV. To check, the reviewer converted the Fig. 3c colour map back to intensity (|k_x| < 0.02 Å^-1): the 10-30 K average rises monotonically from -0.04 eV to its maximum at -0.28 eV (values 0.41, 0.59 at -0.16, 0.61 at -0.20, 0.92 on a 0-1 colour scale), with no local maximum near -0.2 eV and at most a slight flattening between -0.16 and -0.20 eV. This rests on a rendered colour map and can miss a weak shoulder. A two-peak fit returns a second position whether or not a second band exists (P-10).

**Alternatives.** Background, the tail of the main peak, Fermi cut-off, or a weak replica or moiré band; none is excluded.

**Standard practice.** Fitted EDCs with background, and the one-peak alternative (P-8, P-9).

**Strongest reading.** Spectral weight above the main peak is present at both temperatures.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 3c
- **Would settle it:** Raw EDCs at several momenta and temperatures with one- and two-peak fits.
- **Summary:** No peak at 0.2 eV is visible in the maps; it exists as a two-Lorentzian fit result with no spectrum shown.

### C-04: Subband not in DFT, possibly magnetic

**Claim (verbatim).** "This subband is not predicted by DFT calculations and is therefore potentially associated with magnetic effects" (p. 3)

**Internal evidence.** Worded as a possibility; the supporting discussion is in ref. [45], not supplied. Absence from a DFT calculation does not by itself point to magnetism.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: ref. [45]
- **Would settle it:** The supplement, after C-03 is established.
- **Summary:** The discussion is in the missing supplement and the feature itself is not established.

### C-05: Broadening with constant position at Γ

**Check.** Fig. 3c: position about -0.29 eV throughout; width falls from about 200 to 120 meV on cooling from 100 to 10 K, with the fall below about 60 K. The HWHM label conflicts in size with Fig. 4f (see E-03); this does not change the trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3c shows both trends.

### C-06: Crossings preserved above T_C by spin fluctuations

**Claim (verbatim).** "We find that spin fluctuations preserve the nodal-line-derived band crossings even above the Curie temperature" (abstract; pp. 3, 5)

**Internal evidence.** The steep and electron-like bands are seen at 100 K (Figs. 2, 4a), 15 K above the literature T_C, and the Γ band does not move up to 150 K (Fig. 3c). No fluctuation quantity is measured and no crossing position is extracted versus temperature. T_C of these samples is not measured (P-19).

**Literature.** Fluctuation-stabilized splitting is reported in Eu pnictides, which order antiferromagnetically [C-004, C-005]. Correa et al. [C-003] interpret GdAg2 as having in-plane moments that fluctuate in orientation.

**Alternatives.** (i) Local 4f moments give an exchange splitting of the conduction states that need not collapse at T_C: this is the paper's picture but the splitting is not measured. (ii) A crossing of two bands from different orbitals or from substrate-derived states would also be temperature independent whatever the spins do.

**Standard practice.** Spin-resolved spectra, or both exchange partners tracked through T_C (P-12).

**Strongest reading.** The band crossing seen at low temperature is still observed, at essentially the same energy, at 100 K and above.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3c, 4a
- **Would settle it:** Spin-resolved ARPES above and below T_C.
- **Summary:** Bands persist above T_C; that spin fluctuations are what preserves them is not tested.

### C-07: Band splitting above T_C

**Claim (verbatim).** "we demonstrate that strong localized Gd moments induce band splitting even above TC" (conclusion, p. 5)

**Internal evidence.** No splitting energy appears anywhere. Fig. 3c follows one band at Γ. The assignment of the two crossing bands to opposite spins comes from DFT (Figs. 1c, 2d, "expected to show").

**Alternatives.** A position that does not change with temperature is what split bands with a persistent local splitting give, and also what a band with no temperature-dependent splitting gives.

**Standard practice.** A measured splitting versus temperature (P-12, P-20).

**Strongest reading.** Band positions at 100 K match those below T_C, consistent with DFT-assigned spin-split bands persisting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3c
- **Would settle it:** Spin-resolved EDCs, or positions of an identified spin pair from 10 K to well above T_C.
- **Summary:** The splitting is never measured; only unchanged band positions are shown.

### C-08: Earlier proposal of splitting above T_C

**Claim (verbatim).** "it has been proposed that spin splitting persists even above TC" (p. 1)

**Internal evidence.** Imported from [44].

**Literature.** [C-002] was not opened; only its record was confirmed.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: ref. [44]
- **Would settle it:** The text of Ormaza et al.
- **Summary:** Ref. [44] could not be opened.

### C-09: Eu compounds: Weyl states above ordering

**Claim (verbatim).** "Recent studies have shown that spin fluctuations can stabilize Weyl-type electronic states in Eu-based compounds above TC" (p. 1)

**Internal evidence.** Imported from [18], [19].

**Literature.** Ma et al. [C-004] report lifted degeneracy above T_N in EuCd2As2 with ferromagnetic fluctuations; Sprague et al. [C-005] report splitting above T_N in EuZn2Sb2 and predict Weyl nodes from calculations.

**Strongest reading.** Ferromagnetic fluctuations can split bands above the ordering temperature in these Eu compounds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-004, C-005
- **Would settle it:** Wording "above the ordering temperature (T_N)".
- **Summary:** The sources concern antiferromagnets above T_N, and the Weyl nodes partly rest on calculation.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-06
- Registry changes made in this phase: none
