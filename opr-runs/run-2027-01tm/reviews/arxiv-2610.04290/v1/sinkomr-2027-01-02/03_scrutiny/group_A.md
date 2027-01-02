# Scrutiny, group A: Structure and zero-field resistivity

### A-01: Space group

**Claim (verbatim).** "LaTSb2 (T = Cu, Ag) samples crystallize in a simple tetragonal ZrCuSi2 -type structure (P4/mmmm space group)" (Sec. I, p. 1)

**Internal evidence.** The text gives Wyckoff positions 2a, 2b and 2c and lists two inequivalent Sb sites. Those labels and the Table I distances (recomputed: Sb2-Ag 2.81 Å, Sb2-Cu 2.63 Å, La-Sb1 3.44 Å, La-Sb2 3.27 Å) are those of the ZrCuSi2 type in P4/nmm.

**Literature.** Akiba and Kobayashi give P4/nmm, No. 129, for these compounds [C-001].

**Alternatives.** A typographical error is the only reading; the calculations evidently used the right structure.

**Standard practice.** Quote the space group as tabulated (P-6).

**Strongest reading.** The compounds take the ZrCuSi2 type, space group P4/nmm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table I; C-001
- **Would settle it:** Correct the symbol to P4/nmm (No. 129).
- **Summary:** The symbol should be P4/nmm; P4/mmmm is not a space group.

### A-02: Metallic temperature coefficient

**Check.** Fig. 2(a) shows monotonic metallic ρ(T) for both crystals, about 44 and 51 µΩ cm at 300 K falling to about 1 and 4 µΩ cm; the Ag hump near 200 K does not reverse the sign of dρ/dT (Fig. 2(a′)).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract, Sec. IV A, Fig. 2(a)
- **Summary:** Fig. 2(a) shows resistivity falling on cooling for both crystals.

### A-03: CDW anomalies in the Ag compound only

**Claim (verbatim).** "signatures of charge density wave (CDW) ordering is observed only for T = Ag compound" (Sec. I, p. 3; Sec. IV A, Fig. 2(a′))

**Internal evidence.** Fig. 2(a′) shows a sharp downturn with onset near 210 K and minimum near 205 K, a weaker dip near 182 K and a small step near 155-160 K for LaAgSb2; the LaCuSb2 trace is smooth from 140 to 230 K.

**Literature.** The transition temperatures agree with the cited scattering and pressure work as the paper reports it; Akiba's later work gives about 210 K for the upper transition [C-002] and no transition for LaCuSb2 [C-001].

**Alternatives.** A contact or thermal-lag artefact would be expected in both runs; the Cu trace excludes that.

**Standard practice.** Resistivity derivative is the usual transport signature (P-6).

**Strongest reading.** As written, for the resistivity data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** dρ/dT shows a sharp anomaly near 207 K for Ag and nothing for Cu.

### A-04: Fitted exponents

**Claim (verbatim).** "the value of n obtained is 2.65(2) and 2.46(2) in the case of LaCuSb2 and LaAgSb2" (Sec. IV A, Figs. 2(b), 2(c))

**Internal evidence.** The text states 2-30 K. The vertical marker and the departure of the fit curve from the data sit at 30 K for Cu (Fig. 2c) but at 50 K for Ag (Fig. 2b), so the two exponents appear to come from different windows. The fit ranges are not stated beside the values.

**Literature.** Akiba et al. fit 2.5-35 K and find n between about 2.65 and 2.82 under pressure [C-002].

**Alternatives.** In a crossover regime the effective exponent varies with the window, so the difference 2.65 vs 2.46 may be partly the window.

**Standard practice.** State the window and show n against it (P-11).

**Strongest reading.** Both crystals follow an effective power law with n near 2.5 over their low-temperature fit windows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b), 2(c); C-002
- **Would settle it:** n against the upper fit limit (e.g. 15 to 50 K) for both compounds, with residuals.
- **Summary:** Values depend on an unstated, unequal fit window; quoted errors are fit errors only.

### A-05: Deviation from Fermi-liquid behaviour

**Claim (verbatim).** "both the compounds are not following the Fermi-liquid theory at low temperatures" (Sec. IV A, p. 4; Abstract; Sec. V)

**Internal evidence.** The sole evidence is an exponent different from 2 in ρ0 + AT^n. The full ρ(T) curves of Fig. 2(a) go from nearly flat at low T to nearly linear at high T, the shape of phonon scattering added to an impurity term.

**Literature.** Bloch-Grüneisen theory gives a phonon term falling as T^5 well below the Debye temperature in three dimensions and no single power law in the crossover to linear behaviour [C-011]. Effective exponents between 2 and 5 are therefore expected from a Fermi liquid with electron-electron (T²) and electron-phonon scattering.

**Alternatives.** Electron-phonon scattering (T^5 asymptote) added to a T² term; interband phonon scattering. Nothing in the paper excludes either; phonons are not discussed in the analysis.

**Standard practice.** A non-Fermi-liquid claim needs the phonon contribution separated, or an exponent below 2 persisting to low T (P-8).

**Strongest reading.** The resistivity of both compounds is not described by ρ0 + AT² alone over the fitted windows. This does not show a breakdown of Fermi-liquid theory.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2(b), 2(c); C-011
- **Would settle it:** A fit to ρ0 + AT^2 + Bloch-Grüneisen term over 2-300 K; or ρ below 2 K in a field that removes superconductivity.
- **Summary:** n > 2 is what electron-phonon scattering gives in a Fermi liquid; only departure from pure T² is shown.

### A-06: Agreement with pressure studies

**Claim (verbatim).** "The obtained value of n > 2 is in line with the pressure-dependent studies carried out on LaAgSb2 , where the value for exponent n ∼ 2.8 is reported at ambient pressure" (Sec. IV A, p. 4)

**Internal evidence.** The paper's own ambient fit gives 2.46, below the 2.8 it quotes.

**Literature.** In the preprint of Akiba et al., Fig. 3(e) plots n against pressure from about 1.6 to 7 GPa; values near 2.8 occur above 4 GPa and no ambient point is plotted [C-002]. The published version was not opened, so it may differ.

**Alternatives.** The authors may have taken a value from elsewhere in the published version.

**Standard practice.** Quote literature values at their stated conditions (P-7).

**Strongest reading.** Exponents above 2 have been reported for LaAgSb2 under pressure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Locate the ambient-pressure exponent in the published version of [6], or cite n at the pressure where it was measured.
- **Summary:** The preprint of [6] shows n of 2.65-2.82 from about 1.6 GPa up, not an ambient value of 2.8.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
