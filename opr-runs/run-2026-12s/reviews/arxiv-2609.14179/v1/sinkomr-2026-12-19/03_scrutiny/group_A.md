# Group A: Static properties of the 2.35 THz mode (Fig. 1)

Citation ids used in this group: C-001 (Zalewski et al., arXiv:2607.08519, full text), C-002 (Luo et al. 2023, arXiv:2306.03852, full text), C-008 (Schaack 1975/76 records, metadata only), C-007 (ref 40 record), C-004 (Merlin, arXiv:2404.19593).

### A-01: A field-split Raman pair at 2.35 THz

**Claim (verbatim).** "we experimentally observed a pair of Raman-active phonon modes with unusual magnetic moments at a low frequency of 2.35 THz in CeF3 crystals" (p. 3; Fig. 1A, 1B)

**Internal evidence.** Fig. 1A shows an E(1)g line near 2.35 THz in two circular channels at 7 T, 11 K, with different intensities (≈0.88 and ≈0.64 of full scale). Fig. 1B shows its peak position against B: the two channels move apart linearly, to 2.3549 ± 0.0013 THz and 2.3482 ± 0.0010 THz at 7 T (±0.0003 reading), a splitting of 0.0067 ± 0.0016 THz. The splitting is about four times its error and is roughly linear in B, so the field dependence is real at the 11 K, 7 T condition. Table S1 (DFPT) is not supplied, but the observation does not need it.

**Literature.** Phonon Zeeman splitting of Eg modes in CeF3 was reported in the 1970s (C-008 records, and the description in C-001 supplement, which says that early Raman work found Eg phonons split in a field). A separate treatment by Merlin (C-004) puts the large field dependence of phonon frequencies in rare-earth compounds such as CeF3 down to electron-mediated coupling.

**Alternatives.** An electronic (crystal-field) Raman line would also split in a field. The mode lies at 78 cm-1, while the lowest crystal-field transitions are at ≈140 and ≈290 cm-1 (C-001, full text), so the line is not a crystal-field transition. See A-04.

**Standard practice.** Raman peak positions with error bars at 8 field values, two sample batches for the temperature series (Fig. 4A). Adequate for the claim (P-20 partly met: the samples behind Fig. 1B are not named).

**Strongest reading.** A degenerate Raman mode at 2.35 THz splits by about 0.007 THz at 7 T, 11 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1A, 1B
- **Summary:** Fig. 1B shows a field-linear splitting of ≈0.0067 THz at 7 T, well outside its error bars.

### A-02: Moment of 0.07, much larger than nuclear

**Claim (verbatim).** "The magnetic moment at 11 K is 0.07 ... still much larger than expected from nuclear rotation alone" (p. 3; Fig. 1B)

**Internal evidence.** The unit symbol was lost in the text extraction; read from the page it is the Bohr magneton. The splitting read from Fig. 1B at 7 T is 0.0067 ± 0.0016 THz. One Bohr magneton corresponds to 13.996 GHz/T, so μB·B/h = 0.0980 THz at 7 T. A moment μ gives: if the splitting is μB/h, μ = 0.0067/0.0980 = 0.068 (the paper's 0.07); if the splitting is 2μB/h, the usual Zeeman convention for two states at ∓μB, μ = 0.034. The paper does not state which convention it uses, so the number could be a factor of 2 off in another reader's hands. The 25% uncertainty of the splitting (0.0016/0.0067) is also not carried to the moment, and the value holds only for 11 K and 7 T (Fig. 4A shows the splitting at 7 T falls to ≈0 by 50–80 K). "Much larger than expected from nuclear rotation alone": the nuclear magneton is 5.4 × 10^-4 μB, so both 0.034 and 0.07 are two orders larger.

**Literature.** Ref 42 (Juraschek and Spaldin) gives phonon moments of order the nuclear magneton for ionic circular motion; not opened in this run (record only).

**Alternatives.** None for the number; the difference is definition.

**Standard practice.** A moment is normally stated with its definition and uncertainty (P-3, P-28).

**Strongest reading.** A phonon moment of 0.034–0.07 μB (depending on the definition of splitting), ±25%, at 11 K and 7 T, two orders of magnitude above a nuclear-rotation estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1B; p. 3
- **Would settle it:** state the definition of the moment (splitting = μB/h or 2μB/h) and give the uncertainty.
- **Summary:** the value is 0.068 or 0.034 depending on an undeclared convention, with ±25% uncertainty not stated.

### A-03: Elastic scattering lifetime above 6 ps

**Claim (verbatim).** "the elastic scattering lifetime of the phonon is more than 6 ps, 10 times longer than the IR-active mode associated with strong chiral phonon-induced magnetization" (p. 3; Fig. 1A)

**Internal evidence.** The line in Fig. 1A has a width of about 0.03–0.04 THz. For a Lorentzian, τ = 1/(π Δν) gives 8–11 ps for 0.04–0.03 THz, and 6 ps corresponds to 0.053 THz, so "more than 6 ps" is consistent with the plotted width and is a lower bound because the line is near the instrumental width, as the paper says. The deconvolution is not shown.

**Literature.** Ref 8 (C-002, full text): the IR-active phonon lifetime is 0.6 ps at 10 K ("the phonon lifetime decreases from 0.6 ps at 10 K to 0.1 ps at 150 K"), so the ratio is 10.

**Alternatives.** Instrument broadening would only lengthen the true lifetime (the claim is a lower bound).

**Standard practice.** A resolution function and deconvolution should be stated (P-9). Gap, minor.

**Strongest reading.** Coherence lifetime ≥ 6 ps at 11 K, ten times that of the IR mode of ref 8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1A; C-002
- **Summary:** a width of ≈0.03–0.04 THz gives ≥ 6 ps, and ref 8 reports 0.6 ps for its IR mode.

### A-04: Mode assigned to the lattice

**Check.** The line at 78 cm-1 is far from the crystal-field transitions at ≈140 and ≈290 cm-1 reported for CeF3 (C-001, full text). The paper also points to a DFPT frequency (Table S1, not supplied) and to the LaF3 Raman spectrum (ref 40, record only, not opened). The logic that a mode seen in LaF3, which has no 4f electrons, is a lattice mode is sound. The mode's magnetic splitting is electronic in origin (the paper's own D-01), but this claim concerns the existence of the lattice mode.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the mode is far from any crystal-field level in C-001, and the LaF3 comparison is sound, but Table S1 and ref 40 were not opened.

### A-05: Shear displacement from DFPT

**Check.** Fig. 1C is a schematic, not a computed eigenvector, and the evidence (Fig. S2) is not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** Fig. S2 and the DFPT eigenvector in the supplement.
- **Summary:** the eigenvector is only in Fig. S2, which was not supplied.

### A-06: Why the lifetime is long

**Claim (verbatim).** "Such motion has unusually low frequencies compared with typical optical phonons, thereby limiting the phase space for three-phonon scattering to acoustic phonons and extending the lifetime" (p. 3)

**Internal evidence.** Asserted. No phonon-decay calculation or temperature-dependent lifetime is shown. At 2.35 THz an optical phonon can still decay into two acoustic phonons near 1.2 THz, and the paper gives no phonon dispersion to show how limited the phase space is.

**Literature.** Cited: ref 43 (ZnO, long-lived optical phonons) and ref 44 (cubic BAs), which concern different crystals; ref 44's record carries a publisher correction (C-013, metadata only, content not opened). Neither was opened for this statement.

**Alternatives.** Lifetime set by defects, isotope disorder or extrinsic scattering is not discussed.

**Standard practice.** Such an explanation is normally backed by a calculated three-phonon scattering rate or its measured temperature dependence (P-27).

**Strongest reading.** A hypothesis consistent with a low-frequency shear mode.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, no calculation or data
- **Would settle it:** anharmonic phonon-decay calculation and the measured τph against temperature.
- **Summary:** the mechanism is asserted with references to other crystals; no calculation or data are given.

### A-07: Early CeF3 phonon Zeeman effect

**Check.** The 1975–77 Schaack records exist (C-008: Solid State Commun. 1975, J. Phys. C 1976, Physica B+C 1977, record only). C-001 (full text) independently says early Raman measurements "revealed that doubly degenerate Eg phonons split in an applied magnetic field" in CeF3. "Anomalously large" is the paper's wording and was not checked in the originals.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** C-001 confirms 1970s Raman observation of field-split Eg phonons in CeF3; originals not opened.

### A-08: Mode "previously been overlooked in the literature"

**Claim (verbatim).** "the magnetization arises in a low-frequency Raman mode at 2.35 THz that has previously been overlooked in the literature" (p. 2)

**Internal evidence.** The paper says the same mode is verified in the LaF3 Raman spectrum (ref 40) and in its own DFPT, so the line itself is not new. Its Zeeman splitting is cited to ref 41 ("The mode exhibits discernible Zeeman splitting, albeit much smaller than other Eg modes (Fig. 1B) (41)"), which may or may not report this mode.

**Literature.** C-001 says early Raman work studied Eg phonon splitting in CeF3; which modes were listed was not checked. Ref 41 (record only) and ref 40 (record only) were not opened.

**Alternatives.** The mode could have been known as a Raman line but not as a driven or magnetized one; that narrower reading is consistent with the paper.

**Standard practice.** A statement that something was overlooked needs a check of the specific earlier lists.

**Strongest reading.** The paper is the first, as far as it shows, to drive this mode and measure a spin response; the mode itself is known.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3 (LaF3 comparison, ref 41); C-001
- **Would settle it:** the mode lists in Schaack (refs 23, 24) and Gerlinger and Schaack (ref 41).
- **Summary:** the mode is known as a Raman line, so only its use here as the driven magnetic mode can be new.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-03
- Registry changes made in this phase: none
