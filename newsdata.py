# Final 40 items as data for main.py (mirrors FINAL_40.md; single source of truth).
# Fields: id, kind(H/M/Q), title, sub, date, tag, region, scene
# tag: OFFICIAL / REPORTED / CLAIM ; region: NA EU ME ASIA AF LATAM GLOBAL

HEADLINES = [
    dict(id="H1", kind="H", title="U.S. F-16 DOWN NEAR HORMUZ; PILOT RESCUED BY DRONE BOAT",
         sub="Fighter jet crashes near the strait; pilot first picked up by an uncrewed boat, then by an Air Force rescue team. Cause unknown; missile-strike claim unconfirmed.",
         date="Dec 4", tag="REPORTED", region="ME", scene="f16"),
    dict(id="H2", kind="H", title="BITCOIN CRASHES TO ~$42,000, YEAR LOW; $3.6B LIQUIDATED IN 24H",
         sub="Falls ~16% in a day after breaking below $50,000; 497,530 traders liquidated. The Dec 2 NSA quantum warning was one trigger.",
         date="Dec 4", tag="REPORTED", region="GLOBAL", scene="bitcoin"),
    dict(id="H3", kind="H", title="U.S. PAYROLLS FALL 6,000 IN NOVEMBER, VS +90K EXPECTED; UNEMPLOYMENT 4.0%",
         sub="First monthly drop since July; Sep-Oct revised down 78,000 combined. Wages +0.2% m/m to $38.10.",
         date="Dec 4", tag="OFFICIAL", region="NA", scene="payrolls"),
]

SECONDARY = [
    dict(id="M1", kind="M", title="Bolton sentenced to 6 months over classified files",
         sub="Ex-national security adviser, 78, also fined $2.25m; surrenders Feb 8, 2027.", date="Dec 4", tag="OFFICIAL", region="NA", scene="court"),
    dict(id="M2", kind="M", title="Russian strikes kill 25 across Ukraine; German embassy damaged",
         sub="Kyiv 10, Kharkiv 6, 9 elsewhere; German embassy windows shattered.", date="Dec 2", tag="REPORTED", region="EU", scene="kyiv"),
    dict(id="M3", kind="M", title="Nvidia misses 10-Q deadline amid internal control probe; shares fall 7.8%",
         sub="First miss since 2006; says it will file by Dec 9. Stock closes at $138.81.", date="Dec 4", tag="OFFICIAL", region="NA", scene="nvidia"),
    dict(id="M4", kind="M", title="India hikes rate 50bp to 6.00%",
         sub="Bigger than expected (+25bp consensus); vote 5-1; Oct CPI 6.09%.", date="Dec 4", tag="OFFICIAL", region="ASIA", scene="india"),
    dict(id="M5", kind="M", title="Blast kills 5 at Russia's Sarov nuclear center; no radiation risk",
         sub="Conventional explosives workshop; no radiation risk.", date="Dec 3-4", tag="OFFICIAL", region="EU", scene="sarov"),
    dict(id="M6", kind="M", title="Iran president: door still open to U.S. talks",
         sub="Pezeshkian: talks possible if no more attacks.", date="Dec 4", tag="REPORTED", region="ME", scene="tehran"),
    dict(id="M7", kind="M", title="AI selloff deepens; Nasdaq sinks 2.4%, S&P 1.5% on OpenAI revenue fears",
         sub="OpenAI annualised revenue ~$50bn, ~20% below internal target (reported).", date="Dec 4", tag="REPORTED", region="NA", scene="nasdaq"),
    dict(id="M8", kind="M", title="Three get life for Abby Choi murder",
         sub="Ex-husband, ex-father-in-law, ex-brother-in-law jailed for life.", date="Dec 4", tag="OFFICIAL", region="ASIA", scene="hongkong"),
    dict(id="M9", kind="M", title="Trump: Putin unlikely at G20; Lavrov to lead delegation",
         sub="Summit Dec 14-15 in Florida; Zelenskyy expected as extra guest.", date="Dec 4", tag="REPORTED", region="NA", scene="g20"),
    dict(id="M10", kind="M", title="Yoon's drone-case term cut from 30 to 23 years",
         sub="Seoul High Court: drone flights to Pyongyang one offence.", date="Dec 4", tag="OFFICIAL", region="ASIA", scene="seoul"),
    dict(id="M11", kind="M", title="Fort Hood shooter executed by firing squad; first military execution since 1961",
         sub="Nidal Hasan, 56, pronounced dead 1:17pm CT Dec 5; 14-member squad.", date="Dec 5", tag="OFFICIAL", region="NA", scene="scotus"),
    dict(id="M12", kind="M", title="Gaza winter floods swamp displacement camps",
         sub="~20,000 tents flooded, 4,902 families hit; 5-year-old boy drowned.", date="Dec 4-5", tag="REPORTED", region="ME", scene="gaza"),
]

QUICK = [
    ("Q1", "Huang admits chips smuggled to China", "Dec 3", "REPORTED", "NA"),
    ("Q2", 'Huang testimony transcript released; "I don\'t recall" 138 times', "Dec 4", "OFFICIAL", "NA"),
    ("Q3", "Gonzalez returns after 27 months in exile", "Dec 3", "REPORTED", "LATAM"),
    ("Q4", "5.5 quake hits central Turkey, felt in Ankara", "Dec 3", "OFFICIAL", "EU"),
    ("Q5", "Turkey launches PKK disarmament panel", "Dec 4", "OFFICIAL", "EU"),
    ("Q6", "Kim concludes China visit, returns home", "Dec 3", "REPORTED", "ASIA"),
    ("Q7", "UN seeks $2.8B for Horn of Africa famine", "Dec 2", "OFFICIAL", "AF"),
    ("Q8", "Tesla launches Level-2 FSD in China", "Dec 4", "REPORTED", "ASIA"),
    ("Q9", "U.S. arrests Russian state TV journalist", "Dec 2", "OFFICIAL", "NA"),
    ("Q10", "October payrolls revised to +144,000", "Dec 4", "OFFICIAL", "NA"),
    ("Q11", "September payrolls revised to +3,000", "Dec 4", "OFFICIAL", "NA"),
    ("Q12", "Hourly earnings +0.2% m/m to $38.10, +3.0% y/y", "Dec 4", "OFFICIAL", "NA"),
    ("Q13", "Bitcoin spot ETFs see $716M outflow", "Dec 3", "REPORTED", "GLOBAL"),
    ("Q14", "Ethereum falls below $1,400", "Dec 4", "REPORTED", "GLOBAL"),
    ("Q15", "KOSPI plunges 5% to 5,241.55", "Dec 4", "REPORTED", "ASIA"),
    ("Q16", "10-year Treasury yield slips to ~5.02%", "Dec 4", "REPORTED", "NA"),
    ("Q17", "WTI crude falls 1.43% to $83.15", "Dec 4", "REPORTED", "GLOBAL"),
    ("Q18", "Gold futures settle at $3,756.40, highest since Nov 17", "Dec 4", "REPORTED", "GLOBAL"),
    ("Q19", "OECD lifts 2026 growth forecast to 3.2%", "Dec 4", "OFFICIAL", "GLOBAL"),
    ("Q20", "Lebanon Hezbollah protests escalate; grenade wounds soldiers", "Dec 4", "REPORTED", "ME"),
    ("Q21", "Syrian navy commander dies at Saudi base; Houthi-attack claim disputed", "Dec 3", "REPORTED", "ME"),
    ("Q22", "France and UK deny leaked leaders' call", "Dec 4", "OFFICIAL", "EU"),
    ("Q23", "Germany summons Russian envoy over embassy damage", "Dec 3", "OFFICIAL", "EU"),
    ("Q24", "U.S. destroys Iranian mine-laying drone boat", "Dec 4", "OFFICIAL", "ME"),
    ("Q25", "LNG carrier Glasgow struck by projectile leaving Hormuz; crew safe", "Dec 2", "OFFICIAL", "ME"),
]

NUMBERS = [
    ("-6,000", "U.S. JOBS (NOV)"),
    ("4.0%", "UNEMPLOYMENT"),
    ("~$42,000", "BITCOIN LOW"),
    ("6.00%", "INDIA POLICY RATE"),
]

DATE_CHECK = "Event dates: Dec 2-5 (UTC)"
MASTHEAD = "NEWS OF DEC 5"
