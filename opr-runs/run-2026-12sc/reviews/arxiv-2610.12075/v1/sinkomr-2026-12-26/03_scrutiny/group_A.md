# Group A: Samples, setup and prior work

### A-01: Limits of the earlier specific-heat analysis

**Claim (verbatim).** "specific heat measurements have suggested a multigap superconducting state with a large disparity between gap magnitudes, although the analysis relies on extrapolations to low temperatures and fitting over a limited temperature range" (p. 1)

**Internal evidence.** None; it describes [11].

**Literature.** [11] reports gaps of 0.372 and 1.93 meV from a two-band description, so the first half is right [C-003]. It also reports specific heat measured down to 0.05 K, which the preprint calls two orders of magnitude below Tc. The smaller gap therefore does not rest on an extrapolation to low temperature. Separate power-law and exponential fits are used above and below about 1.5 K, so "limited temperature range" has some basis.

**Alternatives.** The authors may mean the subtraction of a residual term and the lattice term; the sentence does not say so.

**Standard practice.** A criticism of prior work names what was extrapolated.

**Strongest reading.** [11] reports two very different gaps, obtained by fitting a two-band form after subtracting a residual term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** a statement of which extrapolation is meant.
- **Summary:** The two gaps are as reported in [11], but [11] measured to 0.05 K rather than extrapolating to low temperature.

### A-02: Field robustness as an open question

**Claim (verbatim).** "An important unresolved question is whether these distinct spectroscopic energy scales possess different magnetic-field robustness and how their suppression relates to the loss of global zero resistance." (p. 1)

**Internal evidence.** Asserted. The paper says [15] differs "quantitatively" in gap size but does not mention that [15] measured the field dependence.

**Literature.** [15] applies fields to 2000 Oe to a two-gap contact, fits both gaps with Δ0·sqrt(1 − H/Hc2), and its Fig. 3d shows the fitted curves for the small and large gap reaching zero near 1.3 and 1.6 kOe (read from the figure, ±0.1 kOe) [C-002]. So the first half of the question has been addressed, with field scales 3 to 5 times lower than those reported here. The relation to zero resistance is not treated there.

**Alternatives.** The paper's question could mean field robustness at the larger gap values seen here; it does not say so.

**Standard practice.** A measurement that repeats a published one states the published result and discusses the difference (P-15).

**Strongest reading.** The relation of the spectroscopic field scales to zero resistance had not been tested; field dependence of two gaps had been measured once.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** a comparison of the two sets of field scales, with sample Tc, Hc2 and field direction.
- **Summary:** Ref. [15] already measured two-gap field dependence and found scales several times lower; the paper omits the comparison.

### A-03: Thermalization and broadening

**Claim (verbatim).** "we achieve excellent thermalization and minimize spurious broadening effects at the contact interface." (p. 2)

**Internal evidence.** Sample and leads are immersed in liquid 3He. No thermometry, heating test or comparison with another cooling scheme is shown. The fitted Γ is 0.28 and 0.47 meV, against kB·T = 0.028 meV at 330 mK and 0.0078 meV at 90 mK, so broadening is 10 to 60 times the thermal scale and is set by something else.

**Literature.** [22] describes the immersion-cell design and supports better thermal coupling in such cells [C-014]; it does not measure point-contact broadening.

**Alternatives.** Disorder or inelastic scattering at the Ag–PdTe interface is the usual source of Γ [C-005].

**Standard practice.** Broadening is compared across contacts or bias ranges (P-9).

**Strongest reading.** Immersion cooling gives good thermal contact to the sample and leads.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 5 (Γ values); C-014
- **Would settle it:** Γ compared between immersed and vacuum mounting on the same contact.
- **Summary:** Immersion is described, but the large fitted Γ shows broadening was not shown to be minimized.

### A-04: Resistive transition

**Check.** Fig. 1b shows resistivity falling from about 3.15 µΩ cm to zero between about 4.65 and 4.4 K at zero field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1b shows zero resistance at about 4.4–4.5 K.

### A-05: Non-thermal regime

**Claim (verbatim).** "The resistance and zero-bias conductance show distinct behaviors below Tc, indicating that the point contact is not in the thermal regime and preserves spectroscopic sensitivity to superconductivity." (Fig. 1 caption)

**Internal evidence.** G0(T) rises to about 0.0333 Ω^-1 near 2 K and falls to 0.0302 Ω^-1 at 0.33 K while the sample resistance stays zero. This shows that G0 is not set by a series sample resistance.

**Literature.** The accepted tests of the spectroscopic regime use contact size against mean free path, and the absence of critical-current dips [C-005].

**Alternatives.** A temperature-dependent contact with local heating would also give G0 unlike ρ(T). The spectra show no conductance dips and follow a BTK shape, which argues against strong heating; the paper does not make that argument.

**Standard practice.** A Sharvin or Wexler estimate of contact size (P-9). None is given.

**Strongest reading.** The junction conductance has its own temperature dependence with an Andreev-like shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-005
- **Would settle it:** contact resistance, normal-state resistivity and mean free path giving a contact-size estimate.
- **Summary:** G0(T) rules out a series sample resistance but does not by itself show a ballistic contact.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
