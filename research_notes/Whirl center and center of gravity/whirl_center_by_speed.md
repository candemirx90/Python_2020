# Whirl center and center of gravity, by speed

**Tags.** [OPENED] = page or file opened by the researcher; text in quotation marks is verbatim. [EXCERPT] = seen only in search results, wording not checked, do not quote. [CALC] = researcher's calculation from an equation in an opened source.

**Letters used here.** O = bearing line, center of the whirl circle. S = wheel's geometric / shaft center (C in Gunter and NPTEL-A, S in NPTEL-B and MIT). G = center of gravity / mass (M in Gunter, C in MIT). e = distance S to G. r = speed / critical speed.

**Sources opened**
- NPTEL-A: course 112103024, module 2, lecture 2, pages 1-6; and module 1, lecture 1 (history)
- NPTEL-B: course 112103111, module 4, lecture 3 (all 14 pages)
- Gunter: "The Jeffcott Rotor" (Dyrobes PDF; section 2.4 read, pages viewed), and part of his "Introduction to Rotor Dynamics"
- San Andres: Texas A&M Notes 7 (diagrams viewed)
- MIT 16.50 lecture 33; Wikipedia "Rotordynamics"

**Not opened:** De Laval's patent, the De Laval company booklet, PolyU, Jeffcott 1919, NASA. See the De Laval section and the last section.

## Short answer: three-row comparison

### Takeaway
The center of whirling stays on the bearing line at all three speeds (ideal rotor). What changes is which point of the wheel is near that line: the shaft center S when slow, the center of gravity G when fast.

### Cited Findings

| | Center of whirling (O) | Shaft center (S) | Center of gravity (G) | Lag of S behind G direction |
|---|---|---|---|---|
| **Well below critical** | Bearing line | Very close to O | OUTSIDE: beyond S, about e from O. "Heavy side flying out" | About 0 deg |
| **At critical** | Bearing line | Far out, limited only by damping | To the SIDE: 90 deg ahead of S, almost as far out as S | 90 deg |
| **Well above critical** | Bearing line | Circles at about e | INSIDE: between O and S, close to O. "Heavy side flying in" | Towards 180 deg |

- [OPENED] Gunter Fig. 2.4-8 (PDF p. 21) and San Andres slide 11 each draw these same three cases, and the table matches both - [Gunter](https://dyrobes.com/wp-content/uploads/2016/04/Fundamentals-of-Rotor-Bearing-Dynamics-Using-Dyrobes-The-Jeffcott-Rotor-E.-J.-Gunter_linked.pdf), [San Andres](https://rotorlab.tamu.edu/me459/NOTES%207%20Rig%20Rotor%20imbalance%20response.pdf)
- Sources for each cell are in the sections below.

### Inferences
- Safe one-liner: "The whirl is always centered on the bearing line. Slow, the heavy side swings out. Fast, the heavy side moves in, and the center of gravity settles almost on that line."

### Gaps
- None for the ideal single-wheel rotor. Limits of the model are listed under synchronous whirl.

## What are the three points, and does the center of whirling move?

### Takeaway
The opened sources place the whirl around the bearing axis, or a fixed point O. None says the whirl center moves with speed. None uses the exact term "center of whirling".

### Cited Findings
- [OPENED] Shaft whirls about the bearing axis: "the shaft whirls about the bearing axis with a whirl frequency" - [NPTEL-A p. 1](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/1.html)
- [OPENED] Same, after its below / at / above comparison: the bent shaft "will whirl (orbiting) about its bearing axis" - [NPTEL-A p. 4](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/4.html)
- [OPENED] Definition of whirling: "the rotation of the plane made by the bent shaft and the line of the centre of the bearing" - [NPTEL-B s9](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/s9.htm)
- [OPENED] S and G: "a disc is mounted at S . G is the mass center of the disc, which is at a distance e from S" - [NPTEL-B s10](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/s10.htm)
- [OPENED] O is called "the fixed point O" - [NPTEL-B last page](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/last.htm)
- [OPENED] Gunter: "The shaft mass center M is offset from the shaft elastic axis C by the distance eu" - [Gunter p. 4](https://dyrobes.com/wp-content/uploads/2016/04/Fundamentals-of-Rotor-Bearing-Dynamics-Using-Dyrobes-The-Jeffcott-Rotor-E.-J.-Gunter_linked.pdf)
- [OPENED] **Terminology trap:** "center of rotation" means the SHAFT center in one source: "The disc center of rotation, C, and its center of gravity, G, is offset by a distance, e" - [NPTEL-A p. 1](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/1.html). Avoid that phrase on screen.

### Inferences
- No source states "at every speed" in those words. It follows because each measures S and G from the same fixed O at all speeds.
- "Center of whirling" is understandable, but it is our label. "Center of the whirl" or "bearing line" is as clear and better supported.
- [CALC] **Center of whirl is not the same as "the point of the wheel that stays still".** In steady synchronous whirl the wheel turns about O like a solid body, so the bit of wheel lying at O stays still. O is fixed in space, but a different part of the wheel sits there at each speed: near S when slow, near G when fast. At critical, O can lie many e away from S.
- So "the whirl center moves to the center of gravity" is backwards. The center of gravity moves to the whirl center.

### Gaps
- "Center of whirling", "whirl center" and "center of precession" were not found in the opened lecture texts. One search for the first two phrases found no definition. Absence there does not prove nobody uses them.

## Low speed: where are the points?

### Takeaway
The shaft center is almost on the bearing line. The center of gravity is outside it, about e from the line. The heavy side points out, phase about 0 degrees.

### Cited Findings
- [OPENED] Föppl's 1895 model: the disc "would whirl synchronously with the heavy side (shown as black spot) flying out (Fig. 1.4a) when the rotation was subcritical and with the heavy side flying in (Fig. 1.4b) when the rotation was supercritical" - [NPTEL-A history p. 3](https://archive.nptel.ac.in/content/storage2/courses/112103024/module1/lec1/3.html). **Best single quote for the video.**
- [OPENED] "the unbalance is in phase with the deflected shaft at low speeds, below the critical speed" - [Gunter p. 20](https://dyrobes.com/wp-content/uploads/2016/04/Fundamentals-of-Rotor-Bearing-Dynamics-Using-Dyrobes-The-Jeffcott-Rotor-E.-J.-Gunter_linked.pdf)
- [OPENED] For very low frequency ratio "the response of the system is very small" (general rotating-unbalance system) - [NPTEL-B s8](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/s8.htm)

### Inferences
- [CALC] At r = 0.3, S is 0.10 e out and G is 1.10 e out. So slow running is nearly "spinning about the shaft center". See the table below.

### Gaps
- No opened source says in one sentence that S is nearly on the line at low speed. It comes from the equation and the "very small" response.

## At critical speed: where are the points?

### Takeaway
S lags G by 90 degrees and swings far out, limited by damping. G is neither inside nor outside: it is off to the side, ahead in the direction of turning.

### Cited Findings
- [OPENED] "At this speed the deflection vector is lagging the unbalance vector CM by 90°"; "the high spot H on the shaft is 90° lagging the heavy spot U on the rotor" - [Gunter p. 22](https://dyrobes.com/wp-content/uploads/2016/04/Fundamentals-of-Rotor-Bearing-Dynamics-Using-Dyrobes-The-Jeffcott-Rotor-E.-J.-Gunter_linked.pdf)
- [OPENED] "the amplitude is restrained by damping only" - [NPTEL-B last page](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/last.htm)
- [OPENED] The 90 degrees holds "even for the case of various level of damping" - [NPTEL-A p. 4](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/4.html)
- [OPENED] Numerical example: orbit radius 9.89 mils for an eccentricity of about 1 mil, about 10 times - [Gunter p. 21](https://dyrobes.com/wp-content/uploads/2016/04/Fundamentals-of-Rotor-Bearing-Dynamics-Using-Dyrobes-The-Jeffcott-Rotor-E.-J.-Gunter_linked.pdf)
- [OPENED] The phase "varies continuously" through critical speed (Jeffcott's result, reported second-hand) - [NPTEL-A history p. 3](https://archive.nptel.ac.in/content/storage2/courses/112103024/module1/lec1/3.html)

### Inferences
- [CALC] At exactly r = 1: S = e/(2 zeta), G = e x sqrt(1 + 1/(4 zeta^2)). With 5% damping (zeta = 0.05): S = 10.00 e, G = 10.05 e.
- The heavy side swings round from out to in; it does not jump, except in the no-damping ideal.

### Gaps
- With damping, the largest swing comes "at a frequency slightly greater than" the undamped critical speed ([NPTEL-B s8](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/s8.htm) [OPENED]). Negligible for a short video.

## High speed: where are the points, and is it exact?

### Takeaway
G lies between O and S and closes in on O; S circles at about e. This is a limit, approached but not reached at any finite speed in the ideal model.

### Cited Findings
- [OPENED] "the center of mass G tends to approach the fixed point O and the shaft center S rotates about it in a circle of radius e" - [NPTEL-B last page](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/last.htm). **Clearest statement of the whole idea.**
- [OPENED] "the center of gravity of the disc comes inside of the whirl orbit and the rotor tries to rotate about the center of gravity" - [NPTEL-A p. 4](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/4.html)
- [OPENED] "the center of mass tends to remain stationary, with the shaft rotating about it"; "This is the normal condition for most engines at design speed" (jet engines) - [MIT 16.50 L33 p. 4](https://ocw.mit.edu/courses/16-50-introduction-to-propulsion-systems-spring-2012/b5b3a7041c460236f0f1ff828a92303b_MIT16_50S12_lec33.pdf)
- [OPENED] When speed greatly exceeds critical, "the phase angle approaches 180. This implies that the rotor has self balanced and is rotating about the mass center with a radial orbit of eu" - [Gunter p. 19](https://dyrobes.com/wp-content/uploads/2016/04/Fundamentals-of-Rotor-Bearing-Dynamics-Using-Dyrobes-The-Jeffcott-Rotor-E.-J.-Gunter_linked.pdf)
- [OPENED] "By self balancing, we mean that the rotor mass center lies along the shaft spin axis" - Gunter p. 22, same PDF. This is worded as exact; the equation, and "tends to" in NPTEL and MIT, show it is a limit.

### Inferences
- "Spins around its center of gravity" (Gunter, MIT) and "whirls around the bearing line" (NPTEL) do not conflict. At high speed the two points almost coincide.
- [CALC] Without damping, G is only closer to O than e once r is above 1.41. Just past critical, both points still swing widely. Say "well above".

#### Position table [CALC]
Formula, opened in [NPTEL-B s13 and last page](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/last.htm) and [San Andres eq. 5-7](https://rotorlab.tamu.edu/me459/NOTES%207%20Rig%20Rotor%20imbalance%20response.pdf):
- OS/e = r^2 / sqrt[(1 - r^2)^2 + (2 zeta r)^2], tan(phase) = 2 zeta r / (1 - r^2)
- G = S + e as vectors. Without damping: OS/e = r^2/|1 - r^2| and OG/e = 1/|1 - r^2|

| r | S, no damping | G, no damping | S, 5% damping | G, 5% damping | Phase, 5% damping | G is |
|---|---|---|---|---|---|---|
| 0.3 | 0.10 | 1.10 | 0.10 | 1.10 | 1.9 deg | outside |
| 0.5 | 0.33 | 1.33 | 0.33 | 1.33 | 3.8 deg | outside |
| 0.9 | 4.26 | 5.26 | 3.85 | 4.78 | 25 deg | outside |
| 1 | no limit | no limit | 10.00 | 10.05 | 90 deg | to the side |
| 1.5 | 1.80 | 0.80 | 1.79 | 0.80 | 173 deg | inside |
| 2 | 1.33 | 0.33 | 1.33 | 0.34 | 176 deg | inside |
| 3 | 1.13 | 0.13 | 1.12 | 0.13 | 178 deg | inside |
| 7 | 1.02 | 0.02 | 1.02 | 0.03 | 179 deg | inside |

Distances from the bearing line, in units of e. The 5% damping is an illustrative choice, not a De Laval value.

### Gaps
- None for the ideal model.

## What is synchronous whirl, and what about gravity sag?

### Takeaway
The wheel turns once on itself for each trip around the bearing line, so the same side always faces out. On a horizontal shaft, the exact center is the slightly sagged rest position, not the straight bearing line.

### Cited Findings
- [OPENED] "In the synchronous motion of the shaft, the orbital speed and its own spin speed are equal"; the source compares it to the Moon, always showing Earth the same face - [NPTEL-A p. 1](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/1.html)
- [OPENED] "The unbalance force, in general, leads to synchronous whirl conditions" - same page
- [OPENED] O precisely: "o is the static equilibrium of the disc (for small deflection it can be approximated as if it is located at bearing axis" - same page
- [OPENED] Measured from the bearing axis, gravity "would give a constant deflection along with the unbalance response" (the source spells it "gavity") - [NPTEL-A p. 2](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/2.html)
- [OPENED] "In a linear dynamical system, the rotor will vibrate about the static equilibrium position" - [Gunter p. 8](https://dyrobes.com/wp-content/uploads/2016/04/Fundamentals-of-Rotor-Bearing-Dynamics-Using-Dyrobes-The-Jeffcott-Rotor-E.-J.-Gunter_linked.pdf)
- [OPENED] Other whirls exist: anti-synchronous (rubbing) and asynchronous - [NPTEL-A p. 1](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/1.html)

### Inferences
- Animation check: the heavy mark must keep a fixed angle to the line O-S during steady running. It must not wander around the wheel as the wheel orbits.
- The three-row story is for one wheel at mid-shaft passing its first critical speed. Gunter notes behavior changes when a higher mode is met (p. 22).
- "Bearing line" is a fair simplification for the video; sag shifts the center by a constant amount and changes nothing else in the ideal model.

### Gaps
- No sag figure for a De Laval shaft.

## What do De Laval's patent and the company booklet say?

### Takeaway
Still unopened. Do not quote either one.

### Cited Findings
- Patent US 431,750: Google Patents answered two address forms, plus one retry, with an automated-queries refusal (HTTP 503). [EXCERPT] titled "Rotating Shaft", dated 8 July 1890; light, flexible shaft sections yield when the body runs out of true, letting it settle into its own position - [Google Patents](https://patents.google.com/patent/US431750)
- Booklet: the connection to vintagemachinery.org dropped on http, on https and on one retry - [vintagemachinery.org](http://vintagemachinery.org/pubs/11234/20733.pdf)
- [OPENED] Secondary: De Laval "aimed at the self-centering of the disc above the critical speed, a phenomenon which he instinctively recognized"; he later used a flexible rotor "operating at a rotational speed about seven times the critical speed (Stodola, 1924)" - [NPTEL-A history p. 2](https://archive.nptel.ac.in/content/storage2/courses/112103024/module1/lec1/2.html)
- [EXCERPT] An Australian engineering article says the De Laval rotor reaches critical at about a sixth of normal speed, then runs about its center of gravity rather than its geometric axis - [Univ. of Sydney journals](https://openjournals.library.sydney.edu.au/EANSW/article/view/4355/5089) (host blocked)

### Inferences
- "Seven times" (Stodola via NPTEL) and "about six times" (excerpt) differ. "Several times its critical speed" is safe.

### Gaps
- No evidence either way on whether the patent uses "center of gravity".

## Which [EXCERPT] items in the earlier notes are now opened?

### Takeaway
Three key excerpts hold, plus the "seven times" figure from another source. None was found wrong. One doubt is settled: MIT's point C is the center of mass.

### Cited Findings

| Earlier [EXCERPT] | Now | Result |
|---|---|---|
| NPTEL 112103024: G comes inside, rotor tries to rotate about it | [OPENED](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/4.html) | Holds. The page ties it to the undamped 0-to-180 phase change |
| NPTEL 112103111: G approaches O, S circles at e | [OPENED](https://archive.nptel.ac.in/content/storage2/courses/112103111/modules/module-4/lecture-3/topic-1/last.htm) | Holds, almost word for word |
| MIT 16.50: mass rotates about C, x and y tend to zero; meaning of C "not seen" | [OPENED](https://ocw.mit.edu/courses/16-50-introduction-to-propulsion-systems-spring-2012/b5b3a7041c460236f0f1ff828a92303b_MIT16_50S12_lec33.pdf) | Holds, doubt resolved: "The center of mass C has coordinates (x,y)" |
| De Laval at 7 times critical (Wiley-VCH) | Wiley host blocked; same figure [OPENED in NPTEL](https://archive.nptel.ac.in/content/storage2/courses/112103024/module1/lec1/2.html) | Holds, as "about seven times", credited to Stodola 1924 |
| PolyU | Site refused access (403, twice) | Still [EXCERPT] |
| US 431,750; De Laval booklet | Not opened, see above | Still [EXCERPT] |
| Pisa, NTU, US 6,354,988, archive.org book, balancing pages, Scribd, Kane's, academia.edu | Not tried in this round | Still [EXCERPT] |

- Listed there as a gap, now opened: Gunter's Jeffcott Rotor PDF, and San Andres Notes 7.

### Inferences
- The earlier verdict (center of mass, not center of gyration) now rests on opened university notes and Gunter, no longer on excerpts alone.
- The earlier notes' undamped values for r = 1.5, 2, 3 and 7 match this table.
- One nuance to add: the earlier table lists "centre of rotation / whirl centre" together as the bearing line. NPTEL 112103024 uses "center of rotation" for the shaft center, so the two should not be treated as synonyms.

### Gaps
- Also not opened: Jeffcott 1919 on zenodo.org (host blocked). [EXCERPT] it says the mass center is farther from the axis than the elastic center well below critical, and closer well above - [Zenodo](https://zenodo.org/record/1506846/files/article.pdf). This would be the best primary source if the host is allowed.
- NASA ntrs.nasa.gov: connection failed twice, no page seen. One Springer chapter address returned 404.
