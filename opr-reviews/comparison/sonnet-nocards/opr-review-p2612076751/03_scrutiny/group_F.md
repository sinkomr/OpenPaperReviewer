# Group F: Context, interpretation and overall conclusions

### F-01: DyPtSb largely unexplored

**Check.** A Crossref bibliographic search in this run for 'DyPtSb' returned only the present paper's own journal record, so no earlier single-crystal study turned up; the search is limited (one index) and not exhaustive.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. I

### F-02: Sb weakens spin-orbit coupling and band inversion

**Check.** Spin-orbit coupling does scale with atomic number, and the opened source [62] (C-006) shows a mixture of Sb and Bi half-Heuslers with negative and positive band-inversion strength. The specific source [16] was not opened (C-008), so the citation itself is unverified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-006; C-008

### F-03: Fermi-surface reconstruction becomes important near 4 T

**Claim (verbatim).** "another mechanism likely the reconstruction of Fermi surface becomes important in this field range." (Sec. V, p. 10; Abstract ('field-induced modification of the electronic structure'); Sec. III.B)

**Internal evidence.** The inference rests on (i) the 4 T upturn and AMR change (B-06, C-07), (ii) the change of Hall fit order at 2 K (B-10), and (iii) calculated band sensitivity to magnetization (E-06). Each is addressed above: (i) has an alternative explanation (orbital plus saturating spin-disorder MR, magnetic polarization crossover, and the same scale at 4 K above T_N); (ii) rests on parameters that fail the zero-field resistivity check (B-09) and ignores a possible anomalous Hall term (B-08); (iii) is a ferromagnetic calculation without Fermi-surface evolution, which the authors acknowledge. No measurement is sensitive to the Fermi surface (no quantum oscillations, no ARPES, no Fermi-surface calculation in field). The wording is hedged ('likely'), and the paper is open that the calculations 'do not explicitly follow' the Fermi surface.

**Literature.** [25] (DyPtBi field-induced magnetic transitions), [33] (RAuSn) and [64] (GdPtBi-type AFM) are cited as precedent that field-induced changes appear in this family; they are about other compounds and were not opened. Their relevance to DyPtSb is by analogy only.

**Alternatives.** Magnetic polarization crossover with competing orbital and magnetic MR terms; metamagnetic-state change of scattering; an anomalous Hall contribution; Fermi-surface reconstruction. The last has the least direct evidence.

**Standard practice.** A field-induced Fermi-surface change is expected to be backed by at least one Fermi-surface-sensitive probe (P-7, P-11, P-12).

**Strongest reading.** A change of magnetotransport character near 3-4 T beyond ordinary multiband conduction is shown. The cause being a Fermi-surface reconstruction is a hypothesis consistent with, but not required by, the data; the ordinary alternatives (magnetic polarization crossover, orbital plus magnetic MR) are untested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06, B-10, C-07, E-06
- **Basis:** paper: Sec. IV ('beyond the scope'), Sec. V; Fig. S4(d)
- **Would settle it:** Shubnikov-de Haas or de Haas-van Alphen measurements across 4 T, or a calculation of the Fermi surface in the polarizing field.

### F-04: DyPtSb near the trivial/inverted boundary

**Claim (verbatim).** "Rather than identifying DyPtSb as a topological semimetal, the present results suggest that it lies close to the boundary between trivial and inverted electronic structures" (Sec. V, p. 10)

**Internal evidence.** This is a statement about the calculations: MBJ-GGA gives trivial order with 27 meV, GGA gives zero gap with inversion, a 1 % lattice change flips GGA to trivial, and FM MBJ gives partial inversion (E-01, E-03, E-04). The sensitivity to functional and lattice constant is real in the paper's own results. Which side the real crystal is on is not determined by the measurements (no ARPES; the optical argument is D-06, not conclusive), so 'lies close to the boundary' is a statement about the proximity within the calculation, not of the measured material.

**Literature.** C-006 (Feng et al.) makes the same point for half-Heuslers in general that results depend on the functional.

**Alternatives.** Not applicable.

**Standard practice.** Topology claims for a material need an experimental probe, or must be phrased as computational (P-12).

**Strongest reading.** The calculations place DyPtSb close to a trivial/inverted boundary; the experimental data do not locate it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. S7; C-006
- **Would settle it:** ARPES or a bulk probe of the band order, plus a calculation with the experimental lattice parameter.

### F-05: Transport governed by multiband conduction and field-induced evolution of electronic states

**Claim (verbatim).** "these observations show that the transport properties of DyPtSb are governed by the combined influence of multiband conduction and magnetic-field-induced evolution of the electronic states." (Sec. V, p. 10)

**Internal evidence.** 'Show ... are governed by' is stronger than anything in the body: the multiband part is argued from the Hall nonlinearity (B-08, partly supported), the field-induced evolution of electronic states is a hypothesis (F-03, unsupported), and no analysis apportions the transport between them (no joint fit of rho_xx, rho_xy, MR and AMR). The paper's own introduction names the aim as determining 'the relative roles of multiband transport, magnetic scattering, and field-induced changes in the electronic structure'; magnetic scattering is not tested or separated, and the Discussion says the combined results 'allow us to assess the relative importance' of the mechanisms without doing so quantitatively.

**Literature.** Not applicable.

**Alternatives.** Magnetic scattering (spin disorder, CEF) plus ordinary orbital multiband effects, without any change of the Fermi surface.

**Standard practice.** A conclusion about relative importance of mechanisms needs a model that includes each mechanism (P-13).

**Strongest reading.** The data are consistent with multicarrier transport and a magnetic crossover at 3-4 T and show a field-dependent change of the MR and AMR; they do not apportion the transport between multiband, magnetic-scattering and electronic-structure effects, so 'governed by' is stronger than shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-08, F-03
- **Basis:** paper: Sec. I (stated aim) vs Sec. V
- **Would settle it:** A joint model of rho_xx(B), rho_xy(B), the AMR and M(B) including magnetic scattering, with parameters constrained by all of them.

### F-06: Characterized as a multiband low-carrier antiferromagnet closely tied to its electronic structure

**Claim (verbatim).** "DyPtSb was characterized as a multi-band low-carrier antiferromagnet whose electrical transport properties are closely tied to the evolution of its electronic structure." (Abstract (last sentence); Sec. V)

**Internal evidence.** Three parts. 'Antiferromagnet' with T_N = 2.2 K: established (A-02). 'Low-carrier': the Hall slope gives about 1.3e18 cm^-3 (B-12), which is low for an intermetallic, and the paper's Hall and optical data agree on that order. 'Multi-band': a two-carrier picture is plausible (B-08) but the quantitative three-band parameters are not reliable (B-09). 'Closely tied to the evolution of its electronic structure': a hypothesis (F-03), with the calculation showing sensitivity to magnetic polarization (E-05) but not a Fermi-surface change in field.

**Literature.** Not applicable.

**Alternatives.** See F-03.

**Standard practice.** See F-03, F-05.

**Strongest reading.** DyPtSb is an antiferromagnet (T_N = 2.2 K) with a low carrier density of about 10^18 cm^-3 and Hall data compatible with more than one carrier type; a close tie between transport and field-induced electronic-structure change is proposed, not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. 2(d); Sec. S3; C-001
- **Would settle it:** See F-03 and B-08.

## Group F summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
