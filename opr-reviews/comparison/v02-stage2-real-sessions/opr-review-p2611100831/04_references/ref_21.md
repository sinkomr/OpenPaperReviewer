# Reference [21]: Dong, Xu, Ma, Natl. Sci. Rev. 11, nwae122 (2024)

**Why it is on the reading list.** Main outside support for claim F-03 and the sole citation (with [22]) for the "distinct approach"; one of four references behind the novelty claim F-04; also in the Jc comparison list [6, 24, 32, 21, 41] on p. 23.

## 1. Record

Record check: matches. Crossref DOI record (doi:10.1093/nsr/nwae122): authors Dong, Xu, Ma; National Science Review 11(11), article nwae122, published 30 March 2024 (open access, CC BY). Title, journal, volume, article number and year agree with the reference list on p. 1243 of the plain text.
Notices on the source: none found (no update or retraction notice in the Crossref record; OpenAlex marks it not retracted).

## 2. Access

Level reached: abstract (record, abstract and open-access locations only). Read at: https://api.crossref.org/works/10.1093/nsr/nwae122 and https://api.openalex.org/works/doi:10.1093/nsr/nwae122. The full text is open access (OUP and a PMC copy) but those hosts are blocked in this session (academic.oup.com, pmc.ncbi.nlm.nih.gov, www.ncbi.nlm.nih.gov, europepmc were refused), and Semantic Scholar's snippet service returned a rate-limit error. The body of the review was therefore not read.

## 3. What the source reports

- System, material or population: iron-based superconducting wires and tapes (a review).
- Method: literature review; fabrication of wires and tapes, factors governing current transport, grain-boundary characteristics, flux pinning and anisotropy, flexible conductor architecture, joints and insert coils (abstract).
- Conditions or regime: practical conductors for high-field use; the abstract does not mention polycrystalline pellets, room-temperature pelletization of precursor powders, or a compaction-pressure series.
- Main results (abstract level): the abstract promises an overview of state-of-the-art wires and tapes and of what limits their current-carrying performance. It says nothing on compaction pressure.
- Limitations its authors state: not available at abstract level.

Supporting quotation: "In this review, we start with the fabrication of iron-based superconducting wires and tapes and continue to discuss several key factors governing the current transport properties." (abstract)

What this does and does not settle: the abstract fits a use of [21] for transport Jc values of dense, textured conductors, which is how it appears in the Jc list on p. 23. It gives no basis either way for "pressure applied only during room-temperature pelletization of precursor powders". Wire fabrication by powder-in-tube involves compaction, drawing, rolling and sometimes hot pressing, so the review may well describe pressure steps; whether it describes room-temperature pressing of precursors as a separate variable is not known from the abstract. That is an inference about a source not read, and it is not used for any verdict.

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "A distinct approach is to apply pressure only during room-temperature pelletization of the precursor powders [21, 22]." (Introduction, p. 4) | That earlier work applied pressure only at the pelletization stage, before an ambient-pressure heat treatment | F-03 |
| "their results do not directly establish how room-temperature pelletization pressure, followed by complete pressure release and an identical ambient-pressure heat treatment, affects the final properties of fluorine-doped REFeAsO or PrFeAsO" ([20], [21], [22], [23] cited for the sentence group; p. 4) | That the cited work does not settle the question the paper addresses | F-04 |
| Bean-model values are "effective magnetic critical current densities ... rather than intrinsic transport Jc values for fully dense material as previously reported for IBS [6, 24, 32, 21, 41]" (p. 23) | Source of fully dense, transport-type Jc values used as a contrast | none registered as a separate claim (context for D-09 and D-10) |

## 5. Alignment

- Same system, material or population? Not established from the abstract. It covers iron-based wires and tapes in general, not F-doped REFeAsO pellets.
- Same regime? Wires and tapes made by powder-in-tube are not pellets pressed at 174 to 1044 MPa and then released; whether [21] treats pelletization pressure as a variable is unknown.
- Same quantity? For the Jc comparison, [21] is a plausible source of transport Jc of dense conductors (abstract). For F-03 not established.
- Experiment or theory? Review. A review can document a practice, but cannot by itself show a pressure-versus-property series.
- Does the source report the opposite, or a null result? Not established.

### Background check on the Jc / density / connectivity framing (C-002, opened)

The paper reads Jc through "porosity, intergrain connectivity, phase assemblage" (p. 23). Iida, Hanisch, Yamamoto (full text of arXiv v1, https://arxiv.org/pdf/2003.09146) support the general principle: "Another strategy for increasing the GB density per unit volume is densification, which also contributes to an improvement in connectivity by decreasing porosities." (MgB2 section). For Fe-based superconductors the review reports that the early polycrystalline LnFeAs(O,F) samples "were multiphase composites containing impurities and structural defects, such as cracks and an amorphous wetting phase", with Jc "one or two orders of magnitude lower than MgB2, which does not show weak-link behaviour", and describes the early samples as electromagnetically granular. It also states that macroscopic defects (cracks) impede the supercurrent flow. So the idea that density and connectivity limit the macroscopic Jc of a polycrystal is standard and the paper's wording (an "effective" Jc, not intrinsic) matches it. The review does not report a controlled density series for 1111 pellets and does not say that a density maximum implies a Jc maximum. I read arXiv v1, not the journal version.

## Search for earlier work on compaction or pelletization pressure

How I searched: one extended and one standard web search (scholarly terms: compaction pressure, pelletization pressure, pressing pressure, with iron-based, pnictide, Ba122, FeSe, SmFeAsO, MgB2, YBCO); about 20 OpenAlex full-record keyword searches (api.openalex.org) with variations on "pelletizing / pressing / green density / cold isostatic pressing" for iron pnictides, chalcogenides, 1111, 122 and for other sintered superconductors. Publisher sites were mostly blocked, so only works reachable through OpenAlex or Crossref abstracts, or arXiv, could be opened. Only works I opened are reported.

- Iron-based superconductors: found no study that varies room-temperature compaction or pelletization pressure of precursor powders and then reacts them at ambient pressure. Pressure studies that came up were of different kinds: hydrostatic pressure on crystals or granular samples (for example the BaFe2(As,P)2 pressure-cycling paper, doi:10.1088/1361-6668/ae702f, abstract opened, crystals in a pressure cell), high-pressure sintering of wires, hot pressing and spark plasma sintering. One of these I opened, [20] Azam et al. on SmFeAsO0.80F0.20 (C-051, abstract): pressure of 45 MPa during heating, and "increased sample density is ineffective on the superconducting properties in the presence of the impurity phases". That is pressure during heating, which is the category the paper itself excludes.
- Closest analogous case opened: Kang et al. 2019, MgB2 (C-050, doi:10.9714/psac.2019.21.2.040, abstract). Powder mixtures were uniaxially pressed at 1 ton or 3 tons, with or without cold isostatic pressing, then reacted identically at 650 C. Higher pressing pressure gave higher apparent density; "The compaction methods (uniaxial pressing and CIP) did not affect the formation of MgB2 and superconducting critical temperature (Tc) of MgB2, but affected the critical current density (Jc) of MgB2 significantly." Higher density gave higher Jc at 5 K and 20 K (0 to 5 T). This is a different material and an in situ reaction, but it is the same design (vary pressing pressure, fixed heat treatment).
- Candidates seen in search results but not opened (listed so the gap is visible, not used): the Korean MgB2 and Turkish YBCO molding-pressure papers surfaced by the web search were on blocked hosts; (Ba,Na)Fe2As2 high-pressure sintering (arXiv:2004.10423) was not opened.

Result: within the access I had, I found no earlier study of room-temperature compaction pressure on sintered F-doped REFeAsO or other iron-based superconductors, and I found one analogous design in MgB2 (abstract only). This is a limited search (abstract-level access, blocked publishers); it does not show that no such study exists.

**Phase 7 correction.** A later arXiv search for "pelletization pressure" found an earlier iron-based study that this search missed: Ding et al., arXiv:1110.4532 (C-300, full text opened). SmFeAsO0.8F0.2 precursors were pressed at 8-20 MPa and sintered at 1160 C for 60 h; the pelletizing pressure set the density, and magnetic Jc, volume fraction and flux pinning were compared. It is not cited by the paper under review. The statement above that no earlier room-temperature compaction study of F-doped REFeAsO was found is therefore withdrawn. The consequence for F-04 below is unchanged in verdict: the sentence concerns the works [20]-[23].

## 6. Citation verdict

Could not access. Only the abstract was read, and it does not settle whether [21] describes room-temperature pelletization of precursor powders or compaction pressure effects. The abstract (wires and tapes) suggests that [21] may not be a study of pelletization pressure at all, but that is an inference, and the sentence in the paper says only that pressure is applied "only during room-temperature pelletization" without claiming that [21] varied it.

## 7. Consequence

- F-03: cannot be checked against the body of [21]. Do not give a negative verdict resting on [21]; [22] (title: pelletization pressure in (Bi,Pb)-2223) is the better-matched citation by title but was not read here. Suggest Cannot Evaluate for the [21] half, with the unread status stated.
- F-04: the novelty statement is not contradicted by anything opened. No earlier iron-based compaction-pressure series was found in a limited search; an analogous MgB2 series exists (C-050), so the idea of studying compaction pressure is not new in itself, but the paper restricts the claim to F-doped REFeAsO or PrFeAsO and to "do not directly establish". No change recommended beyond noting that [21] is unread (Phase 7: see the correction above; an earlier Sm1111 pelletizing-pressure study, C-300, exists).
- Phase 3 files do not exist yet; no edits made.

Citation id in the citations table: C-013

## Citations used in this file

```json
[
  {
    "id": "C-013",
    "reference": "C. Dong, Q. Xu, Y. Ma, Towards high-field applications: high-performance, low-cost iron-based superconductors, Natl. Sci. Rev. 11, nwae122 (2024)",
    "identifier": "doi:10.1093/nsr/nwae122",
    "url": "https://api.crossref.org/works/10.1093/nsr/nwae122 (record and abstract); https://api.openalex.org/works/doi:10.1093/nsr/nwae122 (abstract, locations)",
    "used_for": [
      "F-03",
      "F-04",
      "checklist",
      "references"
    ],
    "access": "abstract",
    "status": "confirmed",
    "error": null,
    "quote": "In this review, we start with the fabrication of iron-based superconducting wires and tapes and continue to discuss several key factors governing the current transport properties.",
    "note": "Record matches (authors, title, journal, volume 11, article nwae122, 2024); no update or retraction notice in Crossref. Full text (OUP, PMC) not reachable from this session, so the body was not read; the abstract describes wires and tapes and does not mention room-temperature pelletization of precursor powders. Confirmed here means the record and abstract were read, not that the sentence in the paper was checked against the body."
  },
  {
    "id": "C-002",
    "reference": "K. Iida, J. Hanisch, A. Yamamoto, Grain boundary characteristics of Fe-based superconductors, Supercond. Sci. Technol. 33, 043001 (2020)",
    "identifier": "doi:10.1088/1361-6668/ab73ef",
    "url": "https://arxiv.org/pdf/2003.09146 (arXiv v1, full text); record at https://api.crossref.org/works/10.1088/1361-6668/ab73ef",
    "used_for": [
      "D-10",
      "E-07",
      "P-27",
      "checklist",
      "methods"
    ],
    "access": "full_text",
    "status": "confirmed",
    "error": null,
    "quote": "Another strategy for increasing the GB density per unit volume is densification, which also contributes to an improvement in connectivity by decreasing porosities.",
    "note": "Read arXiv v1 (2003.09146), not the journal version. That sentence is in the MgB2 section. For Fe-based superconductors the review says early polycrystalline LnFeAs(O,F) samples 'were multiphase composites containing impurities and structural defects, such as cracks and an amorphous wetting phase' and had Jc 'one or two orders of magnitude lower than MgB2, which does not show weak-link behaviour'; it describes macroscopic cracks as impeding supercurrent flow and the early samples as showing electromagnetic granularity."
  },
  {
    "id": "C-050",
    "reference": "M.-J. Kang, J. Joo, B.-H. Jun, K. N. Choo, C.-J. Kim, Effects of a compaction method for powder compacts on the critical current density of MgB2 bulk superconductors, Prog. Supercond. Cryog. 21(2), 40 (2019)",
    "identifier": "doi:10.9714/psac.2019.21.2.040",
    "url": "https://api.openalex.org/works/doi:10.9714/psac.2019.21.2.040",
    "used_for": [
      "F-04"
    ],
    "access": "abstract",
    "status": "confirmed",
    "error": null,
    "quote": "The compaction methods (uniaxial pressing and CIP) did not affect the formation of MgB2 and superconducting critical temperature (Tc) of MgB2, but affected the critical current density (Jc) of MgB2 significantly.",
    "note": "Analogous case (MgB2, not an iron-based superconductor). Uniaxial pressing at 1 ton or 3 tons, with or without cold isostatic pressing at 1800 kg/cm2, before a common heat treatment at 650 C. Abstract only; volume and page from the OpenAlex record, not checked against the publisher."
  },
  {
    "id": "C-051",
    "reference": "M. G. Azam, T. Zajarniuk, K. Kwatek, P. Mele, S. J. Singh, Effect of spark plasma sintering on the superconducting properties of Sm-based oxypnictide, Cryogenics 150, 104125 (2025)",
    "identifier": "doi:10.1016/j.cryogenics.2025.104125",
    "url": "https://api.openalex.org/works/doi:10.1016/j.cryogenics.2025.104125",
    "used_for": [
      "F-04"
    ],
    "access": "abstract",
    "status": "confirmed",
    "error": null,
    "quote": "suggesting that an increased sample density is ineffective on the superconducting properties in the presence of the impurity phases.",
    "note": "This is the paper's own ref [20]. Pressure of 45 MPa is applied during heating (SPS), and comparison samples are made at ambient pressure and at 500 MPa gas pressure. Abstract only."
  }
]
```
