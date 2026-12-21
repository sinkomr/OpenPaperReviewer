# Reference [38]: Sugai, Murase, Kawamura, Solid State Commun. 23, 127 (1977)

**Why it is on the reading list.** High priority in Phase 1: basis of the Raman assignment that supports the SnTe-formation claim (claims A-03, A-07, A-08, A-09)

## 1. Record

Record check: matches. OpenAlex (https://api.openalex.org/works/doi:10.1016/0038-1098(77)90665-2) lists the title "Observation of soft TO-phonon in SnTe by Raman scattering", authors S. Sugai, K. Murase, H. Kawamura, Solid State Communications vol. 23, issue 2, pp. 127-129, 1977, DOI 10.1016/0038-1098(77)90665-2. All fields agree with the paper's entry [38] (the paper omits the issue number and page range end, which is not an error).
Notices on the source: none found (OpenAlex `is_retracted` = false; no correction or concern seen in the record. The publisher page was not reachable, so this is a weak check).

## 2. Access

Level reached: metadata only. Read at: https://api.openalex.org/works/doi:10.1016/0038-1098(77)90665-2 (bibliographic record, no abstract). The Elsevier landing page (linkinghub.elsevier.com, www.sciencedirect.com) returned HTTP 403 through the session proxy; no open-access copy, no abstract and no preprint was found; a web search returned only the bibliographic record. Crossref returned HTTP 429 on one retry and was not used for this source.

## 3. What the source reports

Not read. Everything below is limited to what the title, the bibliographic record and *other sources I did open* say about it, and is therefore unverified as a statement about [38]'s content.

- System, material or population: SnTe (title). Sample type (single crystal, carrier density) not seen.
- Method: Raman scattering (title).
- Conditions or regime: not seen. The title concerns a *soft transverse-optic (TO) phonon*, which in SnTe is tied to the cubic-to-rhombohedral (ferroelectric-type) transition at low temperature. A secondary source I opened (Li et al., arXiv:2201.08031, Phys. Rev. B 105, 014308) states that in SnTe "the TO zone center phonon softens completely ... where the transition temperature depends sensitively on the charge carrier concentration" and finds T_c of about 60 K by x-ray diffraction on a single crystal. That paper does not describe [38]'s content.
- Main results: not seen.
- Limitations its authors state: not seen.

Secondary use of [38] by an opened source: Jamwal et al. (arXiv:2305.02046, Sn1.03-2xInxGaxTe bulk) cite Sugai et al. together with Pine and Dresselhaus (the elemental-tellurium Raman paper) for "the A1 symmetry (optical phonon) and ETO ... breathing modes of tellurium in SnTe" (p. 15). The SnAs paper (Sharma et al., arXiv:2109.10527) states "In SnTe also, Raman modes are observed after slight doping [29] or at low temperatures after a structural transformation [35]" with other references (not [38]). Neither source quotes [38]'s own wording.

Supporting quotation: none from [38] (not read).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "In the ideal rock-salt SnTe structure, Sn and Te atoms sit on centers of inversion symmetry, so the zone-center optical phonons are formally Raman-inactive; the modes observed here become Raman active because of the local symmetry breaking around Te sites caused by the intrinsic Sn vacancies characteristic of p-type SnTe [38]." (Results, printed p. 5) | That [38] establishes vacancy-induced local symmetry breaking as the reason the zone-centre optical modes of SnTe appear in Raman | A-07 |
| "The vertical black lines mark the mode positions reported in the literature [38,39]." (Fig. 1 caption, printed p. 4) | That [38] (with [39]) reports the Raman mode positions of SnTe drawn in Fig. 1c | A-03, A-08 |

## 5. Alignment

- Same system, material or population? Unknown (not read). Title says SnTe, so plausibly bulk/single-crystal SnTe, not a PLD film on Bi2Te3-buffered sapphire.
- Same regime (temperature, scale, geometry, dose, population)? Unknown. The title implies a temperature-dependent soft-mode study, i.e. low-temperature behaviour, whereas the paper's spectra are room temperature (532 nm, 50x objective, Fig. 1c).
- Same quantity? Cannot be judged. The paper uses [38] for two different things (a mechanism for Raman activity, and literature peak positions); I could verify neither.
- Experiment or theory, and does the paper treat it as the right one? Experiment (title); the paper treats it as an authority for a symmetry-breaking mechanism that the title alone does not state.
- Does the source report the opposite, or a null result? Unknown.

## 6. Citation verdict

Could not access: only the bibliographic record could be reached (publisher page blocked, no open copy found), so whether [38] attributes Raman activity to Sn vacancies cannot be judged. The title (soft TO phonon) suggests a different emphasis (a temperature-dependent soft mode) from the paper's vacancy-activation statement, but a title does not settle the point.

## 7. Consequence

- A-07 (citation: vacancy-induced local symmetry breaking attributed to [38]): the verdict cannot be "Supported" on [38]; it stays unverified/Cannot Evaluate for the specific attribution unless a reviewer opens [38]. If the Phase 3 verdict is set from the paper's own evidence alone, A-07 should be recorded with "[38] not opened".
- A-08 (assignment of 91, 119, 139 cm-1 to SnTe TO/A1/LO modes): [38] cannot be used as support; see ref_extra_manjon.md and ref_extra_qin.md for why positions alone do not discriminate SnTe from Te.
- A-03 (phase-pure SnTe, no secondary phases): the Raman evidence offered, with [38] unread, does not by itself exclude elemental Te (see ref_extra_manjon.md).
- No Phase 3 file edited (they do not exist yet).

Citation id in the citations table: C-001
