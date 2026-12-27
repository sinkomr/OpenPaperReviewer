# Group C: Strain modelling and indentation interpretation

### C-01: Coefficient range at 10 K

**Claim (verbatim).** "Prior measurements of biaxially strained WSe₂ at 10K report A exciton energy shifts around -63 to -120 meV/% strain16,17." (p. 4)

**Internal evidence.** Imported.

**Literature.** Ref. 17 reports −120 ± 3 meV/% for 1L-WSe₂ under compressive biaxial strain at cooling to 10 K [C-002]. Ref. 16 reports −63 meV/% for WSe₂ on polypropylene strained by heating, near room temperature, not at 10 K [C-001].

**Alternatives.** Not applicable.

**Standard practice.** State the conditions of each value.

**Strongest reading.** Both values exist; only the −120 meV/% is a 10 K measurement, and it is compressive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** correcting the stated temperature and saying which value applies to which sign of strain.
- **Summary:** The −63 meV/% value was not measured at 10 K.

### C-02: Full-adhesion model predicts −10 to 40 %

**Claim (verbatim).** "modelling our sample as a monolayer adhered to the deformed PMMA layer experiencing biaxial strain (Supporting Information Section 7) predicts unphysical strains ranging from -10 to 40%" (p. 4)

**Internal evidence.** Fig. S6B shows that range. Eqs. 1–4 are the standard in-plane equilibrium of a plate with prescribed height; Eq. 4 is consistent with Eqs. 1–3. Boundary conditions and solver are not given. The plotted quantity is the trace ε_xx + ε_yy, not an equal biaxial strain.

**Literature.** Method follows ref. 15 [C-003].

**Alternatives.** Not applicable (model output).

**Standard practice.** Solver, boundary conditions, grid and code (P-2). Linear elasticity at 40 % is outside its validity, which the word "unphysical" covers.

**Strongest reading.** As written: the full-adhesion assumption leads to impossible strains.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. S6B and used only to reject full adhesion.

### C-03: Converting strain to energy with −63 meV/%

**Claim (verbatim).** "The A exciton energy corresponding to modelled strain levels can be estimated as -63 meV/percent for tensile strain" (SI 7a; applied to ε_tot = ε_xx + ε_yy)

**Internal evidence.** SI p. 25 defines the total strain as ε_xx + ε_yy and the maps and Fig. 5F are labelled ε_tot. The main text (p. 4) gives the range −63 to −120 meV/% for biaxially strained WSe₂ (refs. 16, 17).

**Literature.** Ref. 16 defines the −63 meV/% per percent of biaxial strain, the expansion of the substrate in each in-plane direction, measured near room temperature [C-001]; taken at face value that is about −32 meV per percent of ε_xx + ε_yy. Ref. 17's 10 K value, −120 meV/% of compressive biaxial strain [C-002], is about −60 meV per percent of ε_xx + ε_yy, close to the number used. Ref. 15 applies 63 meV/% to ε_tot, the convention followed here [C-003].

**Alternatives.** The authors' code might use the mean, (ε_xx+ε_yy)/2; the text and labels say the sum.

**Standard practice.** Match the coefficient to the strain measure and temperature (P-26).

**Strongest reading.** About −63 meV per percent of strain trace is a usable estimate at low temperature if the compressive 10 K value also holds in tension. It does not follow from the cited polypropylene measurement, which would give about half. Measured temperature favours the number used, so the curves of Figs. 5G and S6 may well be about right.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; paper: p. 4, SI 7a
- **Would settle it:** stating the coefficient per unit of strain trace and the measurement it comes from.
- **Summary:** The cited source gives half this value per unit trace; the paper's 10 K coefficient roughly restores it.

### C-04: Compressive strain near the rim

**Claim (verbatim).** "This smooth blue shift is consistently observed across the measured indents, suggesting compressive rather than tensile strain dominates in such regions." (p. 4)

**Internal evidence.** A blueshift is what compression gives [C-002]. No independent strain measure. The blueshift extends about 2 µm into flat terrain (Fig. 2D), where the proposed pile-up (rim about 0.5 µm wide) has no visible height change. The paper's own strain model predicts tensile strain and a redshift at these positions (Fig. S6C).

**Literature.** Ref. 17 confirms the sign for compressive biaxial strain [C-002].

**Alternatives.** (i) Change of dielectric screening or contact with PMMA near the indent; (ii) doping or charge redistribution; (iii) relaxation of a built-in tensile strain from transfer once the film is cut; (iv) laser heating or disorder. None is tested; (iii) is a strain change but not compression.

**Standard practice.** Raman mapping or a linewidth and oscillator-strength analysis to separate strain from dielectric effects (P-8).

**Strongest reading.** The blueshift is consistent with net compression (about 0.2–0.4 % per in-plane direction if it is all strain).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2D, S6C; C-002
- **Would settle it:** co-located Raman (mode shifts) around one indent.
- **Summary:** Compression is one consistent reading of the blueshift; other causes are not excluded.

### C-05: Adhesion and tearing drive the blueshift

**Claim (verbatim).** "Adhesion and tearing during plastic deformation drive a compressive exciton blueshift" (abstract)

**Internal evidence.** Fig. 4 is a schematic. Adhesion is not varied or measured; no intact-versus-torn comparison is made.

**Literature.** Ref. 34 shows that tearing relaxes indentation strain [C-005]; it does not report a compressive blueshift from it.

**Alternatives.** As under C-04.

**Standard practice.** A control varying adhesion (rigid or low-adhesion substrate) or indents with and without tears (P-8, P-13).

**Strongest reading.** A blueshift appears around the rim of plastically deformed PMMA, consistent with compression of an adhered layer; the drivers are a proposed mechanism.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4
- **Would settle it:** the same measurement on indents verified intact and verified torn.
- **Summary:** The mechanism is schematic; neither adhesion nor tearing is varied.

### C-06: Missing resonance means tearing

**Claim (verbatim).** "We attribute the lack of resolvable absorption peaks near the edge of the indentation crater, where the s-SNOM signal drops off sharply, to material tearing." (p. 4)

**Internal evidence.** B-01 shows no feature in a window of about 35 meV. The paper's own model predicts shifts of hundreds of meV there (SI p. 26), so an intact, highly strained layer would also show no feature. Steep slopes also suppress and distort the near-field signal (Fig. S3). Fig. S7 is weak (B-07). Fig. S6C plots data points inside the crater, at about 1.65–1.77 eV, which the text says could not be extracted; their status is unexplained.

**Literature.** Tearing of such indents is documented on other samples, and it depends on tip and force: ref. 34 also reports intact indents [C-005]; [C-006] on SiO₂.

**Alternatives.** Resonance outside the window; loss of signal on slopes; delamination; trion or defect dominated response. None excluded.

**Standard practice.** A wider tuning range or far-field spectra over it, or structural imaging (P-27).

**Strongest reading.** Tearing is a plausible explanation; the absence of a resonance does not by itself select it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, SI pp. 25–26, Fig. S3; C-005
- **Would settle it:** SEM of the measured indents, or spectra over several hundred meV at the crater.
- **Summary:** A shift out of the scanned window would look the same as tearing.

### C-07: Far-field maps over a larger window

**Claim (verbatim).** "This is consistent with … the abrupt disappearance of the exciton resonance at the indentation edges, and with far-field maps (Figure S4) taken over a larger energy window." (p. 4)

**Internal evidence.** Fig. S4 shows only fitted centre energy on a 1.730–1.750 eV colour scale, narrower than the near-field window. No spectra, window or crater-resolved result is shown, and the 2 µm spot cannot resolve a crater.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Show the spectra (P-18).

**Strongest reading.** White-light spectra may cover more energy, but nothing shown bears on tearing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Would settle it:** far-field spectra over the full window at indent positions.
- **Summary:** Fig. S4 shows no larger window and cannot resolve the crater.

### C-08: Strain over ten times smaller than inferred

**Claim (verbatim).** "Comparing the strain model results to the experimentally observed energy shifts shows that the nano-indentation strain is over an order of magnitude smaller than previously inferred" (abstract)

**Internal evidence.** No measured strain value is ever quoted. From the figures, 23 meV corresponds to 0.19–0.37 % (at 120 or 63 meV/%) if all strain. The large model strains (10–40 %) are in the crater, where no resonance was measured. Where data exist, at 2.0 µm in Fig. S6C, the model gives a shift of about −30 meV and the data about +15 meV: opposite sign, magnitudes within a small factor. The model curve depends on which coefficient and strain measure are used, by up to a factor of about two (C-03).

**Literature.** Ref. 15's −2 to 4 % is on a different sample [C-003]; against 0.2–0.4 % the ratio is about 5–20 and compares different places and substrates.

**Alternatives.** Large strain persisting in the unmeasured crater (C-06).

**Standard practice.** Compare measured and modelled strain at the same positions, with uncertainties (P-17, P-27).

**Strongest reading.** Where a resonance is resolved, shifts imply sub-percent strain, far below what a full-adhesion topography model gives for the crater; the strain in the crater is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: Fig. S6C, p. 4; C-001
- **Would settle it:** a measurement of strain where the model predicts it to be large.
- **Summary:** The high-strain region that drives the comparison has no measurement.

### C-09: Tear-limited strain captured

**Claim (verbatim).** "our near-field spectral maps instead capture the reduced, tear-limited strain actually present in these samples." (p. 4; abstract: "due to puncturing of the fragile monolayer")

**Internal evidence.** Rests on C-06 and C-08. The maps do not show which indents are torn, and do not report strain where the layer would be torn.

**Literature.** Refs. 34 and 37 support that indentation can tear monolayers [C-005] [C-006].

**Alternatives.** Slip or poor strain transfer from PMMA; out-of-window shifts.

**Standard practice.** Structural confirmation on the same indents (P-13).

**Strongest reading.** Puncturing is a likely contributor to reduced strain in indented monolayers; these maps do not demonstrate it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06, C-08
- **Basis:** paper: Figs. S6, S7; C-005
- **Would settle it:** correlated SEM and near-field data on the same indents.
- **Summary:** Attribution to puncturing is plausible but not demonstrated on the measured indents.

### C-10: Rim displacement is the likely source

**Claim (verbatim).** "This feature indicates the surface displacement of the rim is likely the dominant source of compressive strain as the blue shift maps to the rim formed around each nano-indentation crater." (p. 5)

**Internal evidence.** Fig. 3D arc coincides with the rim (B-06). "Each" crater: one is mapped in 2D. Fig. 2 shows the rise starting well outside the rim.

**Literature.** None.

**Alternatives.** Slope-related fit bias and screening changes also follow the rim.

**Standard practice.** As C-04 (P-8).

**Strongest reading.** The largest blueshift sits on the raised rim; the hedged mechanism is a hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2D, 3D
- **Would settle it:** Raman mapping of the rim.
- **Summary:** Spatial coincidence is shown; the mechanism is a hypothesis.

## Group C summary

- Verdicts: 1 Supported, 8 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06
- Registry changes made in this phase: none
