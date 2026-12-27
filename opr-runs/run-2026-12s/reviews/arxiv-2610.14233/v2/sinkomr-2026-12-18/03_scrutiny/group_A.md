# Group A: Samples, structure and composition

### A-01: Growth and annealing protocol

**Check.** The 100, 150 and 200 °C anneals of a room-temperature 50 nm film are stated consistently in the abstract, introduction and methods. The statement describes what was done, so it is judged as a description. The anneal duration, ramp and gas pressure are missing, and the 50 nm is nominal (taken up in 05_methods.md, Topic 1); a missing detail is a note, not a reason to lower the verdict.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** procedure stated consistently in abstract, introduction and methods

### A-02: Lattice mismatch with and without the buffer

**Check.** Recomputed: SnTe(111) in-plane hexagonal constant a = 6.31 Å / √2 = 4.46 Å; c-plane Al2O3 a = 4.759 Å gives (4.759 − 4.462)/4.759 = 6.2 %; Bi2Te3 a = 4.386 Å gives 1.7 %. Both agree with "approximately 6 % to 2 %". The sapphire and Bi2Te3 constants are standard crystallographic values recalled and not opened in this run, hence Medium confidence. The paper does not claim to have shown the buffer improves growth in this sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 6.2 % and 1.7 % recomputed from standard lattice constants

### A-03: Phase purity from XRD

**Claim (verbatim).** "The omega–two theta (ω–2θ) XRD scans of the films presented in Fig. 1(b) can be indexed to the cubic SnTe phase, confirming the successful growth of phase-pure SnTe without detectable secondary phases." (Sec. III, p. 5)

**Internal evidence.** Fig. 1(b) shows rock-salt SnTe reflections in all three films ((200), (220), (222), (422) against the JCPDS 08-0487 sticks) plus the Al2O3 substrate lines. The 100 °C panel also shows weak peaks labelled Bi2Te3 (006), (101), (015), (0015); the (101) and (015) labels sit near 23 and 27 deg. A symmetric ω–2θ scan records only planes parallel to the surface, so randomly oriented or amorphous minority phases are not excluded. The paper's own EDS result for the 100 °C film is Te:Sn about 2:1 (A-08), yet no Te-bearing secondary phase is mentioned.

**Literature.** None opened for this point. The positions of trigonal Te reflections near 23.0 and 27.5 deg are recalled, not opened, and are not used as a basis.

**Alternatives.** Amorphous Te or oxide, or randomly oriented grains, would be invisible in this geometry. The labelled Bi2Te3 (101) and (015) reflections of an epitaxial buffer are themselves unexpected for a c-oriented layer; the paper does not discuss them.

**Standard practice.** Phase purity is normally supported by a symmetric and an asymmetric or grazing scan and a second method (P-12, P-30).

**Strongest reading.** All three films show rock-salt SnTe reflections and no other phase peaks beyond the buffer and substrate, in a symmetric out-of-plane scan.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), p. 5; paper: EDS statement p. 5
- **Would settle it:** a grazing-incidence or asymmetric XRD scan of the 100 °C film, and Raman or XPS evidence on elemental Te
- **Summary:** SnTe peaks indexed; "phase-pure" is not shown by an out-of-plane scan alone

### A-04: Texture and crystallinity increase with anneal temperature

**Claim (verbatim).** "The films annealed at lower temperatures exhibit multiple diffraction peaks corresponding to different crystallographic orientations, whereas the intensity of the (111) reflection increases progressively with annealing temperature, indicating the development of a stronger (111) preferred orientation. Simultaneously, the diffraction peaks become sharper and more intense, suggesting improved crystallinity." (Sec. III, p. 5)

**Internal evidence.** Read from the 500 dpi crop of Fig. 1(b). 200 °C: the only SnTe reflection is (222), narrow. 100 °C: (222) is the dominant SnTe line and is clearly broader than in the 200 °C panel (by eye about twice as wide); (200) and (220) are barely above the noise. 150 °C: (200), (220), (222) and (422) are all present, and the (222) line is the weakest of the three films. So the (222) intensity is not progressive (100 °C stronger than 150 °C), and the "multiple orientations" belong to the 150 °C film, not to the lowest-annealed film. No peak width, area, rocking curve, thickness normalisation or intensity normalisation is given, and the panels are offset ("arb. units"). The text also says "(111) reflection" while the figure shows (222); that is the same family and the (111) line is nearly extinct for Sn and Te (similar scattering factors), so this is only a naming point.

**Literature.** Assaf et al. (C-001) use a reciprocal-space map and a φ-scan to document crystalline quality.

**Alternatives.** Differences in scattering volume (thickness change with Te loss), alignment or unnormalised counting time could produce the intensity ordering.

**Standard practice.** FWHM and integrated intensity of (222) per film, normalised, and a rocking curve (P-3, P-20, P-30).

**Strongest reading.** The 200 °C film is the only one with exclusively (111)-type out-of-plane texture, and its (222) line is narrower than that of the 100 °C film. A monotonic progression of orientation or intensity with annealing temperature is not shown; the 150 °C film is the most mixed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), p. 5; C-001
- **Would settle it:** (222) FWHM, integrated intensity and rocking-curve width for all three films and an as-deposited film, on one scale
- **Summary:** 200 °C film is purely (111) and sharpest, but the stated progression fails at 150 °C

### A-05: Epitaxial alignment

**Claim (verbatim).** "enhanced epitaxial alignment along the [111] direction in films annealed at elevated temperatures" (Abstract)

**Internal evidence.** Only out-of-plane ω–2θ scans are shown, which establish out-of-plane (111) texture. Epitaxy needs in-plane registry with the buffer and substrate, shown by a φ-scan or pole figure; a rocking curve would show mosaic spread. None is given. The body text says "textured", the introduction says "epitaxial".

**Literature.** Assaf et al. (C-001) establish epitaxy by a φ-scan of the {022} family and a reciprocal-space map.

**Alternatives.** A fibre texture on a hexagonal buffer with random in-plane rotation gives the same ω–2θ pattern. A film deposited at room temperature and annealed at 200 °C or less is a plausible candidate for that.

**Standard practice.** Epitaxial claims carry in-plane diffraction (P-30).

**Strongest reading.** The 200 °C film has a (111) out-of-plane texture; epitaxy is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b), p. 5; C-001
- **Would settle it:** a φ-scan of a {220} family reflection and the (222) rocking curve
- **Summary:** only out-of-plane texture shown; in-plane alignment is not

### A-06: Raman identification

**Claim (verbatim).** "The peaks at 91cm-1 and 139 cm⁻¹ are attributed to the SnTe related transverse optical (TO) vibrations ... These results are consistent with the previously published works on SnTe films." (Sec. III, p. 5)

**Internal evidence.** Fig. 1(c) shows modes at 91, 119.3 and 139.2 cm-1 and a shoulder at 77 cm-1; the three films give nearly the same line shape, although the paper reports Te:Sn of about 2:1 for one film and 1:1 for the other two (A-08).

**Literature.** Two opened sources report modes of elemental trigonal Te: 92 (E1 TO), 121 (A1) and 143 (E2) cm-1 [C-007], and about 120 (A1) and 140 (E2) cm-1 [C-008]. The three "SnTe" lines sit within 1 to 4 cm-1 of these. The SnTe sources [38] to [41] could not be opened, so the claim that the positions match those works is not checked.

**Alternatives.** Elemental Te (the target is "SnTe2.2", and the 100 °C film is said to be Te-rich) or Te segregation gives the same three lines; nothing in the paper excludes it.

**Standard practice.** A Raman assignment that is used as phase evidence needs a reference spectrum of the competing phase (P-29).

**Strongest reading.** The films show three Raman modes at positions quoted in the literature for SnTe and equally for elemental Te; the spectra cannot tell the two apart.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c), p. 5; C-007; C-008
- **Would settle it:** the Raman spectrum of an elemental Te film made from the same target, and a mapped or polarised measurement
- **Summary:** mode positions fit SnTe and also elemental Te

### A-07: XPS shows a well-formed compound

**Check.** The spectra (Fig. S1) were not supplied, so the claim cannot be checked against data. The quoted binding energies (Sn 3d5/2 485.5 eV, Te 3d5/2 571.44 eV, spin-orbit splittings 8.3 and 10.45 eV) are internally plausible. The inference from a shift of 0.6 eV in Sn to a compound "rather than a mixture" rests on a charge reference and surface condition that are not stated in the main text, and on no discussion of oxide components.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: reference [42] and p. 5 (Fig. S1 not supplied)
- **Would settle it:** Fig. S1 with the C 1s reference, oxide components and surface preparation
- **Summary:** spectra are in the missing supplement

### A-08: Composition by EDS

**Claim (verbatim).** "SEM-EDS measurements (Fig.S2 of the Supplemental Material [42]) show that the 200 °C and 150 °C annealed samples have a Sn:Te ratio close to 1:1, whereas the 100 °C film is Te-rich, with a Te:Sn ratio of approximately 2:1." (Sec. III, p. 5)

**Internal evidence.** The data are in Fig. S2, not supplied. Without seeing them, the main text allows three checks. (1) Sampling depth: the Kanaya-Okayama range of 15 kV electrons in SnTe is about 1.5 µm (computed, density 6.45 g/cm3, mean Z 51), against a stack of 50 nm SnTe plus 10 nm Bi2Te3 on sapphire. The signal therefore contains the whole film, the buffer and the substrate. (2) The buffer's Te: 10 nm of Bi2Te3 holds about 1.8 x 10^16 Te/cm2, against 8.0 x 10^16 Sn/cm2 in 50 nm SnTe (bulk densities, nominal thicknesses). A stoichiometric film would therefore read Te:Sn of about 1.2:1 if the buffer is not subtracted; neither "1:1" nor "2:1" can be taken at face value without that correction, and no uncertainty is given. (3) Against the Hall data (calculation): n = 5.5 x 10^20 cm-3 at two holes per vacancy and 1.59 x 10^22 SnTe units per cm3 corresponds to about 1.7 % Sn vacancies, whereas Te:Sn = 2:1 corresponds to a third of the cation sites occupied by Te instead of Sn (fixed number of sites) or, with a full Te sublattice, half of the Sn sites empty; both are far from 1.7 %, and either is incompatible with the single rock-salt phase of A-03 unless the excess Te sits in an unseen phase.

**Literature.** Assaf et al. (C-001) grew SnTe on the Te-rich side and obtained p of 8 x 10^18 to 10^21 cm-3 with the Hall values in the vacancy range.

**Alternatives.** Buffer and substrate signal; surface Te or Te oxide; a Te-rich secondary phase.

**Standard practice.** EDS on films much thinner than the electron range needs lower voltage, a thickness-matched standard or a model, an uncertainty, and a second method such as RBS or depth-profiled XPS (P-28).

**Strongest reading.** None can be stated without Fig. S2.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: reference [42] and p. 5 (Fig. S2 not supplied); C-001
- **Would settle it:** Fig. S2 with spectra, voltage, spot size, quantification and uncertainty, and the Bi and Al signals, or RBS of the three films
- **Summary:** data are in the missing supplement; sampling depth and the buffer's Te make a 2:1 reading hard to interpret

### A-09: Sn vacancies as the origin of the carrier density

**Claim (verbatim).** "The higher carrier density and lower resistivity seen in films annealed at 100 oC are suggestive of Sn vacancies which act as native acceptor defects" (Abstract)

**Internal evidence.** The 100 °C film has the highest hole density (5.5 x 10^20 cm-3) and the lowest resistivity (Fig. 2a, 2e), and a Te-rich composition by EDS. The density falls to 3.6 and 3.0 x 10^20 cm-3 for 150 and 200 °C. In the vacancy picture these are about 1.7 %, 1.1 % and 0.9 % Sn vacancies (calculation), a small change. The "suggestive" wording is hedged, and the direction (more Te-rich, more holes) is the usual one.

**Literature.** Assaf et al. (C-001): "Binary SnTe is known to exhibit heavy p-type conductivity as a result of Sn vacancies and Te substituting for Sn". The paper's own citation [47] states that SnTe is p-type but does not discuss vacancies (C-010).

**Alternatives.** Te antisites, a conducting buffer layer, thickness change on annealing. None is excluded.

**Standard practice.** Hedged inference from composition and transport is common.

**Strongest reading.** The trend of hole density with anneal temperature is of the direction expected for Sn vacancies; the quantitative link to the EDS values is not consistent (see A-08).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), 2(e), p. 6; C-001; C-010
- **Would settle it:** a composition measurement independent of EDS, such as RBS
- **Summary:** direction plausible and hedged; quantity not tied to the EDS values

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04, A-08
- Registry changes made in this phase: none
