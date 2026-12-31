# Above critical speed: centre of mass or "centre of gyration"?

**VERIFICATION LEVEL - read first.** Most suggested sources could NOT be opened. This session's network settings refused archive.nptel.ac.in, dyrobes.com, patents.google.com, archive.org, wikisource, wiktionary, barber-nichols.com and polyu.edu.hk. The connection to ntrs.nasa.gov dropped on every try. One guessed Texas A&M address returned 404, and sandv.com did not resolve. No block was worked around.

- **[OPENED]** = page or file opened by the researcher; quotes are verbatim.
- **[EXCERPT]** = seen only through the web-search tool. The tool mixes page text with its own paraphrase, so wording is NOT a checked quotation. Do not print it in quotation marks.
- **[CALC]** = researcher's own calculation, not a published source.

Opened: GCIDE (Webster's 1913-based dictionary, from the Ubuntu package), Wikipedia "Radius of gyration" and "Rotordynamics", and the ROSS rotordynamics software source package. No textbook, lecture note, NASA report, patent, or historical original was opened.

**Verdict:** "centre of mass" is the right term. "Centre of gyration" is a real but different thing: an equivalent-inertia point, normally a radius away from the axis. The narration line is good; "nearly" or "settles into spinning around" makes it stricter.

## What do rotordynamics sources say the rotor turns about above critical speed?

### Takeaway
Every relevant source found says centre of mass, mass centre or centre of gravity. None said centre of gyration. All of the direct statements are search excerpts, not opened pages.

### Cited Findings
- [EXCERPT] NPTEL: once past critical speed the disc's centre of gravity comes inside the whirl orbit and the rotor tries to rotate about the centre of gravity (undamped case) - [NPTEL 112103024](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/4.html)
- [EXCERPT] NPTEL, second course: at very high speed the centre of mass G tends to approach the fixed point O, and the shaft centre circles it at radius e - [NPTEL 112103111](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/last.htm)
- [EXCERPT] Hong Kong PolyU: far above critical, whirl amplitude tends to e and phase to 180 degrees; the disc turns about its own mass centre - [PolyU](https://www.polyu.edu.hk/aae/AAEVirtualLab/modules/rotor-dynamics/model.html)
- [EXCERPT] MIT OCW 16.50, lecture 33: at very high speed the mass rotates about C as x and y tend to zero. The page's definition of C was not seen; probably the centre of mass - [MIT OCW](https://ocw.mit.edu/courses/16-50-introduction-to-propulsion-systems-spring-2012/b5b3a7041c460236f0f1ff828a92303b_MIT16_50S12_lec33.pdf)
- [EXCERPT] Pisa thesis: the rotor rotates about its centre of mass instead of its geometrical centre ("autocentring"), but this is only approximately true - [Univ. of Pisa](http://eotvos.dm.unipi.it/comandi_thesis/Chapters/Chapter_1.pdf)
- [EXCERPT] Automatic-balancer paper: the centre of mass stays away from fixed point O below critical and approaches it above critical - [NTU](https://scholars.lib.ntu.edu.tw/server/api/core/bitstreams/39c90951-17d5-4fd4-bf12-586cbf4f7796/content)
- [EXCERPT] US centrifuge patent: at and above critical speed the rotor rotates about its mass centre. The search tool did not tie this to one patent; US 6,354,988 is the likeliest - [US 6354988](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6354988)
- [OPENED] Wikipedia builds the rotor model on these two points: "If there is some radial distance between the geometric center and center of mass, then the rotor is unbalanced". The page never uses the word "gyration" (text search: 0 hits), and does NOT itself state what the rotor turns about above critical - [Wikipedia, Rotordynamics](https://en.wikipedia.org/wiki/Rotordynamics)

### Inferences
- Lectures, a thesis, a paper and a patent agree, and the calculation below gives the same result. Confidence in the term is high even though the exact wording is unchecked.

### Gaps
- Gunter/Dyrobes, San Andres, Nelson, and NASA reports not opened. No textbook page was read.

## What is "centre of gyration", and can a body spin about it?

### Takeaway
It is the point where all the mass could be put without changing the moment of inertia about an axis you have ALREADY chosen. Its distance from that axis is the radius of gyration. It describes how mass is spread; it does not say where the axis is.

### Cited Findings
- [OPENED] Webster-based dictionary, "Center of gyration (Mech.)": "that point in a rotating body at which the whole mass might be concentrated (theoretically) without altering the resistance of the intertia [sic] of the body to angular acceleration or retardation." - [GCIDE package, entry "Center"](http://archive.ubuntu.com/ubuntu/pool/main/d/dict-gcide/dict-gcide_0.48.5+nmu2_all.deb)
- [OPENED] Same dictionary, "Radius of gyration": "the distance between the axis of a rotating body and its center of gyration. --Rankine." - [GCIDE package, entry "Gyration"](http://archive.ubuntu.com/ubuntu/pool/main/d/dict-gcide/dict-gcide_0.48.5+nmu2_all.deb)
- [OPENED] Same dictionary lists the two as separate entries. "Center of gravity (Mech.)": "that point of a body about which all its parts can be balanced"; "Centroid": "The center of mass, inertia, or gravity of a body or system of bodies." - [GCIDE package](http://archive.ubuntu.com/ubuntu/pool/main/d/dict-gcide/dict-gcide_0.48.5+nmu2_all.deb)
- [OPENED] Modern form: the radius of gyration "is defined as the radial distance to a point which would have a moment of inertia the same as the body's actual distribution of mass, if the total mass of the body were concentrated there." - [Wikipedia, Radius of gyration](https://en.wikipedia.org/wiki/Radius_of_gyration)
- [EXCERPT] A dictionary of mechanical engineering defines centre of gyration as the point in a rotating body where its angular momentum can be regarded as concentrated - [Scribd copy](https://www.scribd.com/document/548410579/dokumen-pub-a-dictionary-of-mechanical-engineering-9780199587438)

### Inferences
- [CALC] For a uniform disc spinning on its own centre, I = mR^2/2, so the radius of gyration is R/sqrt(2), about 0.71 R. The "centre of gyration" is therefore out in the body of the wheel, about 71% of the way to the rim. By symmetry any point on that circle qualifies, so it is not one unique point.
- **Strongest case for "centre of gyration":**
  1. It is a genuine term in old mechanics, linked to Rankine, who also wrote the early (1869) shaft-whirl analysis.
  2. "Gyration" really can mean whirling (next section), so "centre of gyration" could be read literally as "centre of the whirling motion".
- **Why it still fails:** (1) names the inertia point, not a pivot. (2) names the centre of the orbit, which is the bearing line and not a point belonging to the wheel. No source was found using the term that way for a rotor.
- One could physically put an axle through a point at that radius, but nothing makes a free or flexibly held wheel choose it.

### Gaps
- Absence in the searches made is not proof that no old text ever used it. Full-text search of archive.org, HathiTrust or Google Books was not possible.
- Rankine's own definition was not opened; the dictionary only credits him.

## Which related terms could cause the confusion?

### Takeaway
Most likely "gyration" as an old synonym for whirling, together with "centre of gravity", which sounds similar and is the traditional wording for this very fact.

### Cited Findings
- [OPENED] "Gyration": "The act of turning or whirling, as around a fixed center; a circular or spiral motion; motion about an axis; rotation; revolution." - [GCIDE package](http://archive.ubuntu.com/ubuntu/pool/main/d/dict-gcide/dict-gcide_0.48.5+nmu2_all.deb)
- [OPENED] "Whirl" (v. i.): "to revolve or rotate with great speed; to gyrate." - [GCIDE package](http://archive.ubuntu.com/ubuntu/pool/main/d/dict-gcide/dict-gcide_0.48.5+nmu2_all.deb)
- [OPENED] "Center of motion": "the point which remains at rest, while all the other parts of a body move round it." This is the dictionary term for what the narration describes - [GCIDE package](http://archive.ubuntu.com/ubuntu/pool/main/d/dict-gcide/dict-gcide_0.48.5+nmu2_all.deb)
- [OPENED] Rotor whirl: "This lateral oscillation is called 'whirl'" - [Wikipedia, Rotordynamics](https://en.wikipedia.org/wiki/Rotordynamics)
- [EXCERPT] A whirling entry says an unbalanced rotor bows and gyrates near critical speed, so the synonym survives in engineering use - [Kane's Dictionary](https://kanesdictionary.com/whirling-rotordynamics/)

### Inferences

| Term | What it is | Is it what the wheel spins around above critical? |
|---|---|---|
| Geometric centre (shaft centre) | Middle of the wheel, where the shaft is fixed | No. It circles the mass centre at about radius e |
| Centre of mass / centre of gravity | Balance point, offset e from the geometric centre. Same point in uniform gravity | Yes, closely, and more closely as speed rises |
| Centre of rotation / whirl centre | Fixed point of the motion: the bearing line | The mass centre moves towards this point |
| Centre of gyration | Equivalent-inertia point, a radius of gyration away from the axis | No |

### Gaps
- No standard (e.g. ISO) or opened rotordynamics text for "whirl centre" or "precession centre".

## Is it exact, or only approached?

### Takeaway
It is a limit. The mass centre moves towards the bearing line as speed rises, reaching it only at infinite speed in the simple model. "Nearly" is strictly correct just past critical; at several times critical the unqualified phrase is a fair simplification.

### Cited Findings
- [OPENED] Equation of the simple rotor, undamped: m r'' + k r = m e W^2 sin(W t), with e the distance between geometric centre and mass centre, W the spin speed. The page adds that the model "only loosely approximates the behavior of real-world rotors" - [Wikipedia, Rotordynamics](https://en.wikipedia.org/wiki/Rotordynamics)
- [OPENED] "Phase changes ~180° through each resonance" - file `ross/agent_skills/ross/unbalance_response.md` in the [ROSS 3.2.0 source package](https://files.pythonhosted.org/packages/3e/59/443b9d594218d36451191ef8e9356490d8e7cf210a1ab7d6bf86783b7f24/ross_rotordynamics-3.2.0.tar.gz)
- [EXCERPT] "Tends to" or "approximately" appears in NPTEL, PolyU and Pisa (links in the first section).
- [EXCERPT] Principal axis: the central principal axis of inertia is the axis a rotor would spin about if unconstrained; static balance puts the mass centre on the spin axis but does not guarantee that the inertia axis lines up with it. Found in search results on balancing; exact page not tied down, candidates - [Ascential](https://www.ascentialtech.com/blog/balancing-textbook-chapter-1-unbalanced-rotor-mounting-bearings/), [Machinery Matters](https://www.machinerymatters.com/two-plane-balancing-the-fundamentals/)
- [EXCERPT] "Critical speed inversion": past critical, the change involves the centre of mass or a rotation of the principal inertia direction. Source not tied down; likely - [Rotordynamics Introductory](https://www.academia.edu/33001037/ROTORDYNAMICS_Introductory)

### Inferences
- [CALC] Solving the equation above for steady running, with r = speed / critical speed:
  - shaft-centre orbit / e = r^2 / (r^2 - 1), which tends to 1
  - mass-centre orbit / e = 1 / (r^2 - 1), which tends to 0

| Speed / critical | Shaft-centre orbit / e | Mass-centre orbit / e |
|---|---|---|
| 1.5 | 1.80 | 0.80 |
| 2 | 1.33 | 0.33 |
| 3 | 1.13 | 0.13 |
| 5 | 1.04 | 0.04 |
| 7 | 1.02 | 0.02 |
| 10 | 1.01 | 0.01 |

- At 7 times critical (the figure an excerpt gives for de Laval's rotor - [Wiley-VCH](https://application.wiley-vch.de/books/sample/3527409424_c01.pdf) [EXCERPT]), the mass centre is off the line by only about 2% of the original offset. Adding 5% damping changes this to 2.5%, with phase 179.2 degrees instead of 180.
- Just past critical the phrase is weak: at 1.5 times critical the mass centre still circles at 0.8 e. So "well past it" is safer than "past it".
- A thin disc held square to the shaft needs only "centre of mass". For a thick or tilting disc the fuller idea is the principal axis of inertia through the centre of mass. That refines the mass-centre statement and gives no support to "centre of gyration". For one thin turbine wheel in a short video it can be left out.

### Gaps
- No opened source for the thick or tilting disc case. Whether a given rotor fully aligns to its inertia axis depends on its tilt modes; not verified.

## What did de Laval-era sources say?

### Takeaway
Search results show De Laval-era turbine texts using "centre of gravity" for this exact effect. No original was opened, so do not quote them.

### Cited Findings
- [EXCERPT] De Laval company booklet: the slender flexible shaft lets the wheel, at the critical speed, revolve around its true centre of gravity; a wheel could not be balanced well enough to do so on a rigid shaft without harming the bearings. Date not checked; scan has text-recognition errors - [vintagemachinery.org](http://vintagemachinery.org/pubs/11234/20733.pdf)
- [EXCERPT] An old steam-turbine book describes the wheel at high speed rotating about its centre of gravity rather than its geometric centre - [archive.org, steamturbinespra00lela](https://ia803205.us.archive.org/11/items/steamturbinespra00lela/steamturbinespra00lela.pdf)
- [EXCERPT] US 431,750, "Rotating Shaft", 8 July 1890: the flexible shaft lets the rotating body adjust itself toward and from the axial line of its bearings, so it can run safely at high speed. The searches did NOT show "center of gravity" or "center of gyration" in it - [Google Patents](https://patents.google.com/patent/US431750)
- [OPENED] Jeffcott's 1919 Philosophical Magazine paper "confirmed the existence of stable supercritical speeds"; Föppl "published much the same conclusions in 1895" (secondary source) - [Wikipedia, Rotordynamics](https://en.wikipedia.org/wiki/Rotordynamics)

### Inferences
- "Centre of gravity" is the period wording. "Centre of mass" is the modern wording for the same point.

### Gaps
- Stodola's and Jeffcott's own words: not found, even as excerpts. The full patent text was not read.

## Suggested wording for the narration

### Takeaway
Keep "center of mass". Changing it to "center of gyration" would introduce an error.

### Cited Findings
- No additional facts; see above.

### Inferences
- Acceptable as it stands: "Past it, the wheel spins around its own center of mass, and runs smoothly."
- Stricter, about the same length: "Well past it, the wheel spins almost exactly around its own center of mass, and runs smoothly."
- Short alternative: "Past it, the wheel settles into spinning around its own center of mass, and runs smoothly."

### Gaps
- To turn the excerpts into checked quotations, these hosts need to be allowed: archive.nptel.ac.in, vintagemachinery.org, patents.google.com, archive.org, dyrobes.com, www.polyu.edu.hk. ntrs.nasa.gov also needs a working connection.
