# Group B: heat capacity and transport

### B-01: γ of pristine Rh17S15

**Check.** The introduction quotes 105 mJ/mol K² from earlier work and the text cites refs. 18 and 45 for agreement; 113 is within 8% of 105. The error bar in Fig. 2h is not explained, but nothing turns on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with earlier values within 8%.

### B-02: γ reaches 312 at x = 0.67

**Claim (verbatim).** "At a doping level of x = 0.67 in Rh17-xFexS15, γ reaches 312 mJ mol-1K-2" (Abstract, p. 2; p. 8; Figs. 2g, 2h; Fig. S14g)

**Internal evidence.** The value is the T → 0 intercept of a fit made between 8 and 15 K, extrapolated through a magnetic transition at Tf = 7.0 K. The SI says the fit is made above Tf "to circumvent the influence from the spin-glass state". The data below the fit window are in the same figure. Read from Fig. S14g, C/T is 308 at 8 K, 273 at 6 K, 215 at 4 K, 178 at 3 K and 143 mJ/mol K² at 2 K (each ±7), and still falling. The measured C lies below the fitted curve, which includes γT, at every temperature below about 8 K. Electronic, lattice and magnetic terms are all positive, so C/T at 2 K is an upper bound on the electronic term there: at most about 143, less than half of 312. Refitting the digitised points with the same three terms gives about 240 to 270 (8 to 12 K), 280 to 295 (8 to 15 K) and 313 to 315 mJ/mol K² (10 to 15 K), where each range spans two digitisations. The value depends on the window by far more than the error bar in Fig. 2h.

**Literature.** Spin glasses have a magnetic specific heat linear in T at low temperature [C-007] and a broad maximum above Tf, so C/T above Tf contains spin entropy. The earlier Fe-doped study saw the same loss below 6 K and assigned it to spin-glass order [C-002].

**Alternatives.** Spin entropy of Fe: 0.67 R ln(2S+1) is 3.9 J/mol K for S = 1/2 and 9.0 for S = 2. The excess over pristine Rh17S15 between 2 and 10 K is about 1 J/mol K, so magnetism alone can supply it. The defence that γ describes the state above Tf, with a heavy liquid destroyed by freezing, is possible. It would need the magnetic entropy above Tf to be separated, and would mean that the ground state is not heavy at this level. The paper does not make that argument, and the abstract gives 312 without the condition.

**Standard practice.** Subtract a lattice reference and the magnetic term, and measure to well below Tf in several fields (P-9).

**Strongest reading.** Between 8 and 15 K, C/T of the x = 0.67 crystal is large (about 310 to 340 mJ/mol K²) and contains an unseparated magnetic part. It is not a Sommerfeld coefficient of 312.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S14g (C/T falls to about 143 at 2 K); Fig. 2g; SI caption of Fig. S14; C-002; C-007
- **Would settle it:** C(T) from 0.1 to 20 K at 0 and 9 T with a nonmagnetic lattice reference, separating the magnetic term.
- **Summary:** Measured C/T at 2 K is about 143, less than half of 312, which is an extrapolation from 8 to 15 K across the spin-glass transition.

### B-03: second only to LiV2O4

**Claim (verbatim).** "second only to the well-documented d-electron heavy-fermion material LiV2O4" (Abstract, p. 2; p. 8)

**Internal evidence.** The ranking uses γ = 312 at x = 0.67. With B-02 the electronic term is at most about 143 mJ/mol K² at 2 K. The 200 to 222 quoted for x = 0.27 to 0.48 come from fits above Tf as well.

**Literature.** Two of the paper's own references give larger d-electron values than 143 to 222: In-doped YMn2Zn20 with C/T up to 280 mJ/mol K² (ref. 8) [C-003], and Ca2-xSrxRuO4 with 255 mJ/mol-Ru K² (ref. 9, as quoted in [C-004]). The first has a caveat of its own: its authors tie that peak to a spin glass. The second does not depend on it and is enough. A later paper puts YMn2Zn20 at 200 or more [C-013]. The 420 of LiV2O4 is confirmed [C-013].

**Alternatives.** The comparison is per formula unit, and Rh17S15 has 17 transition-metal ions per formula unit against 2 for LiV2O4. Per mole of transition metal, 312 is 18 mJ/mol K², against 210 for LiV2O4, 140 for YMn2Zn20 and 255 for the ruthenate. Per volume, 312 corresponds to about 1.1 kJ/m³ K² against about 10 for LiV2O4. On either intensive measure the compound is an ordinary enhanced metal.

**Standard practice.** Compare masses, or γ per volume or per magnetic ion, when formula units differ this much (P-16).

**Strongest reading.** If the extrapolated 312 were accepted, the ranking per mole of formula unit would hold narrowly (312 against 280). With the measured low-temperature heat capacity it does not, and on any measure that does not depend on the size of the formula unit it fails even at 312.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Fig. S14g; p. 8; C-003; C-004; C-013
- **Would settle it:** The same measurement as for B-02, with values compared per volume or per transition-metal ion.
- **Summary:** The ranking rests on 312; with the measured C/T, and on any per-ion or per-volume measure, several d-electron metals in its own references are heavier.

### B-04: Fe doping enhances γ and the masses

**Claim (verbatim).** "Fe doping results in a further enhancement of both the γ and electron effective masses." (Abstract, p. 2; pp. 4, 8; Fig. 2h)

**Internal evidence.** C/T does rise with Fe. At 2 K it is 195, 211 and 190 mJ/mol K² for x = 0.27, 0.34 and 0.48 (read from the SI plots, ±5), all above the normal-state 113 of the parent. It then falls to 143 at x = 0.67. So the monotonic rise in Fig. 2h exists only in the fits made above Tf, and the 2 K values peak near x = 0.34. All four doped crystals are at or below Tf (2.7 to 7.0 K) at 2 K, so each value contains spin-glass heat capacity. For the masses, Fig. 2h is flat between x = 0 and 0.34 (28 to 30 m0) while γ almost doubles, and the later rise is carried by γ from the same fits (B-05).

**Literature.** The earlier study of Fe-doped Rh17S15 already reported a doubled fitted γ, 223 mJ/mol K² above 14 K, in a sample with spin-glass order [C-002]. A linear magnetic term is a generic property of spin glasses [C-007].

**Alternatives.** Magnetic heat capacity of Fe moments; disorder broadening. The same crystals show freezing, so the first of these is present for certain. Nothing in the paper separates it.

**Standard practice.** Field dependence of C/T, a lattice reference and an entropy balance would separate electrons from spins (P-9).

**Strongest reading.** The low-temperature C/T of crystals with x = 0.27 to 0.48 is about 1.7 to 1.9 times the parent's γ. How much of the increase is electronic is not known, and no mass enhancement independent of that heat capacity is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2h; Figs. S7h, S10, S12, S14g; C-002; C-007
- **Would settle it:** Field-dependent C/T down to 0.1 K with a magnetic-entropy analysis, or masses from quantum oscillations.
- **Summary:** C/T at 2 K does rise for x = 0.27 to 0.48, but the spin-glass part is not separated and the electronic share is unknown.

### B-05: effective mass of 45 m0

**Claim (verbatim).** "At x = 0.67, m* is enhanced to 45 m0" (p. 8; Fig. 2h)

**Internal evidence.** The formula takes one spherical band with n = 1/(eRH) at 10 K and the fitted γ. Recomputing gives 49 m0 for x = 0.67 and 31 m0 for x = 0, close to the paper's 45 and 28. The input γ = 312 fails (B-02); 143 in its place gives about 22 m0, below the parent.

**Literature.** The compound has several bands at the Fermi level: the paper says two, and refs. 22 and 45 call it multiband [C-010, C-012]. Ref. 19, which the paper cites for this estimate, allows the density a factor of up to 10 for this reason [C-001].

**Alternatives.** The Hall coefficient of the parent changes sign near 70 K (Fig. S4e), which needs carriers of both signs. In a compensated or two-carrier metal 1/(eRH) is not a density, and it can change by large factors without any change in the Fermi surface. The reported rise of n from 0.45 to 2.5 × 10²⁷ m⁻³ for 4% Fe is the kind of change that would follow. The anomalous Hall term of a spin glass is not discussed.

**Standard practice.** Use a multiband model or measure masses directly (P-11).

**Strongest reading.** The number is reproducible arithmetic from a γ that does not apply and a carrier density from a one-band formula in a multiband metal. No mass enhancement at x = 0.67 is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: p. 8; Fig. 2h; Fig. S4e; Fig. S14g; C-001; C-010; C-012
- **Would settle it:** Masses from quantum oscillations, or a two-carrier Hall analysis combined with a γ measured below Tf.
- **Summary:** The mass uses the failed γ of 312 and a one-band Hall density in a multiband metal whose Hall sign changes with temperature.

### B-06: logarithmic upturn at x = 0.27

**Claim (verbatim).** "revealing a clear-cut logarithmic increase in resistivity with decreasing temperature, which is consistent with a Kondo-like scattering scenario" (p. 7; Fig. S7c)

**Internal evidence.** The upturn is real but small: from 223 μΩ cm at 33 K to about 227 at 7 to 10 K, or 1.7%. It follows ln T from about 10 to 33 K, half a decade, and bends away below 10 K.

**Literature.** The cited works discuss Kondo and related upturns. Similar minima in Rh17S15 doped with nonmagnetic Ir, Pd, Se and Ni were assigned to disorder with a −T^0.5 term [C-002].

**Alternatives.** Digitised data from Fig. S7d fit −√T at least as well as −ln T: rms residuals of 0.058 against 0.099 μΩ cm for 10 to 25 K, and 0.050 against 0.074 for 12 to 27 K. Over half a decade the two forms cannot be told apart by eye.

**Standard practice.** A logarithm is normally shown over a decade or more after subtracting the phonon part (P-10).

**Strongest reading.** A 1.7% upturn exists between 33 and about 8 K. Its form is compatible with a logarithm and with a square root.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7c; Fig. S7d; C-002
- **Would settle it:** Fits of competing forms with residuals, after phonon subtraction, on the original data.
- **Summary:** The upturn is real but only 1.7% over half a decade, and a square root fits the plotted data at least as well.

### B-07: disorder mechanisms excluded

**Claim (verbatim).** "However, these mechanisms are unlikely to be the dominant origin for the present upturn behavior because they are not consistent with our temperature-dependent transport data." (p. 7; SI text after Fig. S7)

**Internal evidence.** The SI says the data do "not follow a −T1/2 dependence, as shown in Fig. S7c". Fig. S7c is a plot against ln T; it shows no √T test. The same data, digitised, follow √T at least as well (B-06). The second argument is that field suppresses the upturn: at 5 T the low-temperature resistivity drops by about 1 μΩ cm, some 0.4%. The third is that the enhanced γ is evidence of Kondo physics, which rests on B-02 and B-04.

**Literature.** The earlier doping study of this compound found minima with nonmagnetic dopants (Ir, Pd, Se and Ni) and described them with a −T^0.5 disorder term [C-002]. Fe moments cannot be the cause there. Those minima did not move with field; at x = 0.27 the minimum also stays near 33 K at 5 T, although the resistivity below it falls. The paper does not cite this work.

**Alternatives.** Electron-electron interaction in a disordered metal remains open and has a precedent in this compound. Freezing Fe moments also reduce spin-disorder scattering in a field, which would give the small negative magnetoresistance without a Kondo effect.

**Standard practice.** A nonmagnetic control dopant at the same concentration is the natural test (P-6).

**Strongest reading.** Fe moments may contribute to the upturn. The data shown do not exclude disorder as its main cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI text after Fig. S7; Figs. S7c, S7d; C-002
- **Would settle it:** Resistivity of a crystal with the same amount of a nonmagnetic dopant, with ln T and √T fits compared.
- **Summary:** The cited figure shows no √T test, √T fits equally well, and nonmagnetic dopants gave the same minima in earlier uncited work.

### B-08: magnetoresistance supports Kondo scattering

**Claim (verbatim).** "Furthermore, Magnetoresistance (MR) measurements provide additional support for this interpretation." (p. 7; Fig. 2d)

**Internal evidence.** Negative MR at 10 K appears for x = 0.27, 0.34, 0.48 and 0.67 (Fig. 2d; the text leaves out 0.48). It is strongest at x = 0.48 and 0.67, the two compositions with no resistivity upturn. If the MR and the upturn had one origin, they would appear together.

**Literature.** Refs. 36 and 37 report negative MR in Kondo systems; that does not make it specific to them.

**Alternatives.** Field alignment of Fe moments reduces spin-disorder scattering in any dilute magnetic alloy or spin glass near Tf. The effect grows with x, as the data do.

**Standard practice.** Test scaling of the MR with H/(T + T*) for a single-impurity Kondo effect (P-6).

**Strongest reading.** The doped crystals have negative MR of the kind that field-aligned moments produce. It does not single out Kondo scattering.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Fig. S12; Fig. S14; p. 7
- **Would settle it:** Scaling analysis of MR against H and T for x = 0.27 and x = 0.67.
- **Summary:** The negative MR is largest in the samples without an upturn and follows from field-aligned Fe moments.

### B-09: coherence temperature of 7 K

**Claim (verbatim).** "We therefore identify 𝑇 ∗ = 7 K as the coherence temperature for x = 0.27 sample, which is substantially lower than 𝑇 ∗ = 60 K observed in the parent compound (Fig. S4)." (p. 7; Figs. 2e, 2f, S3, S4)

**Internal evidence.** The evidence is a resistivity maximum of under 2% at 7 K. In CeCu6 and CeCoIn5 the drop below the maximum is a large part of the resistivity. Between x = 0.27 and x = 0 the paper assigns the name coherence temperature to two different features: a weak maximum at 7 K and a broad hump at 60 K where the Hall sign changes. Fe is present at 1.6% of the Rh sites, so if Fe carries the moments there is no lattice of them; if Rh carries them, the parent should show the logarithm too, and it does not.

**Literature.** Spin-glass alloys show this maximum. In AuFe, above Tf "there is a broad maximum in ρ(T) which is due to a competition between Kondo and RKKY interactions" [C-006]. Here Tf = 2.7 K, so a maximum at 7 K fits that picture.

**Alternatives.** RKKY interaction between Fe moments; superconducting fluctuations or a filamentary onset (Tc of x = 0.27 is 1.9 K); disorder. None is discussed.

**Standard practice.** Coherence is normally supported by a T² resistivity below T*, Hall or optical evidence, and by La- or Y-type reference compounds (P-10).

**Strongest reading.** The x = 0.27 crystal has a shallow resistivity maximum at 7 K, a feature that dilute magnetic alloys approaching spin-glass freezing also show. A Kondo-lattice coherence scale is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e; Fig. S4; p. 7; C-006
- **Would settle it:** Resistivity of x = 0.27 in fields up to 9 T and down to 0.1 K, tested for T² behaviour and compared with RKKY scaling of the maximum with x.
- **Summary:** A sub-2% maximum above Tf is what RKKY interactions give in dilute spin-glass alloys; no evidence specific to lattice coherence is shown.

### B-10: λ follows Tc

**Claim (verbatim).** "As x increases, λe-p decreases gradually, mirroring the suppression trend of Tc (Fig. 2c)." (p. 8; Fig. 2i; Eq. 3)

**Internal evidence.** Eq. 3 computes λ from the measured Tc and ΘD. With ΘD nearly constant, λ must follow Tc; the agreement is built in and is no independent finding. Recomputing gives 0.57 for x = 0 and 0.47 for x = 0.48, as plotted. Between x = 0.27 and 0.48 Fig. 2i is flat or slightly rising, so "gradually decreases" is loose. No λ can be computed for x = 0.67, which has no Tc.

**Literature.** Use of the McMillan formula is standard; it assumes phonon pairing, which the paper goes on to question.

**Alternatives.** Pair breaking by Fe moments lowers Tc with no change in λ. That is the ordinary effect of magnetic dopants and would make the inferred λ wrong.

**Standard practice.** State the assumption (P-11).

**Strongest reading.** λ computed from Tc by the McMillan formula falls from 0.57 to 0.47.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3; Fig. 2i; p. 8
- **Would settle it:** An estimate of λ that does not use Tc, for example from a phonon calculation.
- **Summary:** λ is computed from Tc, so it mirrors Tc by construction and carries no independent information.

### B-11: position on the Uemura plot

**Claim (verbatim).** "Notably, it is found that Rh17-xFexS15 samples with x ≤ 0.67 fall well within the unconventional superconductivity regime" (pp. 8-9; Fig. 2j; Eq. 4)

**Internal evidence.** The x = 0.67 crystal does not superconduct down to 0.4 K at ambient pressure (p. 6), so it has no Tc and no place on the plot. Fig. 2j shows five points, not six. The five positions come from a Fermi temperature computed with a one-band density and the heat-capacity mass (B-05).

**Literature.** The Uemura relation compares Tc with the superfluid density from muon spin rotation. The paper puts in a normal-state Hall density and a specific-heat mass.

**Alternatives.** A small Fermi temperature follows from any large γ. The plot does not by itself separate pairing mechanisms.

**Standard practice.** Use the measured penetration depth (P-11).

**Strongest reading.** For x ≤ 0.48 the ratio Tc/TF is about 0.005 to 0.05 (read from Fig. 2j). The five points lie in the shaded band, the three with x ≥ 0.27 near its lower edge. That says nothing decisive on pairing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6 (no superconductivity to 0.4 K for x = 0.67); Fig. 2j
- **Would settle it:** Penetration-depth measurements for the superconducting compositions.
- **Summary:** The x = 0.67 sample has no ambient-pressure Tc, so the statement as written is wrong; the remaining points rest on a one-band estimate.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 4 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-05, B-09, B-11 (used in group E)
- Registry changes made in this phase: none
