"""On-screen and spoken content for Nordic Crypto #9 (30 Nov–6 Dec 2026).

Facts only from the editor-approved stories digest.py selects for this week.
Brand is Nordic Crypto. Presenter: the fictional anchor Anders Fjell (anchor-v1.jpg).
The sign-off card is "The Nordic Crypto team". Kaupr is named only as the source of its
own stories. The trading figures are what Kaupr reported, citing the companies and
Kryptopris. The Storting text is a committee recommendation, not a passed law.
The mayor's remark is what Dagbladet Børs reported. The Nkom register listing is the
paper's account of the register. The seminar is an invitation, not a new rule.
Nasdaq's inflow figure is the exchange's account of the product since launch.
Hilbert's Deribit figures are the company's own and unaudited. The Lendary loan
has not been made, and Lendary's volume is the company's own account. H100's pool
can lose bitcoin. Valuno's halt is what the company reported. Thunes' purchase price
is undisclosed and the deal needs approval.
Nothing on screen or in the narration says the programme is made with artificial intelligence.
"""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
import site_url
VOICE = "nb-NO-FinnNeural"  # male Norwegian Bokmål; English script, Norwegian accent
RATE = "+22%"
NUMBER = "9"
ISSUE = "Issue #9"
ISSUE_RIBBON = "ISSUE #9"
DATES = "30 November–6 December 2026"
DATES_SHORT = "30 Nov–6 Dec 2026"
BUG_LINE = "ISSUE #9 · 30 NOV–6 DEC 2026"
SITE = site_url.HOST
LANG = "en"
ANCHOR = "Anders Fjell"
ANCHOR_ROLE = "NORDIC CRYPTO"
ANCHOR_IMG = "anchor-v1.jpg"
# Kinds where Anders is on camera. The shared lip-sync step refuses a still for these.
ON_CAMERA = ("anchor", "tonight", "story", "end")
TITLE_CARD = "NORDIC CRYPTO #9"

STORIES = {
 "s1": dict(section="NORWAY", head="Kaupr: trading rose at Norwegian crypto exchanges after the bitcoin drop",
            src="Kaupr (Norway) · 4 Dec", big="142M", kicker="KAUPR'S FIGURES · EXCLUDES K33 AND OTC", art="bars", logo="kaupr",
            news_id="2c2a46c8ca5f"),
 "s2": dict(section="NORWAY", head="Storting committee: Norwegian data centres should not mine crypto",
            src="Stortinget (Norway) · 3 Dec · may require a subscription", big="44%", kicker="A RECOMMENDATION · NOT A PASSED LAW", art="scan", logo="stortinget-finanskomiteen",
            news_id="34b99419416c"),
 "s3": dict(section="NORWAY", head="Dagbladet: the mayor says he does not know what the data centre does",
            src="Dagbladet (Norway) · 30 Nov · may require a subscription", big="97%", kicker="THE PAPER'S ACCOUNT OF THE REGISTER", art="nodes", logo="dagbladet",
            news_id="ac8e152d610e"),
 "s4": dict(section="NORWAY", head="Skatteetaten invites the industry to its crypto seminar on 9 December",
            src="Skatteetaten (Norway) · 30 Nov", big="9 DEC", kicker="AN INVITATION · NOT A NEW RULE", art="globe", logo="skatteetaten",
            news_id="ebce4134139f"),
 "s5": dict(section="SWEDEN", head="BlackRock's iShares Bitcoin ETP is listed on Nasdaq Stockholm",
            src="Nasdaq Nordic (Sweden) · 3 Dec", big="IB1T", kicker="NASDAQ'S NOTICE · INFLOWS SINCE LAUNCH", art="bars", logo=None,
            news_id="44fce5631119"),
 "s6": dict(section="SWEDEN", head="Hilbert Finance agrees a credit partnership with Lendary. No loan yet",
            src="Hilbert Group (Sweden) · 3 Dec", big="12 MO", kicker="FIRST LOAN NOT MADE · COMPANY SAYS", art="nodes", logo=None,
            news_id="f7bc1e463b14"),
 "s7": dict(section="SWEDEN", head="Goobit says it bought 4 bitcoin. The holding is now 12.34 BTC",
            src="MFN (Sweden) · 2 Dec", big="12.34", kicker="COMPANY NOTICE · LIQUIDITY RESERVE", art="bars", logo=None,
            news_id="4f2526cbe180"),
 "s8": dict(section="SWEDEN", head="H100 splits its bitcoin into a treasury and an active pool of at most 500",
            src="MFN (Sweden) · 1 Dec", big="500", kicker="COMPANY POLICY · LOSSES ARE POSSIBLE", art="bars", logo=None,
            news_id="efb764667cdb"),
 "s9": dict(section="SWEDEN", head="Valuno reports zero net sales. Trading in the share stays halted",
            src="Valuno (Sweden) · 30 Nov", big="0.0", kicker="COMPANY REPORT · HALT REMAINS", art="scan", logo=None,
            news_id="9c08de1eb5f3"),
 "s10": dict(section="SWEDEN", head="Hilbert says a Deribit outage left one strategy down. Figures are unaudited",
            src="MFN (Sweden) · 30 Nov", big="-16.5%", kicker="COMPANY ESTIMATE · UNAUDITED", art="scan", logo=None,
            news_id="356b883242df"),
 "s11": dict(section="DENMARK", head="Thunes agrees to buy Danish Januar. The deal needs approval",
            src="Kaupr (Denmark) · 3 Dec", big="MiCA", kicker="PRICE UNDISCLOSED · KAUPR", art="nodes", logo="kaupr",
            news_id="6e1fc1e697ef"),
}
END_DISCLOSURE = "Nothing here is investment advice."
TICKER = [
 "NORDIC CRYPTO · ISSUE #9 · " + DATES_SHORT.upper(),
 "Kaupr: Norwegian crypto exchanges turned over more than NOK 142 million on 3 December. K33 and OTC are excluded",
 "Storting committee: data centres in Norway should not mine crypto. A recommendation, not a passed law",
 "Dagbladet Børs: the mayor of Hustadvika says he does not know what the Elnesvågen data centre is used for now",
 "Skatteetaten holds its crypto seminar on 9 December at MUNCH in Oslo. An invitation, not a new rule",
 "Nasdaq: BlackRock's iShares Bitcoin ETP, ticker IB1T, is listed in Stockholm and can be traded in kronor",
 "Hilbert Finance and Lendary: a credit partnership. The company says the first loan has not been made",
 "Goobit says it bought 4 bitcoin. The company says the holding is now 12.34 BTC",
 "H100: a treasury of at least 3,000 bitcoin, and an active pool of at most 500. Losses are possible",
 "Valuno: net sales of zero in the quarter. The company says the trading halt remains until further notice",
 "Hilbert: one strategy down 16.5 percent gross in November, the company estimates. Unaudited. Other strategies positive",
 "Kaupr: Thunes has agreed to buy Danish Januar. The price is undisclosed. The deal needs regulatory approval",
 "All stories at " + SITE,
]

VO = {
 "open_a": "Good morning, I'm Anders Fjell, and this is Nordic Crypto.",
 "open_b": "This week: Kaupr says trading rose at Norwegian crypto exchanges after bitcoin fell by as much as twelve percent. A Storting committee says Norwegian data centres should not mine crypto. And BlackRock's iShares Bitcoin ETP is listed on Nasdaq Stockholm.",
 "s1": "According to Kaupr, trading rose at Norwegian crypto exchanges on Thursday the third of December, after bitcoin fell by as much as twelve percent following an N S A warning. Kaupr, citing the companies and Kryptopris, says Firi, Týr Markets, Bare Bitcoin and N B X together turned over more than one hundred and forty-two million kroner that day. That figure leaves out K thirty-three, which does not publish turnover, and over-the-counter trades. K thirty-three told Kaupr that buying and selling were roughly even.",
 "s2": "In Recommendation ninety-nine L, dated the third of December, the Storting's Standing Committee on Energy and the Environment says data centres in Norway should not mine crypto-assets. A majority, everyone except Rødt, wants the government to come back promptly with proposals for a general and permanent ban on power-intensive crypto mining at data centres, or to screen it out through a licensing scheme. Members from S V and Rødt point to an Nkom estimate that about forty-four percent of electricity use at Norwegian data centres in twenty twenty-five went to crypto mining. According to Klassekampen, S V and Rødt also want a ban to cover existing data centres. This is a committee recommendation. It is not a law that has been passed.",
 "s3": "In an article on the thirtieth of November, Dagbladet Børs reports that the mayor of Hustadvika, Nils Christian Harnes, says he does not know what Troll Housing's data centre in Elnesvågen is used for now. The paper says the company started with crypto mining and is still listed in the Norwegian Communications Authority's data-centre register with crypto mining as its main purpose, accounting for ninety-seven percent of consumption. The register is said to have been updated on the twenty-seventh of November. The municipal council is due on the tenth of December to consider a zoning plan for the Ås data centre, where a centre for artificial intelligence is being sought.",
 "s4": "The Norwegian Tax Administration, Skatteetaten, is holding its annual crypto seminar on Wednesday the ninth of December, from ten in the morning to four in the afternoon, at MUNCH in Oslo. This year's theme is whether new rules, including MiCA, CARF and new reporting requirements, will make it harder to operate with dishonest intent in the crypto market. Speakers from the public sector, finance, the crypto sector and other fields will take part. It is an invitation to a seminar, not a new rule.",
 "s5": "On the third of December, Nasdaq announced that BlackRock's iShares Bitcoin E T P, ticker I B one T, has been listed on Nasdaq Stockholm and can be traded in Swedish kronor. According to the exchange's notice, the product is fully backed by bitcoin held in cold storage by Coinbase Luxembourg, a MiCA-authorised crypto-asset service provider. Nasdaq said the E T P has attracted more than one point two billion dollars in cumulative inflows since its European launch in March twenty twenty-five. That figure is the exchange's account of the product since launch, not a new inflow this week.",
 "s6": "Hilbert Group said on the third of December that its Hilbert Finance division has entered a credit partnership with Hong Kong-based Lendary. Over an initial twelve months, the lending desk may fund loans through Lendary, one loan at a time. The company says those loans would be funded from the hLEND vault, not from Hilbert Group's balance sheet, and that the first loan has not yet been made. The named counterparty is Lendary Alternative Credit Fund, which the release says is regulated in the British Virgin Islands. Lendary's own figure of more than two point five billion dollars in loans since twenty nineteen, with no defaults, is the company's own account.",
 "s7": "In a notice on M F N on the second of December, Goobit Group said it had bought four bitcoin for about two point five million Swedish kronor. The purchase was completed on the first of December. After the transaction the company says its bitcoin holding is twelve point three four bitcoin, up from the previously reported eight point three four. The company said a sale of three bitcoin for about two point two million kronor in September had been used to fund ongoing operations, and that the holding forms part of the group's liquidity reserve.",
 "s8": "H one hundred Group said on the first of December that it has adopted a new bitcoin strategy, replacing the policy of the thirtieth of June twenty twenty-five. Holdings are split into a B T C Treasury, kept as a long-term reserve in third-party cold storage, with a minimum of three thousand bitcoin, and an Active B T C Pool of at most five hundred bitcoin. The pool may be used for active management, mergers and acquisitions, lending and borrowing, and share buybacks. The company says the aim is to increase bitcoin per fully diluted share. The press release states that returns are not guaranteed, and that losses, including the permanent loss of bitcoin, are possible.",
 "s9": "Valuno Group's interim report for the first quarter of the twenty twenty-six, twenty twenty-seven financial year, July to September twenty twenty-six, shows net sales of zero, compared with seven point three million euro a year earlier. Adjusted E B I T D A was minus zero point six million euro, and the operating loss was zero point nine million euro. The company says the former revenue-generating business has been wound up, and that its Atlas and Vestri platforms have not yet generated revenue. The report also states that N G M halted trading in the share on the twenty-fourth of November, and that Finansinspektionen has decided the halt remains in place until further notice.",
 "s10": "Hilbert Group said on the thirtieth of November that a complete outage of more than three hours at Deribit on the twentieth of November, during a sharp fall in bitcoin, left it unable to rebalance its Basis Plus B T C strategy. The company estimates that the fund is down sixteen point five percent gross for November, of which about thirteen percentage points it attributes to the outage, and that its other strategies were positive. Those are unaudited figures as of the twenty-seventh of November. Hilbert says it has formally claimed full compensation from Deribit, has halted trading there, and is waiving Basis Plus management fees for November and December. It also says principal shareholder Russell Thompson has provided an interest-free loan of one point five million dollars.",
 "s11": "The Singapore-based payments company Thunes has agreed to acquire Copenhagen-based Januar, according to Kaupr, which cites a Thunes announcement dated the third of December. Januar is described as authorised by the Danish Financial Supervisory Authority both as a payment institution and under the E U MiCA rules, with direct participation in the SEPA payment systems. The purchase price has not been disclosed, and the agreement is subject to regulatory approval.",
 "close": "That's all for issue number nine. Every story is at nordiccrypto.no. Nothing here is investment advice.",
 "signoff": "I'm Anders Fjell. See you next week.",
}

TONIGHT = [
 ("NORWAY", "Trading rose after bitcoin fell", "trading rose"),
 ("NORWAY", "A committee says data centres should not mine crypto", "should not mine"),
 ("SWEDEN", "BlackRock's bitcoin ETP lists in Stockholm", "nasdaq stockholm"),
]

TIMELINE = [
 ("bumper", "bumper", {}),
 ("open_a", "anchor", {"lower_third": True}),
 ("open_b", "tonight", {}),
 ("b_no", "section", {"label": "NORWAY", "sub": "Trading, a committee text, and two notices"}),
 ("s1", "story", {}), ("s2", "story", {}), ("s3", "story", {}), ("s4", "story", {}),
 ("b_se", "section", {"label": "SWEDEN", "sub": "A listing, and five company notices"}),
 ("s5", "story", {}), ("s6", "story", {}), ("s7", "story", {}), ("s8", "story", {}), ("s9", "story", {}), ("s10", "story", {}),
 ("b_dk", "section", {"label": "DENMARK", "sub": "Thunes agrees to buy Januar"}),
 ("s11", "story", {}),
 ("close", "end", {"fade": False}),
 ("signoff", "anchor", {"lower_third": True, "last": True}),
]
SIGNOFF_CARD = "The Nordic Crypto team"
END_HEAD = "THAT'S ALL FOR ISSUE #9"
TONIGHT_LABEL = "THIS WEEK"
END_GREETING = "SEE YOU NEXT WEEK"
BUMPER_LEN = {"bumper": 4.5, "section": 1.6, "countries": 4.0}
THUMB_STORY = "s1"
THUMB_BIG = "142M"
THUMB_KICKER = "NORWAY · ISSUE #9"
THUMB_HEAD = "Trading rose at Norwegian crypto exchanges after the bitcoin drop"
