# Reference [30]: "Mezzi et al." (record: Kaciulis, Mezzi et al.), Surf. Interface Anal. 42, 692 (2010)

**Why it is on the reading list.** Only support, with [29], for the validity of EDX as a compositional probe of F-doped 1111 (claim F-09); the EDX-derived fluorine content xact underlies B-06, B-08, B-11 and E-05.

## 1. Record

Record check: mismatch in the first author. As cited (p. 1267 of the plain text): "Mezzi et al., 'Chemical composition of superconducting SmFeAsO doped with fluorine,' Surface and Interface Analysis, vol. 42, p. 692-695, 2010". As found (Crossref, doi:10.1002/sia.3217): authors S. Kaciulis, A. Mezzi, C. Ferdeghini, A. Martinelli, M. Tropeano; Surf. Interface Anal. 42(6-7), 692-695, published 25 Feb 2010. Title, journal, volume, pages and year agree. A. Mezzi is the second author, so the intended work is identified; the citation carries the wrong first author (a record issue, not a content issue).
Notices on the source: none found (Crossref has no update notice; OpenAlex not retracted).

## 2. Access

Level reached: abstract (Crossref and OpenAlex records). Read at: https://api.crossref.org/works/10.1002/sia.3217 and https://api.openalex.org/works/doi:10.1002/sia.3217. The publisher host (Wiley) and the repository copy named by OpenAlex (hdl.handle.net) were blocked. Full text not read.

## 3. What the source reports

- System, material or population: SmFeAsO with and without F doping, bulk samples prepared by thermal synthesis of powders; some samples "further pressed and sintered at 1300 C".
- Method: X-ray powder diffraction, resistivity, SEM-EDS, and X-ray photoelectron spectroscopy (XPS). Surface composition and chemical states were measured by XPS before and after Ar-ion sputtering; for bulk composition samples were scraped with a superfine diamond file and moved at once into the XPS apparatus.
- Conditions or regime: surface and near-surface chemistry; the abstract stresses that the in-depth distribution of fluorine and the contribution of surface oxides were revealed.
- Main results (abstract level): the abstract gives no fluorine content, no EDS result and no statement about the accuracy of fluorine quantification.
- Limitations its authors state: not available at abstract level.

Supporting quotation: "The samples were also characterized by resistivity measurements and SEM-Energy Dispersive Spectroscopy (EDS) analysis." (abstract)

Technique summary: EDS was used (among other techniques); XPS is the technique the abstract names for composition, chemical state and fluorine depth distribution. Which technique produced fluorine numbers, and with what accuracy, cannot be told from the abstract. The use of a scraping step to reach "bulk" composition and of sputtering suggests the authors treated surface contamination and surface fluorine as a real problem for the measurement, but that is an inference from the abstract.

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "EDX analysis has previously been employed for compositional characterization of fluorine-doped 1111-type iron-based superconductors, including PrFeAsO0.60F0.12 and F-doped SmFeAsO systems [29, 30]. In the present study, EDX is used primarily to compare compositional trends among samples measured using the same instrument and under identical analytical conditions." (Sec. III(a), p. 10) | That EDX has precedent as a compositional probe of F-doped Sm1111 | F-09 (context for B-06, B-08, B-11, E-05) |

## 5. Alignment

- Same system, material or population? Sm1111 (SmFeAsO, F-doped), not Pr1111; the host differs but the structure type is the same.
- Same regime? Not established; [30] concerns surface chemistry and depth profile of sintered pellets, the paper concerns EDX of polished surfaces of porous pellets.
- Same quantity? The paper's statement is about "compositional characterization" by EDX. [30] used EDS, per the abstract, but the abstract points to XPS for the F analysis.
- Experiment or theory? Experiment.
- Does the source report the opposite, or a null result? Not established. Nothing in the abstract says EDS fluorine values are reliable or unreliable.

### Benchmark on EDS accuracy (C-004, opened at abstract level)

Newbury and Ritchie (Scanning 35, 141 (2013), abstract at https://api.openalex.org/works/doi:10.1002/sca.21041) say three things relevant to P-25:
- Rough or porous surfaces: "EDS spectrometers have such a large volume of acceptance that apparently credible spectra can be obtained from specimens with complex topography that introduce uncontrolled geometric factors ... resulting in very large systematic errors, often a factor of ten or more."
- Standardless analysis: it "is subject to much broader systematic errors" and gives results that "do not have sufficient accuracy to solve critical problems, e.g. determining the formula of a compound".
- Overlapping peaks: with the k-ratio (standards-based) protocol, SEM/EDS can reach accuracy "equivalent to WDS ... even when severe X-ray peak overlaps occur, provided sufficient counts are recorded".
- Light elements: the abstract says only that all elements except H, He and Li can be identified and quantified; it gives no accuracy figure for light elements such as fluorine. I did not find that statement at this access level.

F K-alpha and Fe L-alpha: no source I opened states the line energies (about 0.68 and 0.70 keV) or their overlap in EDS. From memory only (not verified, not used for any verdict), the two lines lie close enough to overlap in a standard EDS spectrum of an Fe-rich compound. I did not open a source that confirms it.

The paper's own position (p. 10) is that EDX is used "primarily to compare compositional trends" under identical conditions; it does not state standards, detection limit, overlap correction or surface-condition control (checklist item P-25). The benchmark says systematic errors from topography can be very large, but also that they depend on geometry; a trend across samples with similar polishing and porosity could survive, while a trend that follows density (porosity changes with pressure by design in this series) could be an artifact. That concern follows from the abstract of C-004 and the paper's own porosity data, not from [30].

## 6. Citation verdict

Supports in part. The literal statement (EDX has been used on F-doped SmFeAsO) is consistent with the abstract, which lists SEM-EDS among the techniques. Nothing at abstract level shows that [30] validates EDX fluorine quantification, and the abstract points to XPS as the technique for fluorine and surface chemistry. Full text not read, so no negative verdict.

## 7. Consequence

- F-09: the citation exists and is attached to the right work; the first author is misattributed (Kaciulis, not Mezzi; Mezzi is an author). As a precedent for EDX use on F-doped Sm1111 it holds at abstract level; as support for the accuracy of EDX fluorine contents it gives nothing. Suggest Partially Supported at most for the "validity" reading, Supported for the literal "has been employed" reading, severity Minor/Cosmetic (record issue: Cosmetic). The accuracy question belongs to P-25 and to claims B-06, B-08, B-11, E-05, where C-004 is the benchmark and the paper provides no standardization.
- Phase 3 files do not exist yet; no edits made.

Citation id in the citations table: C-014

## Citations used in this file

```json
[
  {
    "id": "C-014",
    "reference": "S. Kaciulis, A. Mezzi, C. Ferdeghini, A. Martinelli, M. Tropeano, Chemical composition of superconducting SmFeAsO doped with fluorine, Surf. Interface Anal. 42, 692-695 (2010)",
    "identifier": "doi:10.1002/sia.3217",
    "url": "https://api.crossref.org/works/10.1002/sia.3217; https://api.openalex.org/works/doi:10.1002/sia.3217",
    "used_for": [
      "F-09",
      "checklist",
      "references"
    ],
    "access": "abstract",
    "status": "corrected",
    "error": "Paper cites 'Mezzi et al.'; the DOI record lists Kaciulis first and Mezzi second (the other authors are Ferdeghini, Martinelli, Tropeano). Mezzi is an author, so the work is the intended one; only the first-author attribution is wrong.",
    "quote": "The samples were also characterized by resistivity measurements and SEM-Energy Dispersive Spectroscopy (EDS) analysis.",
    "note": "Abstract also states that surface composition and chemical states were measured by XPS before and after Ar sputtering and that the in-depth distribution of fluorine was revealed; some samples were pressed and sintered at 1300 C. No fluorine content value or accuracy statement is in the abstract. Full text not reachable."
  },
  {
    "id": "C-004",
    "reference": "D. E. Newbury, N. W. M. Ritchie, Is scanning electron microscopy/energy dispersive X-ray spectrometry (SEM/EDS) quantitative?, Scanning 35, 141-168 (2013)",
    "identifier": "doi:10.1002/sca.21041",
    "url": "https://api.openalex.org/works/doi:10.1002/sca.21041 (abstract); record at https://api.crossref.org/works/10.1002/sca.21041",
    "used_for": [
      "F-09",
      "P-25",
      "checklist",
      "methods"
    ],
    "access": "abstract",
    "status": "confirmed",
    "error": null,
    "quote": "EDS spectrometers have such a large volume of acceptance that apparently credible spectra can be obtained from specimens with complex topography",
    "note": "Abstract only. Topography: the abstract says such specimens give 'very large systematic errors, often a factor of ten or more'. Standardless analysis: 'subject to much broader systematic errors' and 'do not have sufficient accuracy to solve critical problems, e.g. determining the formula of a compound'. Peak overlap: with the k-ratio protocol SEM/EDS can match WDS 'even when severe X-ray peak overlaps occur, provided sufficient counts are recorded'. Light elements: the abstract only says all elements except H, He and Li can be quantified; it gives no light-element (fluorine) accuracy figure. The F K-alpha and Fe L-alpha energies are not stated in any source opened in this run."
  }
]
```
