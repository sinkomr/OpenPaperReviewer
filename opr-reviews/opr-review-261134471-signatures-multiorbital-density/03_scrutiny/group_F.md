# Group F: Comparison with experiment and interpretation

Re-read: Sec. I, Sec. III pp. 6–7, Sec. IV, Fig. 3; the five reading-list references (04_references/).

Experimental benchmarks used below: He et al. [26] [C-001] peaks at about 370 cm−1 (B2g, 45.9 meV) and 650 cm−1 (B1g, 80.6 meV), TSDW ≈ 150 K (12.9 meV): ωB2g/kBTSDW ≈ 3.5, ωB1g/kBTSDW ≈ 6.2, ratio 0.57. Gim et al. [27] [C-002]: 47 and 81 meV (ratio 0.58), B2g intensity about 37% of B1g. Zhou et al. [28] [C-003]: B1g peak hardens with pressure in step with TSDW, 2Δ/kBTSDW ≈ 7.5, broadens; B2g peak not resolved in the pressure cell. Model (Fig. 3(d)): ωB2g/TSDW ≈ 2.4, ωB1g/TSDW ≈ 3.9, ratio ≈ 0.62, all nearly pressure independent.

### F-01: Experimental hierarchy of B1g and B2g

**Check.** [26] [C-001] and [27] [C-002] both report the B1g peak above the B2g peak (650 vs 370 cm−1; 81 vs 47 meV) and B1g stronger; [26] describes B1g as broad and nearly symmetric and B2g as asymmetric with a high-energy tail.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: Experimental pressure suppression of B2g, robust B1g

**Claim (verbatim).** "pressure-dependent measurements reveal a pronounced suppression of the B2g response, while the B1g signal remains comparatively robust [28]." (Sec. I, p. 1)

**Literature.** [28] [C-003]: "no clearly distinguishable SDW-related Raman peak is resolved in the B2g channel under pressure"; the B1g peak "remains well defined over a broad pressure range", hardens with pressure and broadens. The first measured pressure is 1.23 GPa in a diamond anvil cell; the loss of the B2g peak is not separated from reduced signal in the cell, and no suppression trend is measured.

**Strongest reading.** In a pressure cell above 1.2 GPa, the B2g SDW peak is not resolved while the B1g peak persists and hardens.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** a B2g pressure series with the ambient-pressure peak measured in the same cell.

### F-03: Unified interpretation of several Raman signatures

**Claim (verbatim).** "These distinct energy scales provide a unified interpretation of several Raman signatures observed in La3Ni2O7" (Abstract)

**Internal evidence.** Sec. III lists four signatures. (1) Larger B1g intensity: reproduced (D-10; model B2g about 38–45% of B1g vs about 37% [C-002]). (2) Peak hierarchy ωB1g > ωB2g: reproduced, with a ratio of about 0.62 vs 0.57–0.58 in experiment. (3) Line shapes: sharp B2g with tail reproduced; the computed main B1g peak is fairly sharp, while experiment reports a broad, nearly symmetric B1g peak [C-001]. (4) Pressure evolution: not reproduced as plotted (D-03, D-04, D-08, F-05). Absolute scales: model ω/TSDW ≈ 2.4 and 3.9 vs about 3.5 and 6.2 [C-001] (calculation at T/TSDW = 0.76, experiment at T/TSDW ≈ 0.33).

**Literature.** [27] [C-002] reproduces peak energies, line shapes and relative intensities of the same features with a two-magnon spin-wave calculation. The paper does not compute the two-magnon response, so the two interpretations are not compared on the same footing (P-4).

**Alternatives.** Two-magnon scattering [27]; strong-coupling, momentum-dependent gaps [26].

**Standard practice.** A comparison stating which observables agree and which do not, including magnitudes (P-8, P-17).

**Strongest reading.** The model reproduces the ordering of the B1g and B2g peak energies, their ratio to within about 10%, the larger B1g intensity and the sharp B2g line shape; it does not reproduce the pressure dependence or the broad B1g line shape, and it underestimates the peak energies relative to TSDW by about 1.5.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: Fig. 3; C-001; C-002; C-003
- **Would settle it:** a side-by-side table of computed and measured peak energies, widths, intensity ratios and pressure slopes.

### F-04: Stronger B1g response and higher B1g energy reproduced

**Claim (verbatim).** "The calculated pressure and temperature evolution reproduces several key experimental trends, including the stronger B1g response, the higher energy of its dominant peak" (Sec. IV, p. 8)

**Internal evidence.** Both features hold in every computed panel (D-06, D-10), with labels matched to the experiments (A-04).

**Literature.** [C-001], [C-002] report both features.

**Alternatives.** Two-magnon scattering also yields them [C-002]; the claim is that the model reproduces them, which it does.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001; C-002

### F-05: Contrasting pressure dependence reproduced

**Claim (verbatim).** "...and the contrasting pressure dependence of the two symmetry channels." (Sec. IV, p. 8)

**Internal evidence.** As plotted, both channels evolve in the same way with pressure: both peaks harden (B2g about +17%, B1g about +30% in absolute terms), both intensities rise (Fig. 3(b,f)), both ωpeak/TSDW stay nearly flat (Fig. 3(d)), and their ratio is constant (about 0.62). There is no contrast between the channels in the computed pressure dependence. The text describing a contrast (D-03, D-04) is contradicted by the same figures. Experimentally [C-003] the B1g peak persists and hardens while the B2g peak is not resolved; the model's B1g hardening agrees with [C-003], but its B2g, which strengthens with pressure, does not reproduce the loss of the B2g peak.

**Alternatives.** None that reconciles the figure with the statement.

**Strongest reading.** The model reproduces the hardening of the B1g peak in step with TSDW reported in [28]; it does not reproduce a contrasting pressure dependence between the channels.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03, D-04
- **Basis:** paper: Fig. 3(b), 3(d), 3(f), 3(h); C-003
- **Would settle it:** computed B1g and B2g integrated intensities and peak energies versus pressure, tabulated next to [28].

### F-06: B2g softens relative to TSDW, B1g robust

**Claim (verbatim).** "In particular, the B2g peak softens relative to the SDW transition temperature under pressure, whereas the dominant B1g feature remains comparatively robust." (Sec. IV, p. 8)

**Internal evidence.** Fig. 3(d): ωB2g/TSDW rises slightly from about 2.35 to 2.45; ωB1g/TSDW rises from about 3.8 to 4.0; the ratio is flat. The B2g peak does not soften relative to TSDW. The Conclusions' corollary that "the characteristic electronic excitation energies and the magnetic ordering temperature need not evolve in parallel" is the opposite of Fig. 3(d), where both peaks scale with TSDW.

**Strongest reading.** Both peaks scale approximately with TSDW under pressure in the model.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: Fig. 3(d), Sec. IV p. 8
- **Would settle it:** the Fig. 3(d) values tabulated.

### F-07: Magnitude of the B1g ratio consistent with experiment

**Claim (verbatim).** "The approximate magnitude of the B1g ratio is consistent with recent experimental observations [29]." (Sec. III, p. 7)

**Internal evidence.** The model value is ωB1g/TSDW ≈ 4 (Fig. 3(d)); no experimental number is quoted.

**Literature.** [29] [C-004] is a phonon/structural Raman study and contains no such ratio. The experimental values in the related works are ωB1g/kBTSDW ≈ 6.2 [C-001] and 2Δ/kBTSDW ≈ 7.5 [C-003] (peak at 20 K); only the gap Δ itself (≈ 3.75 kBTSDW in [28]) is near 4, and comparing a peak energy with Δ rather than 2Δ would not be like with like. The model value is at T/TSDW = 0.76, where the order parameters are below their low-temperature values, which may account for part of the difference.

**Strongest reading.** The cited source does not contain the comparison; the related experiments give ratios about 1.5–1.9 times the model's.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-001; C-003
- **Would settle it:** ωB1g/TSDW computed at low temperature and compared with the experimental number, with the intended reference given.

### F-08: Mx2/Mz2 ∼ 0.15 from the data of Ref. [26]

**Claim (verbatim).** "Assuming that the experimentally observed peak energies can be identified with the corresponding characteristic scales, and using the hierarchy Mz2 > Mx2 obtained in our calculations, the experimental data of Ref. [26] suggest ... an estimated ratio Mx2/Mz2 ∼ 0.15." (Sec. III, p. 7)

**Internal evidence.** Recomputed: r = (1+x)/(2·sqrt(1+x²)); He's peak ratio 370/650 = 0.569 gives x = 0.15, so the arithmetic is right. Three checks weaken it. (1) Sensitivity: r spans only 0.5 (x = 0) to 0.707 (x = 1) and is symmetric under x → 1/x, so the hierarchy has to be imported and small errors in r change x greatly (r = 0.55 → 0.11; r = 0.613, from He's own gap values 23.0/37.5 → 0.27). No uncertainty is given. (2) Self-test on the paper's own spectra: the computed peak ratio, about 0.62 (Fig. 3(d)), inverts to x ≈ 0.3, whereas the paper's own scale lines (ratio 0.686–0.689, group E) correspond to x ≈ 0.6. Applied to its own output, the inversion is off by about a factor 2. (3) The identification rests on E-01 and E-02, whose specific functional forms are not established.

**Literature.** [26] [C-001] gives the peak energies used.

**Alternatives.** Any peak-to-scale mapping proportional to the order parameters with different coefficients would give a different x from the same data.

**Standard practice.** An uncertainty from the experimental peak positions and from the model's own peak-to-scale offset (P-2, P-10).

**Strongest reading.** The claim is stated conditionally ("Assuming that the experimentally observed peak energies can be identified with the corresponding characteristic scales"), and under that assumption the data of [26] give x ≈ 0.15, with a range of roughly 0.1–0.3 from the experimental numbers alone. That conditional, narrower statement stands. The assumption itself fails on the paper's own spectra (the inversion gives about 0.3 where the model's scales imply about 0.6), so the number does not establish the actual size of Mx2/Mz2.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-02
- **Basis:** paper: Fig. 3(a,b,d,e,f), Sec. III p. 7; C-001
- **Would settle it:** apply the inversion to the model's computed spectra over a range of parameters and report recovered versus true Mx2/Mz2; give Mz2, Mx2 values.

### F-09: Predominance of d3z2−r2 compatible with local-moment probes

**Claim (verbatim).** "the inferred predominance of the d3z2−r2 orbital is compatible with the importance of magnetic exchange processes emphasized in local-moment descriptions of neutron scattering [45–47], RIXS [48], and Raman spectroscopy [27]." (Sec. III, p. 7)

**Internal evidence.** Depends on F-08.

**Literature.** [27] [C-002] attributes the B2g two-magnon mode to bond-diagonal exchange "mediated by nickel dx2−y2 orbitals", which does not obviously speak for d3z2−r2 predominance. [45]–[48] were not opened.

**Strongest reading.** Local-moment probes emphasize exchange processes; a link to d3z2−r2 predominance is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** F-08
- **Basis:** C-002
- **Would settle it:** the specific statements in [45]–[48] on orbital character of the exchange.

### F-10: Principal features can arise from particle–hole excitations

**Claim (verbatim).** "our calculations establish that the principal symmetry-dependent spectral features can arise naturally from electronic particle–hole excitations in the reconstructed SDW state." (Sec. IV, p. 8)

**Internal evidence.** As an existence statement, the bare-bubble mean-field calculation does produce a stronger, higher-energy B1g peak and a weaker, sharper B2g peak with a peak ratio close to experiment (F-04). The paper's own list of "principal" features includes the pressure contrast, which the calculation does not produce (F-05), and the broad B1g line shape, which it does not clearly produce. The calculation omits vertex corrections (A-06) and is for one (U, JH) (A-07).

**Literature.** [27] [C-002] reproduces the same features with two-magnon scattering; the paper acknowledges it "cannot exclude" this.

**Alternatives.** Two-magnon scattering; incoherent strong-coupling spectra [C-001].

**Strongest reading.** Within a mean-field bare-bubble model, particle–hole excitations can produce the B1g/B2g energy and intensity hierarchy seen in experiment; not the pressure contrast.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: Fig. 3, App. D; C-002
- **Would settle it:** the two-magnon and particle–hole responses computed for the same model and compared with the data on peak energies, widths, intensities and pressure dependence.

### F-11: Separation of scales does not require collective modes

**Claim (verbatim).** "it establishes that the principal separation of Raman energy scales ... do not require distinct magnetic collective excitations." (Sec. III, p. 7)

**Internal evidence.** The calculation contains no collective magnetic excitations (bare bubble, A-06) and still gives two separated peaks with ratio about 0.62 against 0.57–0.58 measured. That is a sufficiency demonstration within the model, which is what "do not require" asserts.

**Alternatives.** Collective modes could also produce the separation [C-002]; the claim does not deny this.

**Strongest reading.** As written, within the model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d); C-001; C-002

### F-12: Contrasting pressure dependence does not require collective modes

**Claim (verbatim).** "it establishes that the principal separation of Raman energy scales and their contrasting pressure dependence do not require distinct magnetic collective excitations." (Sec. III, p. 7; the pressure part)

**Internal evidence.** The calculation does not produce a contrasting pressure dependence (F-05), so it cannot show that one arises without collective modes.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-05
- **Basis:** paper: Fig. 3(b,d,f)
- **Would settle it:** as for F-05.

## Group F summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-08 (G-02, F-09); F-05 (F-03, F-10, F-12)
- Registry changes made in this phase: F-11 split into F-11 (separation of scales) and F-12 (contrasting pressure dependence); applied to 02_claims_registry.md
