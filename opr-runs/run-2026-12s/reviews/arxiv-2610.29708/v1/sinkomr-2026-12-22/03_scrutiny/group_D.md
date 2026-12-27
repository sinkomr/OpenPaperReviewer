# Group D: Unpolarized inelastic scattering

### D-01: Y-shaped dispersion

**Claim (verbatim).** "reveals a distinctive Y-shape spin excitation dispersion" (Abstract; Sec. III.C; Figs. 4(a)-(d), S3)

**Internal evidence.** Peak positions below 10 meV come from single-Gaussian fits (SM B); above 14 meV from two. The widths in Fig. S3 grow strongly from 3 to 10 meV, as expected when two branches of a steep cone separate but are not yet resolved. The polarized L scans at 10 meV are drawn with two-peak fits (Figs. 5(h), 5(k)), which conflicts with a single crossing point at about 10 meV. No instrumental resolution is given.

**Literature.** The text calls a V shape the linear spin-wave expectation. An antiferromagnet with a gap has omega = sqrt(gap^2 + (vq)^2), which is flat near q = 0 and, with finite resolution, looks like a stem below diverging branches.

**Alternatives.** Not excluded: finite Q resolution, energy resolution, Q integration of a steep cone. These are the ordinary explanations.

**Standard practice.** A dispersion-shape claim needs a resolution analysis (P-12).

**Strongest reading.** The measured intensity has a single ridge at low energy that splits into two above about 14 meV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(a)-(d), 5(h), 5(k), S3
- **Would settle it:** Convolve a gapped spin-wave model with the spectrometer resolution, or measure with finer Q and energy resolution.
- **Summary:** The maps look Y-shaped, but one Gaussian was imposed below 10 meV and unresolved branches of a steep cone give the same shape.

### D-02: Two-gap structure

**Claim (verbatim).** "exhibiting a two-gap structure below 10 meV, likely arising from two nondegenerate spin-wave branches" (Abstract; Sec. III.C)

**Internal evidence.** The paper gives no gap energies. At 1.5 K the energy scans (Figs. 4(e), 5(a)-(c)) show one broad maximum near 10 meV. At 200-300 K Fig. 4(e) develops a plateau from about 4 to 10 meV, which the authors could offer as two features; it is absent at low temperature, has no onset, and is never identified with two gaps. The text itself calls for high-resolution work, but the abstract and Sec. V state the structure. It also sits uneasily with gapless M_ab (E-06).

**Literature.** None.

**Alternatives.** Two branches M_par and M_perp are found degenerate (E-01), and M_c is nearly absent at low temperature, so the data offer no second low-energy branch of different polarization.

**Standard practice.** A gap is normally shown as an onset in an energy scan with known resolution (P-11).

**Strongest reading.** Broad low-energy excitations with no resolved gap.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4(a)-(e), 5(a)-(f), S4(g)
- **Would settle it:** High-resolution energy scans at the zone centre resolving two onsets, with polarization identifying each branch.
- **Summary:** No two gaps or two gap energies are shown in any figure.

### D-03: Anomalous low-energy growth on warming

**Claim (verbatim).** "whereas the low-energy excitations below 10 meV grow anomalously" (Sec. III.C; Figs. 4(e),(f))

**Internal evidence.** chi'' at 3 meV rises from about 25 to 90 (Fig. 4(f)); at 10 meV it is flat, so "below 10 meV" means energies under 10 meV. Polarized chi''_z at 3 meV rises from about 60 to 103 (Fig. 6(b)), a smaller factor.

**Literature.** Growth of low-energy antiferromagnetic fluctuations towards T_N is expected; this is general knowledge, not checked here.

**Alternatives.** Phonon or background changes with temperature: polarized data confirm a magnetic increase.

**Standard practice.** Polarized confirmation is present (P-6).

**Strongest reading.** Low-energy magnetic susceptibility increases on warming.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(e), 4(f), 6(b)
- **Summary:** Bose-corrected intensity at 3 meV rises about threefold in unpolarized data; polarized data rise less.

### D-04: Departure from the Bose factor at both energies

**Claim (verbatim).** "does not appear to follow the Bose population factor at either energy" (Sec. III.C; Figs. S4(h),(i))

**Internal evidence.** 1/(1-exp(-E/kT)) tends to 1 at T = 0, so S tends to chi''(0 K). The dashed lines in Figs. S4(h),(i) start at zero and are nearly linear, which is the high-temperature form kT/E. At 10 meV the factor is 3.12 at 300 K: 150 counts at base x 3.12 = 470 against about 425 measured. The paper's own Figs. 4(f) and 6(d) show chi'' constant at 10 meV, which is the same thing as following the Bose factor. At 3 meV (factor 9.1; data rise about 27-fold) the departure holds.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** The reference curve must be the function named (P-7).

**Strongest reading.** S(Q,E) departs from the Bose factor at 3 meV and follows it at 10 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4(f), 6(d), S4(i), Eq. (1)
- **Would settle it:** Replot Figs. S4(h),(i) with 1/(1 - exp(-E/kT)) normalized at base temperature.
- **Summary:** At 10 meV the data follow the Bose factor; the plotted reference line goes to zero at T = 0, which Eq. (1) does not.

### D-05: Gap opening below 2 meV at 300 K

**Claim (verbatim).** "a spin gap likely opens below 2 meV (beyond the resolution limit of EIGER) at T = 300 K" (Sec. III.C; Fig. 4(e))

**Internal evidence.** chi''(E) is odd in E and must fall to zero as E goes to 0 even without a gap, for instance as E x Gamma/(E^2 + Gamma^2). From Fig. 5(f), chi'' proportional to M x (1-exp(-E/kT)) is about 9 at 2 meV and 24 at 3 meV; a slightly steeper fall than linear, from one point near the edge of the range. No fit is made.

**Literature.** In YbFe6Ge6 the gap was established with 0.14 meV resolution on a cold spectrometer [C-001].

**Alternatives.** A relaxational response with no gap; resolution and elastic-line effects at 2 meV.

**Standard practice.** Gap claims need resolution below the gap (P-11).

**Strongest reading.** Spectral weight peaks near 3-4 meV at 300 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4(e), 5(d), 5(f); C-001
- **Would settle it:** Cold-neutron scans below 2 meV at 300 K.
- **Summary:** A downturn at one point near 2 meV is expected for gapless fluctuations too; no gap is resolved.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
