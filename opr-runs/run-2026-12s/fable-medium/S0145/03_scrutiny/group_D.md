# Group D: First-principles results and their link to the experiment

### D-01: Co2FeAl moments vary weakly with strain

**Check.** Table I: Co 1.158 to 1.188 µB and Fe 2.930 to 2.996 µB from −5% to +5%, both monotonic; Fig. 5(a): total 5.000 to 5.022 µB/f.u. The sums 2Co + Fe are 5.25 to 5.37, a steady 0.25–0.35 above the plotted totals, as expected if Al and interstitial contributions are small and negative. This agrees with the paper's reference [24], which finds a nearly constant moment near 5 µB [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table I and Fig. 5(a) show Co2FeAl moments changing by under 3% over ±5% strain, in line with reference [24].

### D-02: Integer moment of Co2FeAl

**Check.** Fig. 5(a) gives 5.000 µB/f.u. at zero strain; Co2FeAl has 29 valence electrons, and the Slater–Pauling rule gives 29 − 24 = 5 µB. Reference [24] reports the same [C-003]. Table I shows parallel Co and Fe moments.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted 5.000 µB/f.u. equals the Slater–Pauling value for 29 valence electrons and matches reference [24].

### D-03: Stability of the Al2CoFe model

**Claim (verbatim).** "The structure is both dynamically and thermodynamically stable, as the phonon dispersion calculations reveal no imaginary modes, and the computed formation energy is negative" (p. 4; SM Fig. S3)

**Internal evidence.** Fig. S3 shows a phonon dispersion with no imaginary frequencies. It shows five distinct curves (one acoustic, four optical); a four-atom cell has twelve branches, three of them acoustic, and transverse and longitudinal acoustic branches are not degenerate along general directions, so the plot looks incomplete or heavily degenerate; this is not explained. The formation energy is not given as a number anywhere. A negative formation energy with respect to the elements shows stability against decomposition into elements only, not against competing compounds (for example B2 CoAl and FeAl); no convex-hull comparison is given.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Formation energy value and distance to the convex hull; all phonon branches (P-17).

**Strongest reading.** The plotted phonon branches have no imaginary frequencies; thermodynamic stability is asserted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S3; p. 4 (no formation-energy value)
- **Would settle it:** the formation energy and the energy above the convex hull, and the full twelve-branch dispersion.
- **Summary:** No imaginary modes in Fig. S3, which shows 5 of 12 expected branches; formation energy is not quantified and stability against competing phases is not tested.

### D-04: Antiparallel Co–Fe state with reduced moment at zero strain

**Claim (verbatim).** "magnetic moments reveal antiparallel Co-Fe coupling ... resulting in a substantially reduced total moment per formula unit" (p. 4; Table I)

**Internal evidence.** Table I, 0% row: Co −0.708, Fe +1.887 µB. Fig. 5(b): 1.98 µB/f.u. against 5.0 for Co2FeAl, so "reduced" holds within the calculation. Two points weaken it. (i) The Co + Fe sum is 1.18 µB while the plotted total is 1.98; the remaining +0.80 µB would have to come from Al and interstitial regions, which in the same table's other rows contribute between −0.5 and 0 (see D-06). (ii) The zero-strain row is discontinuous with both neighbours: Fe is 1.887 at 0% but 2.729 at −1% and 2.492 at +1%. No total energies of the parallel and antiparallel solutions are given, so it is not shown that the antiparallel state is the ground state at zero strain rather than one of several self-consistent solutions, a known feature of DFT+U (P-27). The pointer "Table I in SM" leads nowhere.

**Literature.** None cited.

**Alternatives.** A metastable solution at 0%; nothing excludes it.

**Standard practice.** Energies of both spin arrangements at each strain.

**Strongest reading.** One DFT+U solution for the model cell at zero strain has antiparallel Co and Fe moments and a total of about 1.2–2.0 µB/f.u.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 5(b)
- **Would settle it:** total energies of the ferromagnetic and ferrimagnetic solutions at each strain, and all site moments.
- **Summary:** Table I shows an antiparallel solution at 0%, but its Co+Fe sum (1.18) differs from the plotted 1.98 and no energy comparison shows it is the ground state.

### D-05: Non-integer moment indicates Stoner-type magnetism

**Claim (verbatim).** "The absence of an integer magnetic moment indicates itinerant Stoner-type magnetism rather than rigid Slater–Pauling behavior." (p. 4)

**Internal evidence.** A non-integer moment shows only that the model is not half-metallic. It does not distinguish itinerant from localized magnetism: Co2FeAl, with its integer moment, is itself an itinerant metal. No Stoner analysis (density of states at E_F times an exchange integral) is given.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable; a passing remark.

**Strongest reading.** The model is metallic in both spin channels.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Table I
- **Would settle it:** a Stoner-criterion evaluation from the non-magnetic density of states, or dropping the remark.
- **Summary:** A non-integer moment shows absence of half-metallicity, not Stoner-type magnetism; no Stoner analysis is given.

### D-06: Model moment rises under compression and falls under tension

**Claim (verbatim).** "compressive strain enhances the total magnetic moment, while tensile strain suppresses it [Fig. 5 (b)]" (p. 4)

**Internal evidence.** Fig. 5(b) shows 1.98 µB/f.u. at 0%, 3.14 at 1–5% compression (flat) and 1.48 falling to 1.40 at 1–5% tension. Table I, which should hold the same calculations, gives Co + Fe sums of:

| Strain | −5% | −1% | 0% | +1% | +2% | +3% | +4% | +5% |
|---|---|---|---|---|---|---|---|---|
| Co + Fe (Table I) | 3.53 | 3.64 | 1.18 | 1.59 | 1.89 | 1.75 | 1.65 | 1.41 |
| Total (Fig. 5b) | 3.14 | 3.14 | 1.98 | 1.48 | 1.41 | 1.40 | 1.40 | 1.40 |
| Difference | −0.39 | −0.50 | +0.80 | −0.11 | −0.48 | −0.35 | −0.25 | −0.01 |

For Co2FeAl the same difference is steady (−0.25 to −0.35). Site-projected moments need not sum to the cell total, so Table I alone does not overturn Fig. 5(b); the finding is that the remainder is steady for one compound and not for the other, and is not explained. For Al2CoFe it swings from +0.80 to −0.50 and is irregular along the tensile branch, where the figure is smooth and the table is not. Taking Table I alone, the Co + Fe sum at zero strain (1.18) is lower than at every tensile strain (1.41–1.89), so tensile strain raises it relative to zero strain, the opposite of the claim; the compressive enhancement holds in both. The table and figure also name the strain differently ("epitaxial" and "uniaxial"), and how it was applied is not stated.

The whole change occurs between 0 and ±1%; beyond that both branches are flat. The response is a switch between two magnetic solutions, located somewhere below 1% strain, with the zero-strain point not shown to be a ground state (D-04).

**Literature.** None.

**Alternatives.** Different solutions reached from different starting moments; nothing excludes it.

**Standard practice.** Consistent table and figure; energies of competing solutions; points inside ±1% (P-15, P-16, P-27).

**Strongest reading.** Compression of 1–5% gives a parallel, higher-moment solution in the model. For tension, the figure and the table disagree on whether the moment falls below the zero-strain value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); Table I
- **Would settle it:** a table of all site and interstitial moments with the total at each strain, including points between −1% and +1%, with the energy of each magnetic solution.
- **Summary:** Fig. 5(b) shows the stated trend, but Table I's Co+Fe sums are lower at zero strain (1.18) than at any tensile strain (1.41–1.89), so table and figure are not reconciled on the tensile side.

### D-07: Model behaviour consistent with experiment

**Claim (verbatim).** "is consistent with the experiment [Fig. 4 (a)]" (p. 4)

**Internal evidence.** The sign of the change in Fig. 5(b) matches Fig. 4(a). Beyond the sign the two do not match:

- Strain scale. Experiment: up to 0.25%, with a smooth change (0%, −7%, −22% at 0.03, 0.12, 0.25% tension). Model: a step of +59% or −25% somewhere between 0 and ±1%, then nothing. No model point lies in the experimental range.
- Absolute magnetization. The model's 1.98 µB/f.u. in a cell of 46.06 Å^3 is 1.98 × 9.274 × 10^-24 / 46.06 × 10^-30 = 4.0 × 10^5 A/m. The measured value is 10.2 × 10^5 A/m, 2.6 times larger, equal to 5.08 µB per formula-unit volume, the value of stoichiometric Co2FeAl. Even the model's high-moment state (3.14 µB, 6.3 × 10^5 A/m) is below every measured value (the lowest is 7.98 × 10^5 A/m). The measured film is therefore not in the low-moment compensated state on which the model's mechanism depends.
- Relative size. Experiment +14%/−22%; model +59%/−25%.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Compare magnitudes, not only signs (P-14, P-28).

**Strongest reading.** The sign of the calculated moment change at ≥1% strain agrees with the sign of the measured Ms differences.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06, C-01
- **Basis:** paper: Fig. 4(a); Fig. 5(b); p. 2 (a = 5.69 Å)
- **Would settle it:** model calculations at 0.03–0.25% strain, and a model whose zero-strain magnetization matches the measured 1.0 × 10^6 A/m.
- **Summary:** Only the sign agrees: the model's moment (2 µB/f.u., 4.0e5 A/m) is 2.6 times below the measured Ms, and its change is a step between 0 and 1% strain.

### D-08: Co moment reverses sign under compression

**Check.** Table I: Co is −0.708 µB at 0% and +0.861 to +0.908 µB from −5% to −1%, with Fe positive throughout, so the sign reversal is as tabulated. It is a model result: no energies show which solution is lowest at each strain (D-04), and with the zero-strain row as the reference the "flip" is equally a statement about that one row (P-27).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table I shows the Co moment negative at 0% and positive at all compressive strains, as stated; ground-state energies are not given.

### D-09: Strain reshapes the DOS near E_F

**Claim (verbatim).** "Compressive strain broadens these features and shifts spectral weight away from the Fermi level, stabilizing the high-spin ferromagnetic state. However, tensile strain sharpens the DOS near EF" (p. 4; SM Fig. S9)

**Internal evidence.** Fig. S9(d–f) shows Al2CoFe at −3%, 0%, +3%. At 0% (e) there is a sharp minority peak at E_F (about −9 states/eV) and a sharp majority Co-d peak near −1.6 eV. At −3% (d) the weight at E_F is lower and the peaks sit near −2.8, −1.5 and +0.3 eV: the compressive statement fits. At +3% (f) the features near E_F are lower and broader than at 0% (largest minority peak about −5 states/eV near −0.5 eV), so the figure does not show tensile strain sharpening the DOS near E_F relative to zero strain; the sharpest near-E_F feature is at zero strain. No widths or values of N(E_F) are tabulated, and the exchange and crystal-field splittings that the mechanism compares are not extracted.

**Literature.** None.

**Alternatives.** The DOS differences may reflect the different magnetic solution at 0% (D-04) rather than a continuous effect of strain.

**Standard practice.** N(E_F) and the two splittings against strain (P-17).

**Strongest reading.** Weight at E_F is highest at zero strain and lower at −3%; the tensile part is not visible in the figure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S9(d–f)
- **Would settle it:** N(E_F), exchange splitting and crystal-field splitting tabulated against strain.
- **Summary:** Fig. S9 shows less weight at E_F at −3% than at 0%, but the +3% DOS is not sharper than at 0%; no splittings are quantified.

### D-10: The origin of the response

**Claim (verbatim).** "First-principles calculations reveal that this unconventional response originates from a strain-induced competition between exchange splitting and crystal-field effects in an inverse-Heusler-like local environment created by Al enrichment." (abstract; restated pp. 1, 6)

**Internal evidence.** For the calculations to reveal the origin of the measured response, five links must hold. None is shown.

1. That the response is a strain response of the film (C-01: seven separately prepared films, no same-film test).
2. That the film has the inverse-Heusler-like local environment. The film is stated to be amorphous (A-01, unshown), and no local-structure measurement exists. The model is an ordered crystal with Co:Fe = 1:1; the EDXS table gives 28.8:18.3. The paper says the models "do not represent the exact amorphous structure" and that they "capture the dominant local chemical rearrangements"; the second part is asserted.
3. That the model describes the film's magnetic state. It does not: the measured Ms (10.2 × 10^5 A/m) is 2.6 times the model's (4.0 × 10^5 A/m) and equals that of the stoichiometric compound (D-07, A-02). The mechanism requires a film sitting in a low-moment, Co-antiparallel state.
4. That the calculated response is established within the model. Table I and Fig. 5(b) disagree on the tensile side, the zero-strain point is not shown to be a ground state, and U-dependence is not shown (D-06, D-04, A-05).
5. That the mechanism is a competition between exchange splitting and crystal-field effects. Neither splitting is computed or plotted against strain; the supporting DOS description fits the figure only in part (D-09). The Landau model is stated to be unfitted (E-01).

The calculated strains (1–5%) are also four to 170 times the experimental ones (0.03–0.25%), with no calculation in the experimental range. And "created by Al enrichment" has no experimental comparison (C-03).

**Literature.** None bears on this directly.

**Alternatives.** Differences between depositions (C-01); a film near stoichiometry, as its Ms suggests (A-02); a Curie temperature near the measurement temperature in a disordered film, so that small structural changes move Ms. None is tested.

**Standard practice.** An element-resolved measurement (XMCD) under strain, a local-structure probe, a control composition (P-6, P-7, P-11, P-12).

**Strongest reading.** A DFT+U calculation on an ordered Al2CoFe cell gives a higher-moment solution at ≥1% compression and, in Fig. 5(b), a lower one at ≥1% tension. This is a possible ingredient of an explanation; it is not shown to operate in the films, and D-07 covers the sign agreement. As a statement of origin the claim does not stand.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-01, D-06, D-07
- **Basis:** paper: Fig. 4(a) against Fig. 5(b) and p. 2 (a = 5.69 Å); Table I against Fig. 5(b); p. 2 and p. 4 (strain ranges); SM Table S1; SM Fig. S5
- **Would settle it:** element-resolved moments of Co and Fe (XMCD) on one film flat and bent, with a stoichiometric control film.
- **Summary:** The model's magnetization is 2.6 times below the measured one, its strains are 4–170 times larger, its table and figure disagree, and no measurement probes local order or sublattice moments.

### D-11: Sublattice-dependent state and reconfiguration of Co and Fe moments

**Claim (verbatim).** "This leads to a highly sensitive, sublattice-dependent magnetic state, consistent with a strain-induced reconfiguration of Co and Fe moments." (abstract)

**Internal evidence.** The sublattice moments exist only in the model (Table I, D-08). No element-resolved measurement of the films is reported, and the measured Ms is that of a fully parallel, stoichiometric-like state (D-07). Within the model the statement holds; for the films it rests on D-10.

**Literature.** None.

**Alternatives.** As for D-10.

**Standard practice.** XMCD or neutron data for a sublattice claim (P-12).

**Strongest reading.** In the model cell, the Co moment changes sign between compressive strain and zero or tensile strain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-10
- **Basis:** paper: Table I; Fig. 4(a); abstract
- **Would settle it:** XMCD at the Co and Fe L edges on a strained film.
- **Summary:** Sublattice reconfiguration is a property of the DFT model (Table I); no element-resolved measurement of the films exists.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06 (E-01); D-10, D-11 (E-03)
- Registry changes made in this phase: none
