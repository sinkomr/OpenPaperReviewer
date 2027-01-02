# Group A: premises, samples and methods

### A-01: two magnetic ground states

**Check.** Refs. [13] and [15] report both ferromagnetic and antiferromagnetic crystals depending on growth [C-001, C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Opened sources report both ordering types.

### A-02: magnetoelectric response of the AFM phase

**Claim (verbatim).** "AFM-EuCd2As2 has a nonzero magnetoelectric response due to its symmetry breaking with spin configuration" (abstract, p. 2)

**Internal evidence.** None: asserted, no reference at the sentence, not measured.

**Literature.** The AFM phase is described as A-type, with in-plane ferromagnetic Eu layers stacked antiferromagnetically along c [C-002].

**Alternatives.** Symmetry argument (established crystallography, not a source opened here): an inversion centre sits on each Eu site. Inversion about layer 0 maps layer n to -n, and spins (axial vectors) do not change. In A-type order layers n and -n carry the same moment, so inversion survives the magnetic order. A linear magnetoelectric tensor is odd under inversion and therefore vanishes. A quantized axion response is a different thing and needs a topological insulator, which the paper does not show.

**Standard practice.** A magnetoelectric claim names the magnetic point group and the allowed tensor components.

**Strongest reading.** The AFM order breaks time reversal combined with no inversion breaking; no magnetoelectric response is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-002 for the magnetic structure; symmetry argument above
- **Would settle it:** the magnetic point group used and the magnetoelectric tensor components it allows.
- **Summary:** No evidence is given, and A-type order on this lattice appears to keep inversion, which forbids a linear magnetoelectric effect.

### A-03: ideal Weyl candidate

**Claim (verbatim).** "FM-EuCd2As2 is an ideal candidate for studies of Weyl physics because of its minimum number of Weyl points with opposite chirality." (abstract)

**Internal evidence.** None; imported premise.

**Literature.** Ref. [4] predicts a single Weyl pair for the field-polarized state, B above 1.6 T along c, not for the zero-field in-plane ferromagnet [C-007]. Ref. [13] computes a single pair for moments along c and reports its own FM crystals with about 1e20 cm-3 carriers and the chemical potential about 100 meV from the Fermi level it targets [C-001]. Ref. [16] finds that canting changes where the nodes sit [C-006]. Not cited: Santos-Cottin et al. report from transport, optics and photoemission that EuCd2As2 is a semiconductor with a 0.77 eV gap [C-004]. Their crystals are antiferromagnetic, so this does not directly measure the FM crystals here.

**Alternatives.** The topological character depends on sample and doping; nothing in this paper tests it.

**Standard practice.** A paper relying on the classification would state that it is disputed.

**Severity note.** Page 2 states the condition (one pair "when the spin configuration is lying along the c-axis") and the abstract says "candidate"; no result rests on the premise, so a caveat suffices.

**Strongest reading.** FM EuCd2As2 has been proposed, from calculations, as a single-pair Weyl candidate when the moments point along c; that classification is contested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001, C-004, C-007
- **Would settle it:** optical or photoemission measurement of the gap and Fermi level on the crystals studied.
- **Summary:** It is a contested theoretical proposal for a c-polarized state, and the contrary evidence is not mentioned.

### A-04: 6 cm-1 resolution

**Claim (verbatim).** "cryogenic polarized Raman spectroscopy with 6-cm-1 resolution" (p. 2)

**Internal evidence.** 6 cm-1 = 6 x 0.12398 meV/cm-1 = 0.74 meV. Fig. 2c gives widths of about 0.19 to 0.20 meV (1.5 to 1.6 cm-1) for peaks I and II at low temperature, and 0.30 meV for III, with error bars near 0.005 meV. A measured width cannot be smaller than the instrument response unless it was deconvolved, and no deconvolution is described. The spectra in Fig. 3b do show II with a width near 0.2 meV, so the instrument was apparently better than stated.

**Literature.** Not applicable.

**Alternatives.** (a) The resolution figure is wrong; (b) the widths are deconvolved and the step is not described; (c) "width" is not a full width at half maximum. The paper does not say which.

**Standard practice.** State the measured instrument function (a laser or lamp line) and how it enters the fits (P-9).

**Severity note.** The spectra themselves (Fig. 3b, II about 0.2 meV wide) resolve such widths, so correcting the resolution figure or describing the deconvolution leaves the conclusions as written.

**Strongest reading.** The data resolve narrower lines than 6 cm-1 allows; the resolution figure or the width procedure is misstated or incompletely described.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 2c
- **Would settle it:** a measured instrument line shape at the same slit setting and the fitting procedure.
- **Summary:** Fitted widths are about four times narrower than the stated resolution.

### A-05: power avoids heating

**Claim (verbatim).** "An excitation power of less than 500 µW is employed to avoid laser-induced heating." (p. 14)

**Internal evidence.** No power series, Stokes/anti-Stokes check or estimate. Calculation (uniform disk source on a semi-infinite solid, dT = P_abs/(4 k a)), assuming absorbed power 0.3 mW and spot radius a = 0.7 um; the thermal conductivity k of these crystals at low temperature is not known to this review:

| k (W/m K) | 1 | 3 | 10 | 30 |
|---|---|---|---|---|
| dT (K) | 107 | 36 | 11 | 3.6 |

dT scales as P_abs/(k a). The DCP differs between 4.2 and 10 K (Fig. 3d), which argues against the largest values at the powers actually used.

**Literature.** Not applicable.

**Alternatives.** The local temperature may exceed the cryostat reading, shifting every temperature near 4 to 30 K.

**Standard practice.** Power dependence at base temperature (P-11).

**Strongest reading.** Power was kept below 500 uW; absence of heating is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14
- **Would settle it:** peak positions and DCP against laser power at 4.2 K.
- **Summary:** No measurement or estimate bounds the local temperature.

### A-06: in-plane spins

**Claim (verbatim).** "The EuCd2As2 undergoes an FM phase transition at around 26 K, with the spins aligned in-plane (red arrows)." (p. 3)

**Internal evidence.** Fig. 2d shows a step in susceptibility at 26 K.

**Literature.** Ref. [13] confirms a transition near 26 K and an easy ab plane, and also quotes neutron work that finds the FM moments canted about 30 degrees out of plane [C-001]; ref. [16], cited by the paper, is that neutron study [C-006].

**Alternatives.** With canting, each domain has a nonzero Mz at zero field.

**Standard practice.** State the canting, since the argument on p. 6 uses Mz.

**Strongest reading.** Ordering at 26 K with an easy plane; the moments are reported canted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001, C-006
- **Would settle it:** neutron or dichroism data on this batch.
- **Summary:** The transition is supported; a reported 30-degree canting is omitted.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
