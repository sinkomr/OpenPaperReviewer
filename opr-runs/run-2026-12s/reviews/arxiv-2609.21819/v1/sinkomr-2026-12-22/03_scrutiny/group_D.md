# Group D: X-ray diffraction

### D-01: Reflection positions

**Check.** Re-read from the embedded figure: FeHCF 17.62° and 35.54°; CoHCF 17.81° and 35.77°; NiHCF 17.90° and about 36.05-36.16° (±0.05°), all as quoted within reading error. With Co Kα, a = 10.13 Å predicts 17.59° and 35.62°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Summary:** Positions re-read from the full-resolution figure agree.

### D-02: Lattice contraction

**Claim (verbatim).** "Calculated lattice parameters revealed a gradual contraction from 10.13 Å(FeHCF) to 10.06 Å(CoHCF) to 10.01 Å(NiHCF)." (Sec. 3, p. 10; Abstract ('systematic lattice contraction from Fe to Co to Ni'))

**Internal evidence.** a = λ√(h²+k²+l²)/(2 sinθ) with λ = 1.78896 Å gives, from (111)/(222): Fe 10.121/10.146, Co 10.030/10.081, Ni 9.985/10.000 Å, reproducing the means. The two orders differ by up to 0.05 Å within a film. The Au(111) peak sits at 44.84° against 44.65° expected (a = 4.0786 Å), an offset of +0.19° that, at 35.6°, is about 0.05 Å in a (Δa/a = cot θ Δθ). No correction or uncertainty is reported. The CoHCF shoulder near 36.3° corresponds to a ≈ 9.95 Å, below the NiHCF value. TEM cannot see the differences (paper, p. 7).

**Literature.** No outside comparison made.

**Alternatives.** Sample displacement differing between mounts, composition (K, water, vacancies) rather than metal size, two phases.

**Standard practice.** Internal standard correction per scan, uncertainties, replicates (P-4, P-11).

**Strongest reading.** In these three scans the main peaks move to higher angle from Fe to Co to Ni; a(Fe) > a(Ni) by about 0.1 Å is likely.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9; paper: Sec. 3, p. 7
- **Would settle it:** Refit all scans with Au as internal standard and report uncertainties for at least two films of each kind.
- **Summary:** Fe above the others is credible; Co above Ni is within uncorrected offsets and the split Co peak.

### D-03: Contraction from ionic radius

**Claim (verbatim).** "This trend is consistent with the decreasing ionic radius from Fe to Ni." (Sec. 3, p. 10; Abstract; Sec. 4)

**Internal evidence.** The N-coordinated ion is what differs. Recalled Shannon high-spin radii (not opened in this run): Fe3+ 0.645, Ni2+ 0.69, Co2+ 0.745, Fe2+ 0.78 Å. Co2+ to Ni2+ decreases. Fe to Co decreases only if the FeHCF N-site is Fe2+; the paper reports a Fe3+/Fe2+ mixture with a large Fe3+ fit component for FeHCF. The abstract says 'atomic radius'.

**Literature.** Shannon values are unverified here [C-022].

**Alternatives.** K content, water, vacancies and spin state also set a.

**Standard practice.** A comparison at equal oxidation state and composition (P-3).

**Strongest reading.** The Co-to-Ni ordering matches divalent ionic radii.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 11d; paper: Sec. 3, pp. 10-11
- **Would settle it:** State the radii, charge and spin used, and control the FeHCF oxidation state.
- **Summary:** Holds for Co to Ni; for Fe it depends on the oxidation state, and the paper's own FeHCF assignment is largely Fe3+.

### D-04: Microstrain and point defects

**Claim (verbatim).** "The pronounced peak broadening, alongside that attributable to grain size observed in NiHCF and the potential split signal for Co at 35.7◦ indicate increased microstrain and the presence of point defects [47, 48, 49]." (Sec. 3, p. 10)

**Internal evidence.** NiHCF (222) is visibly broad. No instrumental width, Scherrer or Williamson-Hall analysis is given, and with one reflection family only two orders are available.

**Literature.** [47] is Raman quantification of NiHCF oxidation state [C-010]; [48] is thermal expansion of analogue powders [C-008]; [49] is ion sorption [C-009]. From abstracts, none concerns XRD microstrain in films.

**Alternatives.** Small grains, two phases of slightly different a, composition gradients.

**Standard practice.** Profile fit with instrument function (P-11).

**Strongest reading.** The Co and Ni (222) peaks are broader or more structured than the Fe one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9; C-010; C-008; C-009
- **Would settle it:** Williamson-Hall or full-profile analysis; rocking curves.
- **Summary:** No width analysis separates size from strain, and the cited studies do not address it.

### D-05: Position of the extra peak

**Claim (verbatim).** "A weak additional reflection at approximately 38.0◦ (marked by an asterisk) is observed exclusively in CoHCF and NiHCF samples" (Sec. 3, p. 10)

**Internal evidence.** Read from the embedded figure: 38.65° (Ni), 38.59° (Co), ±0.05°. The FeHCF trace has a very small bump at 38.59°, near the noise level.

**Literature.** None.

**Alternatives.** A typing error for 38.6°.

**Standard practice.** Quote positions from the data (P-2).

**Strongest reading.** A sharp extra peak near 38.6° is strong in the Co and Ni scans.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Would settle it:** Correct the position and show the FeHCF region enlarged.
- **Summary:** The marked peak is at about 38.6°, not 38.0°, and a faint feature appears there in the FeHCF trace too.

### D-06: Extra peak from surface oxide

**Claim (verbatim).** "We attribute this observation to surface oxidation of the films upon exposure to ambient atmosphere that we observed also via STEM-EELS based elemental mapping" (Sec. 3, p. 10)

**Internal evidence.** The films are on Si(100). Si(200): d = 5.431/2 = 2.716 Å, so 2θ = 38.46° with Co Kα; shifted by the +0.19° offset seen on Au(111) this is 38.65°, the observed position. The peak is sharp compared with the film (222) peaks. One reflection cannot identify a phase; Raman and XPS show no oxide (paper). Hematite (104), d ≈ 2.70 Å, also falls near here.

**Literature.** Si(100) substrates often show the forbidden 200 reflection from multiple diffraction, with intensity varying strongly with azimuth, which would explain its near absence in one scan [C-004]. [52] is about a CoP catalyst and does not mention hexacyanoferrates [C-002]; [51] supports moisture-driven degradation of Na Prussian white to iron oxides [C-011].

**Alternatives.** Si(200) substrate artefact (not excluded); an oxide or hydroxide.

**Standard practice.** Rotate the sample in azimuth, or measure the bare substrate (P-12).

**Strongest reading.** There is an extra sharp reflection of undetermined origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; paper: Sec. 2.1; C-004; C-002
- **Would settle it:** Repeat the scan after rotating the substrate by a few degrees, and in grazing incidence.
- **Summary:** The peak matches the basis-forbidden Si(200) reflection of the substrate, which was not excluded.

### D-07: Metal oxide layer

**Claim (verbatim).** "CoHCF and NiHCF showed the formation of a metal oxide layer on top of the films due to exposure to ambient conditions." (Sec. 4)

**Internal evidence.** EELS maps show O enrichment at the Co and Ni surfaces. No oxide signature appears in Raman or XPS (the paper says so), there is no oxide lattice image, and the XRD peak has a substrate explanation (D-06). XPS was taken after removing 10-20 nm, inside the roughly 50 nm layer.

**Literature.** See [C-004].

**Alternatives.** Adsorbed or bound water, hydroxide, FIB or air damage of the lamella.

**Standard practice.** A phase-sensitive surface measurement (P-12).

**Strongest reading.** The Co and Ni lamellae have an oxygen-enriched surface layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 8; paper: Sec. 3, p. 10; C-004
- **Would settle it:** Electron diffraction or EELS fine structure from the surface layer itself; unsputtered XPS.
- **Summary:** An oxygen-enriched surface is shown; a metal oxide phase is not.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
