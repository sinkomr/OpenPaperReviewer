# Group B: Band structure and ground state

### B-01: Band structure measured

**Check.** Figs. 1-3 show micro-ARPES dispersions from the device. An independent laser micro-ARPES study of the same monolayer exists (C-002) and cites this work.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1-3; C-002
- **Summary:** The measurements are shown.

### B-02: Agreement with HSE

**Claim (verbatim).** "Observed dispersions agree with the Heyd–Scuseria–Ernzerhof (HSE) calculations" (Abstract)

**Internal evidence.** Figs. 1e-g and S3a overlay HSE bands on one half of each cut. The number, ordering and overall dispersion of the occupied bands match. No metric, E_F alignment rule or momentum-scaling statement is given. At the EDC momentum, the dagger band at Gamma sits near -0.37 eV against about -0.32 eV in the HSE overlay, and at Y near -0.48 eV against about -0.54 eV (reading uncertainty about 0.02 eV). The offsets, about 50-60 meV and of opposite sign, exceed the stated 20 meV resolution and are not discussed.

**Literature.** The later laser study (C-002) finds that its PBE-based DFT underestimates this monolayer's dispersion, and that U = 2.5 eV is needed to place the valence bands; it does not test HSE.

**Alternatives.** Agreement of overall dispersion would also be obtained with other functionals or with modest U, which were not compared beyond PBE.

**Standard practice.** A quantitative comparison needs peak positions from EDC/MDC fits with uncertainties (P-13, P-11).

**Strongest reading.** The occupied HSE bands reproduce the measured ones in number, order and dispersion, to within about 0.1 eV. That is the ordinary meaning of agreement between ARPES and a DFT calculation, and it is what the claim says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1e-g, 2, S3a; C-002
- **Would settle it:** Fitted peak positions against calculation, with the energy offset stated.
- **Summary:** Qualitative agreement is shown; unreported offsets of about 60 meV are a caveat.

### B-03: HSE against PBE

**Check.** In Fig. S3a the PBE dagger band at Gamma lies near -0.2 eV and the HSE one near -0.3 eV, against data near -0.38 eV, so HSE is visibly closer. The comparison is by eye.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3a
- **Summary:** HSE is visibly closer than PBE for the dagger band.

### B-04: Insulating ground state without strong correlations

**Claim (verbatim).** "establishing the insulating ground state without strong electronic correlations" (Abstract)

**Internal evidence.** ARPES records occupied states. At neutrality the top of the star band reaches E_F within resolution and no conduction state is seen, so neither a gap nor its size is measured. The evidence for a gap is the HSE calculation (0.237 eV), accepted because its valence bands resemble the data, which do not constrain the conduction-band position.

**Literature.** The paper's ref. 31 reports an activation gap of 20-30 meV at charge neutrality in this monolayer (C-001), about a tenth of the HSE value, and the paper does not mention it. Later DFT (33 meV) and DFT+U (49 meV at U = 2.5 eV) work reports weak correlations from linewidths, without detecting the conduction band (C-002). Transport therefore supports an insulating neutral state, and outside work supports weak correlation, but neither follows from this paper's data alone.

**Alternatives.** A semimetal or a very small gap would give the same occupied spectra (PBE gives 46 meV and also has similar valence bands, Fig. S3a). The sample may also be slightly hole doped, as in C-002.

**Standard practice.** A gap needs a probe of unoccupied states, pump-probe or tunnelling, or transport (P-14).

**Strongest reading.** The occupied bands are consistent with a gapped one-particle calculation and show no gross correlation-driven reconstruction; the insulating state itself is known from transport, not established here.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, Figs. 1f-g, S3a; C-001; C-002
- **Would settle it:** Direct observation of the conduction band, or a gap measurement on the same device.
- **Summary:** ARPES here sees no gap; the HSE gap is about ten times the cited transport gap.

### B-05: Calculated gaps

**Claim (verbatim).** "our PBE calculations produce an indirect gap of 0.0461 eV, whereas our HSE calculations predict a larger gap of 0.237 eV. The HSE result indicates that the charge-neutral monolayer TaIrTe4 is gapped" (p. 6)

**Internal evidence.** The numbers are calculation outputs (PBE 46.1 meV, HSE 237 meV). That the monolayer is gapped at neutrality agrees with transport.

**Literature.** The size does not agree: 20-30 meV by activation (C-001); 33-49 meV in DFT and DFT+U (C-002); 21 meV at Gamma in the DFT of ref. 32 (C-005).

**Alternatives.** HSE may overestimate the gap for this compound, or screening by graphene and graphite may reduce it; neither is examined.

**Standard practice.** Compare a calculated gap with the measured one where it exists (P-14).

**Strongest reading.** Calculations give a gapped neutral monolayer; 237 meV is not shown to be its gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; C-001; C-002
- **Would settle it:** State the transport gap and discuss the difference.
- **Summary:** Gapped is consistent with transport; the 237 meV size is not validated.

### B-06: SOC opens the gap

**Check.** The paper states it and includes SOC throughout; no with/without comparison is shown. Guo et al. (C-003) report a semimetal without SOC and a 32 meV insulator with Z2 = 1 when SOC is included.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** Agrees with the cited earlier calculation.

### B-07: Earlier SOC omission

**Claim (verbatim).** "previous studies may have overlooked SOC and its consequences. For example, in the PBE band structure reported by Zhao et al. [37], the omission of SOC results in a semimetal" (p. 6)

**Internal evidence.** The statement concerns ref. 37 (Zhao et al.).

**Literature.** Only a reconstructed abstract of ref. 37 could be read (C-007); it calls the monolayer a topological insulator and does not mention SOC.

**Alternatives.** None testable from the paper.

**Standard practice.** Check the cited band structure.

**Strongest reading.** Not decidable from what was read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6; C-007
- **Would settle it:** The full text of ref. 37.
- **Summary:** The cited paper's full text was not reached.

### B-08: Valence van Hove singularity

**Check.** Fig. S5a shows an HSE DOS peak at -0.05 eV. The text adds that it is not resolved experimentally, although 50 meV exceeds the quoted 20 meV resolution; linewidths are the likelier limit. The later laser study observes a saddle point at -52 meV (C-002).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5a; C-002
- **Summary:** Calculated position is as stated and matches a later measurement.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
