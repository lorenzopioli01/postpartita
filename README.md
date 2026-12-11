# ♟ PostPartita

**Revisione post-partita gratuita, illimitata e sul tuo computer** per le partite che giochi su
chess.com e Lichess. Un clic su "Analizza" e Stockfish ti dice, mossa per mossa, cosa è stato
**Brillante**, **Migliore**, un'**Imprecisione** o un **Errore grave**, con la mossa giusta e il
perché. In più, le **statistiche su tutte le tue partite**: in quali aperture sbagli, in che fase,
con quale pezzo, e quanto ti costa il poco tempo sul cronometro.

## Installazione (una volta sola)

Ti servono **Python 3.8+** e **Stockfish** (il motore, gratuito e open source):

| Sistema | Stockfish |
|---|---|
| macOS | `brew install stockfish` |
| Linux | `sudo apt install stockfish` |
| Windows | `winget install stockfish` oppure scaricalo da [stockfishchess.org](https://stockfishchess.org/download/) |

Poi, dalla cartella che contiene questo README:

```bash
pip install .
postpartita --chesscom IL_TUO_NOME --lichess IL_TUO_NOME
```

Si apre il browser su `http://localhost:8765`. I nomi utente restano salvati: le volte successive
basta scrivere `postpartita`.

> Su Windows, se `stockfish` non viene trovato, indica il percorso dell'eseguibile:
> `postpartita --stockfish "C:\percorso\stockfish.exe"`

## Come si usa

**Dopo una partita, tre modi:**

1. **⚡ Analizza l'ultima partita**: il pulsante grande nella home. Scarica le tue ultime partite
   e analizza la più recente.
2. **Pulsante nei preferiti** (il più comodo): nella home trovi il pulsante "♟ Analizza partita".
   Trascinalo nella barra dei preferiti del browser. Quando sei su una partita di chess.com o
   Lichess, cliccalo e si apre la revisione.
3. **Incolla un link o un PGN** nella casella della home.

Nella revisione: scacchiera con frecce ← →, barra di valutazione, grafico della partita
(cliccabile), freccia verde con la mossa migliore, spiegazione di ogni errore, tempo usato per
ogni mossa e momenti chiave.

**Prova le tue mosse:** in qualsiasi momento della revisione puoi muovere i pezzi sulla
scacchiera (trascinandoli o con due clic). Stockfish valuta subito la tua mossa, la giudica
(Migliore, Imprecisione, Errore…), ti mostra la mossa migliore e come continuerebbe. Le mosse
formano una variante che puoi scorrere con ← →; **Esc** o "✕ Torna alla partita" ti riporta alla
partita vera. Se provi proprio la mossa giocata in partita, la revisione va semplicemente avanti.
La promozione è sempre a donna.

**Aperture:** nella sezione *Aperture* c'è un **corso guidato** di 46 aperture e 87 linee commentate
e verificate con Stockfish, più un'**enciclopedia** con tutte le 3.865 varianti con nome (149 famiglie,
codici ECO A00–E99) dal database aperto di Lichess, cercabili per nome anche in italiano o per codice
ECO. Nel corso guidato le linee sono: 13 col Bianco, 9 col Nero contro 1.e4, 10 contro 1.d4, 8 gambetti (tra cui Alien e Martian Gambit,
Gambetto di Re, Danese, Stafford, Budapest, Albin, Benko, Smith-Morra) e 6 trappole classiche.
- **📖 Studia**: scorri la linea con ← →; per ogni mossa c'è la spiegazione dell'idea, la freccia
  verde indica la mossa successiva.
- **🎯 Allenati**: giochi tu le mosse del tuo colore, l'app risponde con quelle dell'avversario.
  Se sbagli ti dice perché (e se la tua mossa era comunque giocabile); dopo due errori ti mostra
  la mossa giusta. Una linea è *imparata* quando la completi due volte di fila senza errori.
- **Per te**: le aperture della libreria in cui vai peggio nelle tue partite e il primo errore
  che hai fatto in apertura in ogni partita, con il link per rivederlo.

**Gioca contro Stockfish:** nella sezione *Gioca* scegli un'apertura (della libreria o scrivendo
tu le mosse, es. `1.e4 c5 2.Nf3`), il tuo colore e la forza di Stockfish (da ≈800 alla massima).
Stockfish è obbligato a seguire l'apertura imposta: tu giochi le tue mosse della linea, oppure
parti direttamente dalla posizione finale. Quando la linea finisce, o se la lasci tu, Stockfish
gioca libero. Il **coach in tempo reale** (attivo di default) giudica ogni tua mossa appena la giochi
(Migliore, Eccellente, Imprecisione, Errore grave…), con la spiegazione e la freccia della mossa
migliore; a fine partita mostra la tua accuratezza. Con **✋ Imponi mossa** annulli l'ultima mossa di Stockfish
(o lo interrompi mentre pensa) e scegli tu cosa deve giocare, muovendo un suo pezzo: utile per
vedere come gestisci una certa risposta. Le mosse imposte sono segnate in viola e restano
annotate nella partita salvata. Puoi annullare una mossa, mostrare la barra
di valutazione e, a fine partita,
mandarla alla revisione completa con un clic. Dalla pagina di ogni apertura c'è anche il pulsante
"♟ Gioca contro Stockfish" che la imposta in automatico.

**Statistiche:** premi "Analizza le ultime 20" (o quante vuoi, una alla volta) e apri
**Statistiche**:

- accuratezza partita per partita, con la media mobile
- aperture: punti, accuratezza ed errori gravi per apertura e colore
- fasi: apertura, mediogioco e finale
- **pressione del tempo**: quanti errori fai con meno di 20 s (o del 10% del tempo) e quanti
  errori giochi "di fretta", in meno di 3 secondi
- in quale tratto della partita sbagli (mosse 1–10, 11–20…)
- con quale pezzo sbagli più spesso
- per cadenza (bullet, blitz, rapid) e per colore
- **"Cosa dicono i numeri"**: frasi automatiche con i tuoi punti deboli principali

**Dal terminale:**

```bash
postpartita analizza ultima
postpartita analizza https://lichess.org/AbCdEfGh
postpartita analizza partita.pgn
postpartita statistiche
```

**Barra di valutazione:** come su chess.com, a fianco della scacchiera c'è la barra bianca e nera
che mostra chi è in vantaggio secondo Stockfish (con il valore, o "M3" se c'è un matto). È presente
nella revisione, in *Gioca* e in *Aperture*; il pulsante 📊 sotto la scacchiera la nasconde o la
mostra, e la scelta viene ricordata.

**Tattiche:** per ogni errore PostPartita riconosce il tema tattico in gioco: forchetta,
inchiodatura, infilata, attacco o scacco di scoperta, scacco doppio, pezzo in presa, eliminazione
del difensore, matto (anche sulla traversa) e promozione. Nella revisione trovi tre tipi di riquadro:
⚔ quello che concedi all'avversario con il tuo errore, 🔎 quello che ti è sfuggito, 🎯 quello che hai
trovato dopo un errore avversario. In *Statistiche* il pannello **Tattiche** mostra, tema per tema,
quante volte li concedi, li manchi e li trovi.

**Puzzle:** la pagina *Puzzle* trasforma ogni tuo errore (errore, errore grave, occasione persa) in un
esercizio "trova la mossa migliore" nella posizione della partita. Puoi chiedere un suggerimento o la
soluzione, filtrare per tema e ripassare quelli sbagliati; i progressi restano salvati. Una mossa
diversa da quella di Stockfish vale lo stesso se è altrettanto buona.

**Prepara:** la pagina *Prepara* ha due schede.
- *Avversario*: scrivi lo username (chess.com o Lichess) e PostPartita scarica le sue partite pubbliche
  recenti: Elo, prime mosse e risposte (contro 1.e4, 1.d4…), la sua linea tipica con il bianco e con il
  nero, le aperture in cui rende peggio, i vostri precedenti. Con un tasto ti alleni contro Stockfish
  dalla sua linea tipica, alla forza del suo Elo.
- *Livello*: quanti punti fai contro ogni fascia di Elo (1200, 1300, 1400…), la tua precisione e gli
  errori a quel livello, cosa giocano i tuoi avversari di quella fascia e le tattiche che ti sfuggono.
  Un tasto avvia una partita contro Maia-3 (avversario umano) a quella forza.
- *Avversario simulato*: dalla scheda Avversario puoi giocare contro di lui "simulato": finché la
  partita resta nelle sue aperture usa le mosse delle sue partite pubbliche con le stesse frequenze
  (e ti dice quante volte le ha giocate), poi continua Maia-3 al suo Elo. Non crea nessun modello
  della persona: usa solo le partite che Prepara ha già scaricato.

**Avversario umano (Maia-3):** in *Gioca* puoi scegliere, oltre a Stockfish, un avversario che gioca
come una persona di un certo livello, da 600 a 2600 di Elo. È Maia-3, il modello dell'Università di
Toronto allenato su milioni di partite umane di Lichess: sceglie le mosse che farebbe un giocatore di
quel livello (sbagli compresi), pescandole secondo le sue probabilità, così ogni partita è diversa.
Gira dentro la pagina (anche sul telefono e senza internet); *Prepara* lo usa per allenarti alla
forza della fascia o dell'avversario che studi. File, provenienza e controlli di sicurezza:
`postpartita/maia/README.txt`; il workflow *Verifica Maia-3* confronta a ogni versione il modello
incluso con quello ufficiale e passa l'antivirus.

## App desktop per Windows

Fai doppio clic su **`Crea o aggiorna app.bat`** (nella cartella del progetto). La prima volta prepara
tutto (qualche minuto), poi crea l'app e mette l'icona **PostPartita** sul Desktop e nel menu Start.
L'app si apre in una sua finestra, senza terminale né browser, con Stockfish incluso; quando la chiudi
si ferma tutto.

**Aggiornare:** quando il codice cambia, rilancia lo stesso file. Rifà l'app in circa un minuto,
l'icona resta la stessa e partite, analisi, puzzle e impostazioni non vengono toccati (sono salvati
in `%USERPROFILE%\.postpartita`, fuori dall'app).

Per provarla senza crearla: `pip install pywebview` e poi `python -m postpartita.desktop`.

### Aggiornamenti automatici

Le versioni nuove si pubblicano su GitHub: basta creare un tag `vX.Y.Z` uguale a `__version__`
(`git tag v0.2.8 && git push --tags`). GitHub prova il codice, costruisce l'installatore per Windows
con lo Stockfish ufficiale dentro e lo allega a una nuova *Release*
(`.github/workflows/release.yml`). L'app installata se ne accorge all'apertura e mostra in alto
*"È disponibile PostPartita X — Aggiorna ora"*: un clic scarica l'installatore, lo esegue senza
domande e riapre l'app aggiornata. Le tue partite e analisi non vengono toccate.

Il repository da cui l'app legge le versioni è `REPO` in `postpartita/update.py`.

### Backup dei tuoi dati

Nelle *Impostazioni* della pagina Partite: **Esporta i miei dati** salva un file `.zip` con
impostazioni, partite, analisi e progressi; **Ripristina da file…** li rimette (prima salva una
copia dei dati attuali). Serve anche per spostare tutto su un altro PC.

### Mandarla a un amico

Fai doppio clic su **`Crea installatore.bat`**. Ricrea l'app e produce
`dist\PostPartita-Setup-<versione>.exe` (la prima volta installa da solo Inno Setup, il programma
gratuito che crea gli installatori). Manda quel file: il tuo amico fa doppio clic, preme *Avanti* e
trova PostPartita sul Desktop e nel menu Start. Non servono permessi da amministratore; si disinstalla
da *Impostazioni → App*. Per aggiornarlo basta mandargli il nuovo installatore: i suoi dati restano.
Crediti e licenze dei componenti inclusi sono in `LICENZE.txt`, nella cartella del programma.

## App per Android

Nella cartella `android` (accanto a questa) c'è il progetto per Android Studio: la stessa app,
con Python e Stockfish che girano direttamente sul telefono. Le istruzioni per creare l'APK sono
in `android\README.md`. Dal telefono puoi anche condividere una partita dall'app di chess.com o
Lichess verso PostPartita per analizzarla subito.

## Come giudica le mosse

Per ogni posizione Stockfish calcola la valutazione, che viene trasformata in **probabilità di
vittoria** (lo stesso metodo di Lichess). Ogni mossa è giudicata da quanta probabilità di
vittoria fa perdere rispetto alla mossa migliore:

| | Perdita di % vittoria |
|---|---|
| ★ Migliore | è la mossa del motore |
| 👍 Eccellente | < 2 |
| ✓ Buona | < 5 |
| ?! Imprecisione | < 10 |
| ? Errore | < 20 |
| ?? Errore grave | ≥ 20 |

Le categorie speciali:
- **!! Brillante**: un sacrificio di pezzo che è anche la mossa migliore
- **! Grande mossa**: l'unica mossa buona, quando tutte le altre perdevano molto (escluse
  ricatture ovvie e mosse forzate)
- **✗ Occasione persa**: l'avversario aveva sbagliato e non ne hai approfittato
- **📖 Teoria**: le mosse d'apertura conosciute

L'accuratezza della partita è calcolata come su Lichess (media aritmetica e media armonica
delle mosse), quindi un errore grave pesa davvero. I numeri saranno simili a quelli di
chess.com ma non identici, perché il suo algoritmo non è pubblico.

**Profondità:** di default 14, circa 5–10 secondi a partita. Puoi alzarla da ⚙ Impostazioni
(16–18 è più precisa ma più lenta).

## È legale?

Sì:
- le partite arrivano dalle **API pubbliche ufficiali** di
  [chess.com](https://www.chess.com/news/view/published-data-api) e
  [Lichess](https://lichess.org/api): niente login, niente scraping;
- l'analisi la fa **Stockfish sul tuo computer**: non usa né aggira la Game Review a pagamento
  di chess.com;
- analizzi le tue partite, per uso personale.

Tutti i dati restano sul tuo computer, in `~/.postpartita`.

## Limiti

- chess.com pubblica le partite nell'API con qualche minuto di ritardo. Se "Analizza" non trova
  una partita appena finita, riprova dopo poco.
- Solo scacchi standard (niente Chess960 o altre varianti).
- L'app deve essere aperta (`postpartita`) perché il pulsante nei preferiti funzioni.

## Struttura

```
postpartita/
  fetch.py      download dalle API chess.com e Lichess, import PGN
  analysis.py   Stockfish, probabilità di vittoria, classificazione, spiegazioni
  stats.py      statistiche e frasi automatiche
  tactics.py    riconoscimento dei temi tattici
  puzzles.py    puzzle dai tuoi errori
  prep.py       preparazione: avversario e fascia di Elo
  desktop.py    app desktop (finestra propria)
  maia/         Maia-3: modello, motore WebAssembly e libreria (vedi maia/README.txt)
  update.py     aggiornamenti automatici e backup
  web.py        server locale e coda di analisi
  pages.py      le pagine dell'app (nessuna risorsa esterna, funziona offline)
  store.py      configurazione e cache in ~/.postpartita
tests/          test (python -m unittest discover -s tests)
```

## Crediti

- Aperture dell'enciclopedia: [lichess-org/chess-openings](https://github.com/lichess-org/chess-openings),
  pubblico dominio (CC0).
- Pezzi: set "cburnett" di [Colin M.L. Burnett](https://en.wikipedia.org/wiki/User:Cburnett),
  licenza GPLv2+ (vedi `postpartita/pieces/LICENSE.txt`). Sono gli stessi pezzi classici usati
  su Lichess.
- Suoni: generati dal browser (Web Audio), nessun file audio. Il pulsante 🔊 sotto la scacchiera
  li disattiva.


## Licenza

PostPartita è software libero: GNU GPL versione 3 o successiva (vedi `LICENSE`). Include Stockfish
e python-chess (GPL v3), i pezzi "cburnett" (GPL v2+), il carattere IBM Plex Sans (OFL) e i nomi
delle aperture del progetto chess-openings di Lichess (CC0).
