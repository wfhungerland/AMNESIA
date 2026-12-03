---
title: "Trade Policy Amnesia: Online Appendix"
subtitle: "Draft of 1 December 2026. Not for submission."
---

This appendix documents the data, coding rules and checks behind the manuscript. Its sections follow the order of the manuscript. The data (Section 4) rest on the coding rules (A), the milestones (B), the core responses (C) and the registers and the panel of manufacturing groups (D). The results (Section 6) draw on C and D for timing and reach, and on British parliamentary attention (E), the American placebo before 1914 (F) and congressional attention (G) for the choice of sectors. The results on form draw on alignment and the instruments available (I) and multilateral finance (J), and the extensions (Section 7) on the further cases (H) and the European register (M). Threats to validity (Section 8) are documented in K, and convergence after displacement (Section 9) in L. File names refer to the replication package (`data/`).

# A. Coding rules

## A.1 Purpose

The coding has to record responses before displacement as carefully as responses after it. Otherwise the claim about timing would be circular: early responses might simply be missing or uncoded. The core dataset therefore codes every documented incumbent response in the absorption phase with the same rules as after displacement. Sections D, E and I add sources that do not depend on the literature on major disputes. These are complete registers of trade remedies and broad measures, a panel of all manufacturing groups, and parliamentary records. The claim would fail if responses before displacement were as frequent and as broad as responses after it.

## A.2 Definitions

**Displacement milestone.** The milestone is the first year in which the challenger leads in a contested sector, in the market where the incumbent sells. This market is the export market for Britain, the world market or the American home market for the United States, and the world market for Japan and the European Union (Table B.1). A case has several sectoral milestones. Responses aimed at the challenger's economy as a whole are dated against the case's first milestone.

**Export crossover.** The crossover is the first year in which the challenger's world exports in a manufacturing group reach the incumbent's. The challenger's exports must be at least 50 million US dollars, and its lead must hold in three of the following four years. The data come from UN Comtrade. They use the Standard International Trade Classification (SITC), Revision 1 for 1962-1999 and Revision 3 for 1992-2009, and four-digit headings of the Harmonized System (HS) for 2008-2023. A crossover in the first data year is marked as censored, because the true year may be earlier. For Germany before 1914, the benchmark years of world trade in manufactures in Tyszynski (1951) take its place (Table B.2).

**Absorption phase and lag.** A response falls in the absorption phase if it comes before the milestone of its sector. Its lag is the response year minus the milestone year.

**Reach score (IR).** Each response gets a score from 1 to 5 on an ordered scale (Table A.1). The score measures how far and how bindingly the measure constrains the challenger. It does not measure how loud the debate around it is. In doubtful cases the lower score applies. Measures that only strengthen the incumbent's own economy are excluded, such as education acts and the CHIPS and Science Act. Measures that score 4 or 5 are called broad.

**Table A.1. Reach score (IR)**

| IR | Level | Rule |
|---|---|---|
| 1 | Rhetoric | public statement without an official procedure |
| 2 | Procedure | official investigation, hearing, petition or WTO complaint; nothing binding yet |
| 3 | Narrow binding | binding but narrow: origin marking, patent rule, duty on a single product |
| 4 | Sectoral binding | binding quantity or price limit for a whole sector, or a trade statute creating new sanction powers |
| 5 | Broad binding or denial | tariffs on a large share of imports, or denial of technology to a sector or a national champion |

Intergovernmental announcements without legal obligation, such as the Plaza Agreement of 1985, and official findings that oblige negotiations, such as Treasury's designations of currency manipulators, are scored 2 by analogy with procedures: they are official acts, and nothing in them is binding on trade. This is a judgement call; Section D.2 reports what follows if the Plaza Agreement is scored 5.

## A.3 The core dataset

The core dataset contains 18 sectoral milestones and 41 incumbent responses across the four cases (`data/ds1_milestones.csv`, `data/ds1_responses.csv`, `data/ds1_events.csv`). The electric-vehicle milestone is split by incumbent. Each row cites its source. For Japan, three sectors with disputes before 1980 were added so that the absorption phase would not be empty by construction. These are cotton textiles (milestone 1951), colour television (1970) and steel (1969). For Germany, beet sugar (milestone 1886) was added because the parliamentary record shows it to be the first sector in which Germany became a political issue (Section E.2). One coder has assigned all IR scores. Section A.4 reports a blind second coding.

## A.4 Second coding

Four large language models scored all 90 items blind (`data/coder2/`). The items are the 48 responses of the core dataset, including Japan against Britain, and the 42 entries of the register of broad measures. Each model received the same prompt (`data/coder2/PROMPT.md`). It contained the coding rules of Table A.1, translated into English, and a description of each measure: incumbent, target, measure and legal basis or source. Items were shuffled. We withheld milestones, lags, phases, response types and the first coder's scores. The models were ChatGPT (OpenAI), Gemini (Google), Grok (xAI) and DeepSeek, in the versions available to the author on 26 November 2026. We report a fifth answer, from Claude (Anthropic), separately, because Claude helped to prepare the first coding. The consensus score is the median of the four models. When two values tie, we round down, following the rule for doubtful cases (`data/coder2_models.py`, `data/coder2/models_alpha.txt`).

**Table A.2. Agreement with the first coder (Krippendorff's alpha, ordinal)**

| Second coder | All 90 items | 48 responses | 42 register entries | Same score | Same side of IR 4 |
|---|---|---|---|---|---|
| ChatGPT | 0.83 | 0.91 | 0.63 | 0.80 | 0.82 |
| Gemini | 0.82 | 0.87 | 0.65 | 0.79 | 0.81 |
| Grok | 0.85 | 0.88 | 0.76 | 0.84 | 0.86 |
| DeepSeek | 0.90 | 0.92 | 0.85 | 0.89 | 0.92 |
| Median of the four | 0.87 | 0.91 | 0.76 | 0.84 | 0.87 |
| Claude (separate) | 0.88 | 0.93 | 0.66 | 0.82 | 0.88 |

Among the four models, alpha is 0.89. The consensus differs from the first coder on 14 of 90 items (`data/coder2/models_disagreements.csv`). The models score ten of these one level lower. Most are tariffs on single products or short product lists that the first coder scored as sectoral (4). They include the American tariff on Chinese electric vehicles and the European countervailing duties on Chinese battery-electric cars, both of 2024. They also include the American tariffs on 300 million dollars of Japanese electronics of 1987, the motorcycle tariff-rate quota of 1983 and the retaliation against Brazil of 1988. The models also scored the Section 232 tariffs on steel and aluminium as 4, not 5. The models score four items higher. The Japanese cotton export controls of 1955 and the Indian duty of 1930 receive 4, not 3. The invocation of GATT Article XXXV against Japan in 1955 receives 5, not 3. The British notice ending the Anglo-Japanese treaty for West Africa receives 3, not 2.

The main counts change little. With the consensus scores, 25 of the 41 core responses are binding (IR 3 or more). As with the first coder, 2 of them come before the milestone. Broad responses (IR 4 or 5) fall from 15 with the original scores (14 with the revised scores) to 13. One of them still comes before its milestone: the export controls of October 2022. Eleven responses are broad for both coders. Of the 42 register entries, the consensus scores 37 as broad and 5 as narrow binding. None falls below IR 3. A model coding checks whether the rules can be applied as written. It does not replace an independent human coder.

**Reconciliation.** We then reviewed the 14 disagreements against the rules of Table A.1. Where the models' reading followed the rules more closely, we revised the score; this applied to eight scores (Table A.3). The data keep the original scores (`reach_coder1_original`, `reach_original`), and all agreement figures above refer to them. All other results in the manuscript and this appendix use the revised scores. The revision lowers the number of broad American measures among the first 23 register entries (B-01 to B-23) from 23 to 22. It changes no conclusion, and the rate ratios of Table D.3 move only slightly (`data/register_recode.py` recomputes the outcome columns of both panels).

**Table A.3. Scores revised after the second coding**

| Item | Measure | First coding | Models (median) | Revised | Reason |
|---|---|---|---|---|---|
| R-CN-11 | EU countervailing duties on Chinese battery-electric cars, 2024 | 4 | 3 | 3 | a countervailing duty on one product is IR 3 by rule |
| R-JP-06, B-16 | US 100 per cent tariffs on 300 million dollars of Japanese electronics, 1987 | 4 | 3 | 3 | retaliation on a short product list, no sectoral limit |
| B-28 | US 100 per cent tariffs on Brazilian goods, 1988 | 4 | 3 | 3 | retaliation on a short product list |
| B-19 | Section 232 tariffs on steel and aluminium, 2018 | 5 | 4 | 4 | two sectors, not a large share of imports from the targets |
| R-JP-09 | Japanese controls on cotton exports to the US, 1955 | 3 | 4 | 4 | binding quantity limit for a whole sector |
| R-JP-01 | UK and France invoke GATT Article XXXV against Japan, 1955 | 3 | 5 | 4 | binding and economy-wide, but imposes no tariff itself; lower of two levels |
| R-JPGB-04 | UK notice ending the Anglo-Japanese treaty for British West Africa, 1933 | 2 | 3 | 3 | binding act of narrow, regional reach |

We kept six disagreements. The Section 201 safeguards on motorcycles (1983) and on solar cells and washing machines (2018) stay at IR 4 (reversed in the second round, below). A Section 201 measure covers the whole domestic industry of the product. So does the colour-television agreement, which the models also score 4. The American tariff of 100 per cent on Chinese electric vehicles (2024) stays at IR 4 as a prohibitive limit on a whole sector. The Brussels Sugar Convention (1902) stays at IR 4 as a binding regime for the whole sugar sector. Two of the four models agree. India's duty of 1930 stays at IR 3, and we mark it as doubtful. It applied to British goods too, and only a margin of five points was aimed at foreign goods.

**Second round.** On 27 November 2026 the same four models scored 108 items blind: the 90 items of the first round and the 18 entries of the register sweep (C91-C108; `data/coder2/coding_sheet.csv`, `data/coder2/round2/`, `data/coder2_round2.py`). Against the revised scores, the median of the four gives an ordinal alpha of 0.89 (0.95 for the 48 responses, 0.72 for the 60 register entries); among the four models alpha is 0.88. We now follow the models where three of the four scored a measure below IR 4. This reverses three of the six disagreements kept above: the motorcycle quota of 1983 (B-11), the safeguards on solar cells and washing machines of 2018 (B-18) and the American tariff on Chinese electric vehicles of 2024 (B-23 and R-CN-10) score 3. Among the sweep entries, the unilateral limits on seven Japanese textile categories of 1986 (B-55) and the Korean line-pipe quota of 2002 (B-65) score 3. Where the models split two to two, mainly the colour-television agreements and the specialty-steel quotas of 1976 and 1983, the first scores stay. With the median of the four models throughout, 47 rather than 52 register entries and 17 rather than 18 responses would be broad (`data/coder2/round2/alpha.txt`).

# B. Displacement milestones

**Table B.1. Sectoral displacement milestones and sources**

| Case | Sector | Year | Milestone | Source |
|---|---|---|---|---|
| Germany | synthetic dyes | 1870 | German firms account for about 50 per cent of world dye production around 1870 (75 per cent by 1900) | Murmann and Homburg (2001), p. 183 |
| Germany | beet sugar | 1886 | Imports from beet-growing countries overtake those from cane-growing countries in British sugar imports (raw and refined): 40 per cent in 1880, 45 per cent in 1885, 52 per cent in 1886, 62 per cent in 1887 | House of Commons (1888), Table III; Hansard, HC Deb 22 April 1879 and 22 February 1889 |
| Germany | steel | 1893 | German (with Luxembourg) steel output exceeds British: 3,163 against about 2,997 thousand metric tons | NBER Macrohistory Database, series 01183B and 01216 |
| Germany | electrical engineering | 1900 | Siemens & Halske and AEG Germany's leading electrical firms (AEG the larger by 1890; capital 35 million marks each in 1897); German electrical exports 2.1 times British in 1913 | Kocka (1971); Tyszynski (1951); Hansard, written answers 17 March 1931 |
| Japan | cotton textiles | 1951 | Japan again the world's largest exporter of cotton textiles (1951 cloth exports: Japan 1,092, UK 864 million square yards) | Conlon (2010); Sugihara (1999) |
| Japan | steel | 1969 | Japan becomes the world's largest steel exporter (SITC 67: Japan 2,165, West Germany 2,102 million USD; 1968: 1,713 against 1,829) | Ohashi (2005); UN Comtrade |
| Japan | colour television | 1970 | Japanese share of the US market for medium-sized colour receivers about 30 per cent; Japan the largest colour TV producer from the late 1960s | US Tariff Commission (1971); Gao and Tisdell (2004) |
| Japan | automobiles | 1980 | Japan overtakes the US as largest car producer (7.04 against 6.40 million cars) | USITC (1983, 1985); Sobel (1984); Toyota Motor Corporation (2012) |
| Japan | DRAM | 1981 | Japanese 64K generation overtakes US producers | Semiconductor History Museum of Japan (n.d.) |
| Japan | semiconductors overall | 1986 | Japanese and US shares of the world semiconductor market about equal at 45 per cent in mid-1985, Japan ahead thereafter | Irwin (1996), p. 24; S. Hrg. 112-623 (2012) |
| Korea | DRAM | 1992 | Samsung achieves the world's top DRAM market share | Samsung Semiconductor (n.d.); Irwin (1996) |
| Korea | shipbuilding | 1999 | Korea overtakes Japan in new ship orders; Japan ahead again in 2001 (7.97 against 6.41 million CGT) | The Japan Times (2002) |
| China | manufacturing overall | 2010 | China overtakes the US in manufacturing value added (1.92 against 1.79 trillion US dollars) | World Bank, World Development Indicators, NV.IND.MANF.CD |
| China | solar PV | 2008 | China makes more solar cells than any other country; module share 50 per cent in 2010 | US Senate (2012); USITC (2020) |
| China | telecom equipment | 2012 | Huawei level with Ericsson in total revenue in 2012 (the result turns on exchange rates); ahead in mobile-infrastructure market share in 2017 (28 against 27 per cent) | Huawei (2013); Ericsson (2013); Tan (2018) |
| China | electric vehicles | 2023 | BYD overtakes Tesla in quarterly BEV sales (Q4 2023: 526,409 against 484,507; Tesla ahead for the year with 1,808,581) | Kane (2024); Tesla (2024) |
| China | advanced logic chips | 2022 | TechInsights finds SMIC 7 nm technology in the MinerVa bitcoin-mining chip (July 2022); confirmed as N+2 in the Huawei Mate 60 Pro (4 September 2023) | TechInsights (2022, 2023); The Register (2022); USCC (2023) |

*Notes:* DRAM is dynamic random-access memory, the main type of memory chip. CGT is compensated gross tonnage, a measure of shipbuilding output. BEV is a battery-electric vehicle.

**Quality of the milestones.** Each milestone carries a grade for the evidence behind it (`data/milestone_quality.csv`). Grade A: official annual statistics for the contested market. Grade B: other quantitative sources, or official data whose export crossover lies more than three years away. Grade C: qualitative, approximate or single-source evidence, or no market measure. Of the 18 core milestones, two are A (beet sugar; Japanese cotton textiles), ten B and six C (synthetic dyes, electrical engineering, Japanese DRAM, Korean DRAM, Chinese telecom equipment, advanced chips). Japan against Britain (cotton piece goods) is B. Section C.2 reports the timing tests without the grade C milestones.

**Blind re-dating.** To check the dating independently of the responses, the 19 milestones are given, in random order and without any information on trade measures, to the four language models of Section A.4 (`data/coder2/MILESTONE_PROMPT.md`, `data/coder2/milestone_sheet.csv`). A human re-dating by a second researcher remains open (Section K).

**Table B.2. Contested market and export-crossover check**

| Case | Sector | Milestone | Contested market | Export crossover | Basis |
|---|---|---|---|---|---|
| Germany | synthetic dyes | 1870 | world market (output share) | by 1899 | Tyszynski (1951): chemicals, Germany/Britain 1.43 in the first benchmark year |
| Germany | beet sugar | 1886 | British home market | no series | |
| Germany | steel | 1893 | world output; export markets near parity only by 1913 | not reached by 1913 | Tyszynski (1951): 0.35 (1899), 0.91 (1913) |
| Germany | electrical engineering | 1900 | world market | by 1913 | Tyszynski (1951): 0.58 (1899), 2.11 (1913) |
| Japan | cotton textiles | 1951 | world export market | 1951 | milestone itself export-based |
| Japan | steel | 1969 | world export market | by 1962 | Comtrade SITC 67, first data year |
| Japan | colour television | 1970 | US home market | 1963 | Comtrade SITC 7241 |
| Japan | automobiles | 1980 | world output and US home market | 1970 | Comtrade SITC 7321 |
| Japan | DRAM | 1981 | world market | 1984 | Comtrade SITC 776 (all semiconductors) |
| Japan | semiconductors overall | 1986 | world market | 1984 | Comtrade SITC 776 |
| Korea | DRAM | 1992 | world market | not measurable | SITC 776 does not separate DRAM from logic chips; Korea/US 0.39 in 2004 |
| Korea | shipbuilding | 1999 | world market | 2001 | Comtrade HS 89 (SITC 793 series ends in 2000 at 0.80); Korea/Japan 1.15 in 2001 |
| China | manufacturing overall | 2010 | world output | 2005 | Comtrade SITC 5-8 |
| China | solar PV | 2008 | world market | 2006 | Comtrade HS 854140, against Germany |
| China | telecom equipment | 2012 | world market | 2006 | Comtrade HS 8517 |
| China | electric vehicles (US) | 2023 | world market (BEV sales) | 2021 | Comtrade HS 870380: China 8.6, US 4.6 billion USD (2021) |
| China | electric vehicles (EU) | 2023 | world market (BEV sales) | not reached by 2024 | Comtrade HS 870380 against Germany: 32.0 against 41.1 billion USD (2024) |
| China | advanced logic chips | 2022 | capability, not market lead | not meaningful | HS 8542: Chinese exports higher already in 2017, mostly assembly of foreign chips |

*Notes:* Export crossovers compare exports to the world as reported by the exporter, in current US dollars (UN Comtrade). The data use the Standard International Trade Classification (SITC), Revisions 1 and 3, and the Harmonized System (HS). Figures in the Basis column for Germany before 1914 are ratios of German to British exports in the benchmark years of Tyszynski (1951).

# C. The core responses and tests

## C.1 The 41 responses

Table C.1 lists every response in the core dataset. For each response it gives the sector, the sector's milestone, the lag, the IR score, the phase (before or after the milestone) and the source. Table C.2 summarises the responses by case and phase (Table 5 in the manuscript).

**Table C.1. Incumbent responses in the core dataset** (`data/ds1_events.csv`)

{{C1}}

**Table C.2. Incumbent responses by case and phase**

| Case | Phase | Responses | Binding (IR ≥ 3) | IR ≥ 4 | Max IR |
|---|---|---|---|---|---|
| Germany | absorption | 0 | 0 | 0 | n.a. |
| Germany | post | 8 | 4 | 2 | 5 |
| Japan | absorption | 1 | 0 | 0 | 2 |
| Japan | post | 14 | 11 | 9 | 4 |
| Korea | absorption | 2 | 1 | 0 | 3 |
| Korea | post | 5 | 2 | 0 | 3 |
| China | absorption | 0 | 0 | 0 | n.a. |
| China | post | 11 | 7 | 3 | 5 |
| **All** | **absorption** | **3** | **1** | **0** | **3** |
| **All** | **post** | **38** | **24** | **14** | **5** |

Three of 41 responses come before the milestone of their sector, and all score 3 or lower. They are the dumping complaint on Japanese television receivers (1968, IR 2), the Section 301 investigation of Korea's intellectual-property regime (1985, IR 2) and the US-Korea agreement that resulted from it (1986, IR 3). The speech by the US National Security Adviser (16 September 2022, IR 1) and the export controls of 7 October 2022 (IR 5) fall in the milestone year. They came two and three months after TechInsights first found 7 nm technology of the Chinese chipmaker SMIC, in July 2022, and a year before it appeared in a mass-market phone (September 2023). Dated by the phone, both would come before the milestone; Section C.2 reports the tests with that date.

![Figure C.1. Timing of incumbent responses: each marker is one response, placed by years from the displacement milestone of its sector; darker markers reach further. Shaded area: before the milestone.](figures/fig1_lags.pdf){width=90%}

## C.2 Tests

**Window test and placebo.** Responses cluster after the milestone. In a window of ten years on either side of the milestone, 3 responses fall before it and 28 from it. A binomial test against equal probability gives a one-sided p < 0.0001. For binding responses the counts are 1 and 19 (p < 0.0001). A placebo exercise shifts every milestone by a random number of years between −10 and +10, in 10,000 draws. All responses of a milestone shift together. The mean share of responses after the milestone is then 0.60 (0.62 for binding responses). A share as high as the observed 0.90 occurs in 0.5 per cent of draws for all responses. The observed binding share of 0.95 occurs in 0.1 per cent (`data/tests_sequence.py`, `data/tests_sequence.txt`).

**Initiation dates.** A measure can follow the milestone while the decision behind it came earlier. We therefore date each of the 25 binding responses by the start of the formal process that produced it (Table C.3; `data/tests_initiation.py`, `data/tests_initiation.txt`). This start is the filing of a petition, the opening of an investigation, the introduction of a bill or the opening of negotiations. Twenty dates are confirmed at the source, one of them identical with the measure (R-CN-07). Two rest on secondary sources (R-DE-08, R-JP-14); for R-DE-08 Hansard confirms that the conference was sitting on 17 December 1901. One is confirmed only to the year (R-JP-10). For two we could verify no start, so we keep the measure date (R-JP-09, R-JP-13). Their measures came four and seven years after the milestone. A start up to three years earlier, the longest delay observed, would not move either measure before the milestone. The median delay from initiation to measure is one year, and the longest is three. Three binding processes began before the milestone, although the measure came after it. The first is the steel talks of June 1968 (milestone 1969). The second is the antidumping complaint on television receivers of March 1968 (milestone 1970). The third is the four-year review of the Section 301 tariffs, opened in May 2022, which raised the tariff on Chinese electric vehicles (milestone 2023). With initiation dates, 21 of 25 binding responses begin from the milestone. In the ten-year window the counts are 4 before and 16 after (binomial p = 0.006). For broad responses they are 1 and 11 (p = 0.003). The placebo gives p = 0.060 for binding and p = 0.028 for broad responses. Formal processes thus often begin as the challenger approaches the lead. This fits the panel, where starts become more frequent as the challenger approaches the lead, although that pattern is imprecise (Table D.6).

**Table C.3. Initiation dates of the 25 binding responses** (`data/ds1_initiation.csv`)

| Response | Measure | Milestone | Initiation | Type | Source |
|---|---|---|---|---|---|
| R-DE-02 | 1887-08-23 | 1870 | 1887-01-31 | bill | HC Deb 31 Jan 1887 vol 310 c383 |
| R-DE-05 | 1907 | 1870 | 1907-03-19 | bill | HC Deb 19 Mar 1907 vol 171 cc683-7 |
| R-DE-06 | 1932-02-29 | 1870 | 1932-02-04 | announcement | HC Deb 4 Feb 1932 vol 261 cc279-96 |
| R-DE-08 | 1902-03-05 | 1886 | 1901-12-16 | negotiation | Encyclopaedia Britannica 1911, 'Sugar' (vol. 26 p. 61, Wikisource copy); conference sitting confirmed by HC Deb 04 Dec 1902 vol 115 cc1308-9 (statement of the British delegate on 17 Dec 1901) |
| R-JP-01 | 1955-09-10 | 1951 | 1955-02-21 | negotiation | FRUS 1955-57 vol IX doc 33 (tariff negotiations for Japan's accession in progress since 21 Feb 1955) |
| R-JP-09 | 1955 | 1951 | not verified (measure date used) | negotiation | FRUS 1955-57 vol IX doc 60 (Dulles to Gov. Timmerman, 17 Apr 1956) |
| R-JP-10 | 1957-01-16 | 1951 | 1956 | negotiation | FRUS 1955-57 vol IX doc 99 (Blackman, Commerce, 12 Jul 1957) |
| R-JP-12 | 1971-03 | 1970 | 1968-03-22 | petition | Treasury LTFV determination, 35 FR 18549 (5 Dec 1970) |
| R-JP-13 | 1977-07-01 | 1970 | not verified (measure date used) | petition | USITC Pub. 808 (1977) |
| R-JP-14 | 1969-01-14 | 1969 | 1968-06 | negotiation | Consumers Union v. Kissinger, 506 F.2d 136 (D.C. Cir. 1974) |
| R-JP-15 | 1978-01 | 1969 | 1977-09-29 | investigation | FRUS 1977-80 vol III doc 63 (Blumenthal to Carter, 29 Sep 1977) |
| R-JP-02 | 1981-05 | 1980 | 1980-06-12 | petition | USITC, Report to the President TA-201-44, 45 FR 85194 (24 Dec 1980) |
| R-JP-04 | 1986-09-02 | 1981 | 1985-06-14 | petition | GATT Panel Report L/6309, Japan - Trade in Semi-conductors (24 Mar 1988), para. 11 |
| R-JP-06 | 1987-04-17 | 1981 | 1987-03-27 | announcement | Irwin 1996, 'Trade Politics and the Semiconductor Industry', in Krueger (ed.), The Political Economy of American Trade Policy (NBER), p. 11 |
| R-JP-07 | 1988-08-23 | 1986 | 1987-01-06 | bill | Congressional Record Index 1987, entry 'Rostenkowski, Dan': 'Industry: enhance competitiveness (see H.R. 3), 105 [6JA]' |
| R-KR-02 | 1986-07-21 | 1992 | 1985-11-04 | investigation | USTR notice, 50 FR 45883 (4 Nov 1985) |
| R-KR-04 | 1993-05-10 | 1992 | 1992-04-22 | petition | USITC Pub. 2629 (May 1993), inv. 731-TA-556 (Final), Background |
| R-KR-05 | 2003-08 | 1992 | 2002-11-01 | petition | Commerce notice of initiation, C-580-851, 67 FR 70927 (27 Nov 2002) |
| R-CN-02 | 2012-10 | 2008 | 2011-10-19 | petition | Commerce notice of initiation of antidumping investigation, 76 FR 70960 (16 Nov 2011) |
| R-CN-03 | 2013-06 | 2008 | 2012-07-25 | petition | Notice of initiation 2012/C 269/04, OJ C 269, 6.9.2012, p. 5 |
| R-CN-05 | 2018-07-06 | 2010 | 2017-08-18 | investigation | USTR notice, 82 FR 40213 (24 Aug 2017) |
| R-CN-07 | 2019-05-16 | 2012 | 2019-05-16 | same as measure | BIS final rule, 84 FR 22961 (21 May 2019) |
| R-CN-09 | 2022-10-07 | 2022 | 2022-08-26 | announcement | NVIDIA Form 8-K (filed 31 Aug 2022, event 26 Aug 2022) |
| R-CN-10 | 2024-05 | 2023 | 2022-05-05 | investigation | USTR notice, 87 FR 26797 (5 May 2022) |
| R-CN-11 | 2024-10-30 | 2023 | 2023-10-04 | investigation | Notice of initiation C/2023/160, OJ C, 4.10.2023 |

**Milestone definition and dependence between responses.** The milestones mix several measures of leadership. One of them, advanced chips (2022), marks a capability rather than a market lead. Four checks address this (`data/tests_robust_timing.py`, `data/tests_robust_timing.txt`). First, we drop the advanced-chips milestone. Then 36 of 39 responses come from the milestone, and so do 23 of 24 binding responses. In the window the counts are 1 before and 18 after (placebo p = 0.003). With initiation dates the counts are 4 and 15 (binomial p = 0.010). The placebo then gives p = 0.086. Second, we date the chip milestone by the Huawei Mate 60 Pro (September 2023) instead of the MinerVa chip (July 2022). Then 36 of 41 responses come from the milestone. In the window the counts are 5 before and 26 after (placebo p = 0.024), and 2 and 18 for binding responses (placebo p = 0.012). Third, 23 responses have an exactly dated export crossover. None of them comes before it, with either measure dates or initiation dates. The placebo has little power here, because most of these responses come many years after the crossover (p between 0.08 and 0.31). Fourth, responses to the same milestone are not independent, so we count each milestone once. The first binding response then comes from the milestone in 14 of 15 cases (one-sided sign test, p = 0.0005). Without advanced chips it does so in 13 of 14 (p = 0.001). With initiation dates the counts fall to 11 of 15 (p = 0.059) and 10 of 14 (p = 0.090).

**First rung by episode.** Table C.4 combines the coded responses with the complete registers (`data/us_ad_japan_1955_1979.csv`, `data/broad_register.csv`, Temporary Trade Barriers Database). American antidumping data before 1979 come from the Federal Register and the reports of the US Tariff Commission. From 1955 to 1979 we find 123 cases against Japan and 26 affirmative dumping findings. The first was on azobisformamide (Treasury Decision 56414, 20 May 1965, 30 FR 7187). Before it, every Japanese case before the Tariff Commission was negative. Findings then followed in 1970 (1), 1971 (5), 1972 (5), 1973 (4), 1974 (2), 1976 (3), 1977 (2) and 1978 (3). The count of cases is a lower bound, because Treasury's negative determinations were not published before 1958. The 26 findings and their dates are checked against the official lists of findings in effect (33 FR, 1 June 1968; 45 FR 8207, 6 February 1980).

**Table C.4. First year of each rung, coded responses and registers**

| Episode | Product (IR 3) | Sector outside textiles (IR 4) | Economy (IR 5) | Textiles (IR 4) |
|---|---|---|---|---|
| Germany | 1887 (Merchandise Marks Act) | 1902 (Brussels Sugar Convention) | 1932 (general tariff, not aimed at Germany) | n.a. |
| Japan | 1965 (dumping finding, azobisformamide) | 1969 (steel restraint) | none | 1955 (export controls) |
| Korea | 1982 (antidumping order, steel wire nails; data from 1979) | 1977 (footwear agreement) | none | 1963 (Long-Term Arrangement) |
| China | 1983 (antidumping order, cotton shop towels; first outside textiles 1984) | 1987 (tungsten agreement) | 2018 (Section 301 tariffs) | 1979 (unilateral quotas) |

**Business cycle.** The business cycle does not appear to explain the sequence. Temporary trade barriers rise in downturns (Bown and Crowley 2013a). If milestones coincided with recessions, the sequence could reflect the cycle. We measure the incumbent's output gap as the deviation of log real GDP from its long-run trend. The trend comes from a Hodrick-Prescott filter, a standard smoothing method (λ = 100; Bolt and van Zanden 2024). Of the 39 responses with data, 38 per cent fall in years with a negative output gap. Of all years in the case windows, 45 per cent do. For binding responses the shares are 39 and 45 per cent (`data/tests_cycle.py`, `data/tests_cycle.txt`).

**Export crossover instead of milestone.** Under the export crossover, 28 of the 41 responses follow the crossover. Another 3 cannot be placed, because only an upper bound exists for the crossover. These are British responses of 1885-1896; the export lead in chemicals is first documented in 1899. A further 9 cannot be classified, because the export data do not measure the contested product. DRAM chips cannot be separated from logic chips in SITC 776, the group for all semiconductors in the Standard International Trade Classification, and China's exports of integrated circuits consist largely of assembled foreign chips. One response comes before the crossover. It is the EU's countervailing duties on Chinese battery-electric vehicles of October 2024. They score IR 3 after the second coding of Section A.4 and IR 4 in the first coding. The EU imposed them while Chinese electric-car exports were still below German exports (32.0 against 41.1 billion US dollars in 2024). Chinese exports had passed American ones in 2021, three years before the American tariff increase. Under the milestone no broad response comes before displacement; under the crossover the EU duties on electric cars do.

**Samples.** The timing tests do not depend on the German case (`data/tests_timing_sample.py`). Without Germany, 30 of 33 responses come after the milestone; the window test gives 3 before and 27 after (p < 0.0001) and the placebo p = 0.006; for binding responses p = 0.001. Without Britain's tariff of 1932 (R-DE-06), the placebo gives p = 0.004, and 0.001 for binding responses. Without the six milestones of grade C (Section B), 23 of 24 responses come after the milestone; the window test gives 1 before and 20 after and the placebo p = 0.005. All 15 binding responses come after the milestone (placebo p = 0.018).

# D. Registers, population and control group

## D.1 Trade remedies

Narrow product duties against Korea and China mostly come before the milestone of their sector. The Temporary Trade Barriers Database (TTBD) lists all 759 antidumping and countervailing duty (AD and CVD) cases of the United States and the European Union against Japan, Korea and China from 1979 to 2015 (Bown 2016) (`data/registers_ttbd.py`, `data/ds1_registers_summary.txt`). Antidumping duties answer imports sold below their normal price. Countervailing duties answer foreign subsidies. Against Korea, 67 of 181 cases come before the DRAM milestone, 35 of them with definitive duties. Against China, 314 of 414 cases come before the milestone of their sector, 229 of them with definitive duties. For most of these the relevant milestone is the manufacturing milestone of 2010. The Japanese milestones mostly predate the database. These cases are narrow (IR 2 or 3). They appear to follow imports. For 127 American antidumping cases against China (1996-2015), we compare China's share of American imports of the products concerned four years and one year before the case. The median share rose from 15 to 23 per cent, and the share rose in 82 per cent of cases (UN Comtrade; `data/registers_product_displacement.py`).

## D.2 Register of broad instruments

Most broad American measures follow the export crossover of the products they target. `data/broad_register.csv` lists 23 American measures against Japan, Korea and China from 1957 to 2024 (entries B-01 to B-23). After the second coding (Section A.4), 19 of them score 4 or 5. Four score 3 and leave the analysis: the motorcycle quota of 1983 (B-11), the tariffs on Japanese electronics of 1987 (B-16), the safeguards on solar cells and washing machines of 2018 (B-18) and the tariff on Chinese electric vehicles of 2024 (B-23). On 26 November 2026 we added eight measures against China that the register had missed (B-43 to B-50): the unilateral textile quotas of 1979 and 1983, the textile agreements of 1980, 1983, 1988 and 1994, the Section 406 agreement on tungsten of 1987, and the textile memorandum of understanding of November 2005 (quotas 2006-2008). Each is dated from the Federal Register (`data/nonallied_measures_pre1995.csv`, `data/new_china_safeguards.csv`). The register then listed 27 broad measures against the three challengers. China's paragraph-242 textile safeguards of 2003-2005 and the Section 421 tariff on tyres of 2009 are binding but narrow (IR 3) and stay outside it. The other six Section 421 cases ended without relief. The sources are the USITC's list of Section 201 safeguard protection 1975-2016 (USITC Centennial History, Table 10.1), bilateral restraint agreements, Sections 232 and 301, and the Export Administration Regulations. Section 201 grants temporary relief to an injured industry. Section 232 allows measures on grounds of national security. The Export Administration Regulations govern US export controls. The 27 broad measures form 34 pairs of measure and target. For each pair, `data/population_test.py` dates the export crossover of the products concerned (`data/population_test.txt`). Of the 34 pairs, 20 come after the crossover. For 11 of these the crossover falls in the first data year. Another 4 pairs come before the crossover, and 10 cannot be dated. Of the undated pairs, 6 have data that begin after the measure, 3 come before the data begin, and 1 has no crossover in the data. Of the four that come before, two are genuine exceptions. They are Korea under the cotton-textile Long-Term Arrangement of 1962 and under the textile agreements of 1971. Japan under the 1986 semiconductor agreement appears to be an artefact of the broad SITC group, since DRAM crossed in 1981. China under the global steel safeguard of 2002 was not a target of the measure. For several Section 201 actions, the target countries come from secondary literature and are marked in the register.

**Systematic sweep.** Because the register had missed Chinese measures, we swept the record for all three challengers on 27 November 2026: a sample of the Federal Register 1956-1993 (about 1,400 issues, up to 25 a year, plus phrase searches), govinfo from 1994, and USITC Publications 850 and 2182 and the Section 201 tables (`data/register_sweep.csv`, `data/register_sweep_coverage.md`). The sweep adds 18 entries (B-51 to B-68). Sixteen are textile agreements and quotas: with Japan in 1968, 1972, 1974, 1979, 1986, 1987 and 1991, with Korea in 1967, 1971, 1975, 1977, 1982, 1986 and 1995-2004, and with China in 1997 and 2002-2004. Two concern other sectors: a steel restraint with China (1987, month not verified) and a Korean quota within the line-pipe safeguard (2002). The Japanese agreement of 1979 set only a consultation mechanism and scores IR 3. After the blind second coding of round 2 (Section A.4), the unilateral limits on seven Japanese textile categories of 1986 and the Korean line-pipe quota of 2002 also score IR 3. Two global measures that name none of the three, the flatware quota of 1959 and the line-pipe safeguard of 2000, stay outside. With the sweep and the second round of coding, the register holds 42 broad measures against the three challengers, or 49 pairs. The sweep confirms the existing entries it could check and changes no first year of a rung outside textiles (Table C.4). Its Korean textile agreements came while Korea's covered groups were below parity with American exports, or at it in 1986; Japan's came near parity on average. In the Japan-Korea panel, the textile agreements add 15 starts in textile groups, most before the crossover, and halve the jump at the crossover (1.81, 0.93-3.54, at given exports and imports), while the gradient keeps its size (1.36 per doubling, 1.19-1.55, clustered by group). The main panel therefore leaves out the textile groups (`data/register_sweep_textiles_check.py`). With the sweep, 31 of the 49 pairs come after the crossover, 8 before it and 10 cannot be dated (`data/population_test.txt`). Of the four new pairs before the crossover, three are Korean textile agreements of 1967-1975. The fourth is the steel restraint with China of 1987, part of a programme of restraints with most suppliers, at a time when China was a minor one, like China under the steel safeguard of 2002. Table D.1 is recomputed with the extended register. The sample of the Federal Register is not a full read, and OTEXA, the treaty series and the National Archives catalogue could not be searched.

**Origin of the entries.** The register marks each entry as coming from the literature, statutes and register sources (B-01 to B-50) or from the systematic sweep (B-51 to B-68; column `origin` in `data/broad_register.csv`). If the literature favoured famous disputes that followed displacement, its entries would come after the crossover more often than the sweep's. They do not: of the datable pairs, 20 of 24 from the literature and 11 of 15 from the sweep come after the crossover.

**Currency instruments.** The register scores trade instruments. Exchange-rate diplomacy can reach a whole economy, so we code it separately with the same rules (`data/register_currency.csv`). The Plaza Agreement of the Group of Five (22 September 1985) announced coordinated action for an orderly appreciation of the main non-dollar currencies, the yen and the mark above all (Funabashi 1988; Frankel 2015). It came when the groups Japan had overtaken made up 29 per cent of American manufactured exports. Under Section 3004 of the Omnibus Trade and Competitiveness Act of 1988, Treasury named Korea and Taiwan as manipulating their exchange rates in October 1988 (Lindner 1992; US Senate 1993), and China and Taiwan in 1992. China was named again in 1993 and 1994, and Taiwan no longer from May 1993 (US Senate 1993). No country was named between 1994 and 2019 (US House of Representatives 2007). China was named again on 5 August 2019, and the designation was dropped on 13 January 2020 (PBS NewsHour 2020). Japan was never named. None of these acts is a binding trade measure: the Plaza Agreement is an announcement without legal obligation, and a designation obliges Treasury to negotiate. By the rules of Table A.1 all score 2. Scored as economy-wide (5), the Plaza Agreement would give Japan a third rung in 1985, at a breadth of displacement between that of Korea and Taiwan and that of China in 2018. The order of the ladder would not change.

## D.3 Population of displaced groups

Only a minority of displaced groups drew a targeted broad measure within ten years. The exception is the Chinese HS groups with crossovers in 2009-2023, where the Section 301 tariffs raise the share. Table D.1 covers the manufacturing groups whose crossover is not in the first data year. It reports the share of these groups followed within ten years by a targeted broad measure (`data/population_hazard.csv`). SITC is the Standard International Trade Classification; HS is the Harmonized System.

**Table D.1. Displaced groups and targeted broad instruments within ten years**

| Challenger | Data | Groups | Crossover years | Share with broad instrument | Without Section 301 tariffs |
|---|---|---|---|---|---|
| Japan | SITC Rev. 1 | 41 | 1963-1989 | 0.22 (0.21 of 39 outside textiles) | 0.22 |
| Korea | SITC Rev. 1 | 25 | 1968-1992 | 0.36 (0.20 of 20 outside textiles) | 0.36 |
| Korea | SITC Rev. 3 | 13 | 1997-2009 | 0.00 | 0.00 |
| China | SITC Rev. 3 | 70 | 1993-2009 | 0.16 | 0.03 |
| China | HS four-digit | 242 | 2009-2023 | 0.74 | 0.00 |

## D.4 Control group

A panel of groups compares how often measures start before and after the crossover. `data/population_panel.py` builds a panel of group × year. It covers every manufacturing group in which the challenger exported at least 50 million US dollars in some year. The panel holds 1,316 group series. In SITC Rev. 1 these are Japan 90 and Korea 88. In Rev. 3 they are Korea 156 and China 163. In HS four-digit headings, China has 819. A group counts as "post" from its crossover year onwards. We estimate Poisson models with year effects and cluster standard errors by group (`data/population_panel.txt`). The rate ratio compares the start rate after the crossover with the rate before it.

**Table D.2. Start rates before and after the crossover**

| Outcome | Sample | Rate per 100 group-years, before / after | Rate ratio (95 % interval) |
|---|---|---|---|
| Start of targeted broad instrument (to first hit) | Japan and Korea, SITC Rev. 1 without textiles, 1962-1999 | 0.18 / 0.99 | 5.35 (2.13-13.41) |
| same, without Section 301 tariffs | China, 1992-2023 | 0.02 / 0.02 | 0.52 (0.04-6.35) |
| New US AD/CVD case | all, 1988-2015, controlling for export size | 3.38 / 6.48 | 1.10 (0.75-1.60) |
| same | all, without size control | 3.38 / 6.48 | 1.97 (1.37-2.82) |
| same | Japan, SITC Rev. 1, with size control | 3.62 / 12.00 | 2.01 (1.10-3.68) |

The Section 301 tariffs of 2018 covered all 813 Chinese HS groups at risk. Of these, 609 were displaced and 204 were not. AD and CVD cases carry HS codes from 1988. We match them to SITC groups through the WITS concordances HS 1988/92 to SITC Rev. 1 and Rev. 3. WITS is the World Bank's World Integrated Trade Solution, which publishes tables linking the classifications.

**Scale and relative position.** The rate ratio for broad measures mixes displacement with scale. A measure is unlikely to target a product the challenger barely sells. The control that removes the effect for AD/CVD cases also shrinks it for broad measures. Table D.3 reports the variants (`data/robust_broad.py`, `data/robust_broad.txt`). The panel for Japan and Korea leaves out the textile groups (SITC 65 and 84); Table D.3 also reports the full panel (Section D.2). With the log of the challenger's exports, the ratio for Japan and Korea falls from 5.35 to 3.05. When we add the incumbent's exports of the group, it falls to 1.35 and loses significance. The log ratio of the challenger's to the incumbent's exports keeps its sign in every specification. At given export size and imports, a doubling of relative exports goes with a start rate 33 per cent higher, but not significantly under the wild bootstrap of Table D.6. For the seven further economies of Section H, it raises the rate by 20 per cent. The event study compares displaced groups with groups never displaced. It shows the rise beginning in the five years before the crossover. Starts thus appear to become more frequent as the challenger approaches parity in a group, although the estimates are imprecise. Parity itself is not a sharp threshold. All estimates rest on 21 starts for Japan and Korea and 45 for the further cases.

**Table D.3. Broad measures: scale, relative position and timing**

| Specification | Sample | Rate ratio (95 % interval) |
|---|---|---|
| post, year × challenger effects | Japan and Korea, SITC Rev. 1 without textiles, 5,650 group-years, 21 starts | 5.35 (2.13-13.41) |
| + log challenger exports | same | 3.05 (1.27-7.29) |
| + log US imports from the challenger | same | 3.07 (1.32-7.13) |
| + log US exports of the group | same | 1.35 (0.39-4.73) |
| + SITC one-digit sector effects | same | 1.05 (0.33-3.30) |
| post, year effects | displaced groups, ±10 years around the crossover | 2.17 (0.69-6.85) |
| + log challenger exports and US imports | same | 1.62 (0.56-4.66) |
| post, group fixed effects, log challenger exports, linear trend | groups with a start | 3.92 (0.34-45.93) |
| log export ratio, per doubling, at given exports and imports | Japan and Korea | 1.33 (1.10-1.60) |
| *Full panel with textile groups (5,803 group-years, 36 starts):* | | |
| post, at given exports and imports | same | 1.81 (0.93-3.54) |
| log export ratio, per doubling, at given exports and imports | same | 1.36 (1.19-1.55) |
| post, year × source effects | seven further economies, 45 starts | 7.03 (3.45-14.33) |
| + log challenger exports | same | 0.99 (0.36-2.68) |
| log export ratio, per doubling, at given exports | same | 1.20 (1.08-1.34) |
| *Event study, against groups never displaced (Japan and Korea, with controls):* | | |
| 6-10 years before the crossover | 219 group-years, 1 start | 1.95 (0.18-21.36) |
| 1-5 years before | 263 group-years, 3 starts | 5.83 (1.25-27.08) |
| 0-4 years after | 302 group-years, 5 starts | 4.89 (1.34-17.90) |
| 5-9 years after | 265 group-years, 7 starts | 6.94 (2.05-23.46) |
| 10 or more years after | 740 group-years, 1 start | 1.64 (0.18-14.64) |

Log export ratio: log of (challenger exports + 0.1 million US dollars) over (US exports + 0.1 million), capped at ±5. In the further-cases sample, we drop year × source cells without any start. They do not affect a Poisson fixed-effects estimate. Groups leave the panel after their first start, so the last bin holds mainly groups that were never hit.

**Few decisions behind the starts.** The 21 starts for Japan and Korea come from eight measures. Two of them supply 15 starts. These are the steel restraints of 1969 (B-03, 9 groups) and 1984 (B-13, 6). Clustering by group treats these starts as independent. Table D.4 therefore clusters by SITC two-digit division and adds a cluster bootstrap over divisions. It also leaves out the scope of each large measure and tests at the level of measures (`data/robust_measure.py`, `data/robust_measure.txt`). Further rows report bins of the export ratio, other offsets and caps, and a test of import pressure against relative position (`data/robust_form.py`, `data/robust_form.txt`). The gradient for Japan and Korea survives these checks, but not the wild bootstrap of Table D.6. The jump at the crossover does not. The gradient for the further cases rests on the steel restraints of 1984 with Brazil and Mexico (B-26).

**Table D.4. Broad measures: inference at the level of measures, and the form of the gradient**

| Check | Japan and Korea | Further cases |
|---|---|---|
| Log export ratio per doubling, clustered by group | 1.33 (1.10-1.60) | 1.20 (1.08-1.34) |
| same, clustered by SITC/HS division | 1.33 (1.15-1.54) | 1.20 (0.95-1.52) |
| same, cluster bootstrap over divisions (95 %) | 1.01-7.48 | 0.80-1.74 |
| without B-03 (steel 1969) | 1.45 (1.21-1.75) | |
| without B-13 (steel 1984) | 1.38 (1.03-1.85) | |
| without B-03 and B-13 (6 starts left) | 1.38 (1.03-1.85) | |
| without B-26 (steel 1984, Brazil and Mexico) | | 1.00 (0.80-1.25) |
| Crossover indicator at given exports and imports, clustered by division | 3.07 (1.37-6.89) | |
| same, without B-13 | 1.40 (0.24-8.22) | |
| Measure level: covered groups' mean log ratio in the start year, observed / shifted years | 0.86 / 0.45 (p = 0.010; 12 pairs) | −1.34 / −1.47 (p = 0.32; 12 pairs) |
| Export ratio 0.25-0.5 against below 0.25 (bins; reference bin 1 start) | 7.23 (3.71-14.08) | |
| Export ratio 0.5-1 | 10.47 (5.10-21.46) | |
| Export ratio 1-2 | 7.66 (2.39-24.55) | |
| Export ratio 2 or more | 17.82 (6.80-46.75) | |
| Log ratio per doubling, offsets 0.01 to 10 million USD, with and without cap | 1.32 to 1.50 | |
| Log US imports from the challenger, at given ratio and exports | +0.24 (p = 0.30) | |
| Log export ratio, at given imports and exports | +0.41 (p < 0.001) | |

Rate ratios with 95 per cent intervals. Shifted years: the start year moved by −10 to +10 years (0 excluded), 10,000 draws. The further-case measures are mostly textile agreements that came before displacement (Section H). This explains their low ratios. The panel is a discrete-time hazard: groups leave after their first start.

**Displacement or American weakness?** At given challenger exports, the log export ratio varies only through US exports. Table D.5 separates the two sides (`data/robust_disadvantage.py`, `data/robust_disadvantage.txt`). It uses a measure of US comparative disadvantage that does not depend on the challenger: the US trade balance of the group against the rest of the world, (X − M) / (X + M), with US imports from the world net of imports from the challenger (UN Comtrade, `data/population_fetch_usworld.py`). The challenger's export level predicts measures throughout. Its growth over five years does not. US weakness predicts them too, whether measured by US exports or by the US balance. Entered together with the US balance, the export ratio stays significant (p = 0.02) and the balance does not. Within groups, with group effects and challenger trends, the export ratio takes a negative sign, and with the US balance added the estimates are unstable. The panel thus identifies where broad measures went, not when within a group. Models (10) to (12) hold one side fixed. Each group's base level is the mean of its first three years in the panel. With US exports fixed at their base, so that the ratio moves only with the challenger, a doubling of challenger exports raises the start rate by 22 per cent (4 to 44 per cent; p = 0.018). Split into base levels, the challenger's rise and the US decline, the US decline is the sharper predictor: a halving of US exports from their base raises the rate by about 80 per cent (a doubling lowers it by 45 per cent, −63 to −19 per cent; p = 0.003). The challenger's rise is then not significant (+53 per cent per doubling, −9 to +157 per cent; p = 0.11). It is significant without the US decline (+43 per cent, 7 to 91 per cent; p = 0.017). Both sides thus predict measures, and the US decline more sharply.

**Table D.5. Challenger size, American weakness and timing within groups** (Japan and Korea, coefficients of a Poisson model, errors clustered by SITC division)

| Specification | Log challenger exports | Log US exports | US balance vs rest of world | Log export ratio | Other |
|---|---|---|---|---|---|
| (1) levels | +0.61 (0.031) | −0.44 (<0.001) | | | log US imports from the challenger +0.24 (0.31) |
| (2) levels and five-year changes | +0.59 (0.046) | −0.37 (0.004) | | | change in challenger exports −0.11 (0.47); change in US exports −0.52 (0.11) |
| (3) US balance | +0.52 (0.073) | | −0.95 (0.017) | | |
| (4) export ratio and US balance | +0.09 (0.84) | | +0.35 (0.59) | +0.49 (0.020) | |
| (5) levels and US balance | +0.59 (0.043) | −0.56 (0.013) | +0.52 (0.44) | | |
| (7) within groups, challenger trends | −0.85 (0.14) | | | −1.54 (<0.001) | 225 group-years of the groups with a start |
| (9) within groups, with US balance | −1.96 (0.008) | | +2.33 (0.003) | −0.67 (0.082) | |
| (10) challenger-only ratio | | | | +0.29 (0.018), US exports at base | |
| (11) base levels and rises | rise +0.61 (0.11); base +0.43 (0.11) | rise −0.87 (0.003); base −0.33 (0.004) | | | |
| (12) as (11), challenger's rise only | rise +0.51 (0.017); base +0.47 (0.040) | base −0.24 (0.050) | | | |

p-values in brackets. Models (1) to (5) and (10) to (12) include year × challenger effects and use the 531 group-years in year cells with a start (one of the 532 group-years at risk lacks American imports from the world); all models have 21 starts. Textile groups (SITC 65, 84) are left out.

**Inference with few clusters.** The 21 starts come from eight measures in 25 SITC divisions. Conventional cluster-robust errors over-reject in this setting. Table D.6 reports a wild score bootstrap (Kline and Santos 2012): the model is fitted under the null, the score of the tested term is summed by cluster and re-weighted with Webb six-point weights in 9,999 draws (`data/robust_wild.py`, `data/robust_wild.txt`). Two cluster definitions are used: SITC divisions, and groups linked by a common broad measure (147 clusters; one of them joins the groups linked through shared measures, the others are single groups). Most of the score comes from SITC 67, iron and steel: 12.5 of a total of 17.2.

**Table D.6. Wild score bootstrap for the panel estimates** (Japan and Korea, textiles excluded, 532 group-years, 21 starts; one-sided p, divisions / measure clusters)

| Term | Estimate | Score t (divisions) | p, divisions (25) | p, measure clusters (147) |
|---|---|---|---|---|
| Crossover indicator, raw | rate ratio 5.35 | 1.46 | 0.020 | 0.026 |
| Crossover indicator, at given challenger exports and US imports | rate ratio 3.07 | 1.23 | 0.117 | 0.097 |
| Crossover indicator, also at given US exports | rate ratio 1.35 | 0.50 | 0.312 | 0.341 |
| Log export ratio, at given challenger exports and US imports | +33% per doubling | 1.26 | 0.113 | 0.070 |
| Challenger-only ratio (US exports at base), at given US imports | +22% per doubling | 0.99 | 0.213 | 0.221 |
| Log export ratio, without SITC 67 (6 starts) | +38% per doubling | 1.20 | 0.126 | 0.099 |

All tests use the same 9,999 draws of Webb weights. Two-sided p-values are in `data/robust_wild.txt`. The raw contrast at the crossover survives; the estimates at given exports, and the gradient, do not.

**The American home market.** Import penetration of the US market by the challenger (US imports from the challenger over US shipments of the group; NBER-CES shipments allocated to SITC groups as for employment) predicts broad measures less well than the world-export ratio (`data/robust_homemarket.py`). On the 518 group-years with shipment data (20 starts), the export ratio gives +32 per cent per doubling (14 to 53 per cent), import penetration alone +20 per cent (0 to 45 per cent; p = 0.056). Entered together, the export ratio keeps its effect (+24 per cent, p = 0.041) and import penetration does not (+11 per cent, p = 0.38). Errors are clustered by division. With year × challenger effects, the log export ratio equals the log of the challenger's revealed comparative advantage relative to the United States (Balassa), because the two countries' total exports are absorbed by the effects.

**Adjustment in the protected industries.** For 56 of the 59 displaced groups outside textiles, NBER-CES industries are mapped to the group and weighted by shipments (`data/robust_adjustment.py`). In the ten years after the crossover, the 11 groups with a broad measure lost employment at 3.5 per cent a year, against 0.9 per cent in the 45 without (two-sided permutation p = 0.005), and real shipments at 1.4 per cent a year against a gain of 1.6 per cent (p = 0.010). TFP grew by 0.0 against 0.6 per cent a year (p = 0.22). Relative to each group's trend in the five years before the crossover, none of the three differs (employment −1.5 against −0.4 points, p = 0.43; shipments p = 0.84; TFP p = 0.44). Broad measures thus went to industries that were already shrinking, and did not measurably change their path.


## D.5 Imports and employment

Product duties rise with imports from the challenger. Broad measures show no clear pattern. We split displaced groups into thirds by US imports from the challenger in the crossover year. Across these thirds, the share with an AD or CVD case within five years of the crossover is 0.01, 0.11 and 0.30 (N = 228). The share with a broad measure within ten years is 0.30, 0.16 and 0.15 (Japan and Korea outside textiles, N = 59; `data/population_weight.csv`).

Employment, unlike imports, does not appear to predict product duties once imports are held constant. US employment comes from the NBER-CES Manufacturing Industry Database (NAICS 1997, 1958-2018). We measure it in the crossover year, and in 2018 for later years. NAICS is the North American Industry Classification System. We allocate each industry's employment to groups by the share of its ten-digit HS import lines (HS10) that falls in the group. The allocation uses the Census import concordance 2002 and links HS6 to SITC Rev. 1 through WITS (`data/population_employment.py`, `data/population_employment.txt`). Across thirds of employment, the share with an AD or CVD case within five years rises (0.01, 0.16, 0.25). In such a model the coefficient on employment is 0.43 (p = 0.017). The effect disappears once US imports from the challenger enter the model (0.11, p = 0.64). The coefficient on imports is then 0.33 (p = 0.024). For broad measures within ten years (Japan and Korea outside textiles, N = 56), the shares by third are 0.21, 0.11 and 0.26. The logit coefficient is 0.03 (p = 0.92). The allocation by number of tariff lines rather than by value is an approximation.

# E. Parliamentary attention in Britain, 1850-1914

## E.1 Aggregate attention

We count mentions of Germany in all economic debates of the House of Commons and the House of Lords recorded in Historic Hansard, 1850-1914. Mentions of Prussia and the Zollverein count as mentions of Germany. A fixed title filter selects the economic debates (version `econ_v2`; 14,383 of 281,577 debates). A second indicator flags debates in which Germany appears within 30 words of a competition term (competition, dumping, unfair, bounty, subsidy, undersell, cheap, imitation, rival).

**Table E.1. Germany in British economic debates, pooled by period**

| Period | Economic debates | Mentioning Germany | Germany near a competition term | Mentions per 100,000 words |
|---|---|---|---|---|
| 1850-1869 | 1,054 | 4.7 % [3.6-6.2] | 0.9 % [0.5-1.6] | 14.4 |
| 1870-1892 | 3,523 | 3.3 % [2.8-3.9] | 0.6 % [0.4-0.9] | 20.1 |
| 1893-1902 | 3,430 | 6.2 % [5.5-7.1] | 1.0 % [0.7-1.4] | 44.5 |
| 1903-1914 | 6,376 | 8.8 % [8.1-9.5] | 1.4 % [1.1-1.7] | 42.6 |

Brackets: 95 per cent Wilson intervals.

![Figure E.1. Mentions of Germany per 100,000 words of British economic debate, 1850-1914 (annual and five-year moving average).](figures/fig_e1_hansard.pdf){width=90%}

Parliamentary attention to Germany roughly doubles after the steel milestone of 1893 and stays high through the Tariff Reform campaign. Before 1870, Germany appears in economic debates mostly as a trading partner or transit route, rather than as a competitor. The debates on trade with Russia during the Crimean War are an example. A structural-break search dates the shifts without imposing break dates in advance. It uses log(1 + mentions per 100,000 words). The single best break falls in 1871. When two breaks are allowed, they fall in 1871 and 1894. The Bayesian information criterion (BIC), which trades fit against the number of breaks, prefers one break over none by a wide margin (`data/tests_sequence.py`). A sup-F test for one break in the mean (15 per cent trimming) gives F = 32.0, above the Andrews (1993) 5 per cent critical value of 8.85; a moving-block bootstrap under the null (block length five years, 9,999 draws) gives p = 0.013 (`data/tests_hansard_breaks.py`). The date is less stable than the break itself. Dropping each of the 35 stems of the title filter in turn moves the single break to 1883 in three cases (export, iron, coal), and a narrow filter of trade-policy stems gives 1883 for one break and 1862 and 1883 for two. The level of attention rises significantly between 1850 and 1914, but the data do not pin the rise to a particular milestone.

Two qualifications apply. First, the rise after 1871 is modest in level, and the large increase comes after 1894. Second, the competition indicator differs little between the 1850s and 1860s and the 1870s and 1880s. Its early annual values also rest on very few debates. The record therefore appears to support the ordering, with attention following displacement, but it does not pin the escalation to one milestone.

## E.2 Sector debates

Aggregate attention mixes sectors with very different political weight. A debate belongs to a sector if it uses at least three sector terms. It links Germany to that sector if Germany appears within 30 words of a sector term. We use the number of debates on a sector over the whole period as a measure of its political voice. Census employment by sector is not yet available as a check (Section K).

**Table E.2. Germany in British sector debates before and after the sector milestone**

| Sector | Milestone | Debates on the sector, 1850-1914 | Germany linked, before | Germany linked, after |
|---|---|---|---|---|
| Beet sugar | 1886 | 574 | 7.1 % of 98 [3.5-14.0] | 17.0 % of 476 [13.9-20.7] |
| Iron and steel | 1893 | 172 | 14.6 % of 48 [7.2-27.2] | 24.2 % of 124 [17.5-32.4] |
| Dyes and chemicals | 1870 | 18 | 0 of 1 | 29.4 % of 17 [13.3-53.1] |

Brackets: 95 per cent Wilson intervals.

The sharpest break occurs in sugar, the sector with the most political voice. Germany is almost absent from British sugar debates before 1880 (2 of 75). It appears in 5 of 23 sugar debates in 1880-1885, before beet imports overtook cane. From 1886 it appears in about one sugar debate in six, and this run ends with the Brussels Sugar Convention of 1902. Steel moves in the same direction, but its intervals overlap. Dyes, the sector in which German displacement came first, were almost never debated. The long lag between the dye milestone and the Patents and Designs Act of 1907 is consistent with this reading.

## E.3 Export data by sector

Tyszynski (1951, Tables G and II) reports manufactured exports of eleven countries in sixteen groups for 1899 and 1913 (Table E.3). In chemicals, German exports already exceeded British exports by 43 per cent in 1899. This would be consistent with an early dye milestone. In iron and steel, German exports were only 35 per cent of British exports in 1899 and reached 91 per cent by 1913. In industrial equipment and electrical goods, Germany overtook Britain between the two benchmark years.

The production crossover in steel (1893) thus preceded displacement in export markets. That displacement came in the 1900s, when German competition became a parliamentary theme and Tariff Reform was launched (1903). Crafts (1989, Table 1) confirms the pattern from the side of specialisation, using ranks of revealed comparative advantage. Chemicals ranked among Germany's top five sectors in both 1899 and 1913. Iron and steel did not (ranks 11 and 8). Electrical goods rose from rank 10 to rank 1.

**Table E.3. German and American manufactured exports relative to British exports, by group (Britain = 1)**

| Group | Germany 1899 | Germany 1913 | United States 1899 | United States 1913 |
|---|---|---|---|---|
| Iron and steel | 0.35 | 0.91 | 0.27 | 0.39 |
| Chemicals | 1.43 | 1.70 | 0.52 | 0.44 |
| Industrial equipment | 0.50 | 1.33 | 0.59 | 0.75 |
| Electrical goods | 0.58 | 2.11 | 0.94 | 0.69 |
| All manufactures | 0.68 | 0.89 | 0.34 | 0.42 |

Source: Tyszynski (1951), Tables G and II, current £000. We transcribed the values from the scanned tables and checked them against the text layer and the country totals in Table VIII.

## E.4 Which country did the debates on each measure name?

For each British response, the debates of both Houses on the measure are read in full (`data/hansard_motives.py`, `data/hansard_motives.csv`, `data/hansard_motives.txt`). The table counts mentions of eight trading countries and compares Germany's share with its share in all economic debates of the same years. The debates of February and March 1932 on the Import Duties Bill lie outside the corpus of 1850-1914 and were read from the same source.

**Table E.4. Countries named in the debates on each British measure**

| Measure | Debates | Words | Most named | Germany's share of country mentions | Same, all economic debates of the years |
|---|---|---|---|---|---|
| Royal Commission on the depression of trade (1885-1886) | 23 | 13,145 | Germany, France, Russia (2 each) | 0.25 | 0.17 |
| Merchandise Marks Act (1886-1888) | 16 | 2,926 | none | n.a. | 0.15 |
| London sugar bounties conference (1887-1889) | 37 | 19,477 | United States (34), France (32) | 0.09 | 0.19 |
| Brussels Sugar Convention (1901-1903) | 57 | 148,784 | Germany (185), United States (151), Austria-Hungary (142) | 0.25 | 0.32 |
| Patents and Designs Act (1906-1907) | 55 | 45,845 | United States (34), Germany (27) | 0.41 | 0.27 |
| Import Duties Act (February-March 1932) | 33 | 163,640 | United States (113), France (54) | 0.13 | n.a. |

Historic Hansard records the debates of the 1880s only in short form, which explains the small counts for 1885-1888. The sugar debates name the bounty-giving countries together: Germany, Austria-Hungary, France, Russia and the United States. Apart from the Royal Commission, whose debates name foreign countries only eight times, the Patents and Designs Act is the one measure whose debates single out Germany, together with the United States; speakers complained that foreigners took out British patents to block British manufacture of goods that competed with German production (HC Deb 17 April 1907). The British measures were thus answers to foreign competition in general, with Germany among the leading competitors, not measures aimed at Germany. In the main text the German case therefore serves as a test of timing, not of targeting, and the general tariff of 1932 is shown in brackets in Table 4.

# F. The United States as a placebo before 1914

British attention to the United States did not rise when the United States overtook Britain in income, which makes it a placebo case. The United States overtook Britain in GDP per capita around 1900. The lead changed hands several times in the 1890s and stayed with the United States from 1899 (Bolt and van Zanden 2024). If growth alone triggered escalation, British attention to the United States should have risen as well. The debates show no such rise. Mentions of the United States per 100,000 words of economic debate stay between 41 and 56 across all four periods of Table E.1. Mentions of Germany rise from 14 to 43-45. The share of debates linking the United States to competition terms stays between 0.7 and 2.1 per cent. It is highest in 1850-1869 and never above the German share after 1893.

A phrase search finds no parliamentary echo of the press theme of an 'American invasion' around 1901. The phrase does not occur once in the 14,383 economic debates of 1850-1914. The phrase 'American competition' occurs in six debates in all, against eleven for 'Made in Germany' (`data/hansard_phrases.py`).

Bilateral trade data suggest why. We use a fixed panel of 17 third markets, that is, markets outside the three supplying countries. Each has data for all three suppliers in every benchmark year from 1880 to 1913 (CEPII TRADHIST v4; Fouquin and Hugot 2016). In this panel, German exports rise from 47 to 85 per cent of British exports. By 1913 they exceed British exports in seven markets (Austria-Hungary, Belgium, Denmark, Finland, Italy, Norway, Sweden). US exports rise from 46 to 75 per cent, but only to 51 per cent once Canada is excluded. They exceed British exports only in Canada and Austria-Hungary (Table F.1).

**Table F.1. Exports to 17 third markets relative to British exports (Britain = 1)**

| Year | United States | United States, without Canada | Germany |
|---|---|---|---|
| 1880 | 0.46 | 0.44 | 0.47 |
| 1890 | 0.30 | 0.25 | 0.50 |
| 1900 | 0.56 | 0.46 | 0.70 |
| 1913 | 0.75 | 0.51 | 0.85 |

Markets: Argentina, Austria-Hungary, Belgium, Canada, Chile, Denmark, Finland, France, British India, Italy, Japan, Norway, Ottoman Empire, Portugal, Spain, Sweden, Uruguay. Flows are total goods in current pounds and do not separate manufactures from primary goods.

Shares of world manufactured exports point the same way for manufactures alone, in Tyszynski's (1951, Table VIII) figures. Between 1899 and 1913 the British share fell from 32.5 to 29.9 per cent. The German share rose from 22.2 to 26.4 per cent. The American share rose only from 11.2 to 12.6 per cent. Relative to Britain, Germany moved from 0.68 to 0.88 (0.89 in Tables G and II, Table E.3), and the United States from 0.34 to 0.42. These figures suggest that the United States outgrew Britain at home, while Germany displaced Britain in its export markets.
# G. Congressional attention, 1955-2025

This section repeats the Hansard measure of Section E for the American incumbent. The source is the Congressional Record, retrieved from the govinfo API of the US Government Publishing Office. Code: `data/crec_fetch.py`, `data/crec_filter.py`, `data/crec_salience.py`, `data/crec_sectors.py` (China); `data/crecb_fetch.py`, `data/crecb_salience.py`, `data/crecb_korea.py`, `data/crecb_share.py`, `data/crecb_controls.py` (Japan and Korea); `data/crec_controls.py` (China, controls); `data/fr301_lists.py` (Section 301 lists); break tests in `data/tests_sequence.py`.

## G.1 China: the daily Record, 1995-2025

**Data and filter.** The daily Congressional Record (collection CREC) is divided into granules. A granule is one speech, debate or insertion, and each has its own title. We exclude the Daily Digest and front matter, which leaves 829,450 granules from 1995 to 2025. Of these, 10,904 carry an economic title under a fixed filter (version `crec_econ_v1`). The filter terms are trade, tariff, import, export, duties, customs, manufacturing, industry, dumping, subsidy, competitiveness, currency, outsourcing, WTO, NAFTA, normal trade relations, supply chain, intellectual property and the sector terms of Table G.2. China counts when *China*, *Chinese*, *PRC* or *Beijing* occurs. We first remove *Republic of China* (Taiwan). The competition indicator uses the Hansard list plus *manipulation*, *overcapacity*, *outsourcing*, *offshoring* and *counterfeit*.

**Table G.1. China in economic debates of the US Congress, pooled by period**

| Period | Economic granules | Mentioning China | China near a competition term | Mentions per 100,000 words: China / Japan / Mexico |
|---|---|---|---|---|
| 1995-2000 | 2,838 | 20.1 % [18.7-21.6] | 5.2 % [4.4-6.1] | 130 / 34 / 35 |
| 2001-2009 | 3,616 | 16.4 % [15.2-17.6] | 6.8 % [6.1-7.7] | 77 / 16 / 27 |
| 2010-2017 | 2,600 | 13.8 % [12.5-15.2] | 6.6 % [5.7-7.6] | 80 / 9 / 21 |
| 2018-2025 | 1,850 | 17.9 % [16.3-19.8] | 7.6 % [6.4-8.9] | 113 / 6 / 35 |

Brackets: 95 per cent Wilson intervals (confidence intervals for a proportion).

![Figure G.1. (a) China, Japan and Mexico in economic debates of the US Congress, 1995-2025; (b) Japan and China near a competition term on sampled sitting days, 1955-2025.](figures/fig_e2_crec.pdf){width=90%}

China was a subject in Congress before it displaced any American sector, unlike Germany in the British record. Its trade status was itself the subject of legislation. Congress renewed most-favoured-nation treatment each year in the 1990s and granted permanent normal trade relations in 2000. That year marks the peak of the series, at 399 mentions per 100,000 words. Attention then falls back, with peaks in the currency debates of 2005 and 2011. It rises again after 2018. The competition indicator rises only slowly, from 5.2 to 7.6 per cent of economic granules. We search for structural breaks and choose their number by the Bayesian information criterion (BIC). On log(1 + mentions per 100,000 words) the BIC prefers no break. On the share of economic granules that mention China, it places two breaks, in 2013 and 2018. These breaks mark a trough before the tariffs of 2018. They do not mark a rise after the export crossovers. Under SITC Revision 3 the median crossover falls in 2004 (70 groups). Under the HS it falls in 2015 (242 groups).

**Coverage of the title filter.** A check sample measures what the filter misses. It holds ten random sitting days per year, all retrieved in full (310 days, 46,363 granules). In 259 granules China appears within 30 words of a competition term. Only 48 of these (19 per cent) carry an economic title. The others are bill introductions, appropriations and defence authorisations, nominations and amendment texts. The sample-day measure in G.2 therefore uses the full text of the sampled days.

**Table G.2. China in congressional sector debates and broad American instruments, by sector**

| Sector | Crossover | Broad instrument (register) | China linked, before crossover | China linked, from crossover | Voice 2001-2017 | Share on 301 lists 1-2 | 301 increase 2024 |
|---|---|---|---|---|---|---|---|
| Steel | ≤1992 | B-66, B-17, B-19 | n.a. | 17.4 % of 430 | 8.04 | 0.00 | yes |
| Aluminium | 2004 | B-19 | 11.1 % of 9 | 20.6 % of 34 | 0.32 | 0.03 | yes |
| Solar cells | ≤2008 | n.a. (B-18, IR 3) | 0.0 % of 19 | 25.9 % of 108 | 2.41 | 1.00 | yes |
| Washing machines | 1999 | n.a. (B-18, IR 3) | 0.0 % of 1 | 0.0 % of 4 | 0.00 | 0.00 | no |
| Telecom equipment | 2003 | B-21 | 5.4 % of 240 | 28.0 % of 161 | 1.61 | 0.00 | no |
| Semiconductors | 2009 | B-22 | 16.7 % of 60 | 42.2 % of 64 | 1.29 | 1.00 | yes |
| Cars | 2023 | n.a. (B-23, IR 3) | 20.6 % of 490 | 40.0 % of 40 | 11.26 | 0.87 | yes |
| Furniture | 2001 | n.a. | 0.0 % of 17 | 34.1 % of 41 | 2.09 | 0.00 | no |
| Textiles and apparel | ≤1992 | textile agreements (B-43 to B-50, B-67, B-68) | n.a. | 21.1 % of 294 | 7.72 | 0.00 | yes |
| Footwear | ≤1992 | n.a. | n.a. | 21.5 % of 93 | 2.25 | 0.00 | no |
| Toys | ≤1992 | n.a. | n.a. | 19.1 % of 89 | 2.25 | 0.00 | no |
| Tyres | 2005 | n.a. | 12.0 % of 25 | 32.0 % of 25 | 1.29 | 0.07 | no |
| Paper | ≤2008 | n.a. | 33.3 % of 3 | 20.0 % of 5 | 0.32 | 0.00 | no |
| Chemicals | 2004 | n.a. | 12.6 % of 190 | 4.9 % of 144 | 1.93 | 0.01 | yes |
| Computers | 2003 | n.a. | 11.4 % of 229 | 11.8 % of 153 | 4.50 | 0.20 | no |
| Glass and ceramics | ≤1992 | n.a. | n.a. | 4.6 % of 87 | 0.64 | 0.00 | no |
| Batteries | 2004 | n.a. | 0.0 % of 15 | 32.4 % of 71 | 0.80 | 0.39 | yes |

Sector debate: economic granule with at least three sector terms. China linked: China within 30 words of a sector term. Crossover: earliest year in which Chinese world exports of a group in the sector reached American exports (`data/population_crossovers.csv`; ≤ marks a crossover in the first data year). Voice: China-linked sector debates per 1,000 economic granules, 2001-2017. Share on lists 1-2: mean share of the sector's HTS8 lines (eight-digit tariff lines of the US tariff schedule) on Section 301 lists 1 and 2, which carried 25 per cent from July and August 2018. Instruments come from `data/broad_register.csv`: entries scoring 4 or 5, without the economy-wide Section 301 tariffs (B-20). The textile agreements enter the tests only as a robustness check, as in the main panel. The 2024 increases for textiles and chemicals concern face masks and critical minerals.

**Tests, China.** (a) *Timing.* The timing comparison does not separate displacement from trend. We use the nine sectors with an uncensored crossover after 1999. Before the crossover, China is linked to 14.0 per cent of 1,275 sector debates [12.2-16.0]. From the crossover, it is linked to 22.5 per cent of 733 debates [19.6-25.7]. The share of debates linking China is higher from the crossover in eight of the nine sectors; chemicals is the exception. Attention to China in all debates also rises over time, however. The rise therefore need not reflect displacement.

(b) *Selection.* Four sectors received a sector-specific broad measure: steel, aluminium, telecom equipment and semiconductors. They had more economic debates and more China-linked debates over 1995-2025 than the 13 displaced sectors without one. None of the differences is significant, however. We use exact one-sided permutation tests. The number of economic debates on a sector is 250 against 165 (p = 0.20). The share of debates linking China from the crossover is 27 against 21 per cent (p = 0.18). Voice in 2001-2017 is 2.8 against 2.9 (p = 0.50). In the five years before the crossover p = 0.54. In the five years from the crossover voice is lower in the sectors with a measure (0.4 against 3.6). Import volume and employment do not separate the two groups (p = 0.56 and 0.50). Counting the textile agreements as sector measures does not change this (voice 2001-2017: p = 0.22). The register leaves out the Section 421 tyre safeguard of 2009 and the textile safeguards of 2005, because both fall outside its Section 201 rule. Counting tyres and textiles as sectors with a measure changes little (p = 0.30 for voice 2001-2017).

(c) *Graded tariffs.* The Section 301 tariffs of 2018 covered all groups, but not equally. Lists 1 and 2 took effect first, at 25 per cent. They concentrated on machinery, electronics, vehicles and plastics, several of them priority areas of Made in China 2025. Congressional voice does not predict a sector's share on lists 1 and 2. The rank correlation (Spearman ρ) is 0.06 across 17 sectors. We also run an ordinary least squares (OLS) regression across 229 displaced HS4 groups (four-digit HS headings). It holds import volume and employment constant and clusters standard errors in 13 sector groups. The coefficient on voice is 0.06 (p = 0.50). Voice is weakly associated with the sector increases of the 2024 review (voice 4.2 against 1.7, p = 0.056).

**Controls, China.** None of the three size measures predicts a sector-specific broad measure against China. The data cover the 17 Chinese sectors (`data/ds1_crec_controls.txt`). Volume is the number of economic debates on the sector per 1,000 economic granules in 2001-2017. Employment and imports are computed for every Chinese crossover group in its crossover year. They are summed within the classification that dates the sector's crossover. For the 116 groups in both files, the values match `data/population_weight.csv` exactly. Taken alone, volume has a coefficient of 0.05 per log point (permutation p = 0.34), employment −0.02 (p = 0.51) and imports −0.12. With all three together, none is significant (volume 0.11, p = 0.18; employment 0.08, p = 0.30; imports −0.20, HC1 p = 0.11). The sectors that drew measures had no larger American imports from China at the crossover than consumer-goods sectors that drew none, such as computers, furniture, toys and footwear. At the level of 330 groups, employment is positive once volume and imports are held constant (0.54, p = 0.014), and imports are negative (−0.19, p = 0.050). These results rest on many groups in four treated sectors (17 clusters). They do not appear at the sector level.

**Section 301 lists.** The lists come from the Federal Register. The sources, with the number of lines read, are:

- list 1, 83 FR 28710 (Annex A, 817 lines read);
- list 2, 83 FR 40823 (283);
- list 3, 83 FR 47974 (5,748);
- lists 4A and 4B, 84 FR 43304 (3,233 and 550);
- four-year review, 89 FR 76581 (Annex A, 387 of 389 lines).

In the review we identify 11 of 14 product groups, because three share lines with others. Our counts differ by a few lines from USTR's totals, because some codes also occur in the notes.

## G.2 Japan and Korea: the bound Record, 1955-1994

**Data.** Before 1995 the Record exists in machine-readable form only as the bound edition (collection CRECB). It holds one PDF with a text layer per sitting day and chamber, and it has no debate titles. We draw 20 random sitting days per year from 1955 to 1994, with the seed fixed in the code. This gives 800 days, covering the House, the Senate and the Extensions of Remarks. We read the full text with pdftotext. Without titles no economic filter is possible. The measure therefore counts the places where the challenger stands within 30 words of a competition term or a sector term, per million words of the whole day. For comparison over time, we compute the same measure on the 310 check days of the daily Record (1995-2025). In all, this gives 1,110 days and 279 million words. For Korea, we first remove mentions that do not refer to the South Korean economy (*North Korea(n)*, *Democratic People's Republic of Korea*, *Korean War*, *Korean conflict*, *Korean peninsula*). Korea counts at *Korea*, *Korean(s)*, *Korea's* and *Seoul*.

**Table G.3. Japan and China near a competition term on sampled sitting days of Congress**

| Period | Japan, mentions per 100,000 words | Japan near a competition term, per million words | China near a competition term, per million words |
|---|---|---|---|
| 1955-1964 | 11.2 | 8.2 | 2.6 |
| 1965-1974 | 12.1 | 6.1 | 1.8 |
| 1975-1984 | 13.1 | 8.9 | 2.4 |
| 1985-1994 | 21.0 | 21.9 | 3.4 |
| 1995-2004 | 6.3 | 4.9 | 19.9 |
| 2005-2014 | 4.3 | 1.4 | 14.8 |
| 2015-2025 | 5.4 | 1.8 | 16.5 |

Attention to Japan as a competitor stays low and steady through the 1960s and 1970s and rises in the 1980s. In the earlier decades Japanese textiles, steel and television sets overtook American exports. A break search on log(1 + Japan near a competition term) places the best single break in 1980, the year of the car milestone. Its BIC is −33.8, against −23.3 without a break. With two breaks, the search places them in 1964 and 1980. The sample-day series for China prefers no break. On this common measure, congressional attention to China as a competitor after 1995 was of the same order as attention to Japan in the late 1980s. It was already high in the first years of the series, before most Chinese crossovers. Korea near a competition term rises from 0.7 per million words in 1955-1964 to 1.2 in 1975-1984. It reaches 2.6 in 1985-1994, about a tenth of the level for Japan. It peaks at 6.8 in 2005-2014, the years of the bilateral free trade agreement. A break search prefers no break.

**Raw sector counts.** Tables G.4 and G.5 report, by sector, how often Congress mentioned the challenger near a sector term. These counts mix two things: how much Congress talks about a sector, and how much of that talk names the challenger. We therefore report tests only on the size-adjusted measures of Table G.6.

**Table G.4. Japan near sector terms on sampled days, per million words**

| Sector | Crossover (SITC Rev. 1) | Broad instrument (register) | Five years before crossover | Five years from crossover | 1960-1975 |
|---|---|---|---|---|---|
| Textiles and apparel | ≤1962 | B-01, B-02, B-04, B-51 to B-53, B-56, B-57 (from 1957) | 13.65 | 1.95 | 4.39 |
| Steel | ≤1962 | B-03, B-05, B-09, B-12, B-13, B-17 (from 1969) | 2.20 | 3.66 | 2.80 |
| Television sets | 1965 | B-07 (from 1977) | 0.63 | 0.41 | 0.88 |
| Cars and motorcycles | 1977 | B-10 (from 1981) | 1.16 | 5.69 | 1.26 |
| Semiconductors | 1989 | B-14 (from 1986) | 5.55 | 3.85 | 0.06 |
| Machine tools | 1977 | B-15 (from 1986) | 0.17 | 0.32 | 0.11 |
| Ships | ≤1962 | n.a. | 0.47 | 0.24 | 0.48 |
| Footwear | ≤1962 | n.a. | 0.21 | 0.62 | 0.71 |
| Cameras and optics | 1977 | n.a. | 0.03 | 0.25 | 0.20 |
| Toys | ≤1962 | n.a. | 0.21 | 0.10 | 0.09 |
| Glass and ceramics | ≤1962 | n.a. | 0.63 | 0.43 | 0.55 |
| Ball bearings | 1986 | n.a. | 0.00 | 0.11 | 0.01 |
| Tyres | 1969 | n.a. | 0.16 | 0.12 | 0.13 |
| Plywood | ≤1962 | n.a. | 12.07 | 0.14 | 0.22 |

Crossover: earliest year in which Japanese world exports in a group of the sector reached American exports (≤: in the first data year, 1962). Instruments from `data/broad_register.csv`.

**Table G.5. Korea near sector terms on sampled days, per million words**

| Sector | Crossover (SITC Rev. 1 or 3) | Broad instrument (register) | Five years before crossover | Five years from crossover | 1965-1990 |
|---|---|---|---|---|---|
| Textiles and apparel | 1970 | B-02, B-04, B-58 to B-64 (from 1962) | 0.15 | 1.26 | 0.83 |
| Footwear | 1972 | B-06 (from 1977) | 0.00 | 0.17 | 0.23 |
| Television sets | ≤1992 | B-08 (from 1979) | 0.51 | 0.12 | 0.25 |
| Steel | 1977 | B-13, B-17, B-19 (from 1984) | 0.30 | 0.18 | 0.38 |
| Washing machines | 2002 | n.a. (B-18 of 2018 scores 3) | 0.00 | 0.00 | 0.01 |
| Ships | 1977 | n.a. | 0.11 | 0.14 | 0.10 |
| Telecom equipment | 2003 | n.a. | 0.06 | 0.07 | 0.12 |
| Plywood | 1968 | n.a. | 0.00 | 0.00 | 0.00 |
| Leather | ≤1992 | n.a. | 0.00 | 0.00 | 0.05 |
| Travel goods | 1974 | n.a. | 0.00 | 0.06 | 0.01 |
| Glass and ceramics | 1979 | n.a. | 0.11 | 0.08 | 0.08 |
| Toys | 1985 | n.a. | 0.00 | 0.00 | 0.01 |
| Copper, zinc, nickel | 1988 | n.a. | 0.00 | 0.00 | 0.03 |
| Optical goods | 1991 | n.a. | 0.07 | 0.04 | 0.04 |

**Table G.6. Size-adjusted measures: sector volume and the challenger's share of it (sampled days)**

| Challenger | Sector | Broad instrument | Sector volume, five years before crossover | Sector volume, five years from crossover | Challenger share, before (%) | Challenger share, from (%) |
|---|---|---|---|---|---|---|
| Japan | Textiles and apparel | yes | 309.9 | 203.9 | 5.5 | 1.2 |
| Japan | Steel | yes | 91.9 | 66.2 | 2.4 | 5.2 |
| Japan | Television sets | yes | 92.3 | 104.9 | 0.4 | 0.5 |
| Japan | Cars and motorcycles | yes | 131.0 | 88.8 | 0.9 | 5.6 |
| Japan | Semiconductors | yes | 34.1 | 18.0 | 17.2 | 18.9 |
| Japan | Machine tools | yes | 4.2 | 2.3 | 3.9 | 6.3 |
| Japan | Ships | no | 22.0 | 20.8 | 2.4 | 0.7 |
| Japan | Footwear | no | 10.2 | 18.3 | 2.0 | 3.1 |
| Japan | Cameras and optics | no | 11.0 | 8.0 | 0.2 | 3.1 |
| Japan | Toys | no | 2.3 | 1.9 | 7.0 | 5.1 |
| Japan | Glass and ceramics | no | 31.0 | 20.5 | 2.2 | 1.9 |
| Japan | Ball bearings | no | 1.1 | 1.0 | 0.0 | 7.4 |
| Japan | Tyres | no | 28.6 | 34.3 | 0.3 | 0.4 |
| Japan | Plywood | no | 33.4 | 5.1 | 43.4 | 0.9 |
| Korea | Textiles and apparel | yes | 132.0 | 121.9 | 0.1 | 1.5 |
| Korea | Footwear | yes | 22.4 | 17.5 | 0.0 | 0.8 |
| Korea | Television sets | yes | 99.8 | 135.9 | 0.4 | 0.1 |
| Korea | Steel | yes | 51.4 | 76.6 | 0.5 | 0.3 |
| Korea | Washing machines | no | 6.0 | 7.5 | 0.0 | 0.0 |
| Korea | Ships | no | 11.4 | 18.7 | 0.7 | 1.0 |
| Korea | Telecom equipment | no | 62.0 | 34.2 | 0.1 | 0.4 |
| Korea | Plywood | no | 6.2 | 3.8 | 0.0 | 0.0 |
| Korea | Leather | no | 3.2 | 2.2 | 0.0 | 0.0 |
| Korea | Travel goods | no | 1.7 | 1.1 | 0.0 | 5.1 |
| Korea | Glass and ceramics | no | 18.9 | 13.3 | 0.6 | 0.6 |
| Korea | Toys | no | 4.3 | 7.3 | 0.0 | 0.0 |
| Korea | Copper, zinc, nickel | no | 12.8 | 9.0 | 0.0 | 0.0 |
| Korea | Optical goods | no | 11.2 | 14.6 | 0.6 | 0.3 |

Sector volume: mentions of the sector terms per million words of all sampled days. Challenger share: per cent of those mentions with Japan (Korea) within 30 words (`data/crecb_share.py`, `data/ds1_share_test.txt`).

**Tests, Japan and Korea.** The challenger's share of sector talk does not separate the sectors that drew a broad measure from those that did not. For Japan the share from the crossover is 6.3 against 2.8 per cent (exact one-sided permutation test, p = 0.11). Before the crossover it is 5.0 against 7.2 per cent (p = 0.51). For Korea the share from the crossover is 0.7 against 0.7 per cent (p = 0.35), and before it p = 0.43. Over the window of ten years either side it is 0.9 against 0.4 per cent (p = 0.058). Sector volume does separate the two groups, and already before displacement. In the five years before the crossover, Congress mentioned the Japanese sectors that later drew a broad measure 111 times per million words, and the others 17 times (p = 0.006). For Korea the figures are 76 against 14 (p = 0.005). From the crossover, p = 0.010 for Japan and 0.003 for Korea. The safeguard on Korean washing machines of 2018 (B-18) scores 3 and does not count. The selection of displaced sectors for broad measures therefore appears to follow how much Congress debated a sector before displacement. Attention to the particular challenger does not appear to drive it. This matches the Hansard definition of voice (Section E.2). The sector terms differ in breadth: *television* also covers broadcasting, and *cars* also covers railway cars. This inflates the volume of some large sectors. The ordering does not rest on these terms alone, since textiles and steel lead in both cases.

**Controls, Japan and Korea.** Sector volume keeps its effect once the size of the American industry is held constant. Volume is correlated with that size. The Spearman correlation is 0.38 with employment and 0.24 with imports from the challenger. We therefore regress the indicator for a broad measure on three variables. They are log sector volume before the crossover, log American employment and log American imports from the challenger in the crossover year. The model includes a country indicator (`data/crecb_controls.py`, `data/ds1_share_controls.txt`). We compute employment and imports for every displaced group by the rules of Section D. This includes groups that crossed in the first data year. Employment comes from the NBER-CES manufacturing database. We distribute it to groups through the Census concordance of 2002 and hold it at its 1958 level before 1958. Imports come from UN Comtrade. For the 79 groups already in `data/population_weight.csv`, the values match exactly. All 28 sectors enter, 14 for Japan and 14 for Korea. Of these, 10 drew a broad measure. Taken alone, each variable predicts a broad measure. Volume has a coefficient of 0.24 per log point (permutation p < 0.001). Employment has 0.19 (p = 0.005), and imports 0.10 (p = 0.010). Taken together, volume keeps most of its coefficient (0.20, permutation p = 0.005, 10,000 draws within country). Employment (0.06, p = 0.25) and imports (0.05, p = 0.16) lose their effect. We repeat the test at the level of the 63 displaced groups. The outcome is the sector's measure, and standard errors are clustered by sector. The result is the same (volume p = 0.028, employment p = 0.81, imports p = 0.58). Congressional volume thus appears to carry information that the size of the industry and its exposure to imports do not.

Volume may also reflect earlier protection of the sector (`data/sector_prior.py`, `data/sector_prior.txt`). Three Korean sectors had already drawn a broad measure against Japan before Korea's crossover: textiles, television sets and steel. With an indicator for them, the volume coefficient falls from 0.20 to 0.15 (permutation p = 0.042). Without textiles it is 0.20 (p = 0.005). Without textiles and steel it is 0.17 (p = 0.021). Without all three previously protected sectors it is 0.14 (p = 0.043). For Japan the register holds no earlier challenger. Earlier protection against other suppliers is therefore not captured.

**Limits of the congressional measures.** The congressional measures have four limits. First, the sample of days is small for sector counts in single years. Second, the text layer of the bound Record contains OCR errors and runs adjacent columns together, which blurs the 30-word window. The noise does not appear to rise over time, however. The share of 20 common English function words in all word tokens is similar in 1958, 1970 and 1985 (0.32, 0.30 and 0.30). Each year uses five sampled days, with 0.9 to 1.6 million words per year (`data/crecb_ocr_check.py`). Third, the title filter of the daily Record misses most economic discussion of China (G.1). Fourth, the measures count attention, not lobbying or votes.

**Sampling error.** The sector volumes of 1955-1994 rest on 20 sampled sitting days per year. Redrawing the days of each year with replacement (1,000 draws; `data/crecb_days_boot.py`) and recomputing the volumes five years before the crossover gives a ratio of the two group means of 6.4 (95 per cent 4.4 to 9.0) for Japan and 5.6 (4.9 to 6.2) for Korea. The exact permutation p-value has a median of 0.007 and 0.006 and stays below 0.05 in every draw. Two Korean sectors whose window lies after 1994 (washing machines, telecom equipment) come from the full daily Record and keep their published values.

**Petitioners.** The Global Antidumping Database lists the domestic petitioners of each American antidumping case (Bown 2016; `data/crecb_petitioners.py`, `data/crecb_petitioners.csv`). Cases initiated in 1980-1999 against any country are mapped to the displaced sectors through their HS codes, and petitioner names are standardised. The sectors that drew a broad measure had on average 40.2 distinct petitioning firms, unions or associations (Japan, six sectors) and 52.8 (Korea, four sectors), against 2.4 and 0.0 in the sectors without one (exact one-sided permutation p = 0.005 and 0.011). Before each sector's first broad measure, however, almost no petitions are recorded: two in Japanese semiconductors and one in Korean steel, because the database begins in 1980. The count therefore measures an industry's propensity to seek protection, which is close to the outcome itself, not its voice before displacement. The main text does not use it.

**Strategic sectors against China.** An ex-ante list of strategic sectors is the ten priority areas of Made in China 2025, announced on 8 May 2015 (State Council 2015), three years before the measures of 2018 (`data/crec_strategic.py`). Coded strictly, with the sector's core product named in a priority area, three of the 17 displaced sectors qualify: telecom equipment, semiconductors and cars. Two of them drew a broad measure, against 2 of the other 14 (steel, aluminium; one-sided Fisher p = 0.12). Coded broadly, adding batteries, solar, computers, and steel and aluminium as new materials, 4 of 8 priority sectors drew one and none of the other 9 (p = 0.03). The result turns on steel and aluminium, which drew the Section 232 tariffs on grounds of national security.

## G.3 What legislators remember: America's own protection in complaints about challengers

**Search.** The govinfo full-text search of the daily Congressional Record (collection CREC), 1994-2025, selects granules that name Japan, Korea or China and a trade complaint (dumping, unfair trade, trade deficit, unfair competition, trade barriers, tariff or tariffs): 6,011 distinct granules. The API reports 6,013 because two 2025 granules are listed twice. Of these, 748 also contain a term that could recall America's own past protection: infant industry or industries; Alexander Hamilton with tariff, protection or manufactures; Henry Clay with tariff or the American System; "our own history" or "when we were" with tariff or protection (`data/amnesia_crec_tight.py`). The search matches within a whole granule, not a passage.

**Reading and coding.** Each granule was split at speaker lines. In all 275 granules where the challenger is named in the same speaker turn as the memory term, and in a random 50 of the other 473 (seed 2026), the passage around the term was read and coded. The codes record whether the speaker refers to America's own past protection or imitation, and for what purpose (`data/amnesia_crec_code.py`, `data/amnesia_crec_coded.csv`, with granule IDs, links and quotes). The reading was done by a language model (Claude) and can be checked against the quotes; most hits are false positives, such as Hamilton in constitutional debates or "infant industries" used of Japan's or China's own policy.

**Results.** 36 passages in 33 granules use America's own past; all 33 granules name the challenger in the same speech. In the random sample of the rest, none does (upper 95 per cent bound about 6 per cent). Thirty passages use the past to justify protection now, four to argue against protection, two for other purposes, and none to excuse or understand the challenger. By decade there are 18 passages in the 1990s, 15 in the 2000s, 2 in the 2010s and 1 in 2020-2025. Senator Ernest Hollings supplies 25 of the 36 passages, in 24 of the 33 granules. A typical passage reads: "Alexander Hamilton enunciated the competitive trade policy of the People's Republic of China in 1789" (Hollings, 19 September 2000, CREC-2000-09-19-pt1-PgS8667-7).

**Asymmetry and benchmark.** The same set A was searched for attacks on the challenger's practices in four groups of terms: subsidies; market protection; intellectual property and imitation (theft only near intellectual, technology or trade secret); industrial policy. 3,705 of the 6,011 granules (61.6 per cent) contain at least one, 3,127 after removing the memory hits, against 33 granules that recall America's own past: about 112 to 1, or 95 to 1 without the overlap. By group the ratio is about 77 to 1 for subsidies, 58 to 1 for imitation, 34 to 1 for market protection and 16 to 1 for industrial policy. As a benchmark, set B takes granules that name Canada, the European Union, Germany or France with the same trade complaints and name no challenger: 1,446 granules, of which 87 (6.0 per cent) carry a memory term and 677 (46.8 per cent) an attack term. In a random 30 of the 87 memory hits (seed 2026), none recalls America's own past (upper 95 per cent bound about 10 per cent). Recall is thus rare in both sets. The challengers stand out mainly by a higher share of attack terms (61.6 against 46.8 per cent), not by a different use of memory. Counts by year, queries and the coded benchmark: `data/amnesia_crec_asymmetry.py`, `data/amnesia_crec_asymmetry.csv`, `data/amnesia_crec_benchmark_coded.csv`.

**Limits.** The search covers only the daily Record since 1994. The bound Record before 1995 is searchable only by chamber-day, which makes co-occurrence meaningless (`data/amnesia_crec_counts.csv`). The British record could not be searched in this way.

# H. Further cases

We apply the rules of Sections B to D to eight further dyads, that is, pairs of challenger and incumbent. Code: `data/cases_fetch.py`, `data/cases_test.py` (output `data/cases_panel.txt`, `data/cases_breadth.csv`, `data/cases_crossovers.csv`, `data/cases_hazard.csv`, `data/cases_register_tested.csv`), `data/third_markets_1930s.py`, `data/hansard_japan.py`, `data/tests_sequence.py`.

## H.1 Data

We use world exports by reporter from UN Comtrade in three classifications. These are the Standard International Trade Classification (SITC) Rev. 1 (1962-1999), SITC Rev. 3 (1992-2009) and the Harmonized System (HS) at four digits (2008-2023). Taiwan reports only in HS. For SITC, we take its exports as the imports of all reporters from partner 490 ("Other Asia, nes"). We compare these with the same reporters' imports from the United States, and both are valued c.i.f., that is, including cost, insurance and freight. For Hong Kong we use exports minus re-exports, and re-exports by product are available only to 2016. For Japan against Britain we use CEPII TRADHIST v4. It gives total bilateral exports to 35 markets with values for both suppliers in every year 1924-1938, without Japan's colonies.

**Table H.1. Reach of displacement: share of American manufactured exports in groups the challenger had overtaken (challenger exports ≥ US exports and ≥ USD 50 million)**

| Challenger | Data | Selected years | Peak |
|---|---|---|---|
| Japan | SITC 1 | 0.31 (1977), 0.27 (1981), 0.35 (1987) | 0.48 (1995) |
| China | HS | 0.45 (2018) | 0.55 (2023) |
| Korea | SITC 1 / 3 | 0.024 (1977), 0.027 (1984), 0.024 (2002) | 0.054 (1988, SITC 1); 0.074 (2009, SITC 3) |
| Taiwan | SITC 1 / 3 / HS | 0.011 (1977), 0.031 (1986), 0.087 (2023) | 0.045 (1987, SITC 1); 0.095 (2005, SITC 3) |
| Vietnam | HS | 0.048 (2018), 0.064 (2023) | 0.064 (2023) |
| Mexico | HS | 0.066 (2023) | 0.083 (2022) |
| Malaysia | HS | 0.045 (2023) | 0.060 (2021) |
| Hong Kong | SITC 1 | 0.020 (1988) | 0.022 (1987) |
| Thailand | HS | 0.014 (2023) | 0.016 (2022) |
| Brazil | SITC 1 / HS | 0.007 (1984), 0.008 (2023) | 0.011 (2013) |

**Classification overlaps.** Fig. 3 of the paper splices SITC Revision 1 (to 1991), Revision 3 (1992-2007) and HS four-digit headings (from 2008). In the overlap years of SITC Revisions 1 and 3 (1992-1999) the two give similar shares for Korea and Taiwan, within 0.9 points. For Taiwan, HS gives 2.9 against 7.1 per cent in 2008 and 6.2 against 7.1 per cent in 2009. For China, HS gives lower shares than SITC Revision 3: 28.0 against 34.5 per cent in 2008 and 30.7 against 42.2 per cent in 2009 (`data/cases_breadth_overlap.py`). The HS share of 45 per cent in 2018 is therefore, if anything, low relative to the SITC series used for Japan.

## H.2 Register extension

The extension adds nineteen entries to the register (B-24 to B-42 in `data/broad_register.csv`). Each entry has its primary source:

- footwear orderly marketing agreement (OMA) with Taiwan, June 1977 (Proclamation 4510);
- colour-television OMA with Taiwan, 1979 (Proclamation 4634);
- steel voluntary restraint agreements (VRAs) with Brazil and Mexico, 1984 (Moore 1996, Table 2.8);
- machine-tool VRA with Taiwan, 1986 (Dinopoulos and Kreinin 1991);
- 100 per cent tariffs on Brazilian goods, October 1988 (Proclamation 5885);
- graduation of Hong Kong and Taiwan from the US Generalised System of Preferences (GSP), effective 1989 (Proclamation 5805);
- US-Vietnam textile agreement, May 2003 (FR Doc. 03-12314);
- quotas under the Multifibre Arrangement (MFA) and the Agreement on Textiles and Clothing (ATC) on Taiwan, Hong Kong, Thailand, Malaysia, Brazil and Mexico, in force 1994-2004 by Federal Register notices;
- end of Hong Kong's differential treatment, 2020 (executive order, EO 13936);
- tariffs under the International Emergency Economic Powers Act (IEEPA), 2025, on Mexico (EO 14194), all partners (EO 14257, 14326), Brazil (EO 14323) and Hong Kong (EO 14257).

The MFA and ATC quotas are excluded from the hazard analysis below. The first agreements with these partners are already entered as B-37 to B-42.

Six of the entries (B-37 to B-42) date the first comprehensive US cotton textile agreement with each economy. The dates come from Federal Register notices:

- Hong Kong, 35 categories, from 1 October 1963;
- Taiwan, 19 October 1963;
- Mexico, 2 June 1967;
- Brazil, 23 October 1970;
- Malaysia, 1 September 1970 (USITC Pub. 850, p. 50);
- Thailand, 16 March 1972.

The notes record earlier restraints on single categories, which score 3 on the reach score (IR). They cover Hong Kong from 3 March 1962, Taiwan from 23 June 1962 and Mexico from 10 August 1962. They cover Brazil from October 1963 and Malaysia from August 1966. A restraint on Thailand was requested in April 1971. The Multifibre Arrangement was concluded at Geneva on 20 December 1973. It entered into force on 1 January 1974 (Article 14(1); text reproduced in USITC Pub. 850, Appendix A).

In the next table, the phase column compares each instrument with the export crossover of the groups it covered. "Post" marks an instrument after the crossover, and "absorption" one before it.

**Table H.2. Broad instruments against the further cases and the crossover of the groups they covered**

| Instrument | Target | IR | Crossover of covered groups | Phase |
|---|---|---|---|---|
| Footwear OMA 1977 | Taiwan | 4 | 1970 | post |
| Colour-TV OMA 1979 | Taiwan | 4 | none | extension of instrument against Japan |
| Steel VRAs 1984 | Brazil | 4 | 1983 | post |
| Steel VRAs 1984 | Mexico | 4 | none | extension |
| Machine-tool VRA 1986 | Taiwan | 4 | none | extension of instrument against Japan |
| Section 301 tariffs 1988 | Brazil | 3 (narrow after second coding) | none | retaliation over patents |
| GSP graduation 1989 | Hong Kong, Taiwan | 4 (doubtful) | none (economy-wide) | rule-based |
| Cotton textile agreements 1963 | Hong Kong; Taiwan | 4 | 1965; 1971 | absorption (2 and 8 years) |
| Cotton textile agreements 1967-1972 | Mexico; Brazil; Malaysia; Thailand | 4 | none | restraint without displacement |
| Textile agreement 2003 | Vietnam | 4 | 2006 (apparel, SITC 84, all covered groups summed; groups 841 and 842 alone in 2002) | absorption (3 years) |
| End of differential treatment 2020 | Hong Kong | 5 | none | political |
| IEEPA tariffs 2025 | Mexico; Brazil; Hong Kong | 5 | none (economy-wide) | political |
| Reciprocal tariffs 2025 | all partners | 5 | none (economy-wide) | global, deficit-based |

## H.3 Hazard and control group

Most displaced groups in the further cases drew no targeted sectoral broad measure within ten years. We count the groups whose crossover does not fall in the first data year. For each set we report the share followed within ten years by such a measure. We leave out GSP graduation and politically motivated measures. The shares are:

- Taiwan, SITC 1: 1 of 24;
- Brazil, SITC 1: 4 of 9 (steel);
- Hong Kong, SITC 1: 0 of 9;
- Vietnam, SITC 3: 2 of 5 (apparel; the quota of 2003 came one year after the two groups crossed);
- Thailand, Malaysia, Mexico, Vietnam, Taiwan and Brazil in HS (2009-2023): 0 of 283.

A panel of 3,702 group series gives the start rates of these measures. Targeted sectoral broad measures begin at 0.06 per 100 group-years before the crossover and at 0.12 after it. With year × source effects and clustering by group, the rate ratio is 7.03 (95 per cent interval 3.45-14.33). Graduation from the GSP covered all groups at once. Including it therefore lowers the ratio to 1.34 (1.08-1.67). Antidumping and countervailing duty (AD/CVD) cases (1988-2015) rise from 0.97 to 1.98 per 100 group-years after the crossover. They do not rise once export size is held constant (rate ratio 1.29, 0.70-2.40). This matches the result for Japan, Korea and China (Table D.2). For broad measures, the ratio of 7.03 also falls once export size is held constant (0.99). Relative exports keep a positive coefficient, but it rests on the steel restraints of 1984 (Table D.4).

## H.4 Japan against Britain

The displacement milestone is 1932, in the import market of British India (HC Deb 4 July 1934: Japan 551.9, UK 541.9 million yards). We record seven responses (Table H.5) and checked all of them at Historic Hansard. Two came before the milestone: the economic mission of 1930 (IR 2) and the Indian differential duty of 1930 (IR 3). Five came from the milestone onwards, including all four with IR 4. We report them separately, and they do not enter the core count of 41 responses.

**Table H.3. Japan against Britain: exports to third markets relative to Britain (TRADHIST) and parliamentary attention (Hansard)**

| Year | All 35 markets | Seven Asian markets | Netherlands Indies | British India | Mentions of Japan per 100,000 words |
|---|---|---|---|---|---|
| 1924 | 0.23 | 0.42 | 0.68 | 0.13 | 2.9 |
| 1929 | 0.30 | 0.58 | 0.99 | 0.23 | 1.7 |
| 1930 | 0.29 | 0.67 | 1.14 | 0.24 | 8.5 |
| 1932 | 0.32 | 0.67 | 2.12 | 0.42 | 12.4 |
| 1933 | 0.30 | 0.67 | 3.17 | 0.34 | 102.1 |
| 1934 | 0.31 | 0.75 | 3.88 | 0.39 | 44.0 |
| 1936 | 0.33 | 0.86 | 3.39 | 0.44 | 29.4 |
| 1938 | 0.27 | 0.71 | 1.88 | 0.33 | 16.5 |

The best single break in log(1 + mentions) falls in 1932. Its Bayesian information criterion (BIC) is −11.2, against −0.1 without a break. Ceylon, a colony, adopted quotas in 1934. There the ratio of Japanese to British exports fell from 0.50 in 1934 to 0.28 in 1935.

**Table H.4. Cotton piece goods, Japan relative to Britain**

| Year | UK exports, million sq. yd (Robson 1957, p. 11) | UK exports, million linear yd (Robson, p. 333) | Japanese exports, million sq. yd (Sandberg 1974, Table 25, after Seki) | Japan / UK (square yards) |
|---|---|---|---|---|
| 1929 | 3,672 | 3,764.9 | 1,791 | 0.49 |
| 1931 | 1,716 | 1,790.2 | 1,414 | 0.82 |
| 1932 | n.a. | 2,302.7 | 2,032 | (0.88 against linear yards) |
| 1933 | 2,031 | 2,116.7 | 2,090 | 1.03 |
| 1935 | 1,949 | 2,013.4 | 2,725 | 1.40 |
| 1937 | 1,922 | 2,023.1 | 2,644 | 1.38 |
| 1938 | 1,387 | 1,448.0 | 2,181 | 1.57 |

Other sources confirm the rise of Japanese piece goods. Imports into British India, in million linear yards, were as follows (Robson, p. 10): 1929 UK 1,276 / Japan 521; 1931 356 / 336; 1935 489 / 526; 1937 323 / 337; 1938 258 / 441. By value, Japanese exports of piece goods were 3 per cent of British exports in 1913, 31 per cent in 1928 and 73 per cent in 1935 (League of Nations 1945, p. 111).

Tyszynski (1951), Tables III and IV (pp. 279-280), give values in £000. In textiles (group 12), British exports were 213,152 and Japanese exports 60,446 in 1929 (ratio 0.28). In 1937 they were 121,782 and 65,888 (ratio 0.54). In apparel (group 13), they were 27,053 and 9,379 in 1929 (0.35). In 1937 they were 12,889 and 12,921 (1.00). Japan's shares of the eleven-country totals (3.9 and 7.2 per cent) match Table VIII.

Under the export rule, the world crossover falls in 1933. India's 50 per cent duty of August 1932 therefore precedes the world crossover. It follows, however, the crossover in the Indian market (1932), the market it regulated. Data: `data/cotton_piece_goods_1913_1938.csv`, `data/tyszynski_1951_japan.csv`.

**Table H.5. Responses, Japan against Britain**

{{H5}}

## H.5 Narrative of the further cases

This section gives the full account summarised in Section 7.1 of the manuscript.

The core episodes all ended in broad resistance. We therefore test the argument on eight further pairs, chosen before looking at the responses. They are Japan against Britain in the 1930s; four economies that displaced American exports in a few sectors (Taiwan, Hong Kong, Brazil and Mexico); and three usually described as having absorbed technology without displacing anyone (Thailand, Malaysia and Vietnam). For the American pairs we add 19 entries to the register from the Statutes at Large and the Federal Register (US Statutes at Large; Federal Register; Moore 1996; Dinopoulos and Kreinin 1991), and re-run the crossover rule and the panel. Taiwan's exports are measured by the imports of all reporters from 'Other Asia, not elsewhere specified'. Hong Kong's exclude re-exports.

*Japan against Britain.* Britain defended the markets it lost, not the one it kept. Japanese cotton piece goods overtook British goods in the import market of British India in 1932 (552 against 542 million yards; Hansard, 4 July 1934). In 1933 Japan's world exports of piece goods passed Britain's, with 2,090 against 2,031 million square yards (Robson 1957; Sandberg 1974). By value, Japanese exports were still 73 per cent of British ones in 1935, because Japanese cloth was cheaper (League of Nations 1945). Displacement was regional. Across 35 third markets, Japan's total exports rose only from 23 to 33 per cent of Britain's between 1924 and 1936. In seven Asian markets they rose from 42 to 86 per cent over the same years, and in the Netherlands Indies Japan led from 1930 (Fouquin and Hugot 2016). The response was regional too. All four binding measures (IR 4) came from the milestone onwards. In August 1932 India raised its duty on non-British piece goods to 50 per cent, 'in consequence of the abnormal imports from Japan'. A 75 per cent duty followed in June 1933, an Indo-Japanese quota in January 1934 and colonial quotas on foreign cotton and rayon goods in May 1934. Before the milestone there were only an economic mission to the Far East and India's small preference of 1930, which also protected Indian mills against Lancashire. Mentions of Japan in British economic debates stayed between 1 and 10 per 100,000 words in 1920-1931. They reached 12 in 1932 and 102 in 1933, with a single break in 1932. The British home market, where Japan had not overtaken Britain, received no measure aimed at Japan.

*Newly industrialised economies.* Where displacement was sectoral, so were the measures. Taiwanese footwear overtook American exports in 1970 and met an orderly marketing agreement in 1977. Brazilian steel overtook American exports in 1983 and was included in the restraint agreements of 1984. Three measures do not follow displacement. The colour-television agreement of 1979 and the machine-tool restraint of 1986 extended measures aimed at Japan to Taiwan, and the steel agreements of 1984 extended them to Mexico, in groups where these suppliers had not overtaken American exports. The incumbent closed the route around its earlier measures. The 100 per cent tariffs on Brazilian goods of 1988, which retaliated against Brazil's refusal to patent pharmaceuticals, covered a short list of products and count as narrow (IR 3). Broad measures against the seven economies began 7.0 times as often after a group's crossover as before (95 per cent interval 3.5 to 14.3). But this ratio does not survive a control for export size (1.0). The gradient in relative exports rests on the steel restraints of 1984 (Table D.4). The estimates leave aside the end of tariff preferences for Hong Kong and Taiwan in 1989, an economy-wide but rule-based step. Displacement again was far from sufficient. For Brazil, a sectoral broad measure followed within ten years in 4 of 9 displaced groups, all of them steel. For Taiwan it followed in 1 of 24. For Hong Kong, outside the textile regime, it followed in none of 9.

*Negative controls.* Economies that displaced little met little. At their peak, the groups Thailand and Malaysia had overtaken accounted for 2 and 6 per cent of American manufactured exports. Apart from the quotas of the textile regime, no broad American measure was aimed at either. Vietnam and Mexico are harder cases. By 2023 Vietnam had overtaken American exports in 101 groups worth 6 per cent of American manufactured exports, and Mexico had reached 7 per cent. Neither drew a broad measure aimed at it before 2025. None of the 283 groups that Thailand, Malaysia, Mexico, Vietnam, Taiwan and Brazil overtook between 2009 and 2023 drew one within the period observed. In this period the WTO Agreement on Safeguards had outlawed the sectoral restraints of the earlier cases. The broad tariffs of 2025 on Mexico and Brazil were justified by migration, drugs and the prosecution of a former Brazilian president. The 'reciprocal' tariffs of April 2025 covered all trading partners and were justified by bilateral deficits (US Statutes at Large; Federal Register).

The further cases thus confirm the pattern. Sectoral displacement in Taiwan and Brazil drew sectoral measures, and marginal displacement in Thailand, Malaysia and Hong Kong outside textiles drew none. They add two points. Incumbents extend measures aimed at the main challenger to its followers before these displace them. And they also use broad tariffs for purposes that have nothing to do with displacement.

# I. Alignment, rivalry and the instruments available

Code: `data/geopolitics.py` (output `data/geopolitics.txt`, `data/geopolitics_instruments.csv`, `data/geopolitics_dyads.csv`). The mode of each instrument is in `data/geo_instrument_mode.csv`. We use three sources. The first is the Alliance Treaty Obligations and Provisions data (ATOP 5.1), dyad-years 1815-2018 (Leeds et al. 2002). The second is UN General Assembly ideal points 1946-2025, which place each state on a scale from all its votes (Bailey, Strezhnev and Voeten 2017; file of July 2025). The third is the Correlates of War National Material Capabilities v7, with the Composite Index of National Capability (CINC) for 1816-2022. We carry ATOP values forward after 2018 and CINC values after 2022. Taiwan has no UN votes after 1971, and Hong Kong is not a state in these data. Germany stands in for the European Union.

The first table below classes each broad measure as negotiated or unilateral. Negotiated measures are voluntary restraints, orderly marketing agreements and bilateral or multilateral arrangements. Unilateral measures are tariffs, statutes, listings and export controls.

**Table I.1. Form of targeted, trade-motivated broad US instruments by alliance and period** (register, instrument-target pairs; global, politically motivated and undated instruments excluded; B-12 mixed and excluded)

| Period | Defence pact with the US | Negotiated | Unilateral |
|---|---|---|---|
| before 1995 | yes (Japan, Korea, Taiwan to 1980, Brazil, Mexico, Thailand) | 32 | 1 (B-09) |
| before 1995 | no (China, Taiwan after 1980, Malaysia) | 8 | 3 |
| from 1995 | yes (Korea) | 1 (B-64) | 0 |
| from 1995 | no (China, Vietnam) | 4 (B-30, B-50, B-67, B-68) | 3 (B-20 to B-22) |

**Table I.2. Trade-motivated US measures against economies without a defence pact, before 1995** (`data/nonallied_measures_pre1995.csv`)

| Target | Start | Instrument | Form | Source |
|---|---|---|---|---|
| China | 1979 | global import quota (3 years, 2 million gross) | unilateral | Presidential memorandum of 8 Feb 1979, 44 FR 8861 (12 Feb 1979); Proclamation 4640 of 23 F |
| China | 1987 | orderly marketing agreement (quantitative limits, export certificates) | negotiated | USITC TA-406-11 affirmative (5 Jun 1987); presidential decision 5 Aug 1987; OMA signed 28  |
| China | 1979 | unilateral import quotas | unilateral | CITA directive of 5 Jun 1979, 44 FR 32433 (6 Jun 1979) |
| China | 1980 | bilateral textile agreement (specific limits plus consultation mechanism) | negotiated | CITA notice of 17 Sep 1980, 45 FR 62175 (18 Sep 1980) |
| China | 1983 | unilateral import restraints | unilateral | CITA notice of 14 Jan 1983, 48 FR 2164 (18 Jan 1983); prior warning notice 47 FR 57748 (28 |
| China | 1983 | bilateral textile agreement | negotiated | CITA notice, 48 FR 37684-37685 (19 Aug 1983) |
| China | 1988 | bilateral textile agreement | negotiated | CITA notices 53 FR 55 (4 Jan 1988; 1988 limits), 53 FR 6684 (2 Mar 1988; exchange of notes |
| China | 1994 | unilateral import limits with permanent denial of overshipments | unilateral | CITA directive of 5 Jan 1994, 59 FR 1385-1387 (10 Jan 1994), FR Doc 94-571 |
| China | 1994 | bilateral textile agreement (MOU) | negotiated | CITA notice of 24 Jan 1994, 59 FR (27 Jan 1994), FR Doc 94-1861 |
| USSR | 1988 | bilateral textile agreement | negotiated | CITA notice of 29 Dec 1987, 53 FR 61-62 (4 Jan 1988) |
| East Germany | 1985 | voluntary restraint arrangement (export ceilings) | negotiated | Commerce termination notice, 50 FR 31213-31214 (1 Aug 1985); S. Rept. 101-206 (1989) for p |
| Poland | 1985 | voluntary restraint arrangement (export ceilings) | negotiated | Commerce notices, 50 FR 35283-35284 (30 Aug 1985, wire nails) and 50 FR 36908-36909 (10 Se |
| Yugoslavia | 1986 | voluntary restraint arrangement (export ceilings) | negotiated | Commerce termination notice, 51 FR 4204-4205 (3 Feb 1986); S. Rept. 101-206 |
| South Africa | 1985 | voluntary restraint arrangement (export ceilings) | negotiated | Commerce notice, 50 FR 25615 (20 Jun 1985) (Arrangement Concerning Trade in Certain Steel  |
| Finland; Austria; Hungary; Czechoslovakia; Romania; China | 1985 | voluntary restraint arrangements (export ceilings) | negotiated | S. Rept. 101-206 (1989): VRAs with the EC and 19 countries, no list given |

Of the 15 rows, 11 are negotiated and 4 unilateral. The clothespin quota of 1979 was global, and the grouped row of steel agreements (1985) is not verified item by item. Without these two, 10 of 13 measures aimed at non-allies were negotiated. The political measures (Jackson-Vanik, COCOM, the South African steel ban of 1986) were all unilateral and are left out.

**Table I.3. State of the dyad in the milestone years**

| Dyad | Capability ratio (CINC, challenger/incumbent) | UN ideal-point distance | Defence pact |
|---|---|---|---|
| Germany-Britain (1870-1900) | 0.44-0.79 | n.a. | no |
| Japan-Britain (1932) | 0.59 | n.a. | no |
| Japan-United States (1969-1986) | 0.26-0.40 | 1.1-1.5 | yes |
| Korea-United States (1992, 1999) | 0.15-0.16 | 2.0-2.4 | yes |
| China-United States (2008-2023) | 1.3-1.9 | 3.2-3.5 | no |

Among the core responses, no broad measure comes before displacement. The export controls of October 2022 (IR 5) came three months after China first showed a 7 nm capability and would precede the milestone if it were dated by the mass-market phone of 2023. They fall in the one dyad in which the challenger's composite capabilities exceeded the incumbent's (1.9). In that dyad the UN distance was also the largest (3.5). CINC weights population, energy and steel. It therefore appears to overstate China's military weight relative to spending-based measures.

Distance in UN votes varies widely among the further cases. Mean UN distance to the United States, 2009-2023, was: Japan 1.73, Korea 1.64, Mexico 2.53, Brazil 2.74, Thailand 2.90, Malaysia 3.12, China 3.30, Vietnam 3.40. Mexico, an ally, and Vietnam, not an ally, both displaced the United States in many HS groups. Neither drew a targeted broad measure before 2025.

**Table I.4. Rules on the instruments available to the incumbent (WTO legal texts and accession records)**

| Date | Rule | Effect on the instruments |
|---|---|---|
| 1947 | GATT: Article VI (antidumping, countervailing duties), Article XIX (safeguards) | product remedies and safeguards legal; quantity limits only as exceptions |
| 1961-1962 | Short-Term and Long-Term Arrangements on cotton textiles | negotiated quotas on low-wage suppliers before displacement |
| 1 Jan 1974-1994 | Multifibre Arrangement (bilateral quotas, outside non-discrimination) | same, for all fibres |
| 1 Jan 1995 | WTO; Agreement on Safeguards, Article 11.1(b): no voluntary export restraints or orderly marketing arrangements | negotiated sectoral restraints outlawed; sectoral responses become AD/CVD and global safeguards |
| 1 Jan 1995 | TRIPS, TRIMs, Agreement on Subsidies | rules constrain the challenger's industrial policy (Wade 2003) |
| 1995-1 Jan 2005 | Agreement on Textiles and Clothing | MFA quotas phased out; ended 1 Jan 2005 |
| 11 Dec 2001 | China joins WTO (Chinese Taipei 1 Jan 2002) | China and Taiwan under WTO rules on safeguards |
| 11 Jan 2007 | Viet Nam joins WTO | US quotas on Vietnamese textiles and apparel eliminated with effect from 11 Jan 2007 (FR Doc. 07-65) |

Sources: WTO, Agreement on Safeguards (legal text 25-safeg.pdf); WTO, "Textiles: back in the mainstream" (texintro_e.htm); WTO, completed accessions (completeacc_e.htm); WTO, Viet Nam accession page. The Multifibre Arrangement (MFA) was concluded at Geneva on 20 December 1973 and entered into force on 1 January 1974 (Article 14(1)). Its Article 2(2)-(4) applied from 1 April 1974 (Article 14(2)). The text is as reproduced in USITC Pub. 850, Appendix A.

# J. Multilateral finance: IMF conditions, aid and the Security Council

This section tests whether alignment with the United States shaped IMF conditions and American aid. Code: `data/conditionality.py` (output `data/conditionality.txt`, `data/conditionality_challengers.csv`). The data come from two sets of replication files. The first are those of Stubbs, Reinsberg, Kentikelenis and King (2020; Harvard Dataverse doi:10.7910/DVN/YSZ79K), with country-years 1989-2014. It records binding IMF conditions, temporary Security Council membership and voting similarity with the United States. Binding conditions are quantitative and structural performance criteria plus prior actions, which a country must take before the IMF approves a programme. They are coded by policy area as in Kentikelenis, Stubbs and King (2016). The second are those of Stubbs, Kentikelenis and King (2016; doi:10.7910/DVN/TE8TXZ). They cover US commitments of official development assistance (ODA) in 1980-2011, as reported to the OECD Development Assistance Committee (DAC). It includes the Security Council data of Dreher, Sturm and Vreeland. We treat programme years without coded conditions as missing (for example Thailand 1997-2000).

**Table J.1. Binding IMF conditions per programme year** (Poisson, year effects, errors clustered by country; 1,173 programme years, 116 countries)

| Outcome (mean) | Security Council seat | Voting similarity with the US (0-1) | Same, with country effects: seat / similarity |
|---|---|---|---|
| All binding conditions (26.0) | 1.00 (p = 0.98) | 1.83 (p = 0.009) | 1.00 / 0.59 (p = 0.97 / 0.20) |
| External sector (2.8) | 1.08 (p = 0.67) | 2.05 (p = 0.12) | 1.13 / 1.05 |
| Financial sector (6.3) | 0.76 (p = 0.009) | 1.61 (p = 0.23) | 0.85 / 0.58 |

Rate ratios. Controls: log GDP per head, growth, trade openness. Programme participation (logit, 4,001 country-years): similarity +3.14 (p = 0.001), seat +0.27 (p = 0.17). US aid commitments, log(1 + USD million), with country and year effects (3,257 country-years): seat −0.02 (p = 0.82), similarity +1.07 (p = 0.045), defence pact −0.58 (p = 0.43). A Council seat does not raise American aid commitments once country and year effects are held constant. This result differs from the finding of Kuziemko and Werker (2006).

The challengers of this paper faced more binding conditions on the external sector than other programme countries, though not more conditions overall. The challengers with coded conditions are Mexico, Korea, Brazil and Vietnam. Thailand has no coded conditions, and Malaysia and China had no programmes. These challengers had 0.99 times as many binding conditions as other programme countries. On the external sector they had 2.16 times as many (p = 0.009). Their programmes followed debt or financial crises. The programme years with coded conditions are Mexico 1989-1992, 1995-1996 and 1999-2000, Korea 1998-2000, Brazil 1999 and 2001-2004, and Vietnam 1994-1996 and 2001-2002. In those years the groups they had overtaken held at most 2.3 per cent of American manufactured exports (Korea, 1999). Only Mexico's flexible credit lines of 2009-2014 coincided with a higher share, of 1.3 to 4.9 per cent. These credit lines carried no coded conditions.

# K. Threats to validity and open items

1. **Second coder.** One human coder has assigned every reach score (IR). The blind second coding of Section A.4 uses four language models, not an independent human coder. For the register of broad measures, agreement (alpha 0.76, and 0.72 in the second round) is below the conventional threshold of 0.80.
2. **Milestone sources.** Some displacement milestones were redated, and some rest on indirect evidence. After checking, we redated four: German beet sugar from 1880 to 1886 (House of Commons 1888, Table III), Japanese semiconductors from 1987 to 1986, Chinese solar PV from 2012 to 2008 and Korean shipbuilding from 2000 to 1999. No response changes phase. A fifth redating moved advanced chips from 2023 (the Huawei Mate 60 Pro) to 2022 (the first evidence of SMIC's 7 nm technology). It moves the speech of September 2022 and the export controls of October 2022 into the milestone year; the tests with the 2023 date are reported in Section C.2. The Korean shipbuilding date rests on order statistics reported in the press (The Japan Times 2002), and Japan regained the lead in 2001. For Chinese telecom equipment (2012), total revenue is a near tie that turns on exchange rates. The sugar milestone measures imports by country of origin; it does not distinguish beet from cane sugar. The German dye share around 1870 is taken from Murmann and Homburg (2001, p. 183). The Japanese colour-television milestone (1970) is a market share of about 30 per cent, which falls short of a lead (TC Publication 367). Each milestone now carries a grade of evidence (Section B), and the timing tests hold without the six of grade C. A blind re-dating by a second human researcher remains open; the models' blind re-dating is a first check.
3. **Register rule.** The register of broad measures includes Section 201 safeguards only if they ended in quantity limits or orderly marketing agreements. It therefore leaves out the China-specific Section 421 tyre safeguard of 2009 and the textile safeguards of 2005. Counting them changes the congressional sector test little (G.1). For several Section 201 actions, the target countries come from secondary literature.
4. **Crossover rule.** The export crossover uses world exports, which understate displacement in the American home market. Groups of the Standard International Trade Classification (SITC) do not always measure the contested product (DRAM, integrated circuits). We match antidumping (AD) and countervailing duty (CVD) cases to SITC groups through HS 1988/92 concordances. Employment is allocated by tariff lines, not by values.
5. **Title filter.** We identify economic debates by their title. The filter therefore misses debates on economic matters under other titles, for example within question time. In the daily Congressional Record it captures only 19 per cent of the granules (single speeches, debates or insertions) in which China appears near a competition term (G.1).
6. **Congressional sample.** Before 1995 we use only a sample of 20 sitting days per year of the bound Record (1955-1994). Its text contains OCR errors (G.2).
7. **Political weight in Britain.** The Hansard measure of voice has no independent check yet. Census employment by sector (1881-1911) would provide one, but it is not yet available. The number of debates on a sector stands in for political weight.
8. **Further cases.** Two further cases rest on imperfect trade data. We measure Taiwan's exports from partner imports, which include small amounts from other territories under the same Comtrade code. For Japan against Britain, the bilateral trade data measure total exports and do not isolate cotton goods. The British and Japanese series for piece goods are also not fully comparable, because in some years one series uses square yards and the other linear yards.
9. **Register sweep and textile exclusion.** The sweep of D.2 read a sample of the Federal Register before 1994, not every issue. The panel for Japan and Korea leaves out textile groups; this choice was made after the sweep had added the textile agreements. With them, the crossover indicator is no longer significant, and the gradient keeps its size but, as in the main panel, not its significance under the wild bootstrap (Table D.6). All results were rerun after the sweep from freshly downloaded Comtrade data (27 November 2026); the rebuilt panel reproduces the stored one exactly.
10. **Few decisions.** The 21 starts in the American panel come from eight measures. Under a wild score bootstrap suited to few clusters, only the raw contrast at the crossover is significant (Table D.6).
11. **European register.** The register is built from the titles of acts and from arrangements reported by GATT and Hansard, and three broad entries cannot be dated. The measure inside the Community market covers the EC-12 as a whole, not the national markets the quotas protected (Section M.8).

# L. Convergence after displacement

![Figure L.1. Total factor productivity relative to the United States (PWT 11.0, ctfp), 1954-2023.](figures/fig2_tfp.pdf){width=90%}

The two completed East Asian cases peaked between 0.70 and 0.80 of the American level and then stalled or fell back of total factor productivity (TFP) after the escalation phase. TFP is output per unit of combined inputs; the figure uses the Penn World Table (PWT) measure at current purchasing power parities (ctfp). Japan peaked at 0.80 of the American level in 1991 and fell back to 0.64 by 2023. Korea peaked at 0.71 in 2002 and has stayed between 0.62 and 0.70 since 2010. Germany has been at or above the American level for most years since 2000. Part of its rise in the early 1990s reflects unification. China reached 0.47 in 2023, after a pause at about 0.40 to 0.42 between 2007 and 2015 (`data/ds3_tfp.csv`).

This pattern is descriptive. Domestic explanations remain strong (Acemoglu, Aghion and Zilibotti 2006; Eichengreen, Park and Shin 2012). In a sample of this size, regression to the mean could produce the same observations (Pritchett and Summers 2014). China's pause began at a much lower level. It therefore appears to reflect domestic misallocation, and an approach to the frontier seems an unlikely cause.


# M. A second incumbent: the European Community

**M.1 Register.** The register lists measures of the European Community and of its member states against Japan, Korea and China (`data/eu_register.csv`). Candidate acts come from a sweep of the Official Journal through the Publications Office's Cellar database: all 974 acts from 1960 to 2022 whose English title names Japan, Korea or China together with surveillance, quotas, restraint, safeguards or protective measures (`data/eu_cellar_fetch.py`, `data/eu_cellar_acts.csv`). Anti-dumping and countervailing acts are left out, as are the periodic re-establishments of customs duties after preferential ceilings were reached, which are rule-based. The texts of the selected acts were read in full (`data/eu_cellar_text.py`). Arrangements not published in the Official Journal come from the GATT review of the Community's trade policy (GATT 1991a, Table IV.6; GATT 1991b), a GATT Council record (GATT 1992) and answers in the House of Commons. Scores follow Table A.1. Community surveillance alone scores 2. A restraint scores 4 only where a quantity ceiling or a binding limit is documented; moderation without a documented ceiling scores 2. National quotas authorised under Community law count as measures of the incumbent, with their scope recorded.

**Table M.1. Register of Community and national measures**

| ID | Year | Target | Measure | Form | Scope | IR | SITC Rev. 1 | Source |
|---|---|---|---|---|---|---|---|---|
| E-01 | 1977 | JP | Quota on Japanese motorcycles of 380 cc or more imported into Italy: 18,000 units in 1977 (linked to the dispute on Japanese imports of ski boots) | unilateral | national (Italy) | 4 | 732 | OJ L 188 28.7.1977 p. 11 (CELEX 31977R1692) |
| E-02 | 1977 | JP | Community quantitative limits on certain Japanese textile products under the EEC-Japan agreement on trade in textiles | negotiated | Community | 4 | 65;84 | OJ L 248 29.9.1977 p. 1 (CELEX 31977R2127) |
| E-03 | 1983 | JP | Japanese restraint of exports of video tape recorders to the Community for three years; 1983 ceiling 4.55 million units including kits, with an export floor price | negotiated | Community | 4 | 891 | HC Deb 4 March 1983 vol 38 cc255-6W; OJ L 371 30.12.1982 (CELEX 31982R3545); OJ L 77 23.3.1983 (CELEX 31983R0653) |
| E-04 | 1991 | JP | EC-Japan arrangement on cars and light vans: Commission and MITI agree annual export forecasts to the Community and to restricted national markets until 31 December 1999 | negotiated | Community | 4 | 732 | HC Deb 20 April 1993 vol 223 c74W; HC Deb 27 January 1992 vol 202 c433W; HC Deb 16 November 1998 vol 319 cc427-8W; GATT/1505 (4 April 1991) |
| E-05 | undated | JP | National limits on Japanese cars: Italy 2,500 and Spain 1,000 units a year under bilateral quotas, France 3 per cent of registrations, UK industry-to-industry understanding | unilateral | national (IT; ES; FR; UK) | 4 | 732 | GATT/1505 (4 April 1991) p. 12; GATT C/RM/S/10B (18 March 1991) Table IV.6; HC Deb 20 May 1981 vol 5 cc278-9; HC Deb 29 June 1983 (manufactured goods: UK 11 per cent ceiling) |
| E-06 | undated | JP | Voluntary restraint arrangement on Japanese machine tools (machining centres, NC lathes, planing and gear-cutting machines) with Community surveillance; extended in 1992 | negotiated | Community | 4 | 715 | GATT C/RM/S/10B (18 March 1991) Table IV.6; GATT C/RM/M/23 (12 May 1992) para. 134; OJ L 54 28.2.1981 (CELEX 31981R0536) |
| E-07 | undated | JP | Japanese steel exports to the Community under export cartels | negotiated | Community | 4 | 67 | GATT C/RM/S/10B (18 March 1991) Table IV.6 |
| E-08 | 1976 | KR | Community quantitative limits and Korean voluntary restraint on certain textile products under the EEC-Korea agreement on trade in textiles | negotiated | Community | 4 | 65;84 | OJ L 282 13.10.1976 p. 1 (CELEX 31976R2474) |
| E-09 | 1988 | KR;TW | Import authorisations up to quantitative ceilings for footwear from South Korea and Taiwan imported into Italy, March 1988 to June 1990 (South Korea 9.3 million pairs in 1988) | unilateral | national (Italy) | 4 | 851 | OJ L 54 1.3.1988 p. 59 (CELEX 31988R0561) |
| E-10 | 1988 | KR;TW | Import authorisations up to quantitative ceilings for footwear from South Korea and Taiwan imported into France | unilateral | national (France) | 4 | 851 | OJ L 166 1.7.1988 p. 6 (CELEX 31988R1857) |
| E-11 | 1980 | CN | Quantitative limits on certain textile products from the People's Republic of China under the EEC-China textile agreement (first implementing act) | negotiated | national (UK) within Community regime | 4 | 65;84 | OJ L 69 15.3.1980 (CELEX 31980R0633) |
| E-12 | 1994 | CN | Community quantitative quotas on gloves, footwear, porcelain and ceramic tableware, glassware, radio receivers and toys from China | unilateral | Community | 4 | 841;851;666;665;724;894 | OJ L 67 10.3.1994 p. 89 (CELEX 31994R0519) |
| E-13 | 2005 | CN | Memorandum of understanding on quantitative limits for ten categories of Chinese textiles and clothing | negotiated | Community | 4 | 65;84 | OJ C 170 9.7.2005 p. 9 (CELEX 52005XC0709(02)) |
| E-14 | 1983 | JP | Negotiated restriction on exports of Japanese fork-lift trucks | negotiated | Community | 3 | 719 | HC Deb 29 June 1983 (Parkinson); OJ L 77 23.3.1983 (CELEX 31983R0653) |
| E-15 | 1981 | JP | Community surveillance of Japanese cars, colour television sets and tubes and machine tools; Council calls for Japanese moderation of car exports | unilateral | Community | 2 | 732;724;729;715 | OJ L 54 28.2.1981 (CELEX 31981R0535 to 0537); HC Deb 20 May 1981 vol 5 cc278-9 |
| E-16 | 1986 | KR | Community surveillance of Korean video tape recorders (export moderation by mid-1990) | negotiated | Community | 2 | 891 | OJ L 29 4.2.1986 (CELEX 31986R0235); GATT C/RM/S/10B Table IV.6 |

**M.2 Data.** The incumbent's exports are the exports of the twelve members to the world minus their exports to each other, SITC Revision 1, 1962-1999 (UN Comtrade; `data/eu_comtrade_fetch.py`). The EC-12 is held fixed over the period. Crossovers follow the American rule (`data/eu_population.py`, `data/eu_crossovers.csv`): Japan overtakes the EC-12 in 19 groups, Korea in 3 and China in 14 by 1999. Imports into the Community are the challenger's reported exports to the twelve members (`data/eu_comtrade_imports_fetch.py`); for China they begin in 1984.

**M.3 Tests** (`data/eu_tests.py`, `data/eu_tests.txt`, `data/eu_pairs.csv`). Outside textiles, the six dated broad measures form ten pairs of measure and product group:

| ID | Target | SITC group | Start | World crossover | Change in log imports into the EC, four years before |
|---|---|---|---|---|---|
| E-12 | CN | 665 | 1994 | none | 0.92 |
| E-12 | CN | 666 | 1994 | 1998 | 1.37 |
| E-12 | CN | 724 | 1994 | none | 2.65 |
| E-12 | CN | 851 | 1994 | 1993 | 1.28 |
| E-12 | CN | 894 | 1994 | 1991 | 1.79 |
| E-01 | JP | 732 | 1977 | 1980 | 1.07 |
| E-04 | JP | 732 | 1991 | 1980 | 0.37 |
| E-03 | JP | 891 | 1983 | 1968 | 0.97 |
| E-09 | KR | 851 | 1988 | none | 1.40 |
| E-10 | KR | 851 | 1988 | none | 1.40 |

Four pairs come after the crossover, two before (Italian motorcycle quota, 1977, before Japan overtook the EC-12 in road vehicles as a whole; Chinese porcelain, 1994), and in four the challenger never overtook the EC-12 (Korean footwear, Chinese glassware and radios). Imports into the Community rose in all ten. In a panel of 248 group series (Japan and Korea 1962-1999, China 1984-1999, textiles excluded), the raw start rate is 0.07 per 100 group-years before the crossover and 0.61 after (5 and 3 starts). With few starts, only the gradient approaches significance: at given exports and imports into the EC, a doubling of the export ratio goes with a start rate 41 per cent higher (wild bootstrap one-sided p = 0.054, 26 divisions); the level of imports into the EC gives p = 0.10 and their four-year change p = 0.84. At the level of measures, the mean log export ratio of the covered groups in the start year is 0.29, against −0.35 in shifted years (p = 0.001); the four-year import change is 1.14 against 0.70 (p = 0.13).

**M.4 One test for both incumbents** (`data/pooled_tests.py`, `data/pooled_tests.txt`). The measure-level placebo is pooled over the 12 American measure-target units against Japan and Korea (Section D) and the 6 European ones. For each unit we take the value in the start year minus its mean over the shifted years, so that the two export bases do not drive the result; the start years of all units are shifted together, 10,000 draws.

| Units | Log export ratio: mean difference | p | Four-year change in log imports: mean difference | p |
|---|---|---|---|---|
| United States (12) | +0.41 | 0.009 | +0.10 | 0.22 |
| European Community (6) | +0.63 | 0.001 | +0.43 | 0.13 |
| Pooled (18) | +0.48 | 0.0005 | +0.21 | 0.085 |

One-sided placebo p. The register pairs give the same picture: in both registers together, 35 pairs come after the world-market crossover and 10 before it (one-sided binomial p = 0.0001); 14 cannot be dated or never crossed.

*Stated legal ground.* Each unit carries the legal ground stated in the act or the register (`data/register_ground.csv`): a finding of import injury (Section 201, Regulation 288/82 Article 15; nine units), no formal finding (negotiated restraints and the quotas of Regulation 519/94; five), unfair trade (the trigger prices and the semiconductor agreement; two), retaliation (the Italian motorcycle quota, linked to a dispute on ski boots; one) and national security (the machine-tool restraint after a Section 232 petition; one). For the injury cases the export ratio at the start exceeds its shifted mean by 0.66 (p = 0.0006). For all other grounds together the difference is 0.30 (p = 0.058). Measures taken without an injury finding thus also tend to come in years of high relative position, but the evidence is weaker.

**M.5 Displacement inside the Community market** (`data/eu_intra.py`, `data/eu_intra.txt`). A second measure compares the challenger's exports to the EC-12 with the members' exports to each other in the same group. By this measure the challengers stayed far behind: the median ratio is 0.005, and only 3 of the 248 groups cross, among them video recorders (SITC 891), where Japan passed the members' sales to each other in 1980, three years before the restraint of 1983. None of the other nine pairs crosses. The ratio was higher at the start than four years earlier in nine of ten pairs, and at the level of measures it was clearly above its level in shifted years (mean log ratio −1.85 against −2.64, p = 0.002). In the panel, a doubling of this ratio goes with a start rate 35 per cent higher (wild bootstrap one-sided p = 0.073). With both ratios in the model, neither is significant (p = 0.38 and 0.17); with eight starts the two cannot be told apart. The European measures thus came as the challengers gained on the members inside the Community, long before parity.

**M.6 Membership by year** (`data/eu_membership.py`, `data/eu_membership.txt`). Here the incumbent is the Community of each year: the six founders to 1972, nine members from 1973, ten from 1981 and twelve from 1986. Its exports are the extra-Community exports of these members, and import pressure is the challenger's exports to them. The results barely change: the gradient is 41 per cent per doubling (p = 0.052), the measure-level placebo gives p = 0.001 for the export ratio and p = 0.16 for the import change.

**M.7 The rule of 1993** (`data/eu_rule1993.py`, `data/eu_rule1993.txt`). Until 1992 member states could keep national quantitative restrictions and, under Article 115 of the EEC Treaty, stop indirect imports through other members. Regulation (EC) No 519/94 removed the remaining national quotas on imports from state-trading countries to complete the internal market of 1 January 1993, and replaced some of them by Community quotas (recitals; OJ L 67, 10.3.1994, p. 89). Among the 974 acts of the Cellar sweep, 87 legal acts from 1958 to 1992 name a member-state market, 24 of them outside textiles; the last is of 12 November 1992 (Regulation 3295/92). From 1993 to 2010 there are none, while acts setting or administering Community quotas rise from 20 in 1958-1992 to 96. The only later broad measure outside textiles, the quotas of Regulation 519/94 on six Chinese products, came when China's export ratio in the covered groups stood 0.81 log points above its shifted mean, and when import growth did not (−0.16). The national response to import surges thus ends with the rules that allowed it. With one later measure, this is a consistency check, not a test.

**M.8 Limits.** The register covers Community acts by their titles and arrangements reported by GATT and Hansard; informal arrangements that left no trace in these sources are missing. Three broad entries cannot be dated (national car quotas, machine tools, steel). The measures inside the Community market use the EC-12 as a whole and do not separate the national markets that the quotas protected. The classification of acts in M.7 rests on their titles.

# References

Acemoglu, D., Aghion, P. and Zilibotti, F. (2006) 'Distance to frontier, selection, and economic growth', *Journal of the European Economic Association*, 4(1), pp. 37-74.

Adams, W. (1979) 'Import restraints and industrial performance: the dilemma of protectionism', *Michigan Yearbook of International Legal Studies* (now *Michigan Journal of International Law*), 1(1), pp. 34-52.

Andrews, D. W. K. (1993) 'Tests for parameter instability and structural change with unknown change point', *Econometrica*, 61(4), pp. 821-856.

Bailey, M. A., Strezhnev, A. and Voeten, E. (2017) 'Estimating dynamic state preferences from United Nations voting data', *Journal of Conflict Resolution*, 61(2), pp. 430-456.

Ballinger, R. A. (1978) *A History of Sugar Marketing Through 1974*. Agricultural Economic Report No. 382. Washington, DC: US Department of Agriculture, Economics, Statistics, and Cooperatives Service, March.

Berry, S., Levinsohn, J. and Pakes, A. (1999) 'Voluntary export restraints on automobiles: evaluating a trade policy', *American Economic Review*, 89(3), pp. 400-431.

Bolt, J. and van Zanden, J. L. (2024) 'Maddison-style estimates of the evolution of the world economy: a new 2023 update', *Journal of Economic Surveys*, 39(2), pp. 631-671. Data: Maddison Project Database 2023, DataverseNL, doi:10.34894/INZBF2.

Bown, C. P. (2016) *Temporary Trade Barriers Database*. World Bank Data Catalog, dataset 0039583.

Bown, C. P. and Crowley, M. A. (2013a) 'Import protection, business cycles, and exchange rates: evidence from the Great Recession', *Journal of International Economics*, 90(1), pp. 50-64.

Bush, G. H. W. (1990) 'Statement on United States action against foreign trade barriers', 26 May 1989, in *Public Papers of the Presidents of the United States: George Bush, 1989*, Book I. Washington, DC: Office of the Federal Register, pp. 607-608.

Chamberlain, J. (1903) *Imperial Union and Tariff Reform: Speeches Delivered from May 15 to Nov. 4, 1903*. London: Grant Richards.

Conlon, M. (2010) *The History of U.S. Cotton in Japan*. GAIN Report JA0503. Tokyo: USDA Foreign Agricultural Service, Agricultural Trade Office Tokyo, 12 April. Available at: https://www.usdajapan.org/wpusda/wp-content/uploads/2016/04/The-History-of-U.S.-Cotton-in-Japan-_Tokyo-ATO_Japan_4-12-2010.pdf (Accessed: 25 November 2026).

Crafts, N. F. R. (1989) 'Revealed comparative advantage in manufacturing, 1899-1950', *Journal of European Economic History*, 18(1), pp. 127-137.

Defense Science Board (1987) *Report of the Defense Science Board Task Force on Defense Semiconductor Dependency*. Washington, DC: Office of the Under Secretary of Defense for Acquisition, February. DTIC ADA178284.

Dinopoulos, E. and Kreinin, M. E. (1991) 'The U.S. VER on machine tools: causes and effects', in R. E. Baldwin (ed.) *Empirical Studies of Commercial Policy*. Chicago: University of Chicago Press, pp. 113-134.

Eichengreen, B., Park, D. and Shin, K. (2012) 'When fast-growing economies slow down: international evidence and implications for China', *Asian Economic Papers*, 11(1), pp. 42-87.

Ericsson (2013) *Annual Report 2012*. Stockholm: Telefonaktiebolaget LM Ericsson.

European Commission (2013) 'EU imposes provisional anti-dumping duties on Chinese solar panels', MEMO/13/497, 4 June. Available at: https://ec.europa.eu/commission/presscorner/detail/en/MEMO_13_497 (Accessed: 25 November 2026).

European Commission (2024) 'EU imposes duties on unfairly subsidised electric vehicles from China while discussions on price undertakings continue', IP/24/5589, 29 October. Available at: https://ec.europa.eu/commission/presscorner/detail/en/ip_24_5589 (Accessed: 25 November 2026).

European Commission and High Representative (2019) *EU-China -- A Strategic Outlook*, JOIN(2019) 5 final, Strasbourg, 12 March.

Flamm, K. (1996) *Mismanaged Trade? Strategic Policy and the Semiconductor Industry*. Washington, DC: Brookings Institution Press.

Fouquin, M. and Hugot, J. (2016) *Two Centuries of Bilateral Trade and Gravity Data: 1827-2014*. CEPII Working Paper No. 2016-14. Paris: CEPII.

Frankel, J. (2015) 'The Plaza Accord, 30 years later', NBER Working Paper 21813. Cambridge, MA: National Bureau of Economic Research.

FRUS (1987) *Foreign Relations of the United States, 1955-1957, Vol. IX: Foreign Economic Policy; Foreign Information Program*. Washington, DC: Government Printing Office. Docs. 33, 60 and 99. Available at: https://history.state.gov/historicaldocuments/frus1955-57v09 (Accessed: 1 December 2026).

FRUS (2013) *Foreign Relations of the United States, 1977-1980, Vol. III: Foreign Economic Policy*. Washington, DC: Government Printing Office. Doc. 63: memorandum from Secretary of the Treasury Blumenthal to President Carter, 29 September 1977. Available at: https://history.state.gov/historicaldocuments/frus1977-80v03/d63 (Accessed: 1 December 2026).

Funabashi, Y. (1988) *Managing the Dollar: From the Plaza to the Louvre*. Washington, DC: Institute for International Economics.

Gao, Z. and Tisdell, C. (2004) 'Television production: its changing global location, the product cycle and China', Working Papers on Economic Theory, Applications and Issues No. 26. Brisbane: The University of Queensland, January.

GATT (1991a) *Trade Policy Review: European Communities. Report by the Secretariat, Volume B*. C/RM/S/10B, 18 March 1991. Geneva: GATT.

GATT (1991b) 'Trade Policy Review Mechanism: European Communities', press release GATT/1505, 4 April 1991. Geneva: GATT.

GATT (1992) *Council, Trade Policy Review Mechanism: Minutes of meeting*. C/RM/M/23, 12 May 1992. Geneva: GATT.

House of Commons (1888) *Return (in continuation of Parliamentary Paper, No. 312, of Session 1887), bringing the Tables therein up to Date, together with such later Information as can be given on the Employment of Labour in the various Sugar Industries of the United Kingdom*. House of Commons Papers 1888, No. 353. London: Henry Hansard and Son.

Huawei (2013) 'Huawei announces 2012 financial results', 21 January. Available at: https://www.huawei.com/au/news/au/2013/hw-201987 (Accessed: 25 November 2026).

Hufbauer, G. C. and Vieiro, M. (2012) 'US anti-dumping duties on Chinese solar cells: a costly step', *Realtime Economic Issues Watch*, Peterson Institute for International Economics, 25 May. Available at: https://www.piie.com/blogs/realtime-economic-issues-watch/us-anti-dumping-duties-chinese-solar-cells-costly-step (Accessed: 25 November 2026).

Irwin, D. A. (1996) 'Trade policies and the semiconductor industry', in A. O. Krueger (ed.) *The Political Economy of American Trade Policy*. Chicago: University of Chicago Press, pp. 11-72.

Kane, M. (2024) 'Top all-electric car OEMs by sales in Q4 and 2023: Tesla vs. BYD', *InsideEVs*, 16 January. Available at: https://insideevs.com/news/704678/top-electric-car-oems-sales-2023q4-tesla-byd/ (Accessed: 25 November 2026).

Kentikelenis, A. E., Stubbs, T. H. and King, L. P. (2016) 'IMF conditionality and development policy space, 1985-2014', *Review of International Political Economy*, 23(4), pp. 543-582.

Kline, P. and Santos, A. (2012) 'A score based approach to wild bootstrap inference', *Journal of Econometric Methods*, 1(1), pp. 23-41.

Kocka, J. (1971) 'Family and bureaucracy in German industrial management, 1850-1914: Siemens in comparative perspective', *Business History Review*, 45(2), pp. 133-156. doi:10.2307/3113099.

Kuziemko, I. and Werker, E. (2006) 'How much is a seat on the Security Council worth? Foreign aid and bribery at the United Nations', *Journal of Political Economy*, 114(5), pp. 905-930.

League of Nations (1945) *Industrialization and Foreign Trade*. Geneva: League of Nations.

Leeds, B. A., Ritter, J. M., Mitchell, S. M. and Long, A. G. (2002) 'Alliance Treaty Obligations and Provisions, 1815-1944', *International Interactions*, 28(3), pp. 237-260.

Lindner, D. J. (1992) 'The political economy of the won: U.S.-Korean bilateral negotiations on exchange rates', International Finance Discussion Papers 434. Washington, DC: Board of Governors of the Federal Reserve System.

Moore, M. O. (1996) 'Steel protection in the 1980s: the waning influence of big steel?', in A. O. Krueger (ed.) *The Political Economy of American Trade Policy*. Chicago: University of Chicago Press, pp. 73-132.

Murmann, J. P. and Homburg, E. (2001) 'Comparing evolutionary dynamics across different national settings: the case of the synthetic dye industry, 1857-1914', *Journal of Evolutionary Economics*, 11(2), pp. 177-205.

NBER (n.d.) *NBER Macrohistory Database*, series 01183B (United Kingdom, steel ingots) and 01216 (Germany and Luxembourg, steel). Cambridge, MA: National Bureau of Economic Research. Available at: https://www.nber.org/research/data/nber-macrohistory-i-production-commodities (Accessed: 25 November 2026).

Ohashi, H. (2005) 'Learning by doing, export subsidies, and industry growth: Japanese steel in the 1950s and 1960s', *Journal of International Economics*, 66(2), pp. 297-323.

PBS NewsHour (2020) 'U.S. drops designation of China as currency manipulator', 13 January. Available at: https://www.pbs.org/newshour/economy/u-s-drops-designation-of-china-as-currency-manipulator (Accessed: 30 November 2026).

Pritchett, L. and Summers, L. H. (2014) *Asiaphoria Meets Regression to the Mean*. NBER Working Paper 20573.

Reagan, R. (1989) 'Statement on tariff increases on Japanese semiconductor products', 17 April 1987, in *Public Papers of the Presidents of the United States: Ronald Reagan, 1987*, Book I. Washington, DC: Office of the Federal Register, pp. 382-383.

Robson, R. (1957) *The Cotton Industry in Britain*. London: Macmillan.

Rogin, J. (2012) 'NSA chief: cybercrime constitutes the "greatest transfer of wealth in history"', *Foreign Policy* (The Cable), 9 July. Available at: https://foreignpolicy.com/2012/07/09/nsa-chief-cybercrime-constitutes-the-greatest-transfer-of-wealth-in-history/ (Accessed: 25 November 2026).

Samsung Semiconductor (n.d.) 'History'. Available at: https://semiconductor.samsung.com/about-us/history/ (Accessed: 25 November 2026).

Sandberg, L. G. (1974) *Lancashire in Decline: A Study in Entrepreneurship, Technology, and International Trade*. Columbus: Ohio State University Press.

Schneider, F., Jr. (1926) 'Sugar', *Foreign Affairs*, 4(2), pp. 311-320. doi:10.2307/20028448.

Semiconductor History Museum of Japan (n.d.) '80s trends in the semiconductor industry'. Available at: https://www.shmj.or.jp/english/trends/trd80s.html (Accessed: 25 November 2026).

Sobel, R. (1984) *Car Wars: The Untold Story*. New York: Dutton.

State Council of the People's Republic of China (2015) *Notice of the State Council on the Publication of "Made in China 2025"*. Guofa [2015] No. 28, 8 May. English translation: Center for Security and Emerging Technology, Georgetown University.

Stubbs, T. H., Kentikelenis, A. E. and King, L. P. (2016) 'Catalyzing aid? The IMF and donor behavior in aid allocation', *World Development*, 78, pp. 511-528.

Stubbs, T., Reinsberg, B., Kentikelenis, A. and King, L. (2020) 'How to evaluate the effects of IMF conditionality', *Review of International Organizations*, 15(1), pp. 29-73.

Sugihara, K. (1999) 'International circumstances surrounding the postwar Japanese cotton textile industry', Discussion Papers in Economics and Business 99-06. Osaka: Graduate School of Economics, Osaka University, March.

Tan, J. (2018) 'Huawei now world's largest telecom equipment-maker', *Caixin Global*, 19 March. Available at: https://www.caixinglobal.com/2018-03-19/huawei-now-worlds-largest-telecom-equipment-maker-101223256.html (Accessed: 25 November 2026).

TechInsights (2022) 'SMIC 7nm technology found in MinerVa bitcoin miner', July. Available at: https://www.techinsights.com/blog/disruptive-technology-7nm-smic-minerva-bitcoin-miner (Accessed: 1 December 2026).

TechInsights (2023) 'TechInsights finds SMIC 7nm (N+2) in Huawei Mate 60 Pro', 4 September. Available at: https://www.techinsights.com/blog/techinsights-finds-smic-7nm-n2-huawei-mate-60-pro (Accessed: 25 November 2026).

The Register (2022) 'China's SMIC is shipping 7nm chips, reportedly', 22 July. Available at: https://www.theregister.com/2022/07/22/china_smic_7nm_chips/ (Accessed: 1 December 2026).

Tesla (2024) 'Tesla vehicle production & deliveries and date for financial results & webcast for fourth quarter 2023', 2 January. Austin, TX: Tesla, Inc.

The Japan Times (2002) 'Japan back to No. 1 in shipbuilding', 18 February. Available at: https://www.japantimes.co.jp/news/2002/02/18/business/japan-back-to-no-1-in-shipbuilding/ (Accessed: 25 November 2026).

Time (1957) 'Foreign trade: textile compromise', *Time*, 28 January.

Toyota Motor Corporation (2012) '75 Years of Toyota. Part 3, Chapter 1, Section 1: Voluntary restraints imposed on exports to U.S.; Item 3: U.S. sales structure strengthened amid voluntary restraints'. Available at: https://www.toyota-global.com/company/history_of_toyota/75years/text/leaping_forward_as_a_global_corporation/chapter1/section1/item3.html (Accessed: 25 November 2026).

Tyszynski, H. (1951) 'World trade in manufactured commodities, 1899-1950', *The Manchester School*, 19(3), pp. 272-304.

Urata, S. (2020) 'US-Japan trade frictions: the past, the present, and implications for the US-China trade war', *Asian Economic Policy Review*, 15(1), pp. 141-159. doi:10.1111/aepr.12279.

US Department of Commerce (2012a) 'Crystalline silicon photovoltaic cells, whether or not assembled into modules, from the People's Republic of China: final affirmative countervailing duty determination and final affirmative critical circumstances determination', *Federal Register*, 77, 17 October, pp. 63788-63791.

US Department of Commerce (2012b) 'Crystalline silicon photovoltaic cells, whether or not assembled into modules, from the People's Republic of China: final determination of sales at less than fair value, and affirmative final determination of critical circumstances, in part', *Federal Register*, 77, 17 October, pp. 63791-63798.

US House of Representatives (2007) *Currency Manipulation and Its Effect on U.S. Businesses and Workers*. Hearing, 9 May 2007. Washington, DC: Government Printing Office (govinfo CHRG-110hhrg47300).

US Senate (1993) *Treasury Department's Biannual Report on International Economic and Exchange Rate Policy*. Hearing before the Subcommittee on International Finance and Monetary Policy, Committee on Banking, Housing, and Urban Affairs, 25 May 1993. S. Hrg. 103-129. Washington, DC: Government Printing Office.

US Senate, Committee on Energy and Natural Resources (2012) *Clean Energy Race: The United States and China*. Hearing, 112th Congress, 2nd session, 14 June 2012, S. Hrg. 112-623. Washington, DC: U.S. Government Printing Office.

US Tariff Commission (1971) *Television Receiving Sets from Japan: Determination of Injury in Investigation No. AA1921-66 under the Antidumping Act, 1921, as Amended*. TC Publication 367. Washington, DC, March.

USCC (2023) *2023 Report to Congress of the U.S.-China Economic and Security Review Commission*. Washington, DC: U.S.-China Economic and Security Review Commission, 30 November.

USITC (1978) *The History and Current Status of the Multifiber Arrangement*. USITC Publication 850. Washington, DC: U.S. International Trade Commission, January.

USITC (1983) *Foreign Industrial Targeting and Its Effects on U.S. Industries, Phase I: Japan*. Investigation No. 332-162, USITC Publication 1437. Washington, DC: U.S. International Trade Commission, October.

USITC (1985) *The Internationalization of the Automobile Industry and Its Effects on the U.S. Automobile Industry*. Investigation No. 332-188, USITC Publication 1712. Washington, DC: U.S. International Trade Commission, June.

USITC (2003) *DRAMs and DRAM Modules from Korea*. Investigation No. 701-TA-431 (Final), USITC Publication 3616. Washington, DC: U.S. International Trade Commission, August.

USITC (2020) *Crystalline Silicon Photovoltaic Cells, Whether or Not Partially or Fully Assembled Into Other Products: Monitoring Developments in the Domestic Industry*. Investigation No. TA-201-075 (Monitoring), USITC Publication 5021. Washington, DC: U.S. International Trade Commission, February.

USTR (2018a) 'USTR issues tariffs on Chinese products in response to unfair trade practices', 15 June. Available at: https://ustr.gov/about-us/policy-offices/press-office/press-releases/2018/june/ustr-issues-tariffs-chinese-products (Accessed: 25 November 2026).

USTR (2018b) 'Notice of action and request for public comment concerning proposed determination of action pursuant to Section 301: China's acts, policies, and practices related to technology transfer, intellectual property, and innovation', *Federal Register*, 83, 20 June, pp. 28710-28756.

USTR (2019) 'United States and China reach Phase One trade agreement', 13 December. Available at: https://ustr.gov/about-us/policy-offices/press-office/press-releases/2019/december/united-states-and-china-reach (Accessed: 25 November 2026).

USTR (2024a) *Four-Year Review of Actions Taken in the Section 301 Investigation: China's Acts, Policies, and Practices Related to Technology Transfer, Intellectual Property, and Innovation*. Washington, DC: Office of the United States Trade Representative, 14 May.

USTR (2024b) 'U.S. Trade Representative Katherine Tai to take further action on China tariffs after releasing statutory four-year review', 14 May. Available at: https://ustr.gov/about-us/policy-offices/press-office/press-releases/2024/may/us-trade-representative-katherine-tai-take-further-action-china-tariffs-after-releasing-statutory (Accessed: 25 November 2026).

USTR (2024c) 'Notice of modification: China's acts, policies and practices related to technology transfer, intellectual property and innovation', *Federal Register*, 89, 18 September, pp. 76581-76614.

Wade, R. H. (2003) 'What strategies are viable for developing countries today? The World Trade Organization and the shrinking of "development space"', *Review of International Political Economy*, 10(4), pp. 621-644.

White House (1987) 'Statement by Deputy Press Secretary for Foreign Affairs Djerejian on the South Korea-United States trade policy', 21 July 1986, in *Public Papers of the Presidents of the United States: Ronald Reagan, 1986*, Book II. Washington, DC: Office of the Federal Register, pp. 978-979.

White House (2022) 'Remarks by National Security Advisor Jake Sullivan at the Special Competitive Studies Project Global Emerging Technologies Summit', 16 September. Available at: https://bidenwhitehouse.archives.gov/briefing-room/speeches-remarks/2022/09/16/remarks-by-national-security-advisor-jake-sullivan-at-the-special-competitive-studies-project-global-emerging-technologies-summit/ (Accessed: 25 November 2026).

Williams, E. E. (1896) *Made in Germany*. London: William Heinemann.

World Bank (2026) *World Development Indicators*, series NV.IND.MANF.CD (manufacturing, value added, current US dollars). Available at: https://data.worldbank.org (Accessed: 25 November 2026).

WTO (1995) 'Article XXXV: non-application of the Agreement', in *Analytical Index of the GATT*. Geneva: World Trade Organization, pp. 1031-1038 (citing GATT document L/405, September 1955).

WTO (2018) *Korea -- Measures Affecting Trade in Commercial Vessels*, DS571, request for consultations by Japan, 6 November.

WTO (2020) *Korea -- Measures Affecting Trade in Commercial Vessels (Second Complaint)*, DS594, request for consultations by Japan, 31 January.

Primary legal and parliamentary sources are cited in the tables by their official reference and are not repeated here: the Federal Register by volume and page (FR), Presidential proclamations by number, US public laws by number and Statutes at Large page, British statutes by regnal year and chapter, the Official Journal of the European Union by series, number and date, Hansard by house and date (Historic Hansard), the London Gazette by issue and page, and GATT documents by symbol.
