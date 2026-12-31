# Keep "center of mass" in the narration

**It is the center of mass, and your line is correct as a simplification: "Past it, the wheel spins around its own center of mass, and runs smoothly."** Changing it to "center of gyration" would introduce an error, because that term names a different point. Strictly, the wheel only gets closer and closer to spinning around its center of mass as speed rises, so "well past it" and "almost exactly" would be more precise. The main limit is that every source found stating this directly was seen only as a search excerpt, because the pages were blocked. The definitions below come from sources that were opened, and our own calculation agrees with the excerpts.

*Evidence labels: **[Opened]** = the source was opened and read. **[Excerpt]** = seen only in search results, so it is paraphrased here and is not a checked quote. **[Our calculation]** = not a published source.*

## Sources say the wheel turns about its center of mass

- **University course notes [Excerpt]:** past critical speed, the rotor tries to rotate about its center of gravity ([NPTEL](https://archive.nptel.ac.in/content/storage2/courses/112103024/module2/lec2/4.html)). Far above it, the disc turns about its own mass center ([Hong Kong PolyU](https://www.polyu.edu.hk/aae/AAEVirtualLab/modules/rotor-dynamics/model.html)).
- **University of Pisa thesis [Excerpt]:** the rotor turns about its center of mass instead of its geometric center, but only approximately ([Pisa](http://eotvos.dm.unipi.it/comandi_thesis/Chapters/Chapter_1.pdf)).
- **De Laval company booklet [Excerpt, date not checked]:** the flexible shaft lets the wheel revolve around its true center of gravity ([booklet scan](http://vintagemachinery.org/pubs/11234/20733.pdf)).

"Center of gravity" and "center of mass" are the same point here. None of the relevant sources found said "center of gyration."

## "Center of gyration" describes how mass is spread

An old Webster-based dictionary defines it as the point "at which the whole mass might be concentrated (theoretically)" without changing how hard the body is to speed up or slow down **[Opened]** ([GCIDE](http://archive.ubuntu.com/ubuntu/pool/main/d/dict-gcide/dict-gcide_0.48.5+nmu2_all.deb)). Its distance from the axis is the radius of gyration. You choose the axis first, so the term does not tell you where the axis is. For a uniform disc spinning on its center, that point is **about 71% of the way to the rim** **[Our calculation]**.

The mix-up is understandable. The same dictionary defines "gyration" as "the act of turning or whirling," so the phrase can sound like "center of the whirling." That center is the bearing line, though, not a point belonging to the wheel.

## The match improves as speed rises

Wikipedia gives the equation for a simple unbalanced rotor without damping and warns that the model "only loosely approximates" real machines **[Opened]** ([Rotordynamics](https://en.wikipedia.org/wiki/Rotordynamics)). We solved it for steady running **[Our calculation]**. The "offset" is the distance between the wheel's geometric center and its center of mass.

| Speed ÷ critical speed | How far the center of mass still circles from the bearing line |
|---|---|
| 1.5 | 80% of the offset |
| 2 | 33% |
| 3 | 13% |
| 7 | 2% |

One source puts de Laval's rotor at about seven times critical **[Excerpt]** ([Wiley-VCH](https://application.wiley-vch.de/books/sample/3527409424_c01.pdf)). At that speed your line is very close to exact. Just past critical, it is loose.

## Wording for the video

- **Fine as it is:** "Past it, the wheel spins around its own center of mass, and runs smoothly."
- **Stricter:** "Well past it, the wheel spins almost exactly around its own center of mass, and runs smoothly."

## What we could not check

- **Key texts not opened:** the course notes, the Pisa thesis, the De Laval booklet, de Laval's US patent 431,750 and NASA reports. No rotordynamics textbook was read, and Stodola's and Jeffcott's own words were not found. Do not quote any of these on screen yet.
- **No proof of absence:** we did not find "center of gyration" used this way, but that does not prove nobody ever used it. Full-text searches of old books were not possible.
- **Simple case only:** this covers a thin wheel that stays square to its shaft. Thick or tilting wheels also involve the direction of the wheel's inertia axis, and no source on that was opened.
