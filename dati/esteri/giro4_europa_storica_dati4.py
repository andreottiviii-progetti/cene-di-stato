# Svezia: galamiddag di Stato dalle pagine ufficiali della Casa reale (kungahuset.se, archivio notizie). Solo piatti: la corte non pubblica i vini.
LISTA = []
K = "https://www.kungahuset.se/arkiv/"
def SV(data, ospite, occ, piatti, url, note, aff="alta"):
    LISTA.append(E("Svezia", data, "Re Carlo XVI Gustavo e regina Silvia (Svezia)", ospite, occ, "Palazzo Reale di Stoccolma, Karl XI:s galleri (ricevimento nel Vita Havet)", piatti, [], [url], "ufficiale", aff, note))

SV("2013-03-11", "Presidente Abdullah Gül e signora Hayrünnisa Gül (Turchia), visita di Stato 11-13 marzo 2013", "Galamiddag di Stato",
   ["Spetskålsrullad fylld med pilgrimsmousseline och Kamtjatka-krabba, forellromsvinägrett och jungfrusallad (involtino di cavolo cappuccio con mousseline di capesante e granchio reale, vinaigrette di uova di trota, insalata)",
    "Gösfilé stekt på skinnsidan med smörsås, svart tryffelrisotto och karamelliserad endive (filetto di lucioperca con burro fuso, risotto al tartufo nero, indivia caramellata)",
    "Helstekt oxfilé från Nobisgårdar med schalottenlökskrisp, oxsvanssås, sotad purjolök och syrliga Puy-linser (filetto di manzo intero con scalogno croccante, salsa di coda di bue, porro, lenticchie di Puy)",
    "Körsbärsmousse med torronekärna och kaffeglass (mousse di ciliegie con torrone e gelato al caffè)"],
   K + "aldre-nyheter/2013-03-13-statsbesok-fran-turkiet", "Pagina ufficiale della Casa reale (13/3/2013) con il menù; nessun vino indicato. Lista ospiti anche in PDF sulla stessa pagina. [aperta]")

SV("2018-01-17", "Presidente Guðni Th. Jóhannesson e signora Eliza Reid (Islanda), visita di Stato 17-19 gennaio 2018", "Galamiddag di Stato",
   ["Confit på röding med örter, picklade granskott, forellromsvinägrett och gräslöksolja (confit di salmerino con erbe, germogli d'abete sottaceto, vinaigrette di uova di trota, olio di erba cipollina)",
    "Smörbakad torskfilé med rökta torskkinder, brandade och pepparrotssmörsås (filetto di merluzzo al burro con guanciale di merluzzo affumicato, brandade, salsa al burro e rafano)",
    "Helstekt dovhjortytterfilé med bräckt anklever, potatisfondant, viltsky med svart Périgordtryffel och spröda spenatblad (filetto di daino con fegato d'anatra, patate fondant, salsa di selvaggina al tartufo nero, spinaci)",
    "Citronmousse med yoghurtglass och maränger (mousse al limone con gelato allo yogurt e meringhe)"],
   K + "aldre-nyheter/2018-01-17-statsbesok-fran-island---dag-1", "Pagina ufficiale della Casa reale (primo giorno della visita); nessun vino indicato. [aperta]")

SV("2019-06-14", "Presidente Moon Jae-in e signora Kim Jung-sook (Corea del Sud), visita di Stato 14-15 giugno 2019", "Galamiddag di Stato",
   ["Vit sparris med kräm på ramslök, älvdalsrom, crudité på rädisor och rågkrisp (asparagi bianchi con crema di aglio orsino, uova di coregone di Älvdalen, ravanelli, cracker di segale)",
    "Smörbakad gös, Puylinser, saltbakade betor och blåmusselsås (lucioperca al burro, lenticchie di Puy, barbabietole al sale, salsa di cozze)",
    "Svensk kalvfilénoisette med örttäcke, inkokt kronärtskocka, bakad lök och dragonsky (noisette di vitello svedese in crosta d'erbe, carciofo, cipolla al forno, salsa all'dragoncello)",
    "Rabarbermousse med inkokt rabarber, glass på gräddfil och salta chokladsmulor (mousse di rabarbaro, gelato di panna acida, briciole di cioccolato salato)"],
   K + "aldre-nyheter/2019-06-14-statsbesok-fran-republiken-korea---dag-1", "Pagina ufficiale della Casa reale (primo giorno della visita); nessun vino indicato. [aperta]")

SV("2024-04-23", "Presidente Alexander Stubb e signora Suzanne Innes-Stubb (Finlandia), visita di Stato 23-24 aprile 2024", "Galamiddag di Stato",
   ["Färsk stenbitsrom med blomkål, primörer, dillolja, hollandaise och citron (uova fresche di lompo con cavolfiore, verdure primaverili, olio d'aneto, olandese, limone)",
    "Isländsk marulk med spritärter, confiterad potatis, svartvinbärsblad och lättrökt smörsås (rana pescatrice islandese con piselli, patate confit, foglie di ribes nero, salsa al burro leggermente affumicata)",
    "Vårlamm från Mälardalen med salvia, rosmarin, ramslök, lavendel, kronärtskocka barigoule och lammsky (agnello primaverile del Mälardalen con salvia, rosmarino, aglio orsino, lavanda, carciofo alla barigoule)",
    "Inkokt rabarber med tahitivanilj, citronverbena och myskmadra (rabarbaro cotto con vaniglia di Tahiti, cedrina e asperula)"],
   K + "nyheter/2024-04-24-statsbesok-fran-finland", "Pagina ufficiale della Casa reale (24/4/2024); nessun vino indicato. [aperta]")

SV("2025-05-06", "Presidente Halla Tómasdóttir e marito Björn Skúlason (Islanda), visita di Stato 6-8 maggio 2025", "Galamiddag di Stato",
   ["Inkokt kronärtskocka och ramslök med Wrångebäcksost och timjansvinägrett (carciofo cotto e aglio orsino con formaggio Wrångebäck e vinaigrette al timo)",
    "Lättrökt regnbågslax med nässlor, fänkålsfrön och primörer (trota iridea leggermente affumicata con ortiche, semi di finocchio e verdure primaverili)",
    "Färserad skånsk kyckling med grillad kycklingsky, rostad vitlök och rosmarin (pollo scanese farcito con salsa di pollo grigliato, aglio arrostito e rosmarino)",
    "Rabarber med vårblomster, brynt smörkaka, kardemumma och gräddfilssorbet (rabarbaro con fiori di primavera, torta al burro dorato, cardamomo, sorbetto di panna acida)"],
   K + "nyheter/2025-05-06-statsbesok-fran-island", "Pagina ufficiale della Casa reale; la pagina è del 6/5/2025, giorno di apertura della visita; il galadinner è la sera del primo giorno (data della cena dedotta). Nessun vino indicato. [aperta]", "alta")

SV("2013-10-01", "Presidente Aníbal Cavaco Silva e signora Maria (Portogallo), visita di Stato", "Galamiddag di Stato (circa 160 invitati)",
   ["Anisdoftande havskräftssoppa med löjromsravioli och ångkokt fänkål (zuppa di scampi all'anice con ravioli di uova di coregone e finocchio al vapore)",
    "Helstekt vildfångad piggvar med beurre blanc smaksatt med brynt smör, rostad spetskål och bakad gulbeta från Nobis gårdar (rombo selvatico intero con beurre blanc, cavolo cappuccio arrostito, barbabietola gialla)",
    "Helstekt dovhjortytterfilé med sensommartryffelsky, höstens svampkompott, körsbärspotatis och krispig rödbeta (filetto di daino con salsa al tartufo estivo, composta di funghi, patatine, barbabietola croccante)",
    "Äpple- och chokladterrin med äpplesorbet och Calvadoskaramell (terrina di mela e cioccolato con sorbetto di mela e caramello al calvados)"],
   K + "aldre-nyheter/2013-10-03-statsbesok-fran-portugal", "Pagina ufficiale della Casa reale. Nessun vino indicato. [aperta]")

SV("2015-11-04", "Presidente Béji Caïd Essebsi e signora Saida (Tunisia), visita di Stato", "Galamiddag di Stato",
   ["Sotad och lättrökt öring med blomkålsvariation, syrligt höstäppelmos och Västervikssenapsdressing (trota affumicata con cavolfiore, purè di mele d'autunno, salsa di senape)",
    "Torskfilé bakad i brynt smör med ingefärsdoftande räksås, karamelliserad svartrot och dillpotatispuré (merluzzo al burro con salsa ai gamberetti e zenzero, scorzonera caramellata, purè all'aneto)",
    "Helstekt renkalvytterfilé med honungsstekt spetskål, timjanstekt säsongssvamp, viltsky smaksatt med grönpeppar från Madagaskar (filetto di vitello di renna con cavolo al miele, funghi al timo, salsa di selvaggina al pepe verde)",
    "Hjortronmousse och sorbet med nougatkrisp, hjortronskum och karamell med Lakkalikör (mousse e sorbetto di lampone artico con croccante di nocciola e liquore Lakka)"],
   K + "aldre-nyheter/2015-11-04-statsbesok-fran-tunisien---dag-1", "Pagina ufficiale della Casa reale. Tra gli invitati la rappresentante del Quartetto del dialogo nazionale tunisino (Nobel per la pace 2015). Nessun vino indicato. [aperta]")

SV("2022-05-17", "Presidente Sauli Niinistö e signora Jenni Haukio (Finlandia), visita di Stato", "Galamiddag di Stato",
   ["Charred mackerel from Bohuslän, iced consommé of cucumber and gooseberry with aromatic herbs and flowers (sgombro di Bohuslän scottato, consommé ghiacciato di cetriolo e uva spina)",
    "Confit of rainbow trout from Åland with asparagus from Gotland, buttered asparagus juice and trout roe (trota iridea delle Åland con asparagi di Gotland e uova di trota)",
    "Fillet of veal 'Oscar II' with langoustines from Fjällbacka, spring vegetables with tarragon and truffled veal gravy (filetto di vitello alla Oscar II con scampi di Fjällbacka)",
    "Vanilla-infused forced rhubarb with rhubarb mousse, almonds, sorrel sorbet and wild chamomile (rabarbaro alla vaniglia, mousse di rabarbaro, mandorle, sorbetto di acetosa, camomilla)"],
   "https://www.kungahuset.se/english/archive/news/2022-05-17-state-visit-from-finland", "Pagina ufficiale in inglese. Nessun vino indicato. [aperta]")

SV("2024-05-06", "Re Frederik X e regina Mary (Danimarca), visita di Stato", "Galamiddag di Stato",
   ["Dillkokt havskräfta med pepparrot, aquavit, gräslök, västerbottenost och kummin (scampi all'aneto con rafano, aquavit, erba cipollina, formaggio Västerbotten e cumino)",
    "Stekt mälargös med inkokt vit sparris, vilda örter och nässelvelouté (lucioperca del Mälaren con asparagi bianchi, erbe selvatiche, vellutata di ortica)",
    "Färserad kalv med toppmurklor, dragonört, sherry, primörer och toppmurklor 'a la crème' (vitello farcito con spugnole, dragoncello, sherry, verdure primaverili)",
    "Havtorn med pistagekrokant, örtsorbet och brynt smör (olivello spinoso con croccante di pistacchio, sorbetto alle erbe, burro nocciola)"],
   K + "nyheter/2024-05-06-statsbesok-fran-danmark", "Pagina ufficiale della Casa reale. Nessun vino indicato. [aperta]")
