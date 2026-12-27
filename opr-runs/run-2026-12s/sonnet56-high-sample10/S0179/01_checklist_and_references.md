# 01 Checklist and reference triage

## Part A: Checklist

Techniques used by the paper: MBE growth; XRD and epitaxial-strain analysis; VSM magnetometry; current-pulse switching; harmonic Hall SOT measurement; DFT and Wannier SHC calculation; a phenomenological strain-profile model. Ad hoc items were written for harmonic Hall, current-induced switching, strain profile and bulk SOT, and SHC calculation. Benchmarks were opened in this run unless marked otherwise.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data, code and the supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, carried through to derived ones? | C-UNCERTAINTY | Figs. 1(f), 2(f), 3(d), 4(b); ts, tr |
| P-3 | Is there a control where the claimed effect should be absent (no strain gradient, reversed gradient, other current axis)? | C-CONTROLS | pp. 7-12 |
| P-4 | Is every ordinary alternative for the sign reversal tested by a measurement? | C-CONTROLS | pp. 7-12 |
| P-5 | Are fitting choices (lines through origin, fit ranges, strain model) described and robust? | C-PROCESSING | Figs. 1(f), 3 |
| P-6 | Do the conclusions say no more than the results? Do any values exceed established limits? | C-EVIDENCE | abstract, conclusion, ξ_DL |
| P-7 | Do numbers agree between text, figures and recomputation? | C-CONSISTENCY | whole paper |
| P-8 | Are the number of films and devices and the repeats stated? | C-STATISTICS | Figs. 2, 3 |
| P-9 | Is the planar Hall contribution measured and corrected in H_DL and H_FL? (Hayashi et al., arXiv:1310.4879) | ad hoc | Eq. 1, Fig. 3 |
| P-10 | Are anomalous-Nernst and other thermoelectric signals separated from the SOT, especially across thickness? (Avci et al., arXiv:1412.0865) | ad hoc | Fig. 3 |
| P-11 | Is current direction relative to crystal axes stated and varied? A single Heusler layer can show a self-induced SOT whose sign depends on the axis (Aoki et al., arXiv:2307.11358). | ad hoc | Figs. 2, 3 |
| P-12 | Are interface torques (substrate, capping layer) excluded, for example by changing cap or buffer? GaAs(001)/Fe has a sizeable interfacial SOT (Chen et al., doi:10.1038/ncomms13802). | ad hoc | pp. 7-9 |
| P-13 | Does bulk torque show the thickness scaling expected of it (for example ξ_DL linear in t at large t; Liu et al., arXiv:2203.14193)? | ad hoc | Fig. 3(d) |
| P-14 | Is the assumed strain profile measured (in-plane lattice constants, depth-resolved data), and does the torque argument use it correctly? (Aoki et al.: net gradient torque follows the difference of spin currents at the two faces) | ad hoc | Eqs. 3-5 |
| P-15 | Are k-mesh convergence, unit convention and tensor component given for the SHC? (Qiao et al., arXiv:1810.07637) | ad hoc | Fig. 4(b) |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Records were looked up in OpenAlex (title search, or DOI) because Crossref and the arXiv API refused the container's requests with HTTP 429 at the time. [32] was found by web search and confirmed by DOI in OpenAlex.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] | support for bulk SOT in single layers; CoTb | p. 2 | matches | none found | low |
| [7] | bulk SOT from composition gradient in FePt | p. 2 | matches | none found | medium |
| [17] | broken symmetry gives bulk SOT | p. 2 | matches | none found | medium |
| [21] | large SHE is associated with heavy elements | p. 2 | matches | none found | low |
| [22-25] | Mn-Co-Ga Heusler alloys give intrinsic SHE | p. 2 | matches | [24] has a correction (doi:10.1002/advs.202504185): a y-axis unit in its Fig. 3c | medium |
| [26-28] | sole support for "Co2MnGa exhibits a large SHE" | p. 2 | matches | [26] has an erratum (doi:10.1103/PhysRevLett.122.059901), text not reached | high |
| [29, 30] | strain sensitivity of Co2MnGa | p. 3 | matches ([30] is on Co2MnAl) | none found | medium |
| [31-33] | Mn substitution gives tetragonality and PMA; lattice mismatch | p. 3 | [33] mismatch: published title has Mn1+xCo2−xAl, list has Mn1+xCo1−xAl | none found | medium |
| [33] | also sole support for "typical 1/t" in heavy metal/Co-Heusler | p. 6 | as above | none found | medium |
| [37] | basis of the harmonic analysis | p. 6 | matches | none found | high |
| [38] | sole support for the t2g/eg argument on SHC | p. 9 | matches | none found | high |
| [23] | also the closest prior work on self-induced SOT in a Heusler single layer | p. 2 | matches | none found | high |
| [1-6], [9-16], [18-20], [34-36] | background, methods, general statements | pp. 2-3 | matches, except [36] (software URL, not checked) | none found | low |

Incomplete or placeholder citations: none. The reference list has no DOIs. [19] is given without an article number.

Relevant work not cited, with the reason a reader would expect it:

- Avci et al., Phys. Rev. B 90, 224427 (2014), doi:10.1103/PhysRevB.90.224427: thermoelectric signals in harmonic Hall data.
- Chen et al., Nat. Commun. 7, 13802 (2016), doi:10.1038/ncomms13802: interfacial SOT at epitaxial Fe/GaAs(001), the same substrate family.
