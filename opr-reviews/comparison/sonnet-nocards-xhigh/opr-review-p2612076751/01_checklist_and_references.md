# Phase 1: Checklist and reference triage

Intake: standard review (stated in the request); concerns: none. Sub-agents: none available; Part A and Part B were written by the one agent that runs the whole method.

## Part A: Checklist

### A.1 Core cards

All seven core cards are used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS (paths: `references/checklists/core/<name>.md`).

| Item | Card item and question (short) | Where it applies |
|---|---|---|
| P-1 | C-AVAILABILITY 1: are the data behind the main results available, and where? | whole paper; ref. [35]; "Data and code availability" (none stated) |
| P-2 | C-AVAILABILITY 2: is the analysis code available or the analysis described well enough to repeat? | Sec. III.B-D (Hall, AMR, optical fits), Sec. II.B (DFT) |
| P-3 | C-UNCERTAINTY 1: does each reported quantity carry an uncertainty and its origin? | T_N, mu_eff, theta_P, carrier densities and mobilities, omega_p, gamma, C_2/C_4, L_phi, gap values |
| P-4 | C-UNCERTAINTY 2: are uncertainties carried into derived quantities? | sigma_dc from optics (Eq. 3), n and mu from Hall fits, sigma_xy conversion |
| P-5 | C-UNCERTAINTY 3: is each instrument's calibration described? | transport (geometric factors, contact geometry), magnetometry, reflectivity reference |
| P-6 | C-CONTROLS 1: is there a comparison in which the effect should be absent? | MR upturn and AMR sign change (e.g. above T_N, non-magnetic analogue, other plane) |
| P-7 | C-CONTROLS 3: for each headline interpretation, is every ordinary alternative tested by a measurement? | Sec. III.B (negative/upturn MR), III.C, III.D, V |
| P-8 | C-PROCESSING 1: is every step between raw data and plotted result described? | symmetrisation, sigma_xy conversion, KK analysis, Drude-Lorentz fits, AMR fits |
| P-9 | C-PROCESSING 2: are unprocessed data shown or available beside processed ones? | reflectivity vs sigma_1; rho_xx/rho_xy vs sigma_xy; AMR raw vs maps |
| P-10 | C-PROCESSING 3: do the features survive reasonable changes in processing choices? | KK extrapolation, fit ranges (HLN below 0.5 T), number of Hall bands, harmonics in Eq. (2) |
| P-11 | C-EVIDENCE 1: for each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | any tier-3 claim (decided in Phase 2) |
| P-12 | C-EVIDENCE 2: does more than one independent kind of measurement support each headline claim? | FS reconstruction (Hall, MR, AMR, DFT), "not Dirac" (optics, Hall, DFT) |
| P-13 | C-EVIDENCE 3: does each conclusion in abstract and final section match a result, no more strongly stated? | Abstract; Sec. V |
| P-14 | C-EVIDENCE 4: does any value lie beyond an established limit or far beyond others' best values? | mobilities up to 4.6e3 cm^2/Vs, MR of 30%, mu_eff, saturation moment, gaps |
| P-15 | C-CONSISTENCY 1: does each quantity have the same value wherever it appears? | field scale (3 T, 4 T, 0.8 T), temperatures, geometry labels, Hall-linearity temperatures |
| P-16 | C-CONSISTENCY 2: can derived numbers be recomputed from the reported inputs? | 3-band parameters vs rho(2 K); omega_p/omega_p^scr; sigma_dc; mu_eff; eV/cm^-1 conversions |
| P-17 | C-CONSISTENCY 3: does each figure show what the text says? | Figs. 2, 3, S4, 5; text on Fig. 2(d); "both change sign" |
| P-18 | C-CONSISTENCY 4: are separate measurements separate data? | Figs. 3(b)-(m) vs S4(a),(b); S4 vs S5; Fig. 2(b),(c) |
| P-19 | C-STATISTICS 1: is the number of independent samples stated? | all transport, optical and magnetic data (crystals not counted) |
| P-20 | C-STATISTICS 2: are conclusions based on effect sizes with uncertainties? | MR, C_2/C_4, plasma-frequency trends, fit parameters |
| P-21 | C-STATISTICS 3: are analysis choices (data shown, fits chosen, comparisons made) disclosed? | choice of 3-band at 2 K, of 6 fields in Fig. 3, of fit ranges |
| P-22 | C-STATISTICS 4: does the scatter fit the measurement? | AMR curves and fits, Hall fits, optical spectra |

Card item dropped: C-CONTROLS 2 (randomisation, blinding, pre-fixed analysis). It does not apply to property measurements on one crystal; the "analysis choices disclosed" part is covered by P-21.

### A.2 Technique and claim cards

No technique cards installed (ablation). Techniques used in the paper, all with no card: Bi-flux single-crystal growth with EDS and Laue characterisation; SQUID magnetometry and relaxation heat capacity of a Dy3+ antiferromagnet; four-probe resistivity, magnetoresistance and Hall measurements with semiclassical multiband analysis; angular magnetoresistance with a harmonic fit; weak-antilocalization (HLN) analysis; infrared reflectivity with Kramers-Kronig analysis and Drude-Lorentz fitting; first-principles band structure (VASP, GGA, MBJGGA, GGA+U) for a 4f half-Heusler.

### A.3 User concerns

None (standard review).

### A.4 Ad hoc items for techniques that matter to the headline

Each item names a benchmark. "Logic" means the item rests on the paper's own equations or on a matter of reasoning and needs no outside source. A benchmark that is a source is verified in Phase 7; one that I did not open is marked "unverified judgement".

| Item | Technique | Question | Where it applies | Benchmark |
|---|---|---|---|---|
| P-23 | multiband Hall/MR | Is the multiband model constrained by all the data it must explain: are sigma_xx(B) and sigma_xy(B) fitted with one parameter set, does the sum of e*n_i*mu_i reproduce the measured zero-field conductivity, are parameter uncertainties given, and is the number of bands justified by a model-comparison criterion? | Sec. III.B; SM S3; Fig. S3 | Logic: the paper's Drude model (Eq. S2) implies sigma_xx(0) = sum e n_i mu_i |
| P-24 | multiband Hall/MR | Does the Hall signal contain an anomalous, magnetisation-dependent term (Dy moments, metamagnetic anomaly at 0.8 T, AFM order), and is it separated from the ordinary multiband term before n and mu are quoted? | Fig. 2(d); Fig. S3; Sec. III.B | Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010), arXiv:0904.4154; the paper's refs. [21], [25] |
| P-25 | multiband Hall/MR | Are the model's assumptions (field-independent n_i and mu_i) respected in the regime where the paper itself says the Fermi surface changes with field (2 K)? | Sec. III.B; SM S3 | Logic |
| P-26 | multiband Hall/MR | Does ordinary orbital MR, evaluated from the paper's own mobilities (mu*B of about 0.6-4 at 9 T), plus a saturating spin-disorder term, account for the high-field MR upturn, so that a Fermi-surface change is not needed? | Fig. 2(b),(c); Sec. III.B | Logic |
| P-27 | angular MR | Are the measurement geometry (current direction, rotation plane, crystal axes) and the alignment accuracy stated once and consistently in text, captions and SM? | Fig. 3(a); Sec. III.C; Figs. S4, S5; SM index | Logic |
| P-28 | angular MR | Are the harmonics observed allowed by the crystal symmetry for the stated geometry (cubic F-43m, current along a cube axis, field confined to the plane perpendicular to it), and if not, are misalignment or sample shape ruled out? | Sec. III.C; Figs. 3, S4 | Neumann's principle as in standard texts (e.g. Nye, Physical Properties of Crystals): not opened, unverified judgement; the argument itself is given in Phase 3 |
| P-29 | angular MR | Are C_0, C_2, C_4 and the phases phi_2, phi_4 given with uncertainties, and is a "sign change" a physical zero crossing independent of the phase convention? | Eq. (2); Fig. S4(c),(d) | Logic |
| P-30 | angular MR | Is the field resolution enough to locate a "characteristic field" such as 4 T, are the maps free of interpolation artefacts, and is it compared with independent field scales (M(B), C(T,B), MR minimum)? | Fig. 3(n),(o); Figs. 1, 2 | Logic |
| P-31 | infrared optics | Are the low- and high-frequency extrapolations of the Kramers-Kronig analysis stated, and is their effect on sigma_1 and the loss function assessed near the plasma edge (230-280 cm^-1) and the lowest measured frequency (130 cm^-1)? | Sec. II.A, III.D; Fig. 4 | Tanner, Phys. Rev. B 91, 035123 (2015) (paper's ref. [36]) |
| P-32 | infrared optics | Is the Drude-Lorentz fit documented (parameters, epsilon_infinity, oscillator count, fit range, uncertainties), and is the Drude/L1 decomposition unique enough to support omega_p(T), gamma(T) and sigma_dc compared with transport? | Fig. 4(b) inset; Fig. 5 | Kuzmenko, Rev. Sci. Instrum. 76, 083108 (2005) (paper's ref. [37]) |
| P-33 | infrared optics | Is "no linear-in-frequency sigma_1" tested quantitatively (Drude and phonon subtraction, Pauli-blocking threshold 2E_F from the Hall densities) and compared with the GdPtBi benchmark measured the same way? | Sec. III.D, Abstract | Hutt et al., Phys. Rev. Lett. 121, 176601 (2018) (paper's ref. [46]) |
| P-34 | infrared optics | Does the omega_p^2 proportional to T^2 test apply at the paper's doping level (degenerate carriers of about 1e18 cm^-3), as in the benchmark Dirac and Weyl systems? | Sec. III.D, Eq. (4) | Paper's refs. [51], [52], [56]-[59] |
| P-35 | DFT | Is the lattice parameter used stated and compared with experiment, given that band order in half-Heuslers depends strongly on it and on the functional? | Sec. II.B, IV; Figs. 6, S7 | Al-Sawai et al., Phys. Rev. B 82, 125208 (2010) (ref. [16]); Feng et al., Phys. Rev. B 82, 235121 (2010) (ref. [62]) |
| P-36 | DFT | How is the Dy 4f shell treated in the nonmagnetic and FM calculations (occupation, orbital polarisation, U dependence), and is the magnetisation-direction dependence robust to that treatment? | Sec. II.B, IV; Figs. 6-8 | No benchmark source opened: unverified judgement |
| P-37 | DFT | Is the antiferromagnetic ground state calculated, given that the experiments concern the AFM state and its field-induced change? | Sec. IV | Logic |
| P-38 | DFT | Is the gap or band-order conclusion tied to an experimental observable (activation gap, optical onset), given a functional-dependent gap (27 meV MBJGGA vs zero-gap GGA)? | Abstract; Sec. IV; Fig. S6 | Feng et al. (ref. [62]) |
| P-39 | weak antilocalization | Is the HLN formula applied within its regime (two-dimensional, alpha of order one-half per channel; thickness normalisation stated for a bulk crystal), and are the prefactor's units and magnitude sensible? | Sec. III.B; SM S2 | Lu and Shen, Phys. Rev. B 84, 125138 (2011), arXiv:1107.3959 |
| P-40 | weak antilocalization | Are other low-field contributions (magnetic scattering, the metamagnetic transition at 0.8 T, classical orbital MR) excluded within the fitted range? | SM S2, Fig. S2 | Logic |
| P-41 | magnetometry | Is the moment comparison correct (effective paramagnetic moment 10.48 mu_B versus saturation moment g*J = 10 mu_B for Dy3+), and is a magnetisation of about 6 mu_B at 7 T consistent with a "spin-polarized regime" at 4 T? | Sec. III.A; Abstract | Logic (Hund's rules for Dy3+: J = 15/2, g = 4/3) |
| P-42 | heat capacity | Is the Schottky/CEF attribution of the 8 K hump supported by a lattice-subtracted magnetic entropy or a CEF scheme? | Sec. III.A; Fig. 1(d) | Logic |
| P-43 | magnetic structure | Is the AFM structure known (neutron data) and are field-induced magnetic transitions, as in DyPtBi, considered as the origin of the field scales? | Sec. III.A, V | Zhang et al., Phys. Rev. B 102, 094424 (2020) (paper's ref. [25]) |
| P-44 | crystal growth | Are phase purity, lattice parameter, site order and absence of Bi-flux inclusions established (diffraction), given the low carrier density and reported disorder in a related RPtSb phase? | Sec. II.A; Fig. S1 | Ciesielski et al., J. Alloys Compd. (2020), doi:10.1016/j.jallcom.2020.154467 |
| P-45 | crystal growth | Is the EDS stoichiometry given with its accuracy (points, standards), and is its effect on a carrier density near 1e18 cm^-3 discussed? | Sec. II.A | Logic |

## Part B: Reference triage

Record checks: I looked up every reference with Crossref (DOIs found by a Crossref bibliographic query on each printed reference) and ran `scripts/verify_citations.py` on all 62 resulting identifiers (reference text built from the paper's own list). All 62 returned "matches" (first author, year and title agree; the script flags a title as not found only where the Crossref title contains MathML). No record carries a correction, expression of concern or retraction (`updated-by` empty throughout). Two venue-name discrepancies and two incomplete records were found by hand and are listed after the table. Where "Role" is a sole support, it is the paper's wording that is meant.

### B.1 References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [46] Hutt et al., PRL 121, 176601 (2018) | comparison or benchmark; sole basis of the contrast with GdPtBi (linear sigma_1, omega_p trend, magnitude of omega_p) | pp. 6-9 (Sec. III.D, IV) | matches | none | high |
| [52] Xu et al., PRB 93, 121110(R) (2016) | experimental support for the Dirac/Weyl scaling omega_p^2 proportional to T^2 (TaAs); power-law sigma_1 | p. 6, p. 8 | matches | none | high |
| [51] Chorsi et al., Adv. Opt. Mater. 8, 1901192 (2020) | experimental support for the scaling (Cd3As2); power-law sigma_1 | p. 6, p. 8 | matches (title has MathML) | none | high |
| [16] Al-Sawai et al., PRB 82, 125208 (2010) | theoretical basis: Sb half-Heuslers near the trivial/inverted boundary; "recent findings for LuPtSb"; functional dependence | p. 2, p. 8 | matches | none | high |
| [43] Dhital et al., PRB 107, 224414 (2023) (NdAlGe) and [44] Malick et al., PRB 110, 165149 (2024) (EuAg4Sb2) | sole support for "modification of Fermi surface in the AFM state under an applied magnetic field, as previously discussed" | p. 5 | match (titles contain MathML) | none | high |
| [53] Joshi et al., Heliyon 5, e01155 (2019) (MCoSb) and [54] Mansur et al., RSC Adv. 15, 38562 (2025) (LiSnAl, LiSiIn) | sole outside support for "theoretical optical results for Li- and Sb-based half-Heusler compounds" and for "Comparable optical responses ... have been predicted for related, narrow-gap half-Heusler compounds" | p. 6-7, p. 8 | match | none | high (sole support of a comparison used for H-5/H-9); full text not reachable, abstract level only |
| [56] Liu et al., PRB 96, 235412 (2017) (Na3Bi film) | theoretical basis: n(T) proportional to T^3 near charge neutrality | p. 8 | matches | none | medium |
| [57] Ashby and Carbotte, PRB 89, 245121 (2014); [58] Tabert and Carbotte, PRB 93, 085442 (2016); [59] Tabert et al., PRB 93, 085426 (2016) | theoretical basis: Drude weight proportional to T^2 | p. 8 | match | none | medium |
| [60] Rodionov and Syzranov, PRB 91, 195107 (2015) | caveat: apparent Drude weight can be renormalised | p. 8 | matches | none | medium |
| [48] Hosur et al., PRL 108, 046602 (2012); [49] Shao et al., PNAS 116, 1168 (2019); [50] Neubauer et al., PRB 93, 121202(R) (2016) | one of several supports for "power-law behavior ... commonly associated with topological materials" | p. 6 | match (titles have MathML for [49], [50]) | none | medium |
| [6] Pavlosiuk et al., Sci. Rep. 6, 18797 (2016) (HoPdBi) | one of several supports for the Schottky hump, for "similar behavior reported for HoPdBi" (omega_p, gamma and sigma_dc), and for HLN | p. 3, p. 4, p. 7, SM S2 | matches | none | medium |
| [36] Tanner, PRB 91, 035123 (2015); [37] Kuzmenko, RSI 76, 083108 (2005) | basis of method (KK analysis; fitting package) | p. 2 | match | none | medium |
| [55] Fox, Optical Properties of Solids "Vol. 70 (2001)" | basis of Eq. (3) | p. 7 | not checked as a work: a book with no publisher or edition; the matching Crossref record is an American Journal of Physics 70 (2002) item with title "Optical Properties of Solids" | none found | medium (textbook formula) |
| [42] Tran and Blaha, PRL 102, 226401 (2009); [62] Feng et al., PRB 82, 235121 (2010); [38]-[41] VASP and PBE | basis of method (functionals, code) | p. 3, p. 8 | match | none | medium |
| [25] Zhang et al., PRB 102, 094424 (2020) and [21] Chen et al., Adv. Funct. Mater. 32, 2107526 (2021) | one of several supports for "field-induced changes" and "magnetic scattering" as competing mechanisms; DyPtBi magnetic order and anomalous Hall effect | p. 2, p. 10 | match | none | medium |
| [33] Ueda et al., PRB 111, 035140 (2025); [64] Suzuki et al., Nat. Phys. 12, 1119 (2016) | one of several supports for "field-induced changes in the electronic structure" and for carrier-velocity/scattering effects | p. 2, p. 10 | match ([33] title has MathML) | none | medium |
| [45] Popovic et al., Solid State Commun. 74, 829 (1990); [47] Hermet et al., RSC Adv. 3, 22176 (2013) | support for "infrared-active phonon modes characteristic for members of the half-Heusler family, such as GdPtBi" (cited together with [46]) | p. 6 | match | none | medium |
| [61] Winiarski et al., J. Alloys Compd. 762, 901 (2018) | comparison: split-off band of ScPtSb | p. 8 | matches | none | low |
| [29] Dan et al., [30] Agarwal et al., [31] Agarwal et al., [32] Zhu et al., [34] Agarwal et al. | background: Sb-based and other half-Heusler transport; [29] also HLN precedent | pp. 2, 10, SM S2 | match; [32]: journal given as "J. Phys. Commun." but the record is Communications Physics 6, 346 (2023) | none | low |

### B.2 Background references (low priority, record checked)

[1]-[5], [7]-[10], [12]-[15], [17]-[20], [22]-[24], [26]-[28], [63]: background in the introduction (half-Heusler physics, thermoelectrics, Bi-based REPtBi and REPdBi transport, topology). All records match. [11] Aliev et al. matches by authors, title and year, but the paper gives the venue as "Phys. B: Condens. Matter" and the record is Zeitschrift fur Physik B Condensed Matter 80, 353 (1990) (venue mismatch, cosmetic). [27] Zhu et al., PRB 113, 104401 (2026) and [34] (2026) exist in Crossref with matching authors and titles.

### B.3 Incomplete or placeholder citations in the text

- Ref. [35] (supplementary material): "[URL will be inserted by publisher]"; it also lists "Ref. [6, 29]" as supplement content.
- Ref. [55]: book with no publisher or edition; "Vol. 70 (2001)" does not describe the book.
- Ref. [32]: wrong journal name (Communications Physics, not J. Phys. Commun.). Ref. [11]: venue given as Phys. B (record: Z. Phys. B).
- Text points to Fig. 2(d) (Hall) but the Fig. 2 caption describes (a)-(c) only; Fig. S5 and Fig. S6 are not cited in the main text; the SM contents list "Sec. S6 Fermi surfaces" which is not in the SM.

### B.4 Relevant work not cited

- Ciesielski et al., "Structural, thermodynamic and magnetotransport properties of half-Heusler compound HoPtSb", J. Alloys Compd. (2020), doi:10.1016/j.jallcom.2020.154467 (record confirmed; abstract read). A reader would expect it because HoPtSb is an isostructural rare-earth platinum antimonide, the paper says antimonides have received "much less attention", and the abstract reports atomic disorder and disorder-affected magnetotransport in that compound, which bears on sample quality and on the mobility analysis.
- Nagaosa et al., "Anomalous Hall effect", Rev. Mod. Phys. 82, 1539 (2010), arXiv:0904.4154. A reader would expect an anomalous-Hall discussion when a nonlinear Hall signal is analysed with a purely ordinary multiband model in a moment-bearing compound, although the paper cites anomalous-Hall studies of related compounds (refs. [18]-[23], [25]).
- Gofryk et al., "Magnetic and transport properties of the rare-earth-based Heusler phases RPdZ and RPd2Z (Z = Sb, Bi)", Phys. Rev. B 72, 094409 (2005) (abstract read): earlier magnetisation, resistivity, magnetoresistance and Hall-effect study of rare-earth palladium antimonides (R = Y, Ho, Er) and bismuthides, relevant to the statement that antimonides are little studied.
