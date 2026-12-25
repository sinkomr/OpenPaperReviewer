# Group C: Cited premises

### C-01: Thermal stability ordering

**Check.** Reference 26 gives 435 °C for the onset of InN decomposition in vacuum [C-001]. References 27–29 were checked for their records only, so the GaN and AlN values and the ordering InN < GaN < AlN rest on my recollection of the field, not on a source read in this run.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-001
- **Summary:** The InN value matches its source; the GaN and AlN values were not read and rest on recollection.

### C-02: InN forms only amorphous oxynitride

**Claim (verbatim).** "InN forms only weakly-bonded, amorphous indium oxynitride phases in atmosphere, reducing the potential for re-introduction of oxygen to the system during thermal removal.30,31" (Sec. 1, p. 2)

**Internal evidence.** The statement motivates InN over In.

**Literature.** Reference 30 reports an intermediate amorphous In-O-N phase that converts to bcc In2O3 once oxidized regions exceed about 5 nm, with about half the material In2O3 after six months [C-003]. Its samples are laser-ablated nanostructures on Si. Reference 31 reports XPS of chemisorbed In–NO and In–NO2 complexes and does not describe the oxide as only amorphous or weakly bonded [C-004].

**Alternatives.** Over hours to days only the amorphous stage may form, which is the regime of this work.

**Standard practice.** State the exposure time for which the statement is meant (P-14).

**Strongest reading.** Early air oxidation of InN gives an amorphous oxynitride; long storage can give In2O3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004
- **Would settle it:** O 1s and In 3d spectra of caps after the exposures used here.
- **Summary:** Reference 30 reports the amorphous phase as an intermediate that goes on to crystalline In2O3.

### C-03: In caps would reintroduce oxygen

**Claim (verbatim).** "Amorphous In has been demonstrated as a capping layer for GaN/AlN,25 but the tendency to form In2O3 in atmosphere can lead to a residual partial pressure of oxygen during the decapping process that could oxidize surface species." (Sec. 1, p. 2)

**Internal evidence.** No In-capped control is grown, and no oxygen partial pressure during decapping is reported.

**Literature.** Reference 25 did use an In cap on cubic GaN/AlN, removed it near 600 °C and saw sharp LEED spots; it reports no oxygen problem [C-002].

**Alternatives.** An In cap and an InN cap both leave metallic In to desorb; the difference in oxygen release may be small.

**Standard practice.** A side-by-side In-capped control would show the advantage (P-12).

**Strongest reading.** In caps have been used successfully; a possible oxygen drawback is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Matched In and InN caps with RGA during decapping.
- **Summary:** The drawback of In caps is neither tested nor sourced; the cited In cap worked.

### C-04: InN growth window

**Claim (verbatim).** "previous studies which show the ideal temperature window for high adatom mobility without competition with InN decomposition (400-470°C).26,39–41" (Sec. 2, p. 3)

**Internal evidence.** The growth temperature actually used is not stated.

**Literature.** Reference 26 reports that InN starts decomposing at 435 °C in vacuum and that nothing grew above 500 °C [C-001]. References 39–41 were checked for records only.

**Alternatives.** Under an In and N flux growth can proceed above the vacuum onset, but that is competition with decomposition, not its absence.

**Standard practice.** Report the substrate temperature used and how it was measured (P-7).

**Strongest reading.** InN grows below about 500 °C, with decomposition competing above about 435 °C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** State the growth temperature.
- **Summary:** Reference 26 puts the onset of decomposition in vacuum at 435 °C, inside the quoted window.

### C-05: Soft X-ray ARPES sees sub-monolayers

**Claim (verbatim).** "Soft X-ray ARPES measurements are highly sensitive to even sub-monolayer adsorbates and are therefore a highly sensitive probe of the success of the cap/decap procedure for contamination mitigation.25" (Sec. 3, p. 8)

**Internal evidence.** The claim turns the observation of bands into a contamination test with no stated threshold.

**Literature.** Reference 25 used 7 eV and 15–21 eV ARPES and says soft X-ray photon energies are used to lengthen the mean free path by a factor of 3–5, that is, to reduce surface sensitivity. It makes no sub-monolayer statement about them [C-002].

**Alternatives.** Calculation with assumed numbers: at 750 eV take an escape depth λ ≈ 1.5 nm (recalled, unverified) and a 0.25 nm adlayer; the substrate signal falls by 1 − exp(−0.25/1.5) ≈ 15%. For λ from 1 to 2 nm the loss is 12–22%. Bands can therefore survive a monolayer-scale adsorbate, and the 11 at.% O measured elsewhere need not erase them.

**Standard practice.** Calibrate the probe: show how the band contrast changes with known O coverage (P-15).

**Strongest reading.** Soft X-ray ARPES is surface sensitive; seeing bands shows that the overlayer is thin, not that it is absent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Band contrast against XPS O coverage on the same sample.
- **Summary:** The cited work says the opposite about soft X-rays and depth; band visibility is a weak test of sub-monolayers.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
