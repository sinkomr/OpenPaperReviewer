# Group D: Optical absorption (Fig. 4)

### D-01: Pure ZnO would absorb the 365 nm light in the window

**Check.** A ZnO window of 300 nm (band gap about 3.3 eV, below the 3.40 eV of the 365 nm line) is expected to absorb most of the 365 nm light, so the quoted 81 % is plausible, and the paper uses it correctly to exclude pure ZnO since equal photocurrents at both wavelengths are measured (Fig. 1b). The optical constants come from ellipsometry data of Ref. [24], whose record I could not open (DataCite DOI that doi.org redirects to a NIMS repository page, blocked in this run; C-010), and from the authors' own transfer-matrix code [23]; I did not recompute the stack.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plausible transfer-matrix result consistent with the measured equal photocurrents; optical constants not opened.

### D-02: Se absorbs 55 to 72 % of 365 nm and about 68 % of 455 nm; ratio of photocurrents 0.98

**Check.** The ratio of absorptions, 0.81 to 1.06, brackets the measured 600/611 = 0.98 (B-01). The range is wide because the Mg fraction of the sputtered layer is unknown ("bracketed", p. 3), and the agreement presumes equal internal quantum efficiency at both wavelengths, which the SCAPS model of S5 itself finds to require tuning of the window doping. The comparison is a consistency check, not a sharp test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Calculated absorption ratio range brackets the measured 0.98; the test is weak by construction.

### D-03: Both wavelengths are absorbed within the first tens of nanometres of Se

**Check.** Recomputed from the stated absorption depths: 455 nm, 68 % x (1 - exp(-50/23)) = 0.60; 365 nm, 0.60 x (1 - exp(-50/10.5)) = 0.59 (using 60 % absorbed in Se at x = 0.26, Fig. 4b), matching "59 %". Fig. 4c shows both generation profiles decaying within about 100 nm. The statement is a model result with measured optical constants, and the high absorption coefficient of Se in the blue and ultraviolet is well established qualitatively. The layer composition (x) is unknown, so the 365 nm figure carries the 55 to 72 % bracket.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed 59 to 60 % within 50 nm from the stated depths and absorptions.

### D-04: Carrier generation within 5 nm of the interface about twice as high at 365 nm

**Check.** Recomputed with simple exponentials: 365 nm, 0.55 to 0.72 x (1 - exp(-5/10.5)) = 0.21 to 0.27 (stated 21 to 29 %); 455 nm, 0.68 x (1 - exp(-5/23)) = 0.13 (stated 13 %). The small excess over 27 % is within what interference in the layer stack would give. Ratio 1.6 to 2.2: "about twice". Supported as a model result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed 21 to 27 % and 13 % agree with the stated 21 to 29 % and 13 %.

### D-05: Photon energy itself must decide the sign in batch B

**Claim (verbatim).** "It cannot explain however the crossover of batch B between 455 and 505 nm, since 455, 505 and 530 nm light deposit nearly the same fraction of photons within 5 nm of the interface (13, 12 and 10 %), and for this batch the photon energy itself must decide the sign of the change." (Sec. 3.2, p. 7)

**Internal evidence.** The values 12 % and 10 % for 505 and 530 nm are stated but not shown (Fig. 4c plots 365 and 455 nm only). Granting them, the argument excludes one alternative, a different absorption profile, for the carrier density within 5 nm. It does not exclude other wavelength-dependent factors: (i) the photon dose or flux of each exposure of the sweep is not given, and the 5 min exposures were cumulative and in order of increasing photon energy, so wavelength and history "are not independent" (p. 5); (ii) the total absorption in Se and the carrier density throughout the layer differ between 455 and 530 nm; (iii) wavelength-independent saturation of the dark-current change would make an apparent threshold at the position of a cumulative dose. "Must decide" is stronger than an argument that removes one alternative allows. The abstract's wording "photon energy alone" and the conclusion's "photon energy and the density of carriers generated at the interface ... deciding together" (p. 15) also differ.

**Strongest reading.** The absorption profile near the interface does not differ much among 455, 505 and 530 nm; so it is not by itself the reason for the apparent threshold. A role of wavelength-dependent photon energy is consistent with the data but is not separated from dose and history.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, p. 7; Fig. 3a, p. 6; Sec. 3.2, p. 5
- **Would settle it:** the sweep of Fig. 3a repeated at equal photon dose per exposure, in random order and with a reset between exposures.
- **Summary:** Excludes the absorption-profile alternative; does not separate photon energy from dose and cumulative history.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05 (B-03), D-03 (headline)
- Registry changes made in this phase: none
