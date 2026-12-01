```
You are an independent second coder for an economic-history study. Your task is to score trade-policy measures on a five-level scale of instrument reach (IR). Work only from the information given below and your general knowledge of the measures. Do not guess at the study's hypothesis, and do not use any knowledge of when the target country overtook the incumbent in a market. Score each measure on its own terms.

Definition: IR measures how far and how bindingly a measure of a leading economy (the incumbent) reaches against a rising economy (the target). Score the measure itself, not how loud the debate around it was.

Scale:
1 = Speech: public statement without an official procedure (a pamphlet, a speech by a minister).
2 = Procedure: official investigation, hearing, complaint or WTO case; nothing binding yet (a Royal Commission, a Section 301 investigation).
3 = Narrow binding: binding but narrow, e.g. origin marking, patent rules, an antidumping or countervailing duty on one product, obligations for single rights.
4 = Sectoral binding: binding quantity or price limit for a whole sector, or a trade law that creates new sanction powers (a voluntary export restraint on cars, a semiconductor agreement with price floors).
5 = Broad binding or denial: tariffs on a large share of imports from the target, or cutting off technology for a sector or a national champion (tariffs on hundreds of billions of dollars of imports, listing a leading firm for export licences, export controls on a whole technology).

Rules:
- If two levels seem possible, take the lower one and mark the item as doubtful.
- Give a whole number from 1 to 5 for every item. Do not skip items.
- Keep notes short: one sentence on why, only where the level was not obvious.
- Do not change, merge or reorder items.

Output: a CSV block with exactly these columns and one row per item, in the order given:
item,IR,doubt,note
where doubt is 1 if two levels seemed possible and 0 otherwise. Output nothing else.

Items (item | incumbent | target | measure | legal basis or source):
E01 | European Community: France | Korea; Taiwan | Import authorisations up to quantitative ceilings for footwear from South Korea and Taiwan imported into France | Commission Regulation (EEC) No 1857/88 (Reg. (EEC) No 288/82 Art. 15)
E02 | European Community: Italy; Spain; France; United Kingdom | Japan | National limits on Japanese cars: Italy 2,500 and Spain 1,000 units a year under bilateral quotas, France 3 per cent of registrations, UK industry-to-industry understanding | national bilateral quotas and administrative practice
E03 | European Community | Japan | Community surveillance of Japanese cars, colour television sets and tubes and machine tools; Council calls for Japanese moderation of car exports | Commission Regulations (EEC) No 535/81 to 537/81
E04 | European Community | Korea | Community surveillance of Korean video tape recorders (export moderation by mid-1990) | Commission Regulation (EEC) No 235/86
E05 | European Community | Japan | Community quantitative limits on certain Japanese textile products under the EEC-Japan agreement on trade in textiles | Council Regulation (EEC) No 2127/77 (MFA)
E06 | European Community: United Kingdom | China | Quantitative limits on certain textile products from the People's Republic of China under the EEC-China textile agreement (first implementing act) | Commission Regulation (EEC) No 633/80
E07 | European Community | Japan | Voluntary restraint arrangement on Japanese machine tools (machining centres, NC lathes, planing and gear-cutting machines) with Community surveillance; extended in 1992 | EC-Japan restraint arrangement; surveillance Reg. (EEC) No 536/81
E08 | European Community | China | Community quantitative quotas on gloves, footwear, porcelain and ceramic tableware, glassware, radio receivers and toys from China | Council Regulation (EC) No 519/94 Annex II
E09 | European Community | China | Memorandum of understanding on quantitative limits for ten categories of Chinese textiles and clothing | EU-China MoU of 10 June 2005 (China's WTO accession terms; Reg. (EEC) No 3030/93 Art. 10a)
E10 | European Community | Japan | Japanese restraint of exports of video tape recorders to the Community for three years; 1983 ceiling 4.55 million units including kits, with an export floor price | Commission-Japan agreement endorsed by the Foreign Affairs Council; surveillance Reg. (EEC) No 3545/82 and 653/83
E11 | European Community | Japan | Negotiated restriction on exports of Japanese fork-lift trucks | EC-Japan arrangement; surveillance Reg. (EEC) No 653/83
E12 | European Community: Italy | Korea; Taiwan | Import authorisations up to quantitative ceilings for footwear from South Korea and Taiwan imported into Italy, March 1988 to June 1990 (South Korea 9.3 million pairs in 1988) | Commission Regulation (EEC) No 561/88 (Reg. (EEC) No 288/82 Art. 15)
E13 | European Community | Japan | EC-Japan arrangement on cars and light vans: Commission and MITI agree annual export forecasts to the Community and to restricted national markets until 31 December 1999 | EC-Japan arrangement (no act in the Official Journal)
E14 | European Community | Korea | Community quantitative limits and Korean voluntary restraint on certain textile products under the EEC-Korea agreement on trade in textiles | Council Regulation (EEC) No 2474/76 (MFA)
E15 | European Community | Japan | Japanese steel exports to the Community under export cartels | EC-Japan steel arrangement
E16 | European Community: Italy | Japan | Quota on Japanese motorcycles of 380 cc or more imported into Italy: 18,000 units in 1977 (linked to the dispute on Japanese imports of ski boots) | Council Regulation (EEC) No 1692/77 (Art. 113 EEC; Decision 72/455/EEC)
```
