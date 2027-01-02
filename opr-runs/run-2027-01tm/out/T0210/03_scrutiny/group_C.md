# Phase 3: Group C, Thickness evolution

### C-01: DFT agrees with ARPES

**Claim (verbatim).** "Density functional theory with two different functionals (GGA+U and HSE06) are carried out and the results agree well with the experiments (Fig. S7)." (p. 4-5)

**Internal evidence.** In the monolayer panel the second calculated band lies near -0.42 eV at Gamma while the measured flat band is near -0.54 eV, a difference of about 0.12 eV, twice the quoted monolayer gap. The trilayer data are too broad to compare near E_F.

**Literature.** Cucchi et al. find that hybrid-functional calculations reproduce the overall bands but overestimate the monolayer gap about twofold [C-008].

**Alternatives.** A rigid shift or renormalization from doping could account for part of the offset; no fit of this is given.

**Standard practice.** State any shift applied and the residuals (P-14).

**Strongest reading.** GGA+U reproduces the number and general shape of the deeper bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** Extracted dispersions plotted against both functionals with the offset stated.
- **Summary:** The overlay matches the bands qualitatively, with offsets above 0.1 eV; HSE06 is only in the supplement.

### C-02: Substrate influence negligible

**Claim (verbatim).** "Given the van der Waals nature of the interlayer coupling, the influence of the underlying graphene substrate is expected to be negligible." (p. 5)

**Internal evidence.** The only support is the argument. The paper reports n-type films and later suggests structural changes from Rb at the interface.

**Literature.** Gap and metallicity of monolayer WTe2 depend on carrier density [C-013].

**Alternatives.** Substrate charge transfer, screening and strain.

**Standard practice.** Comparison with another substrate; optional.

**Strongest reading.** Strong hybridization with graphene is not expected.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** A second substrate, or a calculation including graphene.
- **Summary:** Van der Waals bonding limits hybridization but not charge transfer or screening, and the paper itself reports doped films.

### C-03: Bilayer quantum-well band

**Check.** Fig. 2(b) bilayer shows a distinct band at about -0.30 eV that is absent in the monolayer. Whether it is best called a quantum-well state or a layer splitting does not change the observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Summary:** The extra band near -0.30 eV is clear in the bilayer second derivative.

### C-04: Valence top moves up

**Check.** Read from Fig. 2(b): about -0.09 eV (N = 1) and -0.06 eV (N = 2), each +/- 0.02 eV. Second-derivative maxima can be displaced from true band positions, so EDCs would make this firmer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Summary:** The second-derivative maximum moves up by about 30 meV, comparable to the reading uncertainty.

### C-05: Bilayer gap 30 meV

**Claim (verbatim).** "the extracted band gap from line shape fitting to the EDCs is ~30 meV, which is smaller than the monolayer case [35]." (p. 5; Fig. 4)

**Internal evidence.** The EDCs and fits the sentence refers to are not in the manuscript; no supplementary figure is cited for them, though the unavailable supplement could hold them. No bilayer conduction band is visible in Fig. 2(a),(b), so how the upper edge was located is unknown. Headline is 'no' because the abstract gives no bilayer value; the abstract's statement on gap evolution is C-11.

**Literature.** Cucchi et al., cited here, report a smaller gap in the bilayer than the monolayer but describe it as vanishing, if not slightly negative, at 30-40 K [C-008]. Jing et al. favour a semimetal with a negative gap of about 10 meV [C-009]. Fei et al. see insulating transport [C-007]. Those data were taken above 20 K (30-40 K; 44 K and higher), where the bilayer is reported to turn metallic, and on other samples; this paper measured at 10 K, so this is not a contradiction.

**Alternatives.** A 30 meV separation comparable to typical ARPES linewidths (about 30 meV in [C-008]) could follow from the fit model or the Fermi cutoff.

**Standard practice.** Fitted EDCs at both edges, resolution stated, uncertainty given (P-10).

**Strongest reading.** The bilayer valence-band top is slightly higher than the monolayer's.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; paper: Fig. 2; C-008; C-009
- **Would settle it:** Show the EDC fits, including the conduction-band edge, with resolution and uncertainty.
- **Summary:** No EDC, fit, conduction-band edge or uncertainty is shown, and opened studies find a near-zero or negative bilayer gap in other samples.

### C-06: Trilayer metallic

**Claim (verbatim).** "Notably, the gap observed in the monolayer system is suppressed in the three layers, where the film becomes metallic." (Abstract; p. 5)

**Internal evidence.** The text says 'The valence band crosses the Fermi level in the N = 3 layers film'. In Fig. 2(a) the trilayer intensity is diffuse, and in Fig. 2(b) the only feature near E_F is a flat line spanning all momenta from -0.6 to 0.6 1/A. A weaker version of the same line is present in the monolayer and bilayer. The paper states that the trilayer conduction band is not resolved because of high background.

**Literature.** Exfoliated trilayers are metallic in transport [C-007] and near-field imaging [C-009].

**Alternatives.** The flat line can be the Fermi cutoff of momentum-integrated background (from disorder or mixed domains), sharpened by the second derivative. A gapped film with EF inside a smeared band edge would also give it. Nothing shown distinguishes these from a band crossing.

**Standard practice.** MDCs/EDCs showing a dispersing peak reaching E_F, with unprocessed data (P-4, P-5).

**Strongest reading.** A trilayer is expected to be metallic; the spectra show finite intensity at E_F.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b) trilayer; paper: p. 7; C-007; C-009
- **Would settle it:** High-resolution near-E_F data for N = 3 showing a Fermi crossing in MDCs, on a film of verified thickness.
- **Summary:** Calculations and published work indicate a metallic trilayer, but the trilayer ARPES shows no band that can be followed across E_F.

### C-07: Trilayer already bulklike

**Claim (verbatim).** "These results indicate the N = 3 layers system is already bulklike." (p. 5)

**Internal evidence.** The trilayer spectrum (Fig. 2) is not compared with the bulk one (Fig. 1(f), different colour scale and energy window) and looks unlike it. The paper later gives the trilayer a Z2 description and the bulk a Weyl description, and places a trivial semimetal at N = 4 in Fig. 4.

**Literature.** Jing et al. find the few-layer response approaches the bulk limit, with the trilayer consistent with bulk plasmonic behaviour [C-009]; that concerns the Drude response, not band structure.

**Alternatives.** Broadening alone can make a film spectrum featureless and metallic-looking.

**Standard practice.** Side-by-side dispersions on a common scale.

**Strongest reading.** "Bulklike" means the gap has closed, as in the bulk. Neither the abstract nor the conclusion (p. 7) uses the statement, and p. 7 and Fig. 4 treat the trilayer as a distinct phase, so rewording it leaves the conclusions unchanged.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f); paper: Fig. 2(b); paper: p. 7
- **Would settle it:** Quantitative comparison of trilayer and bulk dispersions.
- **Summary:** Metallicity alone does not make three layers bulk-like; the trilayer spectrum is not shown to match the bulk one.

### C-08: Agrees with exfoliated trilayers

**Check.** Fei et al.: undoped trilayer has metallic temperature dependence [C-007]; Jing et al.: metallic behaviour on trilayer regions [C-009]. How well this film's own data show metallicity is C-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007; C-009
- **Summary:** Both opened sources report metallic trilayers.

### C-09: Missing subbands

**Claim (verbatim).** "Some of the subbands in N layers predicted in the calculations exhibit weak intensity or remain unresolved in the ARPES spectra, which can be attributed to the matrix element effects." (p. 5)

**Internal evidence.** One light source and geometry are reported; no polarization or photon-energy test.

**Literature.** Matrix elements strongly affect ARPES intensity [C-011]; Cucchi et al. give the same reason for missing bilayer bands [C-008].

**Alternatives.** Overlapping subbands within the linewidth, disorder, or mixed thickness.

**Standard practice.** Vary photon energy or polarization (P-11).

**Strongest reading.** Some missing subbands may be matrix-element suppressed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-011
- **Would settle it:** Data with a second photon energy or polarization.
- **Summary:** Matrix elements are a real cause of weak bands, but linewidth and disorder are not excluded.

### C-10: Band shape and doping

**Claim (verbatim).** "The ARPES spectra show a more parabolic shape compared to the relatively flat dispersion obtained from calculations. This renormalization is likely influenced by n-type self-doping during film growth." (p. 5)

**Internal evidence.** Rests on Fig. S3.

**Literature.** Cucchi et al. point to many-body effects in these layers [C-008].

**Alternatives.** Functional error, correlation effects, strain.

**Standard practice.** Quantified dispersion versus carrier density.

**Strongest reading.** The measured and calculated shapes differ.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Fig. S3 with extracted dispersions.
- **Summary:** The doping series the argument rests on is in the missing supplement.

### C-11: Gap evolution with thickness

**Claim (verbatim).** "We performed angle-resolved photoemission spectroscopy (ARPES) on WTe2 ranging from a monolayer to the bulk and reveal the evolution of the electronic structure and the band gap." (Abstract; p. 3-4)

**Internal evidence.** Measured evolution of the valence bands is shown (Figs. 1(e),(f), 2). The gap series 55, about 30, 0 meV in Fig. 4 has no EDCs and no error bars; see B-03, C-05, C-06.

**Literature.** The trend from insulating monolayer to metallic trilayer matches exfoliated samples [C-007, C-009].

**Alternatives.** Doping differences between films could change apparent gaps independently of N; carrier densities are not given.

**Standard practice.** One consistent gap extraction at each N with uncertainties.

**Strongest reading.** ARPES shows new valence subbands and a small upward shift of the band top with thickness.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Fig. 4
- **Would settle it:** EDC-based band edges and uncertainties for N = 1, 2, 3.
- **Summary:** Spectra for N = 1-3 and bulk show the band structure changing; the gap values plotted against thickness are not demonstrated.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06
- Registry changes made in this phase: none
