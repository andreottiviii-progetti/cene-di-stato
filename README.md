# Le cene di Stato

I menù di 50 pranzi e cene ufficiali del Presidente della Repubblica, con il racconto dei vini e delle cantine.

Pagina: https://andreottiviii-progetti.github.io/cene-di-stato/

## Dati
- `dati/menu_tutti.json`: tutti i menù (piatti, vini, cantine, annate, fonti).
- `dati/vini_classificazione.json`: tipo, regione e grado di certezza di ogni vino.
- `dati/vini.csv`, `dati/piatti.csv`, `dati/vini_distinti.csv`: le stesse informazioni in tabella.

## Fonti
- Menù di Giorgio Napolitano (2008-2014): Archivio storico della Presidenza della Repubblica, Portale storico, Diario storico. Licenza [CC BY-NC 2.5 IT](https://creativecommons.org/licenses/by-nc/2.5/it/). Ogni menù rimanda alla sua scheda.
- Menù di Sergio Mattarella: ricostruiti dalla stampa, con gli articoli usati e il grado di affidabilità.

I dati si riusano alle stesse condizioni: citazione della fonte, nessun uso commerciale. Questo progetto non è collegato alla Presidenza della Repubblica.

## Come si rigenera la pagina
```
python strumenti/unisci_menu.py
python pagina/g_costruisci.py
```
