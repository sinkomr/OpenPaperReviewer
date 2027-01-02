# Group D: interpretation

### D-01: TaN–Si interface limits

**Claim (verbatim).** "These observations strongly suggest that the TaN to Si interface is the limiting factor in the TaN and TaN/Ta stacks." (§III.B)

**Internal evidence.** TaN and TaN/Ta have the same Qi with different bulk and top surfaces; inserting 10 nm Ta raises Qi about fourfold (Fig. 2).

**Literature.** [C-002] finds metal–substrate and substrate–air interfaces dominate CPW surface loss. [C-005] and [C-006] also find Ta on TaN far worse than Ta on other bases. [C-005] states the low Qi of Ta on TaN was reproduced on a second batch of chips, which supports the effect for that stack.

**Alternatives.** The buffer also changes what TaN grows on (strain, microstructure), the etched sidewall stack and possibly Ta–Si intermixing; substrate–air residue after etching could differ by chip. None is measured.

**Standard practice.** One chip per type as far as stated; no participation-ratio series (P-3, P-9).

**Strongest reading.** Direct TaN-on-Si growth goes with high loss, and the lower interface is the likeliest location.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; C-002
- **Would settle it:** A width/gap (participation) series with and without buffer, on replicate chips.
- **Summary:** The interface is a strong candidate, not an isolated cause.

### D-02: Interface, not film bulk

**Claim (verbatim).** "the dominant loss mechanism in these structures is not determined by the bulk properties of the superconducting film but rather by the metal-to-substrate interface" (§IV)

**Internal evidence.** Same argument as D-01, stated in the conclusion as 'strongly indicates'. Equal Qi for TaN and Ta-on-TaN does argue against a film-bulk limit.

**Literature.** [C-005] reaches the same for TaN seed thickness: bulk seed losses do not dictate Qi.

**Alternatives.** A lossy TaN region at the etched edge or in the first nanometres (material, not the Si interface) is common to both.

**Standard practice.** P-3, P-9.

**Strongest reading.** Bulk properties of the 200 nm film do not set the loss; its location at the substrate interface is likely but not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-005
- **Would settle it:** As for D-01.
- **Summary:** Film bulk is disfavoured; the specific interface is inferred.

### D-03: Low nc means strong coupling

**Claim (verbatim).** "the Ta buffer layer results in a much lower critical photon number. This suggests that the TLSs are strongly coupled to the electrical field and saturate with less power" (§III.B)

**Internal evidence.** Rests on the low nc of the buffered stack (B-07), a model-dependent fit parameter.

**Literature.** [36] [C-004] is a study of CPW coupling and design and reports nothing on TLS saturation or field coupling. [37] [C-003] shows a surface distribution of TLS from frequency shifts; it does not link a low nc to stronger coupling.

**Alternatives.** nc depends on TLS relaxation times and on how the applied field is converted to photon number, not only on coupling strength.

**Standard practice.** Not applicable.

**Strongest reading.** No inference about coupling strength follows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-003; C-004
- **Would settle it:** The fitted law with uncertainties on nc, and a source for the interpretation.
- **Summary:** The cited works do not supply the inference from low nc to coupling strength.

### D-04: Metal–air TLS with buffer

**Claim (verbatim).** "This lets us assume that in the stack with the buffer layer, we see Qi mostly influenced by surface TLSs at the metal-to-air interface" (§III.B)

**Internal evidence.** The paper words this as an assumption. It is argued from high fields at edges and the low nc; no measurement or simulation isolates the metal–air surface. The same edges concentrate field at the substrate–metal interface. Neither the Abstract nor §IV repeats it.

**Literature.** [C-002] (cited by the paper as [38]) finds metal–air participation 40–60 times below metal–substrate and substrate–air for equal layer parameters.

**Alternatives.** Substrate–air residue on the over-etched Si, or the remaining Ta–Si interface, can equally limit the buffered stack.

**Standard practice.** P-9.

**Strongest reading.** The limiting loss in the buffered stack is not located.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §III.B; C-002
- **Would settle it:** Surface-treatment or participation-ratio series on the buffered stack.
- **Summary:** A stated assumption; nothing isolates the metal–air interface from other surfaces.

### D-05: Nitrogen defects dominate TLS

**Claim (verbatim).** "This correlation suggests that nitrogen-related interfacial defects form a dominant source of TLS that limits resonator performance." (§IV; §III.C)

**Internal evidence.** Correlates nitrogen at the interface with disturbed contrast and high loss in one comparison (Figs. 2, 3). Nitrogen content, TaN growth on Si, strain and disorder change together. §IV says the correlation gives no direct proof of the microscopic mechanism, but goes on to name nitrogen-related defects as a dominant source.

**Literature.** [C-005], by the same group, reports Ta on a TiN seed, also reactively sputtered on Si with 2 sccm N2, at Qi ≈ 0.9×10^6 ([C-006]: 5×10^5); so nitrogen at the Si boundary need not by itself be very lossy.

**Alternatives.** Ta–Si–N amorphous phase, non-stoichiometric TaN, strain or bombardment damage specific to TaN.

**Standard practice.** P-3, P-12.

**Strongest reading.** Some feature of the direct TaN/Si growth is associated with high loss; nitrogen is one candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; C-005; C-006
- **Would settle it:** Interface controls varying nitrogen and disorder independently, with EELS quantification.
- **Summary:** Nitrogen's role is not separated from other features of TaN on Si.

### D-06: Consistent with less interface TLS

**Check.** The wording is only consistency. A buffer that changes the substrate–metal contact and lowers power-dependent loss (Fig. 2) is consistent with fewer interface two-level systems; it does not exclude other causes (see D-01, D-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The data do not conflict with an interface two-level-system origin.

### D-07: Interface control is pivotal

**Claim (verbatim).** "strongly supports the hypothesis that controlling the substrate-metal interface is pivotal for the performance of superconducting qubit circuitry" (Abstract; §IV)

**Internal evidence.** The buffer changes the substrate–metal side and Qi changes fourfold (Fig. 2).

**Literature.** That substrate–metal interfaces matter strongly is established [C-002] [C-001] and [C-005] finds the same with other seeds.

**Alternatives.** See D-01: the mechanism within the interface is open, which does not affect the general statement.

**Standard practice.** One comparison only.

**Strongest reading.** Substrate–metal interface control matters for this loss.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-002; C-005
- **Summary:** Read with established work, the general statement holds.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
