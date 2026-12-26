# Group D: Exchange field, current and model

### D-01: Negative exchange field

**Claim (verbatim).** "implying a negative sign for the exchange field induced by RuOx" (p4)

**Internal evidence.** With a positive h_GdN, higher Tc for GdN parallel to the cooling field means the RuOx exchange field opposes the GdN one. The sign is therefore relative to the cooling-field direction. The direction of the RuOx moment is never measured. The positive h_GdN rests on a monotonic Tc(H) with a cusp (Fig. S4) that S4 itself attributes tentatively to GdN domains, and on literature.

**Literature.** The asymmetric-stack sign argument follows de Gennes-type switching; the source was not opened [C-006].

**Alternatives.** A moment coupled antiparallel to the cooling field (to another interfacial moment) with a positive exchange coupling gives the same data.

**Standard practice.** P-15: assumption not stated in the text.

**Strongest reading.** The effective field of the hard layer in Nb is antiparallel to the cooling field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S4; p4
- **Would settle it:** Element-resolved dichroism (Ru) after field cooling to fix the moment direction.
- **Summary:** The data fix the field direction relative to FC, not the sign of the coupling to the moment.

### D-02: h_RuOx = -0.004 meV

**Claim (verbatim).** "we obtain ℎRuOx to be −0.004 meV" (p7, S12)

**Internal evidence.** Re-solving Eqs. S4-S7 numerically gives tau_sf = 1.80 ps and h_RuOx = -0.0041 meV from the paper's inputs, so the arithmetic reproduces. The value scales inversely with the imported h_GdN (0.065 to 0.26 meV gives -0.0082 to -0.0020 meV) and changes with tau_so (0.1 to 0.4 ps gives -0.0065 to -0.0029 meV). Tc0 matters little (4.85-6.7 K: -0.0040 to -0.0043). No uncertainty is given. The main text cites ref. 37 for h_GdN, the SI ref. 39 [C-007].

**Literature.** h_GdN comes from another group's GdN/Nb/GdN films; the source was not opened.

**Alternatives.** Interface quality differs between laboratories and samples (compare C-03).

**Standard practice.** P-2, P-15.

**Strongest reading.** h_RuOx is a few microelectronvolts within this model, to roughly a factor of two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S12, Eqs. S4-S11; p7
- **Would settle it:** Fit h_GdN on a GdN/Nb film grown in the same run and quote the range.
- **Summary:** The value reproduces but carries a factor-of-two model uncertainty that is not stated.

### D-03: 30 times weaker field detectable

**Claim (verbatim).** "capable of detecting an exchange field more than 30 times weaker than that of GdN" (p7)

**Internal evidence.** h_GdN/h_RuOx = 0.129/0.004 = 32 within the model. It is a ratio from one fit; no noise floor in field units is given. Controls resolve about 2 mK against a 8 mK signal.

**Literature.** No outside source needed.

**Alternatives.** Same dependence on h_GdN as D-02.

**Standard practice.** P-2.

**Strongest reading.** The fitted field is about 30 times smaller than the assumed GdN field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p7, S12
- **Would settle it:** State the smallest resolvable dTc and convert it to meV.
- **Summary:** A fitted ratio, not a demonstrated detection limit.

### D-04: Current amplifies the shift

**Check.** Fig. 4a: the mean of the four FC values rises from about 8.0 mK at 0.05 mA to about 15.9 mK at 0.225 mA (ratios 1.6 to 2.3 per trace). The ZFC trace also rises to 3 mK at -0.225 mA, and values differ by up to about 5 mK between current directions, more than the error bars. One measurement series is shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The FC shift grows by about a factor of two over the current range.

### D-05: Model reproduces enhancement

**Claim (verbatim).** "The quasiclassical model qualitatively reproduces this enhancement" (p7, Fig. 4b)

**Internal evidence.** Fig. 4b plots |dTc| against q*xi0 with no relation to current, which the paper states. Re-solving Eqs. S4-S7 with these parameters, |dTc| is 8.0 mK at q = 0, 8.4 mK at q*xi0 = 0.2 and reaches 16 mK only near 0.56, where Tc has fallen from 3.2 to about 1.2 K (the plotted Fig. 4b reaches 16 mK near 0.54). The paper does not show the measured Tc(I).

**Literature.** Depairing by condensate momentum is standard; no source needed for the arithmetic.

**Alternatives.** Heating, vortex motion or a change of transition shape at high current could raise |dTc| instead.

**Standard practice.** P-15.

**Strongest reading.** The model gives an increase of |dTc| with depairing; whether it matches the data depends on a Tc suppression that is not reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Eqs. S4-S7
- **Would settle it:** Plot measured Tc against current beside the model Tc(q); this fixes q and tests the doubling.
- **Summary:** Doubling in the model needs Tc to fall to about a third, which is not shown.

### D-06: ZFC shift stays small

**Check.** Fig. 4a ZFC points stay between about 0 and 3 mK, below the FC traces at all currents.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ZFC trace stays well below the FC traces.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-04, D-05
- Registry changes made in this phase: splits or merges, or none: none
