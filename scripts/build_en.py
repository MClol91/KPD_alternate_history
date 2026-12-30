"""Erzeugt die englische Spielversion (`out/html/game-en.json`) aus `out/html/game.json`.

Übersetzt alle QDisplays (`QDISPLAYS_EN`) sowie deutschen Szenentexte anhand von
`REPLACEMENTS` und gibt abschließend einen Inhalts-Audit (Karten, Berater, Events,
Endings, QDisplay-Fehler) auf der Konsole aus.
"""

import json
import os

SRC = os.path.join("out", "html", "game.json")
DST = os.path.join("out", "html", "game-en.json")
EXACT_PATH = os.path.join("scripts", "en_translations.json")

EXACT_TRANSLATIONS = {}
if os.path.exists(EXACT_PATH):
    with open(EXACT_PATH, "r", encoding="utf-8") as _ef:
        EXACT_TRANSLATIONS = json.load(_ef)

QDISPLAYS_EN = {
    "month": [
        {"min": 1, "max": 1, "output": "January"},
        {"min": 2, "max": 2, "output": "February"},
        {"min": 3, "max": 3, "output": "March"},
        {"min": 4, "max": 4, "output": "April"},
        {"min": 5, "max": 5, "output": "May"},
        {"min": 6, "max": 6, "output": "June"},
        {"min": 7, "max": 7, "output": "July"},
        {"min": 8, "max": 8, "output": "August"},
        {"min": 9, "max": 9, "output": "September"},
        {"min": 10, "max": 10, "output": "October"},
        {"min": 11, "max": 11, "output": "November"},
        {"min": 12, "max": 12, "output": "December"},
    ],
    "strength": [
        {"min": 0, "max": 10, "output": "weak"},
        {"min": 10, "max": 25, "output": "moderate"},
        {"min": 25, "max": 40, "output": "strong"},
        {"min": 40, "max": 60, "output": "very strong"},
        {"min": 60, "output": "dominant"},
    ],
    "dissent": [
        {"max": 4.999, "output": "very low"},
        {"min": 4.999, "max": 14.999, "output": "low"},
        {"min": 14.999, "max": 30.999, "output": "medium"},
        {"min": 30.999, "max": 49.999, "output": "high"},
        {"min": 49.999, "output": "very high"},
    ],
    "relationships": [
        {"max": 5, "output": "hostile"},
        {"min": 5, "max": 14.9, "output": "frigid"},
        {"min": 14.9, "max": 29.9, "output": "cold"},
        {"min": 29.9, "max": 39.9, "output": "cool"},
        {"min": 39.9, "max": 54.9, "output": "neutral"},
        {"min": 54.9, "max": 64.9, "output": "warm"},
        {"min": 64.9, "max": 74.9, "output": "friendly"},
        {"min": 74.9, "output": "very friendly"},
    ],
    "militancy": [
        {"max": 0.05, "output": "Nonexistent"},
        {"min": 0.05, "max": 0.14, "output": "Very low"},
        {"min": 0.14, "max": 0.24, "output": "Low"},
        {"min": 0.24, "max": 0.44, "output": "Medium-low"},
        {"min": 0.44, "max": 0.69, "output": "Medium"},
        {"min": 0.69, "max": 1, "output": "High"},
        {"min": 1, "output": "Very high"},
    ],
    "loyalty": [
        {"max": 0.06, "output": "completely disloyal"},
        {"min": 0.06, "max": 0.19, "output": "very disloyal"},
        {"min": 0.19, "max": 0.31, "output": "generally disloyal"},
        {"min": 0.31, "max": 0.41, "output": "mostly disloyal"},
        {"min": 0.41, "max": 0.54, "output": "divided"},
        {"min": 0.54, "max": 0.71, "output": "mostly loyal"},
        {"min": 0.71, "max": 0.95, "output": "generally loyal"},
        {"min": 0.95, "output": "completely loyal"},
    ],
    "komintern": [
        {"max": 20, "output": "very low (autonomous)"},
        {"min": 20, "max": 40, "output": "low"},
        {"min": 40, "max": 60, "output": "medium"},
        {"min": 60, "max": 80, "output": "strong"},
        {"min": 80, "output": "dominant (Moscow-loyal)"},
    ],
    "streik": [
        {"max": 15, "output": "very low"},
        {"min": 15, "max": 35, "output": "low"},
        {"min": 35, "max": 55, "output": "growing"},
        {"min": 55, "max": 75, "output": "high"},
        {"min": 75, "output": "revolutionary (ready for general strike)"},
    ],
    "rgo_adgb": [
        {"max": -30, "output": "open split (strict RGO line)"},
        {"min": -30, "max": -10, "output": "confrontational (RGO focus)"},
        {"min": -10, "max": 10, "output": "tense (neutral)"},
        {"min": 10, "max": 30, "output": "rapprochement (union work)"},
        {"min": 30, "output": "united action (RGO + ADGB)"},
    ],
}

# Exact / longest-first phrase replacements for German UI, scenes, cards, advisors, events, and endings
REPLACEMENTS = [
    # Begriffe aus Effektangaben: vor den kürzeren Ersetzungen weiter unten
    ("Arbeiter/Erwerbslose-KPD", "Workers/Unemployed KPD"),
    ("Arbeiter-Zustimmung", "worker support"),
    ("NSDAP-Zustimmung", "NSDAP support"),
    ("NSDAP-Erwerbslose", "NSDAP support among the unemployed"),
    ("RFB-Verbot droht", "risk of an RFB ban"),
    ("RFB wieder legal", "RFB legal again"),
    ("SA & Stahlhelm verboten", "SA & Stahlhelm banned"),
    ("Keine Veränderungen", "No changes"),
    ("Wirtschaftswachstum", "Economic Growth"),
    ("Arbeitslosigkeit,", "Unemployment,"),
    ("Sowjet-Beziehung", "Soviet relation"),
    ("Frauenrechte", "Women's Rights"),
    ("Wohlfahrt", "Welfare"),
    ("Justizreform", "Judicial Reform"),
    ("Bodenreform", "Land Reform"),
    ("Putschgefahr", "Coup Risk"),
    ("+1 Enteignungen", "+1 Expropriations"),
    ("+1 Planwirtschaft", "+1 Planned Economy"),
    ("Pazifismus", "Pacifism"),
    ("(ZK-Mehrheit)", "(CC Majority)"),
    ("Ruth Fischer (Linksopposition) berufen", "Appoint Ruth Fischer (Left Opposition)"),
    ("Kommunistische Partei Deutschlands", "Communist Party of Germany"),
    ("Sozialdemokratische Partei Deutschlands", "Social Democratic Party of Germany"),
    ("Deutsche Demokratische Partei", "German Democratic Party"),
    ("Deutsche Volkspartei", "German People's Party"),
    ("Deutschnationale Volkspartei", "German National People's Party"),
    ("Nationalsozialistische Deutsche Arbeiterpartei", "National Socialist German Workers' Party"),
    ('title="Zentrum + BVP"', 'title="Center Party + BVP"'),
    ('title="Zentrum"', 'title="Center Party"'),
    ("0.04 Militanz", "0.04 Militancy"),
    ("0.05 Militanz", "0.05 Militancy"),
    ("0.06 Militanz", "0.06 Militancy"),
    ("0.08 Militanz", "0.08 Militancy"),
    ("RFB-Stärke & Militanz", "RFB Strength & Militancy"),
    ("Deutsche Räterepublik", "German Council Republic"),
    ("+5 Komintern-Einfluss", "+5 Comintern Influence"),
    ("-5 Komintern", "-5 Comintern"),
    ("+5 Komintern", "+5 Comintern"),
    # Titles & Menus
    ("KPD: Eine alternative Geschichte", "KPD: An Alternate History"),
    ("KPD: An Alternate History (1928–1934)", "KPD: An Alternate History (1928–1934)"),
    ("Spiel starten", "Start game"),
    ("Wahlsimulation", "Election simulation"),
    ("Erfolge", "Achievements"),
    ("Unterstützen / Spenden:", "Support / Donate:"),
    ("Historische Fotografien & Porträts: Bundesarchiv / Wikimedia Commons / Deutsche Fotothek – lizenziert unter **CC BY-SA 3.0 DE** (https://creativecommons.org/licenses/by-sa/3.0/de/) bzw. **Public Domain / Gemeinfrei** (siehe @images).", "Historical photographs & portraits: German Federal Archives (Bundesarchiv) / Wikimedia Commons / Deutsche Fotothek — licensed under **CC BY-SA 3.0 DE** (https://creativecommons.org/licenses/by-sa/3.0/de/) or **Public Domain** (see @images)."),
    ("Historische Arbeiter- & KPD-Lieder: Wikimedia Commons / Internet Archive – **Public Domain** bzw. **CC BY-SA 3.0** (siehe @music).", "Historical workers' & KPD songs: Wikimedia Commons / Internet Archive — **Public Domain** or **CC BY-SA 3.0** (see @music)."),
    ("Quellcode & Spiel-Lizenz: siehe `LICENSE` im Repository (Open Source).", "Source code & game license: see `LICENSE` in the repository (Open Source)."),
    ("Start (Leicht)", "Start (Easy)"),
    ("Start (Normal)", "Start (Normal)"),
    ("Start (Schwer)", "Start (Hard)"),
    ("Start (Historischer Modus)", "Start (Historical mode)"),
    ("Eigene Schwierigkeit anpassen", "Customize difficulty"),
    ("Mehr Ressourcen, 4 Handkarten, geringerer Fraktionsdruck und stärkerer RFB.", "More resources, 4 hand cards, lower faction dissent, and a stronger RFB."),
    ("Ausgewogene historische Herausforderung (empfohlen).", "Balanced historical challenge (recommended)."),
    ("Knappe Mittel, stärkere SA, höherer Fraktions- und Moskau-Druck, kein Zurücklegen von Karten.", "Tight resources, stronger SA, higher faction and Moscow pressure, no returning cards to hand."),
    ("Monatlicher Druck:", "Monthly pressure:"),
    ("Speichern, Laden und Umfragen deaktiviert.", "Saving, loading, and polls disabled."),
    ("Für den ersten Durchlauf nicht empfohlen.", "Not recommended for a first playthrough."),
    ("Die Geschichte aller bisherigen Gesellschaft ist die Geschichte von Klassenkämpfen.", "The history of all hitherto existing society is the history of class struggles."),
    ("Dies ist ein Alternate-History-Spiel aus der Perspektive der Kommunistischen Partei Deutschlands (KPD) ab Januar 1928. Dein Ziel ist es, den Aufstieg des Faschismus zu verhindern und die kapitalistische Ordnung zu überwinden – durch Betriebszellen, den Rotfrontkämpferbund (RFB), Massenstreiks oder den Kampf um eine proletarische Einheitsfront.", "This is an alternate history game from the perspective of the Communist Party of Germany (KPD) starting in January 1928. Your goal is to stop the rise of fascism and overcome capitalism — through factory cells, the Red Front Fighters' League (RFB), mass strikes, or forging a proletarian united front."),
    ("Weitere Informationen zur Politik der Weimarer Republik findest du oben links im „Archiv“.", "For more information on Weimar Republic politics, see the \"Archive\" on the top left."),
    ("Die scheinbare Stabilisierung der Weimarer Republik täuscht über tiefe Klassengegensätze hinweg. Im Reichstag regiert der Bürgerblock unter Wilhelm Marx, während in den Fabriken die Rationalisierung den Druck auf die Arbeiterschaft erhöht und der Rechtsradikalismus im Verborgenen wächst.", "The apparent stabilization of the Weimar Republic masks deep class antagonisms. A bourgeois-right coalition under Wilhelm Marx governs in the Reichstag, while rationalization in the factories squeezes workers and far-right extremism grows."),
    ("Die Aufgabe der KPD ist es, die Arbeiterklasse in den Betrieben und auf der Straße zu organisieren, den Rotfrontkämpferbund zu stärken und die Richtung der Partei zwischen Moskauer Linie, Einheitsfront und Opposition zu bestimmen. Bis zu den Reichstagswahlen im Mai bleibt wenig Zeit.", "The KPD's task is to organize the working class in the factories and streets, strengthen the RFB, and chart the party's course between Moscow's line, a united front, and opposition. Little time remains before the May Reichstag elections."),

    # Main & Decks
    ("Nächster Monat", "Next month"),
    ("Parteiarbeit (Die Rote Fahne)", "Party Affairs (Die Rote Fahne)"),
    ("Parlament & Massenarbeit", "Parliament & Mass Work"),
    ("Berater – eine Aktion ist verfügbar.", "Advisors – an action is available."),
    ("Berater – nächste Aktion in 1 Monat.", "Advisors – next action in 1 month."),
    ("Berater – nächste Aktion in ", "Advisors – next action in "),
    (" Monaten.", " months."),
    ("Die bürgerliche Regierung unter Wilhelm Marx ist zerbrochen. Für Mai dieses Jahres sind Reichstagswahlen angesetzt.", "The bourgeois government under Wilhelm Marx has collapsed. Reichstag elections are scheduled for May."),
    ("Karte zurück auf die Hand legen.", "Return card to hand."),
    ("Zurück zum Hauptmenü", "Return to main"),
    ("Weiter...", "Continue..."),

    # Status UI
    ("Verfügbare Ressourcen:", "Resources available:"),
    ("KPD-Position:", "KPD position:"),
    ("Einheitsfront-Regierung", "United Front Government"),
    ("Räterepublik", "Council Republic"),
    ("Interne Abweichung (Dissent):", "Internal dissent:"),
    ("KPD-Kernwerte", "KPD Core Metrics"),
    ("Komintern-Einfluss:", "Comintern Influence:"),
    ("RFB-Stärke:", "RFB Strength:"),
    ("Militanz:", "Militancy:"),
    ("Streikbereitschaft:", "Strike Readiness:"),
    ("RGO/ADGB-Verhältnis:", "RGO/ADGB Relations:"),
    ("Regierung & Reichstag", "Government & Reichstag"),
    ("Reichspräsident:", "President:"),
    ("Reichskanzler:", "Chancellor:"),
    ("Reichstagszusammensetzung:", "Reichstag composition:"),
    ("Reichstagszusammensetzung", "Reichstag composition"),
    ("Sonstige:", "Others:"),
    ("Nächste Wahl:", "Next election:"),
    ("Wirtschaft", "Economics"),
    ("Arbeitslosigkeit:", "Unemployment:"),
    ("Wirtschaftswachstum:", "Economic growth:"),
    ("Beziehungen zu anderen Parteien", "Inter-party Relations"),
    ("Interne Fraktionen der KPD", "Internal Factions of the KPD"),
    ("Thälmann-Linie", "Thälmann Line"),
    ("Versöhnler", "Conciliators"),
    ("KPO / Rechte Opposition", "KPO / Right Opposition"),
    ("Linksopposition", "Left Opposition"),
    ("Stärke:", "Strength:"),
    ("Abweichung:", "Dissent:"),
    ("Paramilitärs", "Paramilitaries"),
    ("RFB-Militanz:", "RFB Militarization:"),
    ("Reichsbanner-Militanz:", "Reichsbanner Militarization:"),
    ("Stahlhelm-Militanz:", "Stahlhelm Militarization:"),
    ("SA-Militanz:", "SA Militarization:"),
    ("Staatliche Machtorgane", "State Armed Forces"),
    ("Soldaten (Loyalität:", "troops (Loyalty:"),
    ("Preußische Polizei:", "Prussian Police:"),
    ("Beamte (Loyalität:", "officers (Loyalty:"),
    ("Wahlprognose (bei sofortiger Wahl)", "Projected election results (if held now)"),
    ("Demografische Verteilung", "Demographic breakdown"),
    ("Arbeiter:", "Workers:"),
    ("Erwerbslose:", "Unemployed:"),
    ("Neuer Mittelstand:", "New Middle Class:"),
    ("Alter Mittelstand:", "Old Middle Class:"),
    ("Landbevölkerung:", "Rural:"),
    ("Katholiken:", "Catholics:"),
    ("Unterstützung für die Republik:", "Support for the Republic:"),
    ("Tsd.", "k"),

    # Library / Archive
    ("KPD-Archiv (1928–1934)", "KPD Archive (1928–1934)"),
    ("Hier findest du Hintergrundinformationen zur Weimarer Republik, der Geschichte der KPD, den Fraktionen sowie aktuelle Diagramme und Wahlstatistiken.", "Background information on the Weimar Republic, KPD history, internal factions, plus live charts and election statistics."),
    ("Das politische System der Weimarer Republik", "The Political System of the Weimar Republic"),
    ("Geschichte der KPD & Arbeiterbewegung (1914–1928)", "History of the KPD & Labor Movement (1914–1928)"),
    ("Aktuelle Regierung & Reichstag", "Current Government & Reichstag"),
    ("Interne Fraktionen der KPD & Kernmechaniken", "Internal KPD Factions & Core Mechanics"),
    ("Parteien der Weimarer Republik", "Parties of the Weimar Republic"),
    ("Paramilitärs & Staatsgewalt", "Paramilitaries & State Forces"),
    ("Diagramme & Statistiken", "Charts & Statistics"),
    ("Archiv verlassen.", "Exit archive."),
    ("Wahlergebnisse im Verlauf", "Election History"),
    ("Noch keine Wahlen seit Spielbeginn.", "No elections held yet since game start."),
    ("Entwicklung der Parteizustimmung", "Party Support History"),
    ("Im historischen Modus deaktiviert.", "Disabled in historical mode."),
    ("Wirtschaftsentwicklung", "Economic History"),

    # Advisors & Cards (Titles & Subtitles & Common Labels)
    ("Nächste Berateraktion in ", "Next advisor action in "),
    ("Nicht genügend Ressourcen.", "Not enough resources."),
    ("Der RFB ist verboten.", "The RFB is banned."),
    ("RFB-Großaufmarsch", "RFB Mass Rally"),
    ("Parteidisziplin durchsetzen", "Enforce Party Discipline"),
    ("Komintern-Rücksprache", "Consult the Comintern"),
    ("Einheitsfront-Sondierung", "United Front Soundings"),
    ("Gewerkschafts-Brückenschlag", "Trade Union Bridge-Building"),
    ("Tagesordnung bereinigen", "Clear the Agenda"),
    ("Antifaschistischer Massenappell", "Antifascist Mass Appeal"),
    ("Frauen- & Solidaritätskampagne", "Women's & Solidarity Campaign"),
    ("Sondersammlung für die Parteikasse", "Emergency Party Fundraising"),
    ("Betriebsräte-Offensive", "Factory Council Offensive"),
    ("Bündnis mit dem ADGB", "Alliance with the ADGB"),
    ("Zellenapparat straffen", "Tighten Cell Apparatus"),
    ("Rote Hilfe & Parteifinanzen", "Red Aid & Party Finances"),
    ("AIZ-Medienoffensive", "AIZ Media Offensive"),
    ("IAH-Solidaritätssammlung", "IAH Solidarity Drive"),
    ("Antifaschistischer Kulturkongress", "Antifascist Cultural Congress"),
    ("Berliner Zellen-Offensive", "Berlin Factory Cell Offensive"),
    ("RGO-Streikleitung aufbauen", "Build RGO Strike Leadership"),
    ("Kritik am Moskauer Apparat", "Criticize Moscow Apparatus"),
    ("Revolutionäre Betriebsräte", "Revolutionary Workers' Councils"),
    ("Geheime Reichswehr-Aufrüstung enthüllen", "Expose Secret Reichswehr Rearmament"),
    ("Appell an die linke Intelligenz", "Appeal to Leftist Intelligentsia"),

    ("Betriebszellen", "Factory Cells"),
    ("RFB-Mobilisierung", "RFB Mobilization"),
    ("Einheitsfront-Verhandlungen", "United Front Negotiations"),
    ("Streikkassen & Erwerbslose", "Strike Funds & Unemployed"),
    ("ZK-Führung umbilden", "Shuffle CC Leadership"),
    ("Die Rote Fahne & Arbeiterpresse", "Die Rote Fahne & Workers' Press"),
    ("Antifaschistische Aktion", "Antifascist Action"),
    ("Bauern- & Landarbeiter-Agitation", "Peasant & Farmhand Agitation"),
    ("Komintern & Sowjetunion", "Comintern & Soviet Union"),
    ("Wahlkampf & Massenkundgebungen", "Election Campaign & Mass Rallies"),
    ("Rote Hilfe & Rechtsschutz", "Red Aid & Legal Defense"),
    ("KJVD & Rote Jungfront", "KJVD & Red Young Front"),
    ("Proletarische Frauenbewegung", "Proletarian Women's Movement"),
    ("Arbeitersport, Agitprop & Kultur", "Workers' Sports, Agitprop & Culture"),
    ("Parteilinie & Marxismus-Leninismus", "Party Line & Marxism-Leninism"),
    ("Fraktionskämpfe schlichten", "Mediate Factional Disputes"),
    ("Häuser- & Versammlungsschutz", "Building & Rally Defense"),
    ("Reichserwerbslosen-Ausschuss", "National Unemployed Committee"),
    ("Hauptfeind bestimmen", "Identify Main Enemy"),
    ("Agitation in Polizei & Reichswehr", "Agitation in Police & Reichswehr"),
    ("Reichstagsfraktion & Anträge", "Reichstag Faction & Motions"),
    ("Rote Kommunalpolitik", "Red Municipal Politics"),
    ("Reichsbetriebsräte-Kongress", "National Factory Councils Congress"),
    ("Mieterstreiks & Wohnungsnot", "Rent Strikes & Housing Crisis"),
    ("Antimilitaristische Kampagne", "Antimilitarist Campaign"),
    ("Sozial- & Arbeitslosenanträge", "Social & Unemployment Bills"),
    ("Demokratische Planwirtschaft", "Democratic Planned Economy"),
    ("Enteignung von Konzernen & Junkern", "Expropriate Corporations & Junkers"),
    ("Polizei demokratisieren & SA entwaffnen", "Democratize Police & Disarm SA"),
    ("Klassenjustiz brechen", "Break Class Justice"),
    ("Bündnis mit der Sowjetunion", "Alliance with the Soviet Union"),
    ("Sechsstundentag & Arbeiterrechte", "Six-Hour Day & Workers' Rights"),
    ("Kabinett", "Cabinet"),

    # Key Events & Endings
    ("Reichstagswahlen", "Reichstag Elections"),
    ("Ergebnisse auszählen...", "Count the results..."),
    ("Wahlergebnis", "Election Results"),
    ("Partei", "Party"),
    ("Stimmenanteil", "Vote share"),
    ("Veränderung", "Change"),
    ("Mögliche Mehrheiten:", "Potential majorities:"),
    ("Arbeiter-Einheitsfront (KPD + SPD):", "Workers' United Front (KPD + SPD):"),
    ("Große Koalition (SPD + Z + BVP + ", "Grand Coalition (SPD + Z + BVP + "),
    ("Rechtskoalition (Z + BVP + DVP + DNVP + Sonstige):", "Right-wing Coalition (Z + BVP + DVP + DNVP + Others):"),
    ("Faschistisch-reaktionärer Block (NSDAP + DNVP):", "Fascist-Reactionary Bloc (NSDAP + DNVP):"),
    ("Die KPD gewinnt die absolute Mehrheit im Reichstag!", "The KPD wins an absolute majority in the Reichstag!"),
    ("Der SPD eine Arbeiter-Einheitsfront-Regierung (KPD + SPD) anbieten.", "Offer the SPD a Workers' United Front Government (KPD + SPD)."),
    ("In kompromissloser Opposition bleiben – die bürgerlichen Parteien und die SPD bilden die Regierung.", "Remain in uncompromising opposition — the bourgeois parties and SPD form the government."),
    ("Aus der Opposition heraus Einheitsfront-Druck auf die SPD-Basis ausüben.", "Exert united-front pressure on the SPD rank-and-file from opposition."),

    ("Die Wittorf-Affäre", "The Wittorf Affair"),
    ("Wittorf-Affäre", "Wittorf Affair"),
    ("Blutmai 1929", "Bloody May 1929"),
    ("Weltwirtschaftskrise (Schwarzer Donnerstag)", "Great Depression (Black Thursday)"),
    ("Volksbegehren gegen den Panzerkreuzer A", "Referendum Against Panzerkreuzer A"),
    ("12. Parteitag in Berlin-Wedding", "12th Party Congress in Berlin-Wedding"),
    ("Das Bauernhilfsprogramm", "The Peasant Aid Program"),
    ("Die Harzburger Front", "The Harzburg Front"),
    ("Der Preußenschlag", "The Prussian Coup"),
    ("Der Berliner BVG-Streik", "The Berlin BVG Transit Strike"),
    ("Brünings Notverordnungen & Reichstagsauflösung", "Brüning's Emergency Decrees & Reichstag Dissolution"),
    ("Deutsche Bankenkrise 1931", "German Banking Crisis 1931"),
    ("Reichspräsidentenwahl 1932", "1932 Presidential Election"),
    ("Der Ruhreisenstreit", "The Ruhr Iron Dispute"),
    ("Kellogg-Briand-Pakt & Kriegsgefahr", "Kellogg-Briand Pact & War Danger"),
    ("Young-Plan & Volksbegehren der Rechten", "Young Plan & Far-Right Referendum"),
    ("Der Berliner Sklarek-Skandal", "The Berlin Sklarek Scandal"),
    ("Bruch der Großen Koalition", "Collapse of the Grand Coalition"),
    ("Programm zur nationalen und sozialen Befreiung", "Program for National and Social Liberation"),
    ("Volksentscheid in Preußen 1931", "1931 Prussian Landtag Referendum"),
    ("Die Boxheimer Dokumente", "The Boxheim Documents"),
    ("Kabinett der Barone (Franz von Papen)", "Cabinet of Barons (Franz von Papen)"),
    ("Altonaer Blutsonntag", "Altona Bloody Sunday"),
    ("Kabinett Schleicher & Querfront-Pläne", "Schleicher Cabinet & Querfront Schemes"),
    ("Ultimatum aus Moskau", "Ultimatum from Moscow"),
    ("Aufhebung des RFB-Verbots", "Lifting the RFB Ban"),
    ("Putsch der Reaktion!", "Reactionary Coup!"),
    ("Stunde der Entscheidung", "Hour of Decision"),
    ("Januar 1933: Entscheidung über Deutschland", "January 1933: Decision for Germany"),
    ("Hitler ergreift die Macht", "Hitler Takes Power"),
    ("Eine Einheitsfront-Regierung mit Planwirtschaft und Enteignungen bilden!", "Form a United Front Government with planned economy and expropriations!"),
    ("Den landesweiten Generalstreik gegen den Faschismus ausrufen!", "Call a nationwide General Strike against fascism!"),
    ("Den revolutionären Aufstand wagen und die Deutsche Räterepublik ausrufen!", "Launch the revolutionary uprising and proclaim the German Council Republic!"),
    ("Noch nicht losschlagen – den Kampf in den Betrieben fortsetzen.", "Do not strike yet — continue building strength in the factories."),
    ("Sieg der Einheitsfront-Regierung: Planwirtschaft und Enteignungen", "Victory of the United Front Government: Planned Economy and Expropriations"),
    ("Triumph des Generalstreiks: Faschismus gestoppt", "Triumph of the General Strike: Fascism Stopped"),
    ("Die Deutsche Räterepublik", "The German Council Republic"),
    ("Faschistische Diktatur und Verbot der KPD", "Fascist Dictatorship and Banning of the KPD"),

    # Common terms inside subtitles/descriptions
    ("Ressourcen", "resources"),
    ("Streikbereitschaft", "Strike Readiness"),
    ("Komintern-Einfluss", "Comintern Influence"),
    ("SPD-Beziehung", "SPD relation"),
    ("Arbeiter-KPD", "Workers KPD"),
    ("Erwerbslose-KPD", "Unemployed KPD"),
    ("Neuer Mittelstand-KPD", "New Middle KPD"),
    ("Landbevölkerung-KPD", "Rural KPD"),
    ("RFB-Stärke", "RFB Strength"),
    ("RFB-Militanz", "RFB Militancy"),
    ("SA-Stärke", "SA Strength"),
    ("Benötigt", "Requires"),
    ("aktuell", "currently"),
    ("mind.", "min."),
    ("benötigt", "required"),

    # Custom Difficulty, Election Simulation, Credits, Game Over & Achievements
    ("Schwierigkeit anpassen", "Customize Difficulty"),
    ("Schwierigkeitseinstellungen (KPD)", "Difficulty Settings (KPD)"),
    ("Start-Ressourcen der Partei:", "Starting party resources:"),
    ("Einnahmen aus Sammlungen:", "Fundraising income:"),
    ("Jährliche Parteibeiträge:", "Annual party income:"),
    ("Staatshaushalt (bei Regierungsbeteiligung):", "Starting government budget:"),
    ("Start-Abweichung (Dissent):", "Starting dissent:"),
    ("Beziehung zur SPD:", "Relations with SPD:"),
    ("Start-Stärke RFB (in Tsd.):", "Starting RFB strength (in thousands):"),
    ("Start-Komintern-Einfluss (%):", "Starting Comintern influence (%):"),
    ("Start-Streikbereitschaft (%):", "Starting strike readiness (%):"),
    ("Historischer Modus:", "Historical mode:"),
    ("Führungsumbildung angepinnt:", "Shuffle leadership pinned card:"),
    ("Kabinett-Karte angepinnt:", "Cabinet pinned card:"),
    ("Speichern/Laden:", "Saving/loading:"),
    ("Kartenhand-Größe:", "Hand size:"),
    ("Karten auf die Hand zurücklegen:", "Returning cards to hand:"),
    ("Deaktiviert", "Disabled"),
    ("Aktiviert", "Enabled"),
    ("Leicht (35)", "Easy (35)"),
    ("Normal (25)", "Normal (25)"),
    ("Schwer (15)", "Hard (15)"),
    ("Leicht", "Easy"),
    ("Schwer", "Hard"),

    ("1928 Historisches Szenario", "1928 historical scenario"),
    ("1930 Historisches Szenario", "1930 historical scenario"),
    ("1932 (Juli) Historisches Szenario", "1932 (July) historical scenario"),
    ("Das deutsche Wahlsystem ist ein Verhältniswahlrecht ohne Sperrklausel.", "The German electoral system is proportional representation without an electoral threshold."),
    ("Wahlergebnis (Simulation):", "Election results (Simulation):"),
    ("Weimarer Koalition (SPD + Z + DDP):", "Weimar Coalition (SPD + Z + DDP):"),
    ("Rechtsradikale Mehrheit (NSDAP + DNVP):", "Far-right majority (NSDAP + DNVP):"),
    ("Zurück zum Startmenü", "Back to start menu"),

    ("Fork von *Social Democracy: An Alternate History* (geschrieben und entwickelt von **Autumn Chen**, Dendrynexus / Dendry von Ian Millington).", "Fork of *Social Democracy: An Alternate History* (written and developed by **Autumn Chen**, Dendrynexus / Dendry by Ian Millington)."),
    ("Historische Fotografien & Porträts: Wikimedia Commons / Bundesarchiv / Deutsche Fotothek.", "Historical photographs & portraits: Wikimedia Commons / Bundesarchiv / Deutsche Fotothek."),
    ("Historische Arbeiter- & KPD-Lieder: Wikimedia Commons / Internet Archive.", "Historical workers' & KPD songs: Wikimedia Commons / Internet Archive."),
    ("Bücher & Quellen", "Books & Sources"),
    ("Fachartikel", "Articles"),
    ("Bildquellen (Original)", "Image sources (Original)"),
    ("Musikquellen (Original)", "Music sources (Original)"),
    ("Zurück", "Back"),

    ("Spielende", "End"),
    ("Spiel beenden.", "End game."),
    ("Langanhaltender Bürgerkrieg gegen den Faschismus", "Protracted Civil War Against Fascism"),
    ("1934: Der Faschismus wurde aufgehalten", "1934: Fascism Was Stopped"),
    ("Erfolge (KPD-Edition)", "Achievements (KPD Edition)"),
    ("KPD-Erfolge", "KPD Achievements"),
    ("Abgeschlossene Erfolge (aktueller Lauf)", "Completed Achievements (Current Run)"),

    # New mirrored events
    ("Bürgerkrieg in Deutschland", "Civil War in Germany"),
    ("Zum Spielende", "Proceed to Ending"),
    ("Gründung der SAPD", "Founding of the SAPD"),
    ("Der Weltbühne-Prozess", "The Weltbühne Trial"),
    ("Kapitalstreik & Unternehmer-Sabotage", "Capital Strike & Employer Sabotage"),
    ("Konferenz von Lausanne", "Lausanne Conference"),
    ("Tod von Clara Zetkin", "Death of Clara Zetkin"),
    ("Februarkämpfe in Österreich 1934", "Austrian Civil War (February 1934)"),
    ("1934: Ein neues Kapitel für Deutschland", "1934: A New Chapter for Germany"),
    ("Zur Abschlussauswertung", "To Final Evaluation"),

    # Common card/event UI phrases
    ("Keine Sonderaktion", "No special action"),
    ("Keine Aktion", "No action"),
    ("Keine Kampagne", "No campaign"),
    ("Kuratierte Mods:", "Curated mods:"),
    ("URL einer Mod eingeben:", "Enter a mod's URL:"),
    ('<button id="submit">Laden</button>', '<button id="submit">Submit</button>'),
    ("Ja – zu den Waffen!", "Yes — to arms!"),
    ("Wir sind nicht stark genug.", "We are not strong enough."),

    # Remaining KPD event/card/achievement translations
    ("Die Mehrheit des Zentralkomitees weist die Einmischung zurück. Die KPD wird zu einer unabhängigen deutschen Arbeiterpartei, was eine breite Einheitsfront deutlich erleichtert.", "The Central Committee majority rejects the interference. The KPD becomes an independent German workers' party, making a broad United Front much easier."),
    ("Entgegen dem Zögern der Reformisten schließen sich SPD-Basis, ADGB-Gewerkschaften und KPD-Betriebszellen zum sofortigen Generalstreik zusammen. Preußen steht still, Papens Staatsstreich bricht zusammen – die Arbeiterklasse stoppt die Konterrevolution!", "Defying reformist hesitation, the SPD rank-and-file, ADGB unions, and KPD factory cells unite in an immediate general strike. Prussia stands still, Papen's coup collapses — the working class stops the counterrevolution!"),
    ("Gemeinsame Kundgebungen von KPD und SAPD stärken die Einheitsfrontbewegung.", "Joint rallies by the KPD and SAPD strengthen the United Front movement."),
    ("Aus den Großbetrieben, Häfen und Bergwerken schallt der Ruf zum Generalstreik durch ganz Deutschland. RGO und ADGB stehen Seite an Seite, Eisenbahnen und Kraftwerke stehen still. Ohne Unterstützung bricht der faschistische Putschversuch zusammen – die Arbeiterklasse hat die Republik vor dem Untergang gerettet.", "From the major factories, ports, and mines, the call for a general strike echoes across Germany. RGO and ADGB stand side by side; railways and power plants grind to a halt. Deprived of support, the fascist coup attempt collapses — the working class has saved the republic from ruin."),
    ("Ihr Vermächtnis der proletarischen Einheitsfront gegen den Faschismus hochhalten!", "Uphold her legacy of the proletarian United Front against fascism!"),
    ("Im Juni 1933 stirbt Clara Zetkin im Alter von 75 Jahren. Ihr Leben lang kämpfte sie für Frauenemanzipation, Frieden und die Einheit der Arbeiterklasse gegen Krieg und Faschismus.", "In June 1933, Clara Zetkin dies at the age of 75. Throughout her life she fought for women's emancipation, peace, and the unity of the working class against war and fascism."),
    ("Antifaschistische Einheitsfront & gemeinsames Krisenprogramm mit SPD/ADGB.", "Anti-fascist United Front & joint crisis program with SPD/ADGB."),
    ("Sofortige Bewaffnung des Selbstschutzes und Einheitsfront-Appell an Reichsbanner & SPD!", "Immediate arming of self-defense units and a United Front appeal to the Reichsbanner & SPD!"),
    ("Scharfe Abgrenzung zur KPO – keine Tolerierung rechter Abweichungen!", "Sharp demarcation from the KPO — no toleration of right-wing deviations!"),
    ("Alle Kräfte für die „Antifaschistische Aktion“ und Einheitsfront bündeln!", "Unite all forces for \"Antifascist Action\" and the United Front!"),
    ("Über sechs Millionen Menschen sind ohne Arbeit. Die Wirtschaft liegt am Boden, die Notverordnungen treiben Millionen in die Verzweiflung. 1932 wird entscheiden, ob der Faschismus oder die Arbeiterklasse siegt.", "Over six million people are unemployed. The economy is in ruins, and emergency decrees drive millions into despair. 1932 will decide whether fascism or the working class prevails."),
    ("Klare antifaschistische Einheitsfront gegen NSDAP und Notverordnungen.", "Clear anti-fascist United Front against the NSDAP and emergency decrees."),
    ("Die SAPD als Bündnispartner für die antifaschistische Einheitsfront gewinnen!", "Win the SAPD as an ally for the anti-fascist United Front!"),
    ("Den ADGB vor Schleichers Fallen warnen und stattdessen das Einheitsfront-Angebot erneuern!", "Warn the ADGB against Schleicher's traps and renew the United Front offer instead!"),
    ("Kurskorrektur: Keine Spaltung der Gewerkschaften, Einheitsfront in den Betrieben!", "Course correction: No splitting the unions, United Front in the factories!"),
    ("Die Macht der Arbeiterklasse liegt in den Fabriken, Zechen und Verkehrsbetrieben. Wie sollen unsere Betriebszellen in diesem Monat vorgehen?", "The power of the working class lies in the factories, mines, and transport depots. How should our factory cells proceed this month?"),
    ("„Einheitsfront von unten“ – Appell direkt an die SPD-Basis", "\"United Front from below\" — appeal directly to the SPD rank-and-file"),
    ("Ideologische Ausrichtung der Partei zwischen Moskau, Einheitsfront und Opposition.", "Ideological orientation of the party between Moscow, the United Front, and the opposition."),
    ("Gramsci/Zetkin-Linie – breite Hegemonie und Einheitsfront", "Gramsci/Zetkin line — broad hegemony and United Front"),
    ("Ein geschlossener Generalstreik von RGO, ADGB und den Betriebszellen hat die faschistische Machtergreifung im Keim erstickt. Die organisierte Arbeiterklasse hat ihre Macht bewiesen und den Weg für tiefgreifende soziale Umwälzungen geöffnet.", "A united general strike by RGO, ADGB, and the factory cells has nipped the fascist seizure of power in the bud. The organized working class has proven its strength and opened the path for profound social transformation."),
    ("Sieg für die Einheitsfront", "Victory for the United Front"),
    ("Einheitsfront-Regierung", "United Front Government"),
    ("Einheitsfront", "United Front"),
    ("Räterepublik", "Council Republic"),
    ("Arbeiterklasse", "working class"),
    ("Betriebszellen", "factory cells"),
    ("Streikbereitschaft", "strike readiness"),
    ("Komintern-Einfluss", "Comintern influence"),
    ("Abweichung", "dissent"),

    ("RGO/ADGB", "RGO/ADGB"),
    ("Sozialismus", "Socialism"),
    ("Dissent", "Dissent"),
    ("KPD", "KPD"),
]

# Sort longest-first so longer phrases always match before shorter substrings
REPLACEMENTS.sort(key=lambda x: len(x[0]), reverse=True)


# Sichtbare Texte, die innerhalb von JavaScript-Blöcken stehen (Beraterleiste, Diagramme)
CODE_REPLACEMENTS = [
    ("'Berater – eine Aktion ist verfügbar.'", "'Advisors – an action is available.'"),
    ("'Berater – nächste Aktion in 1 Monat.'", "'Advisors – next action in 1 month.'"),
    ("'Berater – nächste Aktion in '", "'Advisors – next action in '"),
    ("' Monaten.'", "' months.'"),
    ('"legend": "Zentrum"', '"legend": "Center"'),
    ('"name": "Zentrum"', '"name": "Center"'),
    ('"legend": "Sonstige"', '"legend": "Others"'),
    ('"name": "Sonstige"', '"name": "Others"'),
    ("'other': 'Sonstige'", "'other': 'Others'"),
    ("'unemployment': 'Arbeitslosigkeit'", "'unemployment': 'Unemployment'"),
]


def translate_code(code):
    for de, en in CODE_REPLACEMENTS:
        code = code.replace(de, en)
    return code


def translate_text(s: str) -> str:
    if not isinstance(s, str) or not s:
        return s
    if s in EXACT_TRANSLATIONS:
        return EXACT_TRANSLATIONS[s]
    stripped = s.strip()
    if stripped in EXACT_TRANSLATIONS:
        lead = s[:len(s) - len(s.lstrip())]
        trail = s[len(s.rstrip()):]
        return lead + EXACT_TRANSLATIONS[stripped] + trail
    out = s
    for de, en in REPLACEMENTS:
        if de in out:
            out = out.replace(de, en)
    return out


def walk_and_translate(node):
    if isinstance(node, dict):
        for k, v in list(node.items()):
            # In JS-Blöcken nur die bekannten Anzeigetexte ersetzen, nie die Logik
            if k == "$code" and isinstance(v, str):
                node[k] = translate_code(v)
                continue
            # Never touch JS logic expressions or condition predicates
            if k in ("$code", "viewIf", "chooseIf", "stateDependencies"):
                continue
            # Only translate display text fields, never scene/option IDs or logic expressions
            if k in ("title", "subtitle", "unavailableSubtitle", "content", "legend", "name"):
                if isinstance(v, str):
                    node[k] = translate_text(v)
                else:
                    walk_and_translate(v)
            elif k in ("onArrival", "onDeparture", "onDisplay"):
                for action in v if isinstance(v, list) else [v]:
                    if isinstance(action, dict):
                        walk_and_translate(action)
            elif k in ("options", "sections", "paragraphs", "children", "content"):
                walk_and_translate(v)
            else:
                walk_and_translate(v)
    elif isinstance(node, list):
        for i, item in enumerate(node):
            if isinstance(item, str):
                node[i] = translate_text(item)
            else:
                walk_and_translate(item)


def main():
    with open(SRC, "r", encoding="utf-8") as f:
        data = json.load(f)

    data["title"] = "KPD: An Alternate History"
    for qname, entries in QDISPLAYS_EN.items():
        if qname in data.get("qdisplays", {}):
            data["qdisplays"][qname]["content"] = entries

    walk_and_translate(data.get("scenes", {}))

    with open(DST, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    print(f"Wrote {DST} ({os.path.getsize(DST)} bytes)")

    # Content & Integrity Audit
    scenes = data.get("scenes", {})
    tl = data.get("tagLookup", {})
    print("=== KPD CONTENT AUDIT ===")
    print("kpd_party_affairs cards:", len(tl.get("kpd_party_affairs", [])))
    print("kpd_govt_affairs cards:", len(tl.get("kpd_govt_affairs", [])))
    print("advisor cards:", len(tl.get("advisor", [])))
    print("kpd_event scenes:", len(tl.get("kpd_event", [])))
    print("kpd_endings scenes:", len(tl.get("kpd_endings", [])))
    q_errors = [k for k, v in data.get("qdisplays", {}).items() if not isinstance(v, dict) or "content" not in v]
    print("qdisplay structure errors:", len(q_errors), q_errors)
    print("total scenes:", len(scenes))


if __name__ == "__main__":
    main()
