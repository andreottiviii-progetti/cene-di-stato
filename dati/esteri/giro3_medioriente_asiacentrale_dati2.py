# -*- coding: utf-8 -*-
# Dati giro3 medioriente_asiacentrale - lotto 2
V = lambda vino, cantina=None, annata=None, tipo="altro", paese=None, regione=None: {
    "vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo,
    "paese_vino": paese, "regione_vino": regione}

DATI = [
{
 "paese": "Spagna",
 "data": "2022-05-17",
 "ospitante": "Re Felipe VI e regina Letizia",
 "ospite": "Tamim bin Hamad Al Thani (Emiro del Qatar) e consorte, visita di Stato",
 "occasione": "Cena di gala per l'emiro, circa 100 invitati (tra cui il premier Sanchez e dirigenti d'impresa)",
 "luogo": "Comedor de Gala, Palazzo Reale, Madrid",
 "piatti": [
  "Asparagi bianchi e verdi con tartare di ventresca di tonno",
  "Cernia (mero) con riso cremoso (arroz meloso)",
  "Ciliegie, formaggio fresco e pepe del Sichuan",
 ],
 "vini": [
  V("Acqua", None, None, "altro", "Spagna", None),
  V("Succo di frutta", None, None, "altro", "Spagna", None),
 ],
 "fonti": [
  "https://www.elindependiente.com/espana/2022/05/17/sin-carne-sin-vino-y-con-un-regalo-para-letizia-los-detalles-de-la-cena-con-el-emir-de-qatar-y-la-jequesa/amp/",
 ],
 "tipo_fonte": "stampa",
 "affidabilita": "alta",
 "note": "[aperta] El Independiente, 17/5/2022: menu dello chef Ramon Freixa, senza carne e senza vino secondo le regole islamiche. Il giornale scrive che e' prassi non servire vino ai capi di Stato musulmani: acqua e succo come uniche bevande. Il menu e' riassunto in spagnolo, non il testo del cartoncino.",
},
{
 "paese": "Corea del Sud",
 "data": "2026-09-16",
 "ospitante": "Presidente Lee Jae-myung e Kim Hye-kyung",
 "ospite": "Leader dei cinque paesi dell'Asia centrale (Kazakistan, Uzbekistan, Kirghizistan, Tagikistan, Turkmenistan), primo vertice Corea-Asia centrale",
 "occasione": "Cena ufficiale del primo vertice Corea-Asia centrale",
 "luogo": "Albergo a Seul (nome non indicato)",
 "piatti": [
  "Shashlik della Via della Seta di manzo coreano (hanwoo) e agnello (reinterpretazione coreana dello shashlik dell'Asia centrale)",
  "Eomandu (ravioli di pesce di cucina di corte coreana) abbinati ai manti dell'Asia centrale",
  "Kimchi di carote (tradizione dei coreani dell'Asia centrale, i Koryo-saram)",
  "Dessert a base di mela (frutto originario dell'Asia centrale) e ginseng rosso coreano",
 ],
 "vini": [
  V("'O' (bevanda frizzante analcolica di tè verde di Boseong e mela), usata per il brindisi", None, None, "altro", "Corea del Sud", None),
 ],
 "fonti": [
  "https://supple.kr/news/cmu46lee1001jgcf4lgpf1kgb",
 ],
 "tipo_fonte": "stampa",
 "affidabilita": "media",
 "note": "[aperta] Articolo di agenzia (supple.kr, 16/9/2026) aperto e letto: menu e brindisi con bevanda analcolica scelta per rispetto della cultura islamica dei paesi ospiti. Yonhap (non aperto) conferma 'menu coreano con ingredienti dell'Asia centrale'. Un'altra fonte indicava presenti Tagikistan e Turkmenistan: la presenza di Tokayev e Mirziyoyev alla cena non e' confermata nelle pagine lette. Il sito del ministero degli Esteri (mofa.go.kr) e' stato aperto ma parlava solo dei business forum.",
},
]
