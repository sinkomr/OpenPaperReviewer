# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | Data availability statement, p. 11 |
| P-2 | Is the analysis code available, or the analysis described well enough to repeat? | C-AVAILABILITY 2 | Scherrer, Kiessig, overlayer, dead-layer and derivative analyses |
| P-3 | Does each reported quantity carry an uncertainty, with how it was obtained? | C-UNCERTAINTY 1 | D, MS, δ, tox, HC, ∆HEB, Tsw; Table 1 |
| P-4 | Are uncertainties carried into derived quantities, including those of model assumptions? | C-UNCERTAINTY 2 | tox, δ, ttop, tbot (Sec. 3.2.1, Table 1) |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | Deposition rates; magnetometer field zero and moment; XPS energy scale and sputter rate |
| P-6 | Is there a comparison in which the claimed effect should be absent, shown to be absent? | C-CONTROLS 1 | Oxide-driven effects: a capped stack, a single Co layer, field-cooled loops |
| P-7 | Is each ordinary alternative to a headline interpretation tested by a measurement? | C-CONTROLS 3 | Layer asymmetry, two-step switching, exchange bias |
| P-8 | Is each processing step between raw data and plotted result described well enough to repeat? | C-PROCESSING 1 | Substrate subtraction, XPS fits, derivative smoothing, histogram construction |
| P-9 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | M(T) with units and zero; XPS peak areas |
| P-10 | Do the features a claim rests on survive reasonable changes in processing? | C-PROCESSING 3 | Tsw from derivative maxima; 70:30 XPS split; HC = 200 Oe crossing |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-12 | Does each conclusion in the abstract and final section match a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract, conclusion |
| P-13 | Does any value lie beyond an established limit or far from reported values, without comment? | C-EVIDENCE 4 | M0, MS, HC, ∆HEB, binding energies |
| P-14 | Are the same samples and values given everywhere? | C-CONSISTENCY 1 | Sample lists; "3 nm stack"; MS of the 4 nm stack; remaining metallic Co in the 4 nm stack |
| P-15 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | δ, M0, tin, ttop/tbot, thickness ratios, predicted shifts, HC crossing temperatures, overlayer thickness |
| P-16 | Does each figure show what the text says, with axes and labels that allow a check? | C-CONSISTENCY 3 | Figs. 4, 5, 7, 9, 12 |
| P-17 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 6, 9; Fig. 4 images |
| P-18 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | One stack per thickness; XPS on one stack; TEM grain counts |
| P-19 | Do conclusions rest on effect sizes with uncertainties? | C-STATISTICS 2 | ∆HEB of ±50 Oe against a stated field offset of up to 20 Oe; δ(T) |
| P-20 | Are choices that affect the result disclosed (which data are shown, which temperatures, which sample for XPS)? | C-STATISTICS 3 | Loop temperatures (175 K lowest); XPS on 10 nm only; hand-traced grains |
| P-21 | Is the scatter in the data what the stated measurement should give? | C-STATISTICS 4 | Fig. 5a (values of exactly 0 and 100 at.%); Fig. 7b; derivative traces in Fig. 9 |

Dropped as plainly not applicable: C-EVIDENCE 1 (no claim was placed in tier 3) and C-CONTROLS 2 (randomization and blinding do not apply to a four-sample thickness series measured by instrument; the related point, how the data shown were chosen, is kept as P-20).

### Techniques, and ad hoc items

Techniques the paper uses: magnetron sputtering; GIXRD with Scherrer analysis; XRR (Kiessig-fringe thickness); plan-view HRTEM and SAED; XPS with Ar⁺ depth profiling and an overlayer estimate; VSM hysteresis loops; a magnetic-dead-layer fit; ZFC/FCW magnetization; loop-shift (exchange-bias) analysis.

Ad hoc items were written for the four techniques the headline rests on: XPS, the dead-layer fit, ZFC/FCW and the loop shift. One item each was added for XRR and Scherrer analysis, which set the thickness and grain-size inputs. None was written for sputtering or TEM.

| Item | Question | Benchmark source | Where it applies |
|---|---|---|---|
| P-22 | XPS overlayer thickness: is the oxide-to-metal ratio taken from fitted peak areas, is the uniform-overlayer assumption justified, and is the result within the method's range (about three inelastic mean free paths)? | Strohmeier, Surf. Interface Anal. 15, 51 (1990) [C-002] | Sec. 3.1.3; Fig. 5b |
| P-23 | XPS overlayer thickness: is the inelastic mean free path taken for the right material and energy, with its uncertainty carried into the thickness? | Tanuma, Powell, Penn, Surf. Interface Anal. 43, 689 (2011) [C-003] | Sec. 3.1.3 |
| P-24 | XPS depth profile: is chemical reduction of the oxide by the Ar⁺ beam considered before the absence of an oxide signal after sputtering is read as absence of oxide? | Choudhury et al., J. Phys. D 22, 1185 (1989) [C-004] | Fig. 5a |
| P-25 | Dead-layer fit: is MS·t linear in t over the whole range, or is the thin end non-linear, and is the fit uncertainty reported? | Won and Lim, Sci. Rep. 11, 10779 (2021) [C-010] | Fig. 7c; Eq. (2) |
| P-26 | ZFC/FCW derivative: the derivative of MZFC − MFC is a method for blocking-temperature distributions of non-interacting particles. Is its use here justified, and is the initial magnetic state defined? | Mamiya et al., IEEE Trans. Magn. 41, 3394 (2005) [C-008]; Bruvera et al., J. Appl. Phys. 118, 184304 (2015) [C-009] | Eq. (3); Fig. 9 |
| P-27 | Loop shift: is exchange bias separated from instrument artefacts (remanent field of the magnet, minor loops) by a test in which the shift follows the cooling field or the initial magnetization direction? | Wang et al., Phys. Rev. Lett. 106, 077203 (2011) [C-005]; Bufaiçal and Bittar, J. Magn. Magn. Mater. 599, 172109 (2024) [C-006] | Sec. 3.2.3; Fig. 11 |
| P-28 | Loop shift: are the usual marks of exchange bias checked (training over repeated loops, a blocking temperature at or below the Néel temperature)? | Bufaiçal and Bittar (2024) [C-006] | Sec. 3.2.3 |
| P-29 | XRR: are layer thicknesses and interface widths obtained from a fit of the stratified-layer model, as the text says XRR gives them? | Parratt, Phys. Rev. 95, 359 (1954) [C-015] | Sec. 3.1.1; Fig. 3 |
| P-30 | Scherrer size: is the apparent size distinguished from the true size, with the reflection and the breadth measure defined? | Langford and Wilson, J. Appl. Cryst. 11, 102 (1978) [C-014] | Sec. 3.1; Fig. 2 |

All benchmark sources were opened in this run, [C-005] and [C-006] in full text and the others as abstracts. They go through Phase 7 like any other citation.

## Part B: Reference triage

Record check: the 72 references for which a DOI could be found were run through `verify_citations.py` (Crossref); all 72 matched on first author and year. The reference list prints no titles, so titles were compared by hand for the references below.

| Ref | Role in the paper | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [33] Parkin, PRL 67, 3598 (1991) | Sole support for "coupling through Ir is significant only below about 1 nm", hence for decoupled layers | pp. 1, 4 | matches | none | high |
| [46] Strohmeier, Surf. Interface Anal. 15, 51 (1990) | Basis of the overlayer method that gives the 2 nm oxide | p. 4 | matches | none | high |
| [47] Tanuma, Powell, Penn, Surf. Interface Anal. 43, 689 (2011) | Source of the 1.2 nm inelastic mean free path | p. 4 | matches | none | high |
| [59] Nogués and Schuller, JMMM 192, 203 (1999) | Main support for the exchange-bias reading: blocking temperature, coercivity enhancement, 1/t scaling | pp. 8, 9 | matches | none | high |
| [76] Demirci et al., J. Supercond. Nov. Magn. 25, 2591 (2012; online 2011) | With [59], support for pinning inversely proportional to Co thickness | p. 9 | matches (year printed as 2011, the online year) | none | high |
| [14] Singh and Kumar, J. Mater. Sci.: Mater. Electron. 33, 24942 (2022) | Source of the dead-layer model, Eq. (2) | pp. 1, 7 | matches | none | high |
| [20] Roy, Singh, Kumar, J. Mater. Sci.: Mater. Electron. 34, 762 (2023) | Support for expected Co–Si intermixing at the substrate interface | pp. 1, 2 | matches | none | high |
| [70] Wang et al., PRL 106, 077203 (2011) | Support for a bias set after zero-field cooling | p. 9 | matches | none | high |
| [71] Bufaiçal and Bittar, JMMM 599, 172109 (2024) | Support for a bias set after zero-field cooling | p. 9 | matches | none | high |
| [65] Mamiya et al., IEEE Trans. Magn. 41, 3394 (2005) | Basis of the Tsw definition, Eq. (3) | p. 8 | matches | none | medium |
| [66] Bruvera et al., J. Appl. Phys. 118, 184304 (2015) | Basis of the Tsw definition, Eq. (3) | p. 8 | matches | none | medium |
| [75] Ambrose and Chien, PRL 76, 1743 (1996) | Support for a reduced ordering temperature in thin CoO | p. 9 | matches | none | medium |
| [48] Biesinger et al., Appl. Surf. Sci. 257, 2717 (2011) | Support for the Co²⁺ assignment and "consistent with CoO" | p. 4 | matches | none | medium |
| [15] Grundy et al., PRB 62, 9566 (2000) | Background on Co/Si multilayers; relevant to the Si/Co interface | p. 1 | matches | none | medium |
| [45] Herzer, IEEE Trans. Magn. 26, 1397 (1990) | Basis of the exchange-length argument on grain size | pp. 3, 7, 10 | matches | none | medium |
| [9] Singh, Yadav, Khiangte, JMMM 629, 173222 (2025) | Source of Eq. (1); cited for oxidation and roughness and for the ZFC/FCW protocol | pp. 3, 8 | matches (title: anomalous Hall effect in Si/Ni multilayers) | none | medium |
| [39] Langford and Wilson, J. Appl. Cryst. 11, 102 (1978) | Scherrer constant and meaning of apparent size | p. 2 | matches | none | medium |
| [52] Zhang and Willis, PRL 86, 2665 (2001) | Reduced Curie temperature of very thin Co | p. 6 | matches | none | low |
| [53] Sharma et al., J. Nanosci. Nanotechnol. 7, 2041 (2007); [55] Jafri et al., Mater. Today Proc. 60, 1031 (2022); [56] Won and Lim, Sci. Rep. 11, 10779 (2021) | Bulk MS of hcp Co; [55] also non-monotonic coercivity in Hf/Co/Hf; [53] also "reduced volume rather than reduced moment" | pp. 6, 7 | match | none | low |
| [58] Camarero et al., J. Phys.: Condens. Matter 12, 7713 (2000) | Reversal not set by magnetic volume alone | p. 7 | matches | none | low |
| [60], [67] Meiklejohn and Bean (1957, 1956) | Exchange anisotropy in Co/CoO | pp. 8, 9 | match | none | low |
| [77] Skumryev et al., Nature 423, 850 (2003) | Co clusters biased by CoO | p. 10 | matches | none | low |
| [44] T. V V et al., J. Phys. D 59, 445003 (2026); [50] V. SR et al., JMMM 652, 174188 (2026); [57] Muhammed Shameem et al., AIP Conf. Proc. 1728, 020333 (2016) | Method citations: lognormal fit; Co²⁺ satellites and ZFC/FCW protocol; HC and ∆HEB formulas | pp. 3, 4, 7, 8, 9 | match (titles: Ni on GeSn layers; Co-doped ZnS nanoparticles; Fe3O4 thin film) | none | low |

Background, low priority, records checked and matching: [1]–[7], [10]–[13], [16]–[19], [21]–[32], [34], [35], [40]–[43], [49], [54], [61]–[64], [68], [69], [72]–[74]. Of these:

- [24] Han et al., Appl. Phys. Lett. 118, 120502 (2021) carries a correction on its record (erratum, doi:10.1063/5.0054656) [C-024]. No claim of the paper leans on it.
- [17] is printed without volume or pages ("Open Physics 10.2478/s11534-010-0145-2 (2011)"); the record gives Open Physics 9, 276–286 (2011).
- [8] Das and Kumar, "IEEE Transactions on Magnetics 50, 1 (2014)": not found by a bibliographic search (page given as 1, no article number). Not checked further; background only.
- [36], [37] are ICDD powder-diffraction cards with no year; [38] (Scherrer 1918) and [51] (Néel 1962) have no DOI. Not checked.

Incomplete or placeholder items in the text:

- Fig. 1 caption: "(Co Kα, coplanar geometry, incidence angle)" has no value for the angle.
- Sec. 3.2.3 and Fig. 12 refer to a "3 nm stack" that is not in the sample list.
- Sec. 3.1.1 refers to "Fig. 3(ii)" and Sec. 3.2.2 to "Fig. 9(ii)"; the panels are labelled (b) and (e)–(h).

Relevant work not cited where a reader would expect it: none named. The paper already cites its own sources on the points this review raises (Co/Si intermixing [15], [20]; exchange bias after zero-field cooling [70], [71]).
