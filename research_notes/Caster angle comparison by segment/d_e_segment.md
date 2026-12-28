# Front caster angle: D-segment and E-segment cars

**READ FIRST: evidence quality.** Direct page fetching was blocked by the session's network allowlist (workshop-manuals.com, mbworld.org and audiclub.fi all failed). **No source page was opened. Every number below is SNIPPET ONLY**, i.e. as returned by the search tool's extract of the page. No value was filled from memory. Items not found say "not found".

**Source types**
- **[OEM]** manufacturer document, seen as a search extract.
- **[DB]** J&L Techno alignment database (aligner maker). It gives min/max; the nominal shown is the midpoint I calculated. It is third-party, not a factory document. Cross-checks: its US Passat range (7.42-8.42) matches VW's own 7°55' ± 30', its Passat CC range (7.23-8.23) matches VW's 7°44', and its Mondeo range matches the Ford manual copy. Its coverage ends about 2013-14, so it has nothing on W205, W213, G20, G30, B8 Passat, B9 A4 or Talisman.
- **[FORUM-SPEC]** an owner quoting a factory value. **[MEASURED]** a reading from one car, not a spec.

## D-segment premium: C-Class vs 3 Series vs A4

### Takeaway
A like-for-like factory comparison is not possible from what I found: only the W204 C-Class returned a real specification (about 10.3° for the US coupe). BMW (E90/F30) and Audi (B8/B9) apparently do not publish an absolute caster target. Only measured or aftermarket figures exist for them (BMW about 6-7°, Audi about 5°).

### Cited Findings
| Car | Variant / market / years | Caster spec | Decimal (nominal, range) | Type | Confidence | Source |
|---|---|---|---|---|---|---|
| Mercedes C-Class W204 | "Luxury Coupe", US, 2012-14 | 10°19' ± 30' (calculated) | 10.31°, 9.81-10.81 | DB | Medium | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=MERCEDES-BENZ%28NA%29&ModelName=C-Class%C2%A0%28204.*%29%2CLuxury%C2%A0Coupe&ModelID=304873) |
| Mercedes C63 AMG W204 | Coupe, US, 2012-14 | 11°01' ± 30' (calculated) | 11.01°, 10.51-11.51 | DB | Medium | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=MERCEDES-BENZ%28NA%29&ModelName=C-Class%C2%A0%28204.*%29%2CC63%C2%A0AMG%C2%A0Coupe&ModelID=304877) |
| Mercedes W204 saloon, EU market | any | not found | - | - | - | - |
| Mercedes W205 | any | not found | - | - | - | - |
| Mercedes W206 | - | not searched specifically; nothing surfaced | - | - | - | - |
| BMW E90 | 328i Sport, US, 2007-11 | listed N/A | - | DB | Medium that no target exists | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=BMW%28%28NA%29&ModelName=3%C2%A0Series%C2%A0%28E90%29%2C328i%C2%A0Sedan%2CSport%C2%A0Suspension&ModelID=300398) |
| BMW E90/E91 | TIS table | only a left/right difference limit, max 30' | max 0.50° | OEM extract / forum transcription | Medium | [TIS copy, E90 320d rough-road](https://workshop-manuals.com/bmw/3_series_e90/320d_n47_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/2_td__wheel_alignment_e90_e91___rough_road_package/), [e90post](https://www.e90post.com/forums/showthread.php?t=176658) |
| BMW E90/E92/E93 M3 | Dinan aftermarket kit sheet, NOT BMW factory | 6°30' ± 30' | 6.5°, 6.0-7.0 | aftermarket | Low as a factory proxy | [Dinan/Holley](https://documents.holley.com/d100-0919.pdf) |
| BMW F30 | Sport, EU, 2012-13 | listed N/A | - | DB | Medium that no target exists | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=BMW%28EUR%29&ModelName=3%C2%A0Series%C2%A0%28F30%29%2CSport&ModelID=105577) |
| BMW G20 | any | not found | - | - | - | - |
| Audi A4 B8 | Sport 1BD/1BE, US, 2009-14 | listed N/A | - | DB | Medium-high that no target exists | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=AUDI%28NA%29&ModelName=A4%C2%A0%28B8%29%2CSport%C2%A0Suspension%C2%A0%281BD%2F1BE%29&ModelID=300182) |
| Audi S4 B8 | 2011 alignment sheet | "not specified" | - | FORUM-SPEC | Medium-high | [Audizine](https://www.audizine.com/threads/alignment-specs-for-the-b8-s4.428806/) |
| Audi A4 B9 | - | factory publishes none (seller's statement); SPC *recommends* 5-6° | not a factory spec | aftermarket | Medium | [SPC B9 arms listing](https://www.streetfx.com.au/spc81381) |

**Measured on individual cars (not specs)**
- BMW 335i xDrive F30, *lowered*: left 6.7°, right 6.2° — [bimmerpost](https://f30.bimmerpost.com/forums/showthread.php?t=1857067)
- BMW E90-family car: 6.54° and 7.00° (search extract did not make the exact thread or variant clear) — [e90post results](https://www.e90post.com/forums/showthread.php?t=123482)
- Audi S4 B8: about 4.8°, anecdotal — [Audizine](https://www.audizine.com/threads/alignment-specs-for-the-b8-s4.428806/)

**Trap to avoid: "1°40' ± 30'" on the E90 is NOT caster.** Several extracts put this number beside the words "Caster angle". The fuller extract reads "Caster angle (difference between left/right max. 30')" followed by a value "with 20° lock on inside wheel -1°40' ± 30'" — [TIS copy](https://workshop-manuals.com/bmw/3_series_e90/320d_n47_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/2_td__wheel_alignment_e90_e91___rough_road_package/). See Inferences.

**Suspension type**
- BMW: "double-pivot" front axle (strut with two lower links), used from E90 to E93 and on the F30 — [BMW training manual](https://www.e90post.com/forums/attachment.php?attachmentid=1584213&d=1488750075)
- Audi A4 (older B8-era allroad sheet, 2009): five-link front, upper and lower wishbones — [Audi UK](https://press.audi.co.uk/assets/documents/original/14326-AudiUK00000198A4allroad20TDIquattro.pdf)
- Mercedes W204: MacPherson strut (a weak aggregator that also says "multi-link" elsewhere) — [mercedes-specs](https://mercedes-specs.pages.dev/c-class/2007-2014/suspension/specs). W205 and G20: not found.

### Inferences
- The E90 1°40' value is almost certainly the toe difference angle (toe-out on turns at 20° lock), not caster: a 20° inside-wheel-lock condition and a negative sign fit that quantity, and measured E90 caster is 6.5-7°.
- W204 appears to carry roughly 3-4° more caster than measured BMW 3 Series cars. This mixes a spec with measurements, and a US coupe with other body styles, so treat it as indicative only.

### Gaps
- W205, W206, G20: no value. W204 saloon and European-market figures: none.
- An mbworld thread links a Hunter OE spec PDF for the 2008 W204 Sport (non-4MATIC), but its numbers were not visible — [thread](https://mbworld.org/forums/c-class-w204/336800-alignment-specs.html)

## D-segment mainstream: Passat, Insignia/Vectra, Camry/Avensis, Laguna/Talisman, Mondeo, Croma, 508, Superb

### Takeaway
The Passat B6/B7 family is the clear outlier at about 7.3-8.1°. The other mainstream cars with a found specification sit at about 2.7-3.4°, except the Insignia at 4.7° (one unsourced forum post).

### Cited Findings
| Car | Variant / market / years | Caster spec | Decimal (nominal, range) | Type | Confidence | Source |
|---|---|---|---|---|---|---|
| VW Passat (US-built NMS, not the European B7) | Basic suspension G02/G11, US, 2014 book | 7°55' ± 30', max L/R diff 30' | 7.92°, 7.42-8.42 | OEM | High | [VW spec book, NHTSA](https://static.nhtsa.gov/odi/tsbs/2014/MC-10241739-9999.pdf); [J&L agrees](http://www.jltechno.com/en/alignment_specs.php?brand=VOLKSWAGEN%28NA%29&ModelName=Passat%2CBase%C2%A0Suspension%2CG02%2C%C2%A0G11&ModelID=307291) |
| VW Passat (US NMS) | Comfort suspension G05, US | 7°27' ± 30' | 7.45°, 6.95-7.95 | OEM | High | [same book](https://static.nhtsa.gov/odi/tsbs/2014/MC-10241739-9999.pdf) |
| VW Passat (B6/B7), EU | Sport G03/G08, 2005-13 | 7°44' ± 30' (calc.) | 7.73°, 7.23-8.23 | DB | Medium-high | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=VOLKSWAGEN%28EUR%29&ModelName=Passat,%28PR%3DG03/8%29,Sport&ModelID=104236) |
| VW Passat (B6/B7), EU | "std ACC" G41 (adaptive chassis), 2005-13 | 7°49' ± 30' (calc.) | 7.82°, 7.32-8.32 | DB | Medium-high | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=VOLKSWAGEN%28EUR%29&ModelName=Passat%2C%28PR%3DG41%29%2Cstd%C2%A0ACC&ModelID=104238) |
| VW Passat (B6/B7), EU | HD / rough-road G04/G09, 2005-13 | 7°16' ± 30' (calc.) | 7.27°, 6.77-7.77 | DB | Medium-high | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=VOLKSWAGEN%28EUR%29&ModelName=Passat%2C%28PR%3DG04%2F9%29%2CHD&ModelID=104241) |
| VW Passat Alltrack (B7), EU | G42/G43, 2012-13 | 7°16' ± 30' (calc.) | 7.27°, 6.77-7.77 | DB | Medium-high | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=VOLKSWAGEN%28EUR%29&ModelName=Passat%C2%A0Alltrack%2C%28PR%3DG42%2F43%29&ModelID=105572) |
| VW Passat R36, EU | G36/G46, 2007-13 | 8°07' ± 30' (calc.) | 8.12°, 7.62-8.62 | DB | Medium-high | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=VOLKSWAGEN%28EUR%29&ModelName=Passat%2CR36%2C%28PR%3DG36%2F46%29&ModelID=104244) |
| VW Passat CC / CC | std G60/G61, EU, 2008-13 | 7°44' ± 30' | 7.73°, 7.23-8.23 | DB + OEM | High | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=VOLKSWAGEN%28EUR%29&ModelName=Passat%C2%A0CC/CC,%28PR%3DG60/G61%29,std&ModelID=104245); [VW CC book (US) lists 7°44' and 7°35'](https://static.nhtsa.gov/odi/tsbs/2014/MC-10119357-9999.pdf) |
| VW Passat B7 EU standard suspension (non-adaptive); Passat B8 | - | not found | - | - | - | - |
| Opel Vectra C | "HD" (heavy duty), years not given | 2°50' ± 1° (calc.) | 2.83°, 1.83-3.83 | DB | Medium; variant unclear | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=OPEL-VAUXHALL&ModelName=VECTRA-C%2FHD&ModelID=615080) |
| Opel/Vauxhall Insignia A | 2014, engine/suspension not given, UK | 4°43' ± 45' (calc.) | 4.72°, 3.97-5.47 | FORUM-SPEC | Low-medium (one owner quoting "factory settings", no document) | [Vauxhall Owners Network](https://www.vauxhallownersnetwork.co.uk/threads/insignia-front-and-rear-wheel-alignment.899528/) |
| Ford Mondeo Mk4 | 2007-10, EU | 3°08', range 2°06' to 4°10' | 3.13°, 2.10-4.17 | OEM manual copy + DB | High | [Ford 204-00 on Scribd](https://www.scribd.com/document/637241427/Untitled); [J&L 2.11-4.17](http://www.jltechno.com/en/alignment_specs.php?brand=FORD%28EUR%29&ModelName=Mondeo%282007-2010%29&ModelID=101079) |
| Ford Mondeo Mk3 | Estate std, EU, 2000-07 | 2°50' ± 1°01' (calc.); max L/R diff 1°00' | 2.83°, 1.81-3.85 | DB; L/R from Ford manual copy | Medium-high | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=FORD%28EUR%29&ModelName=Mondeo,Estate,std%282000-2007%29&ModelID=101075); [Ford manual copy](https://workshop-manuals.com/ford/mondeo_2001_10.2000-02.2007/mechanical_repairs/2_chassis/204_suspension/204-00_suspension_system_general_information/specifications/) |
| Ford Fusion US 2014 (sold as Mondeo Mk5 in Europe) | variant unclear, maybe Hybrid | 3°21' ± 45' (calc.) | 3.35°, 2.60-4.10 | Q&A site | Low | [Fixya](https://www.fixya.com/cars/t24049337-wheel_alignment_specs) |
| Toyota Avensis (T25 years) | "EPS", 2003-04 | 2°54' ± 45' (calc.) | 2.90°, 2.15-3.65 | DB | Medium | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=TOYOTA&ModelName=AVENSIS%C2%A0EPS&ModelID=617197) |
| Toyota Avensis (T25 years) | "PAS HD", 2003-06 | 2°40' ± 45' (calc.) | 2.67°, 1.92-3.42 | DB | Medium | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=TOYOTA&ModelName=AVENSIS%2FPAS+HD&ModelID=616925) |
| Toyota Avensis (T22 years) | 1997-2003 | 1°20' ± 45' (calc.) | 1.33°, 0.58-2.08 | DB | Medium | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=TOYOTA&ModelName=AVENSIS&ModelID=616947) |
| Toyota Camry LE | US, 2002-06 | 2°39' ± 45' (calc.) | 2.65°, 1.90-3.40 | DB | Medium | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=TOYOTA%28NA%29&ModelName=Camry%2CLE&ModelID=306421) |
| Toyota Avensis T27; Camry XV50 | - | not found | - | - | - | - |
| Toyota Camry XV70 | 2020 | +3.5° ± 0.5° claimed by an uncited aggregator; do not use | - | unreliable | Very low | [specsndocs](https://specsndocs.com/alignment-specs-by-vehicle) (source page as best identified from search results) |
| Renault Laguna II, III, Talisman | - | factory spec not found (J&L Laguna II entry shows 0/0, i.e. empty) | - | - | - | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=RENAULT&ModelName=Laguna%C2%A0II%C2%A02,0IDE/2,2dCi&ModelID=615879) |
| Fiat Croma (2005-11), Peugeot 508 | - | not found (J&L lists the models; values not visible) | - | - | - | [Fiat index](http://www.jltechno.com/en/alignment-data-lookup/10016/FIAT%28EUR%29.html), [Peugeot index](http://www.jltechno.com/en/alignment-data-lookup/10042/PEUGEOT%28EUR%29.html) |
| Skoda Superb I | HD, 2002-06 | listed N/A | - | DB | Medium | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=SKODA&ModelName=SUPERB%2FHD&ModelID=616197) |
| Skoda Superb II (2008-13), III | - | not found | - | - | - | [index only](http://www.jltechno.com/en/alignment-data-lookup/10050/SKODA%28EUR%29.html) |

**Measured on an individual car (not a spec)**
- Renault Laguna II: left 3°48' (3.80°), right 3°21' (3.35°) — [planeterenault](https://www.planeterenault.com/forum/laguna-ii-vos-valeurs-de-parallelisme-t7361.html)
- Mondeo Mk4 2.0 TDCi, Hunter data: +3°08', matching the spec nominal — [talkford](https://www.talkford.com/threads/mondeo-mk-4-alignment-data.191265/)

### Inferences
- "B6/B7" and "T22/T25" labels are mine, from J&L's model-year ranges; J&L itself does not print the chassis code.
- Within the Passat, raised suspension has lower caster (7.27°) and the R36 the highest (8.12°). This is consistent with caster changing with ride height.
- The Mondeo's wide tolerance (about ±1°) versus VW's ±30' means nominal differences under 1° between mainstream cars are not meaningful.

### Gaps
- Passat B8, Superb II/III, Peugeot 508, Talisman, Laguna III, Croma, Avensis T27, Camry XV50/XV70: no reliable value.
- Front suspension type for these cars was not confirmed by a source.

## E-segment: E-Class vs 5 Series vs A6

### Takeaway
Only the W212 E-Class returned specification values: about 6°57' ± 30' for standard cars per owners quoting Mercedes WIS (at least one is a 4MATIC), and 8.34° ± 0.5° for the E63 AMG. BMW F10/G30 and Audi C7 appear to have no published caster target.

### Cited Findings
| Car | Variant / market / years | Caster spec | Decimal (nominal, range) | Type | Confidence | Source |
|---|---|---|---|---|---|---|
| Mercedes E-Class W212 | variant not stated | 6°57' ± 30' | 6.95°, 6.45-7.45 | FORUM-SPEC (WIS) | Medium | [mbworld](https://mbworld.org/forums/e-class-w212/892108-alignment-comments.html) |
| Mercedes E-Class W212 | 4MATIC, suspension codes 486/677 | 6°56' (tolerance not shown) | 6.93° | FORUM-SPEC (WIS) | Medium | mbworld W212 threads; exact thread not certain, likely [this E550 4MATIC one](https://mbworld.org/forums/w212-s212-e-2009-2016-e-200-cdi-300-cdi-350-cdi-400-h-500/804667-w212-wheel-alignment-e550-4-matic.html) |
| Mercedes E63 AMG W212 | Sedan, US, 2010-14 (Wagon 2011-14 identical) | 8°20' ± 30' (calc.) | 8.34°, 7.84-8.84 | DB | Medium | [J&L sedan](http://www.jltechno.com/en/alignment_specs.php?brand=MERCEDES-BENZ%28NA%29&ModelName=E-Class%C2%A0Sedan%C2%A0%28212.*%29%2CE63%C2%A0AMG&ModelID=304931); [wagon](http://www.jltechno.com/en/alignment_specs.php?brand=MERCEDES-BENZ%28NA%29&ModelName=E-Class%C2%A0Wagon%C2%A0%28212.*%29%2CE63%C2%A0AMG&ModelID=304939) |
| Mercedes W212 non-AMG RWD | - | not found (confirmed as RWD) | - | - | - | - |
| Mercedes W213 | - | not found | - | - | - | - |
| BMW F10/F11 | Sport/EfficientDynamics, EU, 2010-13 | listed N/A | - | DB | Medium-high that no target exists | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=BMW%28EUR%29&ModelName=5%C2%A0Series,%28F10/11%29,Sport/Eff.Dyn.&ModelID=105020) |
| BMW F10 | owner: printout gives no caster value | estimate "usually 6-7°" (not a spec) | - | anecdote | Low | [bimmerfest](https://www.bimmerfest.com/threads/f10-aligment.1367597/) |
| BMW G30 | owner: alignment sheet has no caster target | reading looked about 6° (not a spec) | - | MEASURED | Low | [bimmerpost G30](https://g30.bimmerpost.com/forums/showthread.php?t=1581406) (thread as best identified) |
| Audi A6 (C7) | Sport 1BE/BK/2MB, EU, 2011-13 | listed N/A | - | DB | Medium-high that no target exists | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=AUDI%28EUR%29&ModelName=A6,%28PR=1BE/BK/2MB%29,Sport/+A/S&ModelID=105050) |
| Audi A6 (C7) | HD 1BR, EU, 2011-13 | listed N/A | - | DB | same | [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=AUDI%28EUR%29&ModelName=A6,%28PR=1BR%29,HD&ModelID=105052) |
| Audi A6 C8 | - | not found | - | - | - | - |

**Measured**
- W212, owner's car, out of spec against 6°57' ± 30': left 7°32' (7.53°), right 7°41' (7.68°) — [mbworld](https://mbworld.org/forums/e-class-w212/892108-alignment-comments.html)

**Predecessor context (older cars that did have BMW/Mercedes numbers)**
- BMW E39 5 Series, US: 6.18-7.18° (calc. 6°41' ± 30') — [J&L](http://www.jltechno.com/en/alignment_specs.php?brand=BMW%28%28NA%29&ModelName=5%C2%A0Series%C2%A0%28E39%29%2C525i%2C%C2%A0528i%2C%C2%A0530i%C2%A0Sedan%2CReg.%C2%A0Suspension&ModelID=300463) (listing as best identified; the extract said only "E39")
- BMW E46 325i, US, 2001-05: 4.93-5.93° (calc. 5°26' ± 30') — [J&L](http://www.jltechno.com/en/alignment_specs.php?ModelID=300374&ModelName=3%C2%A0Series%C2%A0%28E46%29%2C325i%2CReg.%C2%A0Suspension&brand=BMW%28%28NA%29)
- Mercedes W211: 10.2-11.2° on the [general listing](http://www.jltechno.com/en/alignment_specs.php?brand=MERCEDES-BENZ&ModelName=E-Class%C2%A0%28211%29&ModelID=613914), but 7.18-8.18° for [4MATIC Sport](http://www.jltechno.com/en/alignment_specs.php?brand=MERCEDES-BENZ%28NA%29&ModelName=E-Class%C2%A04Matic%C2%A0%28211.*%29%2CSteel%C2%A0Front%2FRear%C2%A0Air%2CSport%C2%A0Suspension&ModelID=304924)

**Suspension type**
- W212: MacPherson strut front, multi-link rear per a weak aggregator that contradicts itself — [mercedes-specs](https://mercedes-specs.pages.dev/e-class/2010-2016/suspension/specs). Others not found.

### Inferences
- On the W211, 4MATIC caster is about 3° lower than the general (presumably RWD) listing. The W212 values near 6.9° may therefore be 4MATIC-specific, and an RWD W212 could be materially higher. Do NOT present 6°57' as the value for all W212s.

### Gaps
- W213, G30, C8, and a confirmed RWD W212 value.

## Adjustability and measurement conventions

### Takeaway
Caster is not freely adjustable on any of these cars where a source was found; it is a diagnostic check. Mercedes values depend on measured ride height, and BMW and Audi largely omit an absolute target, so cross-brand comparison needs care.

### Cited Findings
- **BMW:** caster is positive on all BMWs, not adjustable, and measured only as a damage check — [BMW wheel alignment training, ST503](https://archive.org/download/BMWTechnicalTrainingDocuments/ST503%20Undercar%20Technology/03_Wheel%20Alignment%20Procedures.pdf). It is measured by sweeping the wheel through 10 to 20° of steer, and ride height is crucial — [BMW chassis manual](https://www.e90post.com/forums/attachment.php?attachmentid=1584213&d=1488750075). G20 and G30 owners report only toe is adjustable — [G20](https://g20.bimmerpost.com/forums/showthread/1774833/alignment-issue).
- **Mercedes:** WIS document AR40.20-P-0263 (models 172, 204, 207) changes camber/caster by swapping in a repair bolt, then requires vehicle level to be rechecked — [WIS extract PDF](https://mbworld.org/forums/attachments/c-class-w204/429027d1617100451-front-castor-camber-issue-caster.pdf). The offset bolt gives about ±0.3° on C and E platforms — [SPC catalogue](https://www.spcalignment.com/spcalign/public/assets/SPCInteractiveCatalog_2025/83/).
- **Mercedes ride height:** the W212 caster specification depends heavily on measured ride height; an alignment without it is unreliable — [StarTuned](https://automotivetechinfo.com/wp-content/uploads/2021/12/Techniques-Tips-and-Strategies-for-Getting-Wheel-Alignment-Right.pdf). Level is measured as an angle with a Romess inclinometer (owner posts) — [mbworld](https://mbworld.org/forums/e-class-w212/892108-alignment-comments.html). On the older ML 350, technicians look the caster value up from axle level — [workshop-manuals](https://workshop-manuals.com/mercedesbenz/ml_350_%28163.157%29/v6-3.7l_%28112.970%29/maintenance/alignment/system_information/specifications/page_1588/).
- **VW:** caster is not adjustable on any model except the Touareg — [VW bulletin 2013, NHTSA](https://static.nhtsa.gov/odi/tsbs/2013/MC-10125817-9999.pdf)
- **Audi:** no published factory caster target; aftermarket upper arms give ±1.5° — [SPC listing](https://www.streetfx.com.au/spc81381). Caster is not adjustable on the B7 A4 (previous generation, forum) — [AudiWorld](https://www.audiworld.com/forums/a4-b7-platform-discussion-69/wheel-alignment-specs-2679220/)
- **Opel Insignia:** not adjustable (forum) — [Vauxhall Owners Network](https://www.vauxhallownersnetwork.co.uk/threads/insignia-front-and-rear-wheel-alignment.899528/)
- **Toyota Camry 2002-11:** front caster non-adjustable — [Tomorrow's Technician](https://www.tomorrowstechnician.com/toyota-camry-alignment-specs/)

### Inferences
- "N/A" in J&L means that database holds no value. For Audi this agrees with an alignment sheet and SPC. For BMW it agrees with the TIS table giving only a left/right limit and with F10/G30 owners' printouts. It is strong but not conclusive evidence that no target is published.

### Gaps
- No source confirmed that BMW quotes an absolute caster *value* at 10° or 20° of lock; the documents only describe the measuring sweep. BMW's normal-load condition for alignment was not confirmed in these extracts.
- Load condition for the VW, Ford, Toyota and Opel values was not visible.
- Adjustability on Ford, Renault, Peugeot, Fiat, Skoda: not found.
