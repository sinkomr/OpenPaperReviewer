# Group C: Normal-state transport under pressure

Re-read before this group: pp. 7-8, Fig. 2(a,b,d), Fig. 4 (zoomed), p. 11.

### C-01: metallic at all pressures

**Check.** All curves in Fig. 2(a,b) have positive dR/dT over most of the range; the 5.3 GPa curve flattens above about 200 K but does not turn insulating. Resistance is given in ohms, not converted to resistivity (P-37), which does not affect a metallic/insulating statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Hall slope changes sign between 9.9 and 14.2 GPa

**Claim (verbatim).** "The effective Hall slope α (=Ryx/H) is negative at 5.3 and 9.9 GPa … Noticeably, α changes sign and becomes positive at 14.2 GPa" (pp. 7-8)

**Internal evidence.** Fig. 2(d): Ryx at 5.3 and 9.9 GPa reaches about −4.5 and −4.0 mΩ at 5.5 T (slopes ≈ −0.83 and −0.73 mΩ/T); at 14.2 GPa about +2.2 mΩ (+0.40 mΩ/T); at 27.6 and 47.1 GPa small positive slopes. Fig. 4 plots α10K ≈ −0.89, −0.73, +0.40, +0.10, +0.06 mΩ/T at these pressures, consistent with the panel to within reading accuracy. Ryx is linear in field. The sign change is large compared with the scatter. The sign change rests on one pressure step (9.9 to 14.2 GPa), and the 14.2 GPa value is four times any later positive value.

**Literature.** Not needed for the observation.

**Alternatives.** (i) Contact misalignment mixing in Rxx: removed by antisymmetrization (p. 5), and Rxx is about 0.17 Ω while the change is several mΩ of opposite sign, so a residual admixture would need to be odd in field to matter. (ii) A change of contact configuration between loadings: unknown, since the number of loadings is not stated (P-58, P-64).

**Standard practice.** Antisymmetrization (P-38) is done; raw Ryx before antisymmetrization is not shown (P-15), optional.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), Fig. 4

### C-03: negative slope indicates dominant electron carriers

**Claim (verbatim).** "consistent with the ambient-pressure behavior [37], indicating dominant electron-type carriers." (p. 7)

**Internal evidence.** Only the sign of a single Hall slope at 10 K.

**Literature.** The ambient Hall sign in [37] is not in its abstract (C-002), so it was not checked.

**Alternatives.** (i) Multiband compensation: 2H-TaS2 has both electron- and hole-like Fermi-surface sheets, and the sign of a single low-field slope reflects mobility-weighted contributions, not simply the majority carrier. (ii) Anomalous Hall effect: the measurement is at 10 K, below the ambient freezing temperature (about 14 K) of the Mn moments; an anomalous term proportional to the magnetization, which is roughly linear in field in a spin glass, would be indistinguishable from an ordinary linear slope and could set or change its sign. Nothing in the paper separates these (P-39, P-9).

**Standard practice.** A carrier-type assignment usually rests on Hall data at several temperatures, ideally above the magnetic freezing, or a two-band fit, with the anomalous term separated using M(H) (P-39).

**Strongest reading.** The Hall slope at 10 K is negative at 5.3 and 9.9 GPa; whether electrons dominate the carriers is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), p. 7
- **Would settle it:** Hall data at temperatures well above the freezing temperature (for example 50-100 K) at the same pressures, or M(H) to separate an anomalous Hall term.

### C-04: R10K minimum near the Hall sign change

**Check.** Fig. 4 shows R10K falling from about 0.19 Ω at 5.3 GPa to a minimum of about 0.165 Ω near 14-19 GPa, then rising to a broad maximum near 85-90 GPa and falling above 90 GPa. As described.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: coincidence suggests electronic reconstruction

**Claim (verbatim).** "The coincidence between the Hall sign reversal and the resistance minimum suggests a pressure-driven electronic reconstruction." (p. 11)

**Internal evidence.** The coincidence is shown (C-02, C-04), but only to within the 9.9-14.2-19 GPa spacing of the data. No electronic-structure probe (quantum oscillations, calculation, spectroscopy) is offered.

**Literature.** None cited for this specific inference.

**Alternatives.** Changes in the CDW remnant (pristine CDW collapses near 7 GPa per [8], abstract C-007), in the Mn moments' anomalous Hall contribution (C-03), or in contact geometry or stress state of a solid-medium cell could each change both quantities. None is tested (P-9, P-51, P-52).

**Standard practice.** A claim of a Fermi-surface or band reconstruction normally needs a probe of the electronic structure; transport coincidences are suggestive only. The claim says "suggests", which matches a hypothesis.

**Strongest reading.** R10K and the Hall sign both change between about 10 and 15 GPa; whether this reflects an electronic reconstruction is open.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** quantum oscillations or band-structure calculations across 5-20 GPa, or Hall data above the freezing temperature showing the same sign change.

### C-06: three pressure regimes

**Check.** Fig. 4 supports the division as a description: negative α below about 10 GPa, positive α with rising R10K between about 14 and 90 GPa, superconductivity above about 100 GPa. "Electron-dominated" inherits the caveat of C-03, but as a label for the regime the description holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: c/a evolution may be relevant to superconductivity

**Claim (verbatim).** "This correlation raises the possibility that a pressure-induced electronic reconstruction, potentially associated with the evolution of c/a, may be relevant to the high-pressure transport behavior and superconductivity." (p. 11)

**Internal evidence.** The "correlation" is that the R10K decrease (above 90 GPa) and superconductivity (above about 100 GPa) occur at higher pressure than the c/a upturn (above about 75 GPa). Two features at different pressures in one sample, with no uncertainties on c/a (D-04), make a weak correlation. The claim is explicitly a possibility.

**Literature.** None specific.

**Alternatives.** Any monotonic pressure effect would produce features ordered in pressure; nothing links them causally.

**Standard practice.** P-9: an interpretation offered as a possibility is acceptable if labelled so, as it is.

**Strongest reading.** The pressure scales are ordered as described; their connection is a hypothesis, labelled as such.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 3(d) inset, Fig. 4
- **Would settle it:** c/a with uncertainties from a hydrostatic or synchrotron measurement, and transport and XRD on the same loading with matched pressures.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04 (E-06)
- Registry changes made in this phase: none
