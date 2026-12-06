"""On-screen and spoken content for Nordic Crypto #9 (23–29 Nov 2026).

Facts only from newsletter/published/009/issue.html. Nothing is added from outside that issue.
Brand is Nordic Crypto. Presenter: the fictional anchor Anders Fjell (anchor-v1.jpg).
The sign-off card is "The Nordic Crypto team". Kaupr is not a story this week and is not named.
Huddlestock and Firi have a partnership agreement for a tied-agent solution, subject to
customary regulatory notifications. Firi will say when the services start. The Visa Flex
Card is a plan for 2027, not a card on sale. The CFTC text is a staff advisory, not a
Commission rule. K33's profit is mainly non-cash reversals of earlier bitcoin impairments.
The EBA item is a report on stablecoins in decentralised finance. Switzerland's crypto-asset
information exchange is planned from 2028, and only with partner states that take part and
meet the OECD standard.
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
DATES = "23–29 November 2026"
DATES_SHORT = "23 Nov–29 Nov 2026"
BUG_LINE = "ISSUE #9 · 23 NOV–29 NOV 2026"
SITE = site_url.HOST
LANG = "en"
ANCHOR = "Anders Fjell"
ANCHOR_ROLE = "NORDIC CRYPTO"
ANCHOR_IMG = "anchor-v1.jpg"
# Full-head portrait from the still and the voice. Not a mouth patch on a frozen plate.
ANCHOR_METHOD = "talkinghead"
# Kinds where Anders is on camera. The talking-head step refuses a still for these.
ON_CAMERA = ("anchor", "tonight", "story", "end")
TITLE_CARD = "NORDIC CRYPTO #9"

STORIES = {
 "s1": dict(section="NORWAY", head="Huddlestock and Firi agree a tied-agent partnership",
            src="MFN · 27 Nov", big="AGREED", kicker="TIED AGENT · REGULATORY NOTICES STILL APPLY", art="nodes", logo="firi",
            news_id="7211abf1eb1a"),
 "s2": dict(section="NORWAY", head="Visa and NBX plan a stablecoin Visa Flex Card for 2027",
            src="Visa Norge · 27 Nov", big="2027", kicker="A PLAN FOR 2027 · NOT ON SALE", art="bars", logo="nbx",
            news_id="69be74bd8fb4"),
 "s3": dict(section="UNITED STATES", head="CFTC staff say some crypto may count as financial resources",
            src="CFTC · 25 Nov", big="STAFF", kicker="STAFF VIEWS ONLY · NOT A NEW RULE", art="globe", logo=None,
            news_id="02b72c69c782"),
 "s4": dict(section="SWITZERLAND", head="A spot bitcoin ETF starts trading on SIX Swiss Exchange",
            src="SIX · 26 Nov", big="BBIT", kicker="PHYSICAL BITCOIN · TER 0.19% A YEAR", art="bars", logo=None,
            news_id="cdaf088d54a6"),
 "s5": dict(section="SWEDEN", head="K33's Q3 profit is mainly non-cash bitcoin reversals",
            src="MFN · 26 Nov", big="19.9M", kicker="NON-CASH REVERSALS · ADJUSTED EBITDA NEGATIVE", art="bars", logo="k33",
            news_id="1576803c5bb9"),
 "s6": dict(section="SWEDEN", head="Virtune moves selected index ETPs to quarterly rebalancing",
            src="Via TT · 25 Nov", big="QTR", kicker="FEES UNCHANGED · NO ACTION NEEDED", art="nodes", logo=None,
            news_id="a376ead22df7"),
 "s7": dict(section="SWITZERLAND", head="Switzerland approves 57 states for crypto-asset reporting",
            src="SIF · 25 Nov", big="2028", kicker="CARF · EXCHANGE PLANNED FROM 2028", art="globe", logo=None,
            news_id="3d69a5bd6fae"),
 "s8": dict(section="SWEDEN", head="Hilbert Group narrows its third-quarter loss",
            src="Hilbert Group · 23 Nov", big="−44.4M", kicker="REVENUE NOT COMPARABLE WITH LAST YEAR", art="bars", logo=None,
            news_id="90274395780d"),
 "s9": dict(section="EU", head="EBA reports on stablecoins, including e-money tokens, in DeFi",
            src="EBA · 25 Nov", big="DEFI", kicker="A REPORT · CONSUMER AND ARBITRAGE RISKS", art="nodes", logo="eba",
            news_id="9fdd09796d92"),
}
END_DISCLOSURE = "Nothing here is investment advice."
TICKER = [
 "NORDIC CRYPTO · ISSUE #9 · " + DATES_SHORT.upper(),
 "Huddlestock and Firi: a partnership for a tied-agent solution. Firi will set the scope and timing. Regulatory notices still apply",
 "Visa, NBX, Tieto and IDT Finance plan a Visa Flex Card for 2027. It is not on sale",
 "CFTC staff advisory on crypto as financial resources. Staff views only. It does not create a rule",
 "Bitcoin Fund ETF, BBIT, began trading on SIX on 26 November. Physical bitcoin. The sponsor states a 0.19 percent fee",
 "K33: Q3 revenue SEK 261 million. Profit SEK 19.9 million, mainly non-cash bitcoin reversals. Adjusted EBITDA minus SEK 1.7 million",
 "Virtune Crypto Top 10 Index ETPs move to quarterly rebalancing. Fees unchanged. Investors need not act",
 "Swiss Federal Council approves 57 partner states for crypto-asset reporting. Exchange planned from 2028",
 "Hilbert Group: Q3 loss SEK 44.4 million, narrower than a year earlier. Revenue is not comparable with last year",
 "EBA report: stablecoins, including e-money tokens, in decentralised finance. A report, not a new rule",
 "All stories at " + SITE,
]

VO = {
 "open_a": "Good morning, I'm Anders Fjell, and this is Nordic Crypto.",
 "open_b": "This week: Huddlestock and Firi have a partnership agreement for a tied-agent solution. Visa and NBX plan a stablecoin-enabled card for twenty twenty-seven. And the European Banking Authority has published a report on stablecoins in decentralised finance.",
 "s1": "Huddlestock Fintech has entered into a partnership agreement with Firi for a tied-agent solution under Huddlestock's MiFID two framework, MFN reported on the twenty-seventh of November. Firi will itself communicate the scope and timing of the new services. The commercial terms are a fixed monthly fee plus a volume-based fee, and the agreement is subject to customary regulatory notifications. The deal follows the letter of intent published on the twenty-first of November.",
 "s2": "Visa, NBX, Tieto and IDT Finance have announced plans for a Visa Flex Card, Visa Norge said on the twenty-seventh of November. It is slated for launch in twenty twenty-seven, as a debit card in Norway, Sweden, Denmark, Finland and Germany, and later in Poland. Eligible NBX customers would be able to pay from fiat or supported stablecoin balances, through Visa Flexible Credential. The announcement follows NBX's earlier agreement with Tieto on a stablecoin payment card. This is a plan for twenty twenty-seven, not a card that is available now.",
 "s3": "On the twenty-third of November, staff at the US Commodity Futures Trading Commission, in the Division of Market Oversight and the Division of Clearing and Risk, issued an advisory on how swap execution facilities, designated contract markets and derivatives clearing organisations may use crypto assets to meet financial-resources requirements. Staff say certain crypto assets, including bitcoin, ether and payment stablecoins, may be counted towards resources covering at least twelve months of operating costs, subject to haircuts. They do not count towards a separate liquidity requirement for cash or highly liquid securities. In Staff Letter twenty-six dash thirty-one, the divisions state that they would not object to a minimum haircut of twenty per cent for bitcoin and ether, and two per cent for payment stablecoins. A crypto asset that is not readily marketable would generally require a one hundred per cent haircut. The advisory is the views of staff only. It does not create new rules or enforceable rights, and it does not necessarily reflect the views of the Commission.",
 "s4": "The Bitcoin Fund ETF, ticker BBIT, began trading on SIX Swiss Exchange on the twenty-sixth of November, in Swiss francs and US dollars. Pernet von Ballmoos AG is the fund management company. BIT Asset Management is the sponsor and the manager. Flow Traders is the market maker. The fund holds physical bitcoin in segregated cold storage, and it is subject to the Swiss Collective Investment Schemes Act. BIT Asset Management states a total expense ratio of zero point one nine per cent a year.",
 "s5": "K33 reported group revenue of two hundred and sixty-one million Swedish kronor in the third quarter of twenty twenty-six, MFN said on the twenty-sixth of November. That is up thirty-five per cent on the second quarter, and down sharply from nine hundred and thirty-three point three million kronor in the third quarter of twenty twenty-five. Trading volume at K33 Markets rose thirty-nine per cent quarter on quarter, while global bitcoin spot volumes fell twelve point six per cent. The company reported a profit of nineteen point nine million kronor, mainly from non-cash reversals of earlier bitcoin impairments, and adjusted EBITDA of minus one point seven million kronor, compared with minus four point six million in the second quarter.",
 "s6": "Index provider MarketVector is moving the Virtune Crypto Top Ten Index exchange-traded products, offered in Swedish kronor and euro, from monthly to quarterly rebalancing, in February, May, August and November. Via TT reported that on the twenty-fifth of November. The next rebalance is in November twenty twenty-six, and the following one is in February twenty twenty-seven. The products' strategy and fees are unchanged, and investors need not take any action.",
 "s7": "Switzerland's Federal Council, on the twenty-fifth of November, approved fifty-seven partner states and territories for the automatic exchange of information on crypto-assets, under the OECD Crypto-Asset Reporting Framework. The State Secretariat for International Finance published the decision. The exchange is planned to start in twenty twenty-eight, and only with partner states that want to take part and that meet the OECD standard, including its requirements on confidentiality and data security. The approved group includes all EU member states, and thus Sweden, Denmark and Finland, as well as the United Kingdom and various G20 states.",
 "s8": "Hilbert Group, on the twenty-third of November, published its interim report for the third quarter of twenty twenty-six. The Stockholm-listed digital-asset investment firm reported a loss of forty-four point four million Swedish kronor for the quarter, an eighteen per cent improvement on the loss of fifty-four point three million a year earlier. Earnings per share were minus zero point three four kronor, against minus zero point six six. Equity was eight million kronor, against minus zero point seven million. Fee-paying assets under management, excluding the Xapo mandate, rose fifty-five per cent in the quarter, to ninety-two point seven million US dollars at the thirtieth of September. Of that, fourteen point four million dollars was net new capital from clients. The company notes that reported revenue is not directly comparable with the third quarter of twenty twenty-five, because of a change in accounting presentation, including the treatment of Enigma's proprietary trading result.",
 "s9": "The European Banking Authority, on the twenty-fifth of November, published a report on the use of e-money tokens and other selected stablecoins in decentralised finance. The Authority says stablecoins, including some e-money tokens issued under the Markets in Crypto-Assets Regulation, are used for liquidity, collateral and settlement in decentralised trading and lending. It has identified consumer-protection and regulatory-arbitrage risks, including around the prohibition on paying interest on e-money tokens. Consumer participation in the EU remains limited, the Authority says, but access is becoming easier through crypto-asset service providers. The release states that forty-two per cent of European-based investors are expected to engage with decentralised finance by twenty twenty-eight. The Authority repeats its recommendation that the European Commission, in the review of that regulation, assess whether further requirements should apply to service providers that facilitate access to decentralised finance, in particular lending protocols.",
 "close": "That's all for issue number nine. Every story is at nordiccrypto.no. Nothing here is investment advice.",
 "signoff": "I'm Anders Fjell. See you next week.",
}

TONIGHT = [
 ("NORWAY", "Huddlestock and Firi: a tied-agent partnership", "Huddlestock"),
 ("NORWAY", "Visa and NBX plan a card for 2027", "Visa"),
 ("EU", "The EBA on stablecoins in decentralised finance", "Banking Authority"),
]

TIMELINE = [
 ("bumper", "bumper", {}),
 ("open_a", "anchor", {"lower_third": True}),
 ("open_b", "tonight", {}),
 ("b_no", "section", {"label": "NORWAY", "sub": "A partnership, a card plan, and a US staff advisory"}),
 ("s1", "story", {}), ("s2", "story", {}), ("s3", "story", {}),
 ("b_se", "section", {"label": "SWEDEN", "sub": "Swiss and Swedish market news"}),
 ("s4", "story", {}), ("s5", "story", {}), ("s6", "story", {}), ("s7", "story", {}), ("s8", "story", {}),
 ("b_eu", "section", {"label": "EU", "sub": "A report on stablecoins in decentralised finance"}),
 ("s9", "story", {}),
 ("close", "end", {"fade": False}),
 ("signoff", "anchor", {"lower_third": True, "last": True}),
]
SIGNOFF_CARD = "The Nordic Crypto team"
END_HEAD = "THAT'S ALL FOR ISSUE #9"
TONIGHT_LABEL = "THIS WEEK"
END_GREETING = "SEE YOU NEXT WEEK"
BUMPER_LEN = {"bumper": 4.5, "section": 1.6, "countries": 4.0}
THUMB_STORY = "s2"
THUMB_BIG = "2027"
THUMB_KICKER = "NORWAY · ISSUE #9"
THUMB_HEAD = "Visa and NBX plan a stablecoin card for 2027"
