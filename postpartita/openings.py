"""Opening library and trainer data.

Lines are standard main-line theory, written as SAN. Notes are keyed by
ply (1 = White's first move) and explain the idea of the move just played.
"""

from __future__ import annotations

import csv
import os
import re
import unicodedata
from typing import Dict, List, Optional

import chess

GROUPS = [
    ("white", "Col Bianco"),
    ("black-e4", "Col Nero contro 1.e4"),
    ("black-d4", "Col Nero contro 1.d4"),
    ("gambits", "Gambetti"),
    ("traps", "Trappole da conoscere"),
]

OPENINGS: List[dict] = [
    # ------------------------------------------------------------ white
    {
        "id": "italiana", "name": "Partita Italiana", "en": "Italian Game", "side": "white", "group": "white",
        "match": ["italian game", "giuoco", "two knights"],
        "summary": "Sviluppo rapido, alfiere puntato su f7 e centro con c3-d4. Ideale per imparare "
                   "i principi: sviluppa, arrocca, controlla il centro.",
        "lines": [
            {"id": "italiana-pianissimo", "name": "Giuoco Pianissimo",
             "moves": "e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d3 d6 O-O O-O Re1 a6 Bb3 Ba7 h3",
             "notes": {1: "Il pedone centrale occupa il centro e apre la strada ad alfiere e donna.",
                       3: "Il cavallo si sviluppa attaccando e5.",
                       5: "L'alfiere punta su f7, il punto più debole del Nero.",
                       7: "c3 prepara d4 e dà all'alfiere una via di ritirata in b3-c2.",
                       9: "Con d3 si gioca con calma: centro solido e manovre, senza aprire subito.",
                       11: "Arrocco: re al sicuro prima che il gioco si apra.",
                       13: "La torre difende e4 e prepara la manovra Cbd2-f1-g3.",
                       15: "Ab3 evita che ...b5 o ...Ca5 attacchino l'alfiere guadagnando tempo.",
                       17: "h3 impedisce ...Ag4, che inchioderebbe il cavallo f3."}},
            {"id": "italiana-duecavalli", "name": "Due Cavalli con 4.d3",
             "moves": "e4 e5 Nf3 Nc6 Bc4 Nf6 d3 Be7 O-O O-O Re1 d6 c3",
             "notes": {6: "Difesa dei Due Cavalli: il Nero attacca subito e4 invece di sviluppare l'alfiere.",
                       7: "d3 protegge e4 con calma ed evita le complicazioni di 4.Cg5.",
                       8: "Il Nero sceglie la solidità: l'alfiere in e7 protegge il re.",
                       13: "Stessa struttura del Pianissimo: c3, poi d4 o Cbd2-f1."}},
        ],
    },
    {
        "id": "spagnola", "name": "Partita Spagnola", "en": "Ruy Lopez", "side": "white", "group": "white",
        "match": ["ruy lopez", "spanish"],
        "summary": "L'apertura più classica: pressione lenta ma costante sul pedone e5 attraverso il "
                   "cavallo c6. Piani lunghi e strategici.",
        "lines": [
            {"id": "spagnola-chiusa", "name": "Spagnola Chiusa",
             "moves": "e4 e5 Nf3 Nc6 Bb5 a6 Ba4 Nf6 O-O Be7 Re1 b5 Bb3 d6 c3 O-O h3",
             "notes": {5: "L'alfiere attacca il cavallo che difende e5: pressione indiretta sul centro.",
                       6: "Variante Morphy: il Nero chiede subito all'alfiere cosa vuole fare.",
                       7: "L'alfiere resta sulla diagonale. Axc6 (variante di cambio) è l'alternativa.",
                       9: "Il Bianco arrocca: e4 non va difeso subito grazie alle minacce su e5.",
                       11: "Te1 difende e4 e minaccia Axc6 seguito da Cxe5.",
                       13: "L'alfiere si mette al sicuro e punta ancora verso f7.",
                       15: "c3 prepara d4 e la ritirata dell'alfiere in c2.",
                       17: "h3 toglie la casa g4 all'alfiere nero prima di spingere d4."}},
            {"id": "spagnola-berlinese", "name": "Difesa Berlinese",
             "moves": "e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Nxe4 d4 Nd6 Bxc6 dxc6 dxe5 Nf5 Qxd8+ Kxd8",
             "notes": {6: "La Berlinese, la 'muraglia': una delle difese più solide che esistano.",
                       8: "Il Nero prende e4, ma il Bianco recupera subito il pedone.",
                       12: "Si ripende verso il centro, aprendo la colonna d.",
                       16: "Finale senza donne: il Nero ha la coppia degli alfieri, il Bianco più spazio."}},
        ],
    },
    {
        "id": "gambettodonna", "name": "Gambetto di Donna", "en": "Queen's Gambit", "side": "white", "group": "white",
        "match": ["queen's gambit", "queens gambit"],
        "summary": "1.d4 e 2.c4: il Bianco offre un pedone laterale per allontanare il pedone d5 dal "
                   "centro. Gioco posizionale con piani chiari.",
        "lines": [
            {"id": "gd-rifiutato", "name": "Rifiutato, variante Tartakower",
             "moves": "d4 d5 c4 e6 Nc3 Nf6 Bg5 Be7 e3 O-O Nf3 h6 Bh4 b6",
             "notes": {3: "Il 'gambetto': se il Nero prende c4, il Bianco di solito recupera il pedone.",
                       4: "Gambetto di Donna Rifiutato: il Nero tiene saldo d5.",
                       7: "L'alfiere inchioda il cavallo f6, che difende d5.",
                       12: "...h6 chiede all'alfiere di decidere: restare in diagonale o cambiare.",
                       14: "Variante Tartakower: l'alfiere c8 uscirà in b7."}},
            {"id": "gd-accettato", "name": "Accettato",
             "moves": "d4 d5 c4 dxc4 Nf3 Nf6 e3 e6 Bxc4 c5 O-O a6",
             "notes": {4: "Il Nero accetta, ma non cercherà di tenere il pedone.",
                       9: "Il Bianco ha recuperato il pedone con un buon sviluppo.",
                       10: "...c5 colpisce il centro bianco: è la reazione tipica."}},
        ],
    },
    {
        "id": "londra", "name": "Sistema di Londra", "en": "London System", "side": "white", "group": "white",
        "match": ["london"],
        "summary": "Un sistema più che un'apertura: si giocano quasi sempre le stesse mosse "
                   "(d4, Af4, e3, c3, Cd2). Poca teoria, struttura solidissima.",
        "lines": [
            {"id": "londra-main", "name": "Linea principale",
             "moves": "d4 d5 Bf4 Nf6 e3 c5 c3 Nc6 Nd2 e6 Ngf3 Bd6 Bg3 O-O Bd3",
             "notes": {3: "L'alfiere esce prima di e3: è il marchio del Sistema di Londra.",
                       6: "...c5 è la reazione più attiva contro il Londra.",
                       7: "c3 completa la catena c3-d4-e3: centro solidissimo.",
                       9: "Cd2 (non c3!) lascia libero il pedone c e sostiene e4.",
                       13: "Ag3: se il Nero cambia, il Bianco riprende hxg3 e apre la colonna h.",
                       15: "Tutti i pezzi minori sviluppati: ora arrocco e, spesso, Ce5."}},
        ],
    },
    {
        "id": "scozzese", "name": "Partita Scozzese", "en": "Scotch Game", "side": "white", "group": "white",
        "match": ["scotch"],
        "summary": "Il Bianco apre subito il centro con 3.d4: gioco aperto, pezzi attivi, meno "
                   "manovre lente rispetto all'Italiana e alla Spagnola.",
        "lines": [
            {"id": "scozzese-classica", "name": "Variante Classica",
             "moves": "e4 e5 Nf3 Nc6 d4 exd4 Nxd4 Bc5 Be3 Qf6 c3 Nge7 Bc4",
             "notes": {5: "d4 apre subito il centro.",
                       8: "L'alfiere attacca il cavallo d4.",
                       10: "Doppio attacco su d4: il Bianco deve difenderlo ancora.",
                       11: "c3 difende d4 con un pedone.",
                       13: "L'alfiere si sviluppa verso f7: sviluppo completo e centro saldo."}},
        ],
    },
    # ------------------------------------------------------------ black vs e4
    {
        "id": "siciliana", "name": "Difesa Siciliana", "en": "Sicilian Defense", "side": "black", "group": "black-e4",
        "match": ["sicilian"],
        "summary": "La risposta più combattiva a 1.e4: il Nero lotta per d4 dal lato e crea "
                   "posizioni sbilanciate, giocate per vincere.",
        "lines": [
            {"id": "siciliana-najdorf", "name": "Najdorf, attacco inglese",
             "moves": "e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 a6 Be3 e5 Nb3 Be6 f3 Be7 Qd2 O-O O-O-O Nbd7",
             "notes": {2: "La Siciliana: invece di ...e5 il Nero controlla d4 dal lato.",
                       6: "Il Nero cambia un pedone laterale (c) con un pedone centrale (d).",
                       10: "...a6, la mossa della Najdorf: controlla b5 e prepara ...e5 o ...b5.",
                       12: "...e5 caccia il cavallo e prende spazio al centro.",
                       14: "L'alfiere controlla d5, la casa chiave della posizione.",
                       19: "Arrocchi opposti: ognuno attaccherà il re avversario con i pedoni.",
                       20: "Il cavallo va verso b6 o c5. Conta la velocità dell'attacco."}},
            {"id": "siciliana-alapin", "name": "Contro l'Alapin (2.c3)",
             "moves": "e4 c5 c3 Nf6 e5 Nd5 d4 cxd4 Nf3 Nc6 cxd4 d6",
             "notes": {3: "2.c3 (Alapin) prepara d4 per avere due pedoni al centro.",
                       4: "Il Nero attacca subito e4, senza aspettare.",
                       6: "Il cavallo sta benissimo in d5: non può essere cacciato da c4 facilmente.",
                       12: "...d6 colpisce la catena bianca prima che si consolidi."}},
        ],
    },
    {
        "id": "carokann", "name": "Difesa Caro-Kann", "en": "Caro-Kann Defense", "side": "black", "group": "black-e4",
        "match": ["caro-kann", "caro kann"],
        "summary": "Solida e sana: il Nero prepara ...d5 con ...c6 e fa uscire l'alfiere c8 prima "
                   "di chiuderlo con ...e6. Pochi rischi, finali buoni.",
        "lines": [
            {"id": "ck-avanzata", "name": "Variante d'Avanzata",
             "moves": "e4 c6 d4 d5 e5 Bf5 Nf3 e6 Be2 c5 Be3 Nd7 O-O Ne7",
             "notes": {2: "...c6 prepara ...d5 senza chiudere l'alfiere c8.",
                       6: "L'alfiere esce prima di ...e6: è il vantaggio rispetto alla Francese.",
                       10: "...c5 attacca la base della catena di pedoni bianca.",
                       14: "Il cavallo va in c6 o f5 per premere su d4."}},
            {"id": "ck-classica", "name": "Variante Classica",
             "moves": "e4 c6 d4 d5 Nc3 dxe4 Nxe4 Bf5 Ng3 Bg6 h4 h6 Nf3 Nd7 h5 Bh7 Bd3 Bxd3 Qxd3 e6",
             "notes": {6: "Il Nero cede il centro per sviluppare i pezzi liberamente.",
                       8: "L'alfiere esce attaccando il cavallo.",
                       11: "h4 minaccia h5 per intrappolare l'alfiere: serve ...h6.",
                       18: "Il cambio toglie al Bianco il suo alfiere migliore.",
                       20: "Struttura solidissima: il Nero completerà con ...Cgf6, ...Ae7 e arrocco."}},
        ],
    },
    {
        "id": "francese", "name": "Difesa Francese", "en": "French Defense", "side": "black", "group": "black-e4",
        "match": ["french"],
        "summary": "Struttura robusta con ...e6 e ...d5: il Nero accetta meno spazio e contrattacca "
                   "la catena di pedoni bianca con ...c5 e ...f6.",
        "lines": [
            {"id": "francese-avanzata", "name": "Variante d'Avanzata",
             "moves": "e4 e6 d4 d5 e5 c5 c3 Nc6 Nf3 Qb6 a3 c4 Nbd2 Na5",
             "notes": {2: "La Francese prepara ...d5 con una struttura solida.",
                       6: "...c5 attacca subito la catena: è il piano tipico.",
                       10: "La donna in b6 aumenta la pressione su d4 e b2.",
                       12: "...c4 chiude il lato di donna e guadagna spazio.",
                       14: "Il cavallo punta a b3: il Nero controlla le case bianche."}},
            {"id": "francese-winawer", "name": "Winawer",
             "moves": "e4 e6 d4 d5 Nc3 Bb4 e5 c5 a3 Bxc3+ bxc3 Ne7 Qg4 O-O",
             "notes": {6: "La Winawer: l'alfiere inchioda il cavallo che difende e4.",
                       10: "Il Nero cede l'alfiere e rovina la struttura di pedoni bianca.",
                       13: "La donna attacca g7: il Nero deve reagire con precisione.",
                       14: "Arrocco: g7 è difeso dalla torre. Posizione molto sbilanciata."}},
        ],
    },
    {
        "id": "scandinava", "name": "Difesa Scandinava", "en": "Scandinavian Defense", "side": "black", "group": "black-e4",
        "match": ["scandinavian", "center counter"],
        "summary": "Il Nero sfida subito e4 con 1...d5. Facile da imparare: struttura simile alla "
                   "Caro-Kann e piani semplici.",
        "lines": [
            {"id": "scandinava-qa5", "name": "Con 3...Da5",
             "moves": "e4 d5 exd5 Qxd5 Nc3 Qa5 d4 Nf6 Nf3 Bf5 Bc4 c6 Bd2 e6",
             "notes": {2: "La Scandinava sfida subito il pedone e4.",
                       6: "La donna va in a5: casa sicura, da cui inchioda il cavallo c3.",
                       10: "L'alfiere esce prima di ...e6, come nella Caro-Kann.",
                       12: "...c6 dà una ritirata alla donna in c7 e rinforza d5.",
                       14: "Struttura solida: arrocco, poi ...Cbd7 e ...Ab4."}},
        ],
    },
    {
        "id": "petrov", "name": "Difesa Petrov", "en": "Petrov's Defense", "side": "black", "group": "black-e4",
        "match": ["petrov", "russian game"],
        "summary": "Simmetrica e solidissima: il Nero contrattacca e4 invece di difendere e5. "
                   "Molto usata ai massimi livelli per pattare col Nero.",
        "lines": [
            {"id": "petrov-classica", "name": "Linea classica",
             "moves": "e4 e5 Nf3 Nf6 Nxe5 d6 Nf3 Nxe4 d4 d5 Bd3 Nc6 O-O Be7 c4 Nb4",
             "notes": {4: "Il Nero contrattacca e4 invece di difendere e5.",
                       6: "Attenzione: 3...Cxe4? perde per 4.De2! Prima si caccia il cavallo con ...d6.",
                       8: "Ora il Nero può riprendere il pedone.",
                       12: "Sviluppo naturale: il cavallo e4 è ben sostenuto.",
                       16: "Il cavallo attacca l'alfiere d3, un pezzo chiave del Bianco."}},
        ],
    },
    # ------------------------------------------------------------ black vs d4
    {
        "id": "estindiana", "name": "Difesa Est-Indiana", "en": "King's Indian Defense", "side": "black", "group": "black-d4",
        "match": ["king's indian defense", "kings indian defense"],
        "summary": "Il Nero lascia al Bianco il centro per attaccarlo dopo, con l'alfiere in "
                   "fianchetto e la spinta ...e5. Gioco ricco di attacchi sul re.",
        "lines": [
            {"id": "ei-classica", "name": "Variante Classica",
             "moves": "d4 Nf6 c4 g6 Nc3 Bg7 e4 d6 Nf3 O-O Be2 e5 O-O Nc6 d5 Ne7",
             "notes": {4: "Fianchetto: l'alfiere in g7 premerà sulla grande diagonale.",
                       8: "Il Nero lascia costruire al Bianco un grande centro.",
                       12: "...e5: la spinta centrale tipica dell'Est-Indiana.",
                       15: "Il Bianco chiude il centro.",
                       16: "Il cavallo va verso il lato di re: il Nero attaccherà con ...Cd7 e ...f5."}},
        ],
    },
    {
        "id": "slava", "name": "Difesa Slava", "en": "Slav Defense", "side": "black", "group": "black-d4",
        "match": ["slav"],
        "summary": "Contro il Gambetto di Donna il Nero difende d5 con ...c6, senza chiudere "
                   "l'alfiere c8. Solida e molto popolare a tutti i livelli.",
        "lines": [
            {"id": "slava-main", "name": "Linea principale",
             "moves": "d4 d5 c4 c6 Nf3 Nf6 Nc3 dxc4 a4 Bf5 e3 e6 Bxc4 Bb4 O-O O-O",
             "notes": {4: "...c6 difende d5 lasciando libero l'alfiere c8.",
                       8: "Ora il Nero prende c4: potrebbe difenderlo con ...b5.",
                       9: "a4 impedisce ...b5.",
                       10: "L'alfiere esce prima di ...e6.",
                       14: "L'alfiere inchioda il cavallo c3: sviluppo armonioso e arrocco."}},
        ],
    },
    {
        "id": "nimzo", "name": "Difesa Nimzo-Indiana", "en": "Nimzo-Indian Defense", "side": "black", "group": "black-d4",
        "match": ["nimzo"],
        "summary": "L'alfiere inchioda il cavallo c3 e controlla e4. Il Nero è pronto a cedere la "
                   "coppia degli alfieri per rovinare la struttura di pedoni del Bianco.",
        "lines": [
            {"id": "nimzo-rubinstein", "name": "Variante Rubinstein (4.e3)",
             "moves": "d4 Nf6 c4 e6 Nc3 Bb4 e3 O-O Bd3 d5 Nf3 c5 O-O Nc6",
             "notes": {6: "L'alfiere inchioda il cavallo che vorrebbe sostenere e4.",
                       8: "Arrocco subito: il Nero è flessibile.",
                       12: "...c5 attacca il centro bianco, come nel Gambetto di Donna.",
                       14: "Sviluppo completo: pressione su d4 e piani chiari."}},
        ],
    },
    # ------------------------------------------------------------ traps
    {
        "id": "fegatello", "name": "Attacco Fegatello", "en": "Fried Liver Attack", "side": "white", "group": "traps",
        "match": ["fried liver"],
        "summary": "Nella Difesa dei Due Cavalli, se il Nero riprende in d5 col cavallo, il Bianco "
                   "sacrifica un cavallo in f7 e porta il re nero in mezzo alla scacchiera.",
        "lines": [
            {"id": "fegatello-main", "name": "Il sacrificio in f7",
             "moves": "e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 d5 exd5 Nxd5 Nxf7 Kxf7 Qf3+ Ke6 Nc3",
             "notes": {7: "Cg5 attacca f7 due volte (cavallo e alfiere).",
                       8: "...d5 è la difesa giusta: chiude la diagonale dell'alfiere.",
                       10: "Errore! Meglio 5...Ca5, che attacca l'alfiere.",
                       11: "Sacrificio! Il cavallo si dà per stanare il re.",
                       13: "Scacco e attacco al cavallo d5, inchiodato.",
                       15: "Il re nero è al centro sotto il fuoco: attacco fortissimo per il Bianco."}},
        ],
    },
    {
        "id": "legal", "name": "Matto di Légal", "en": "Légal Trap", "side": "white", "group": "traps",
        "match": ["legal"],
        "summary": "Il Bianco 'regala' la donna: se il Nero la prende, arriva il matto con i pezzi "
                   "minori. Insegna a non fidarsi delle inchiodature.",
        "lines": [
            {"id": "legal-main", "name": "La trappola",
             "moves": "e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6 Nxe5 Bxd1 Bxf7+ Ke7 Nd5#",
             "notes": {6: "L'alfiere inchioda il cavallo f3 alla donna.",
                       8: "...g6? è già imprecisa: il Nero perde tempo invece di sviluppare.",
                       9: "Il cavallo 'inchiodato' si muove lo stesso e lascia la donna in presa!",
                       10: "Il Nero prende la donna... errore fatale. Meglio era 5...dxe5.",
                       11: "Scacco con l'alfiere, protetto dal cavallo e5.",
                       13: "Scacco matto con tre pezzi minori!"}},
        ],
    },
    {
        "id": "elefante", "name": "Trappola dell'Elefante", "en": "Elephant Trap", "side": "black", "group": "traps",
        "match": ["elephant"],
        "summary": "Nel Gambetto di Donna Rifiutato il cavallo d5 sembra prendibile, ma il Bianco "
                   "che lo cattura perde un pezzo. Una trappola da conoscere col Nero.",
        "lines": [
            {"id": "elefante-main", "name": "La trappola",
             "moves": "d4 d5 c4 e6 Nc3 Nf6 Bg5 Nbd7 cxd5 exd5 Nxd5 Nxd5 Bxd8 Bb4+ Qd2 Bxd2+ Kxd2 Kxd8",
             "notes": {8: "Il cavallo d7 sembra lasciare il cavallo f6 inchiodato... ma è una trappola.",
                       11: "Il Bianco prende d5 pensando che il cavallo f6 sia inchiodato.",
                       12: "Il Nero ignora l'inchiodatura e lascia la donna!",
                       14: "Scacco: il Nero riprenderà la donna.",
                       18: "Alla fine il Nero ha un pezzo in più."}},
        ],
    },
]


# ======================================================================
# More variations for openings above
EXTRA_LINES = {
    "italiana": [
        {"id": "italiana-evans", "name": "Gambetto Evans",
         "moves": "e4 e5 Nf3 Nc6 Bc4 Bc5 b4 Bxb4 c3 Ba5 d4 exd4 O-O",
         "notes": {7: "Il Gambetto Evans: un pedone per guadagnare tempo e un grande centro.",
                   9: "c3 attacca l'alfiere e prepara d4.",
                   11: "d4: il Bianco apre il centro prima che il Nero completi lo sviluppo.",
                   13: "Arrocco: per il pedone il Bianco ha sviluppo e iniziativa."}},
        {"id": "italiana-ng5", "name": "Due Cavalli con 4.Cg5",
         "moves": "e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 d5 exd5 Na5 Bb5+ c6 dxc6 bxc6 Be2 h6 Nf3 e4 Ne5",
         "notes": {7: "Cg5 attacca f7 due volte.",
                   10: "La risposta corretta: il cavallo attacca l'alfiere (non ...Cxd5?, vedi Fegatello).",
                   14: "Il Nero ha dato un pedone in cambio di sviluppo rapido.",
                   18: "...e4 caccia il cavallo: il Nero ha molta attività per il pedone."}},
    ],
    "spagnola": [
        {"id": "spagnola-cambio", "name": "Variante di Cambio",
         "moves": "e4 e5 Nf3 Nc6 Bb5 a6 Bxc6 dxc6 O-O f6 d4 exd4 Nxd4 c5 Nb3 Qxd1 Rxd1",
         "notes": {7: "Il Bianco cede l'alfiere per rovinare la struttura di pedoni nera.",
                   10: "...f6 difende e5 in modo solido.",
                   14: "Il Nero ha la coppia degli alfieri, il Bianco una maggioranza di pedoni sana.",
                   17: "Finale anticipato: il Bianco punta sulla struttura migliore."}},
        {"id": "spagnola-marshall", "name": "Attacco Marshall",
         "moves": "e4 e5 Nf3 Nc6 Bb5 a6 Ba4 Nf6 O-O Be7 Re1 b5 Bb3 O-O c3 d5 exd5 Nxd5 Nxe5 Nxe5 Rxe5 c6 d4 Bd6 Re1 Qh4 g3 Qh3",
         "notes": {16: "L'Attacco Marshall: il Nero sacrifica un pedone per attaccare il re.",
                   21: "Il Bianco ha un pedone in più, ma i pezzi neri escono con tempo.",
                   26: "La donna va verso h3: il re bianco è sotto pressione.",
                   28: "Posizione famosissima: il Nero ha forte compenso per il pedone."}},
    ],
    "gambettodonna": [
        {"id": "gd-cambio", "name": "Variante di Cambio",
         "moves": "d4 d5 c4 e6 Nc3 Nf6 cxd5 exd5 Bg5 c6 e3 Be7 Bd3 Nbd7 Qc2 O-O Nge2",
         "notes": {7: "Il Bianco cambia in d5 e fissa la struttura.",
                   15: "Donna e alfiere puntano su h7.",
                   17: "Cge2 prepara f3 ed e4, oppure l'attacco di minoranza con b4-b5."}},
    ],
    "londra": [
        {"id": "londra-kid", "name": "Contro il fianchetto",
         "moves": "d4 Nf6 Bf4 g6 e3 Bg7 Nf3 O-O Be2 d6 h3 c5 c3",
         "notes": {4: "Il Nero sceglie una struttura da Est-Indiana.",
                   11: "h3 dà una casa all'alfiere e impedisce ...Cg4/...Ag4.",
                   13: "c3 rinforza d4: il Bianco resta solido e flessibile."}},
    ],
    "scozzese": [
        {"id": "scozzese-mieses", "name": "Variante Mieses",
         "moves": "e4 e5 Nf3 Nc6 d4 exd4 Nxd4 Nf6 Nxc6 bxc6 e5 Qe7 Qe2 Nd5 c4 Ba6",
         "notes": {9: "Il Bianco cambia e spinge subito e5.",
                   12: "La donna blocca il pedone e5 e lo attacca.",
                   14: "Il cavallo trova una bella casa in d5.",
                   16: "L'alfiere inchioda il pedone c4 alla donna: posizione molto tattica."}},
    ],
    "siciliana": [
        {"id": "siciliana-dragone", "name": "Dragone, attacco iugoslavo",
         "moves": "e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 g6 Be3 Bg7 f3 O-O Qd2 Nc6 Bc4 Bd7 O-O-O Rc8 Bb3 Ne5",
         "notes": {10: "Il Dragone: l'alfiere in g7 punterà sulla grande diagonale verso b2.",
                   17: "L'alfiere bianco va in c4 per colpire f7 e la diagonale a2-g8.",
                   19: "Arrocchi opposti: il Bianco attaccherà con h4-h5.",
                   20: "La torre sulla colonna c aperta: il contrattacco nero passa da qui.",
                   22: "Il cavallo punta a c4, una casa ideale."}},
        {"id": "siciliana-sveshnikov", "name": "Sveshnikov",
         "moves": "e4 c5 Nf3 Nc6 d4 cxd4 Nxd4 Nf6 Nc3 e5 Ndb5 d6 Bg5 a6 Na3 b5 Bxf6 gxf6 Nd5 f5",
         "notes": {10: "...e5: il Nero accetta un buco in d5 in cambio di gioco attivo.",
                   11: "Il cavallo minaccia Cd6+.",
                   17: "Il Bianco elimina il difensore di d5.",
                   18: "Pedoni doppiati, ma il Nero ha la coppia degli alfieri e il centro.",
                   20: "...f5 colpisce subito il centro bianco."}},
        {"id": "siciliana-morra", "name": "Contro il Gambetto Smith-Morra",
         "moves": "e4 c5 d4 cxd4 c3 dxc3 Nxc3 Nc6 Nf3 d6 Bc4 e6 O-O Nf6 Qe2 Be7 Rd1 e5",
         "notes": {5: "Smith-Morra: il Bianco offre un pedone per sviluppo rapido.",
                   6: "Il Nero accetta: con una difesa precisa il pedone in più conta.",
                   12: "...e6 chiude la diagonale dell'alfiere c4 verso f7.",
                   18: "...e5 toglie al cavallo bianco la casa d5 e d4: il Nero si consolida."}},
    ],
    "carokann": [
        {"id": "ck-cambio", "name": "Variante di Cambio",
         "moves": "e4 c6 d4 d5 exd5 cxd5 Bd3 Nc6 c3 Nf6 Bf4 Bg4 Qb3 Qd7 Nd2 e6 Ngf3",
         "notes": {6: "Struttura simmetrica: il Bianco giocherà sul lato di re, il Nero su quello di donna.",
                   12: "L'alfiere esce attivo prima di ...e6.",
                   13: "La donna attacca b7.",
                   16: "Il Nero completa lo sviluppo: posizione equilibrata."}},
        {"id": "ck-panov", "name": "Attacco Panov",
         "moves": "e4 c6 d4 d5 exd5 cxd5 c4 Nf6 Nc3 e6 Nf3 Bb4 cxd5 Nxd5",
         "notes": {7: "L'Attacco Panov: il Bianco gioca con un pedone isolato in d4.",
                   12: "L'alfiere inchioda c3 e controlla d5.",
                   14: "Il Nero blocca d5: classica lotta contro il pedone isolato."}},
    ],
    "francese": [
        {"id": "francese-tarrasch", "name": "Tarrasch",
         "moves": "e4 e6 d4 d5 Nd2 Nf6 e5 Nfd7 Bd3 c5 c3 Nc6 Ne2 cxd4 cxd4 f6",
         "notes": {5: "Cd2 evita l'inchiodatura ...Ab4 della Winawer.",
                   8: "Il cavallo si ritira e prepara ...c5 e ...f6.",
                   16: "...f6 colpisce il secondo anello della catena: piano tipico francese."}},
        {"id": "francese-cambio", "name": "Variante di Cambio",
         "moves": "e4 e6 d4 d5 exd5 exd5 Nf3 Nf6 Bd3 Bd6 O-O O-O",
         "notes": {5: "Il Bianco cambia e libera l'alfiere c8 nero: posizione simmetrica.",
                   12: "Gioco semplice: il Nero è a suo agio, buona per imparare i piani."}},
        {"id": "francese-classica", "name": "Classica (Steinitz)",
         "moves": "e4 e6 d4 d5 Nc3 Nf6 e5 Nfd7 f4 c5 Nf3 Nc6 Be3 a6 Qd2 b5",
         "notes": {9: "f4 sostiene e5: il Bianco vuole attaccare sul lato di re.",
                   10: "...c5: come sempre, il Nero colpisce la base della catena.",
                   16: "...b5: il Nero espande sul lato di donna, il Bianco attaccherà sul lato di re."}},
    ],
    "scandinava": [
        {"id": "scandinava-nf6", "name": "Moderna (2...Cf6)",
         "moves": "e4 d5 exd5 Nf6 d4 Nxd5 Nf3 g6 Be2 Bg7 O-O O-O c4 Nb6",
         "notes": {4: "Il Nero riprende il pedone col cavallo invece che con la donna.",
                   8: "Fianchetto: l'alfiere premerà su d4.",
                   14: "Il Bianco ha più spazio, il Nero attaccherà d4 con ...Cc6 e ...Ag4."}},
        {"id": "scandinava-qd6", "name": "Con 3...Dd6",
         "moves": "e4 d5 exd5 Qxd5 Nc3 Qd6 d4 Nf6 Nf3 a6 g3 Bg4 Bg2 Nc6",
         "notes": {6: "La donna in d6 è centrale e difficile da attaccare.",
                   10: "...a6 toglie le case b5 a cavallo e alfiere bianchi.",
                   14: "Il Nero preme su d4 con alfiere e cavallo."}},
    ],
    "petrov": [
        {"id": "petrov-d4", "name": "Con 3.d4",
         "moves": "e4 e5 Nf3 Nf6 d4 Nxe4 Bd3 d5 Nxe5 Nd7 Nxd7 Bxd7 O-O Bd6 c4 c6",
         "notes": {5: "3.d4: il Bianco apre subito il centro.",
                   10: "Il Nero sfida il cavallo forte in e5.",
                   16: "Struttura solida: il Nero ha pareggiato lo sviluppo."}},
    ],
    "estindiana": [
        {"id": "ei-samisch", "name": "Sämisch",
         "moves": "d4 Nf6 c4 g6 Nc3 Bg7 e4 d6 f3 O-O Be3 e5 d5 Nh5 Qd2 f5 O-O-O Nd7",
         "notes": {9: "f3 consolida e4 e prepara Ae3, Dd2 e spesso l'arrocco lungo.",
                   12: "...e5 come sempre: il Nero colpisce il centro.",
                   14: "Il cavallo prepara ...f5.",
                   17: "Arrocchi opposti: corsa all'attacco."}},
    ],
    "slava": [
        {"id": "slava-cambio", "name": "Variante di Cambio",
         "moves": "d4 d5 c4 c6 cxd5 cxd5 Nc3 Nf6 Bf4 Nc6 e3 Bf5 Nf3 e6",
         "notes": {5: "Il Bianco cambia: posizione simmetrica e tranquilla.",
                   12: "Alfiere fuori prima di ...e6, il principio della Slava.",
                   14: "Posizione equilibrata: chi gioca meglio i piani vince."}},
        {"id": "slava-meran", "name": "Semi-Slava, Merano",
         "moves": "d4 d5 c4 c6 Nf3 Nf6 Nc3 e6 e3 Nbd7 Bd3 dxc4 Bxc4 b5 Bd3 Bb7 O-O a6 e4 c5",
         "notes": {8: "Semi-Slava: ...e6 e ...c6 insieme, struttura molto solida.",
                   12: "Il Nero prende c4 per giocare ...b5 con tempo.",
                   16: "L'alfiere in b7 preme sul centro.",
                   20: "...c5: il Nero libera il gioco. Una delle linee più ricche di teoria."}},
    ],
    "nimzo": [
        {"id": "nimzo-classica", "name": "Classica (4.Dc2)",
         "moves": "d4 Nf6 c4 e6 Nc3 Bb4 Qc2 O-O a3 Bxc3+ Qxc3 b6 Bg5 Bb7 f3 h6 Bh4 d5",
         "notes": {7: "Dc2 evita i pedoni doppiati: se ...Axc3, riprende la donna.",
                   12: "...b6 e ...Ab7: il Nero controlla e4.",
                   18: "...d5 colpisce il centro: posizione dinamica ed equilibrata."}},
    ],
}

NEW_OPENINGS = [
    {
        "id": "inglese", "name": "Partita Inglese", "en": "English Opening", "side": "white", "group": "white",
        "match": ["english"],
        "summary": "1.c4: il Bianco controlla d5 dal lato, spesso con il fianchetto g3-Ag2. "
                   "Flessibile e strategica, porta a posizioni diverse dalle aperture con 1.e4.",
        "lines": [
            {"id": "inglese-siciliana-rovesciata", "name": "Siciliana rovesciata",
             "moves": "c4 e5 Nc3 Nf6 Nf3 Nc6 g3 d5 cxd5 Nxd5 Bg2 Nb6 O-O Be7",
             "notes": {1: "1.c4 controlla d5 senza impegnare i pedoni centrali.",
                       2: "Il Nero occupa il centro: è come una Siciliana a colori invertiti.",
                       7: "Fianchetto: l'alfiere in g2 sarà fortissimo sulla grande diagonale.",
                       14: "Il Bianco giocherà a3, b4 e Tb1 sul lato di donna."}},
            {"id": "inglese-simmetrica", "name": "Simmetrica",
             "moves": "c4 c5 Nc3 Nc6 g3 g6 Bg2 Bg7 Nf3 Nf6 O-O O-O d4",
             "notes": {2: "Il Nero copia le mosse del Bianco.",
                       13: "d4 rompe la simmetria e apre il centro."}},
        ],
    },
    {
        "id": "catalana", "name": "Apertura Catalana", "en": "Catalan Opening", "side": "white", "group": "white",
        "match": ["catalan"],
        "summary": "Gambetto di Donna più fianchetto in g2: l'alfiere preme sulla diagonale verso "
                   "b7 e a8. Pressione lenta e duratura, amata dai campioni del mondo.",
        "lines": [
            {"id": "catalana-aperta", "name": "Catalana aperta",
             "moves": "d4 Nf6 c4 e6 g3 d5 Bg2 Be7 Nf3 O-O O-O dxc4 Qc2 a6 a4 Bd7",
             "notes": {5: "g3: il segno della Catalana.",
                       12: "Il Nero prende c4: il Bianco recupererà il pedone con calma.",
                       13: "La donna attacca c4.",
                       16: "L'alfiere va verso c6 per contrastare l'alfiere g2."}},
        ],
    },
    {
        "id": "viennese", "name": "Partita Viennese", "en": "Vienna Game", "side": "white", "group": "white",
        "match": ["vienna"],
        "summary": "2.Cc3 prepara f4, come un Gambetto di Re ma più solido. Ideale per giocatori "
                   "aggressivi che vogliono attaccare sul lato di re.",
        "lines": [
            {"id": "viennese-gambetto", "name": "Gambetto Viennese",
             "moves": "e4 e5 Nc3 Nf6 f4 d5 fxe5 Nxe4 Nf3 Be7 d4 O-O Bd3 f5",
             "notes": {3: "Cc3 sostiene e4 e prepara f4.",
                       5: "f4: il Bianco attacca subito e5.",
                       6: "...d5! è la risposta migliore: contrattacco al centro.",
                       14: "...f5 sostiene il cavallo e4: posizione tesa e complessa."}},
        ],
    },
    {
        "id": "pirc", "name": "Difesa Pirc", "en": "Pirc Defense", "side": "black", "group": "black-e4",
        "match": ["pirc"],
        "summary": "Il Nero lascia il centro al Bianco, fa il fianchetto in g7 e lo attacca dopo. "
                   "Flessibile e combattiva, simile all'Est-Indiana contro 1.e4.",
        "lines": [
            {"id": "pirc-classica", "name": "Variante Classica",
             "moves": "e4 d6 d4 Nf6 Nc3 g6 Nf3 Bg7 Be2 O-O O-O c6 a4 Nbd7",
             "notes": {2: "...d6 e ...Cf6: il Nero attacca e4 con i pezzi.",
                       6: "Fianchetto: l'alfiere premerà su d4.",
                       12: "...c6 prepara ...b5 o ...e5.",
                       14: "Il cavallo prepara ...e5: il Nero colpirà il centro."}},
        ],
    },
    {
        "id": "grunfeld", "name": "Difesa Grünfeld", "en": "Grünfeld Defense", "side": "black", "group": "black-d4",
        "match": ["grunfeld"],
        "summary": "Il Nero lascia al Bianco un grande centro di pedoni e lo attacca con i pezzi "
                   "e con ...c5. Dinamica e molto teorica.",
        "lines": [
            {"id": "grunfeld-cambio", "name": "Variante di Cambio",
             "moves": "d4 Nf6 c4 g6 Nc3 d5 cxd5 Nxd5 e4 Nxc3 bxc3 Bg7 Bc4 c5 Ne2 Nc6 Be3 O-O O-O",
             "notes": {6: "...d5: la mossa della Grünfeld, sfida subito il centro.",
                       10: "Il Nero cambia e lascia al Bianco il centro c3-d4-e4.",
                       12: "L'alfiere in g7 attacca d4.",
                       14: "...c5: il secondo colpo al centro.",
                       16: "Tre pezzi neri contro d4: il Bianco deve difenderlo con cura."}},
        ],
    },
    {
        "id": "olandese", "name": "Difesa Olandese", "en": "Dutch Defense", "side": "black", "group": "black-d4",
        "match": ["dutch"],
        "summary": "1...f5 controlla e4 e prepara un attacco sul lato di re. Squilibrata e "
                   "combattiva: ottima per giocare per vincere col Nero.",
        "lines": [
            {"id": "olandese-leningrado", "name": "Leningrado",
             "moves": "d4 f5 g3 Nf6 Bg2 g6 Nf3 Bg7 O-O O-O c4 d6 Nc3 Qe8 d5 a5",
             "notes": {2: "...f5 controlla e4 dal lato.",
                       6: "Fianchetto: struttura da Est-Indiana con il pedone in f5.",
                       14: "La donna va in e8 per preparare ...e5 o ...Dh5.",
                       16: "...a5 assicura la casa c5 al cavallo."}},
        ],
    },
    {
        "id": "ovestindiana", "name": "Difesa Ovest-Indiana", "en": "Queen's Indian Defense", "side": "black", "group": "black-d4",
        "match": ["queen's indian", "queens indian"],
        "summary": "Con ...b6 e l'alfiere in fianchetto il Nero controlla e4 e d5. Molto solida, "
                   "ottima contro chi gioca 3.Cf3 per evitare la Nimzo-Indiana.",
        "lines": [
            {"id": "ovestindiana-main", "name": "Con 4.g3 Aa6",
             "moves": "d4 Nf6 c4 e6 Nf3 b6 g3 Ba6 b3 Bb4+ Bd2 Be7 Bg2 c6 Bc3 d5 Ne5 Nfd7",
             "notes": {6: "...b6: l'alfiere uscirà in fianchetto per controllare e4.",
                       8: "...Aa6 attacca subito c4.",
                       10: "Scacco intermedio: l'alfiere d2 toglie una casa al cavallo b1.",
                       18: "Il Nero sfida il cavallo e5: posizione solida ed equilibrata."}},
        ],
    },
    {
        "id": "barbiere", "name": "Difendersi dal Matto del Barbiere", "en": "Scholar's Mate defense", "side": "black", "group": "traps",
        "match": ["scholar"],
        "summary": "Il Bianco minaccia matto in f7 con donna e alfiere. Ecco come difendersi e "
                   "ottenere una posizione migliore.",
        "lines": [
            {"id": "barbiere-main", "name": "La difesa giusta",
             "moves": "e4 e5 Bc4 Nc6 Qh5 g6 Qf3 Nf6 Ne2 Bg7",
             "notes": {5: "Minaccia Dxf7#: donna e alfiere puntano entrambi su f7.",
                       6: "...g6 attacca la donna e difende f7 indirettamente.",
                       7: "Di nuovo minaccia di matto in f7.",
                       8: "...Cf6 chiude la diagonale della donna: f7 è al sicuro.",
                       10: "Il Nero è sviluppato meglio: la donna bianca è uscita troppo presto."}},
        ],
    },
    {
        "id": "englund", "name": "Trappola dell'Englund", "en": "Englund Gambit trap", "side": "black", "group": "traps",
        "match": ["englund"],
        "summary": "Contro 1.d4 il Nero gioca il gambetto 1...e5: se il Bianco non sta attento, "
                   "finisce con un matto in c1.",
        "lines": [
            {"id": "englund-main", "name": "Il matto in c1",
             "moves": "d4 e5 dxe5 Nc6 Nf3 Qe7 Bf4 Qb4+ Bd2 Qxb2 Bc3 Bb4 Qd2 Bxc3 Qxc3 Qc1#",
             "notes": {2: "Il Gambetto Englund: dubbio contro chi lo conosce, pericoloso per chi no.",
                       7: "Af4? difende e5 ma lascia b2 debole.",
                       8: "Scacco e attacco a b2.",
                       11: "Errore decisivo: meglio 6.Cc3.",
                       12: "L'alfiere inchioda l'alfiere c3.",
                       16: "Scacco matto!"}},
        ],
    },
    {
        "id": "blackburne", "name": "Trappola di Blackburne", "en": "Blackburne Shilling trap", "side": "black", "group": "traps",
        "match": ["blackburne"],
        "summary": "3...Cd4 sembra un errore che lascia e5, ma se il Bianco prende il pedone e poi "
                   "f7 arriva un matto spettacolare.",
        "lines": [
            {"id": "blackburne-main", "name": "Il matto in f3",
             "moves": "e4 e5 Nf3 Nc6 Bc4 Nd4 Nxe5 Qg5 Nxf7 Qxg2 Rf1 Qxe4+ Be2 Nf3#",
             "notes": {6: "...Cd4: mossa dubbia ma insidiosa.",
                       7: "Il Bianco prende e5... è già un errore (meglio 4.Cxd4).",
                       8: "Doppio attacco: cavallo e5 e pedone g2.",
                       9: "Il Bianco attacca donna e torre, ma è troppo tardi.",
                       12: "Scacco con presa.",
                       14: "Scacco matto di cavallo!"}},
        ],
    },
]

ALIEN = "e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nf6 Ng5 h6 Nxf7 Kxf7 Bc4+ e6 f4 Bd6 Nf3 Rf8 Ne5+ Kg8"
MARTIAN = "e4 c6 d4 d5 Nc3 dxe4 Nxe4 Bf5 Ng5 Bg6 N1f3 h6 Ne6 fxe6 Bd3 Bxd3 Qxd3 Qa5+ Bd2 Qf5"
ALIEN_NOTES = {9: "Cg5!? invece del normale ritiro: il cavallo punta su f7.",
               10: "...h6 caccia il cavallo, la reazione naturale.",
               11: "L'Alien Gambit: il cavallo si sacrifica in f7 per stanare il re. Per Stockfish è scorretto.",
               13: "Scacco: l'alfiere entra in gioco con tempo.",
               15: "f4 prepara Cf3 ed e5: il Bianco porta altri pezzi all'attacco.",
               19: "Scacco con il cavallo: il re nero deve stare attento.",
               20: "Secondo Stockfish il Nero è meglio di circa due pedoni, ma deve giocare con precisione."}
MARTIAN_NOTES = {8: "L'alfiere esce come nella Caro-Kann classica.",
                 9: "Cg5!?: il primo segnale del Martian Gambit.",
                 13: "Il Martian Gambit: il cavallo si offre in e6!",
                 14: "Prendere è giusto: il Nero ha un pezzo in più.",
                 16: "Il Nero cambia l'alfiere pericoloso.",
                 18: "Scacco di donna: il Nero sviluppa con tempo.",
                 20: "La donna in f5 offre il cambio: senza donne l'attacco bianco svanisce."}

EXTRA_LINES["carokann"] += [
    {"id": "ck-vs-alien", "name": "Contro l'Alien Gambit", "moves": ALIEN, "notes": ALIEN_NOTES},
    {"id": "ck-vs-martian", "name": "Contro il Martian Gambit", "moves": MARTIAN, "notes": MARTIAN_NOTES},
]

GAMBITS = [
    {
        "id": "alien", "name": "Alien e Martian Gambit", "en": "Caro-Kann: Alien / Martian Gambit", "side": "white", "group": "gambits",
        "match": ["alien", "martian"],
        "summary": "I gambetti di cavallo resi famosi dallo streamer Witty_Alien contro la Caro-Kann. "
                   "Stockfish li considera scorretti, ma in blitz gli avversari sbagliano spesso. "
                   "Armi a sorpresa, non per partite lunghe.",
        "lines": [
            {"id": "alien-main", "name": "Alien Gambit (5.Cg5 h6 6.Cxf7)", "moves": ALIEN, "notes": ALIEN_NOTES},
            {"id": "martian-main", "name": "Martian Gambit (7.Ce6)", "moves": MARTIAN, "notes": MARTIAN_NOTES},
        ],
    },
    {
        "id": "gambettore", "name": "Gambetto di Re", "en": "King's Gambit", "side": "white", "group": "gambits",
        "match": ["king's gambit", "kings gambit"],
        "summary": "Il gambetto romantico per eccellenza: 2.f4 offre un pedone per aprire la colonna f "
                   "e attaccare. Rischioso ma pieno di attacchi.",
        "lines": [
            {"id": "gr-kieseritzky", "name": "Accettato, Kieseritzky",
             "moves": "e4 e5 f4 exf4 Nf3 g5 h4 g4 Ne5 Nf6 Bc4 d5 exd5 Bd6 d4 Nh5",
             "notes": {3: "2.f4: il Bianco offre un pedone per avere il centro e la colonna f. Stockfish lo considera leggermente dubbio.",
                       6: "...g5 difende il pedone f4.",
                       7: "h4 attacca subito la catena di pedoni neri.",
                       9: "Gambetto Kieseritzky: il cavallo si piazza in e5.",
                       12: "...d5 restituisce materiale per sviluppare in fretta.",
                       16: "Il cavallo difende f4: posizione tagliente per entrambi."}},
        ],
    },
    {
        "id": "danese", "name": "Gambetto Danese", "en": "Danish Gambit", "side": "white", "group": "gambits",
        "match": ["danish"],
        "summary": "Il Bianco offre due pedoni in cambio di due alfieri lanciati contro il re. "
                   "Il Nero deve restituire materiale al momento giusto.",
        "lines": [
            {"id": "danese-schlechter", "name": "Difesa Schlechter",
             "moves": "e4 e5 d4 exd4 c3 dxc3 Bc4 cxb2 Bxb2 d5 Bxd5 Nf6 Bxf7+ Kxf7 Qxd8 Bb4+ Qd2 Bxd2+ Nxd2",
             "notes": {5: "Il Gambetto Danese: c3 offre un altro pedone.",
                       8: "Il Nero prende anche il secondo pedone.",
                       9: "I due alfieri puntano verso il re nero: tanta iniziativa.",
                       10: "...d5! restituisce un pedone e apre la diagonale c8.",
                       13: "Il Bianco recupera materiale.",
                       16: "Scacco intermedio che permette di cambiare le donne.",
                       19: "Finale: il Nero ha un pedone in più, il Bianco pezzi attivi."}},
        ],
    },
    {
        "id": "morra", "name": "Gambetto Smith-Morra", "en": "Smith-Morra Gambit", "side": "white", "group": "gambits",
        "match": ["morra"],
        "summary": "Contro la Siciliana il Bianco offre un pedone per sviluppo rapido e colonne "
                   "aperte. Popolare nei tornei amatoriali.",
        "lines": [
            {"id": "morra-main", "name": "Accettato",
             "moves": "e4 c5 d4 cxd4 c3 dxc3 Nxc3 Nc6 Nf3 d6 Bc4 e6 O-O Nf6 Qe2 Be7 Rd1 e5",
             "notes": {5: "c3: il gambetto.",
                       7: "Il cavallo riprende con sviluppo: il Bianco ha già due pezzi in gioco.",
                       11: "L'alfiere punta su f7.",
                       15: "La donna libera d1 per la torre.",
                       17: "La torre sulla colonna d aperta preme su d6.",
                       18: "...e5 chiude la colonna d: il Nero si consolida."}},
        ],
    },
    {
        "id": "stafford", "name": "Gambetto Stafford", "en": "Stafford Gambit", "side": "black", "group": "gambits",
        "match": ["stafford"],
        "summary": "Contro la Petrov il Nero sacrifica il pedone e5 e prepara trappole velenose. "
                   "Scorretto, ma famoso per i matti rapidi contro chi non lo conosce.",
        "lines": [
            {"id": "stafford-trappola", "name": "La trappola Ag5",
             "moves": "e4 e5 Nf3 Nf6 Nxe5 Nc6 Nxc6 dxc6 d3 Bc5 Bg5 Nxe4 Bxd8 Bxf2+ Ke2 Bg4#",
             "notes": {6: "Il Gambetto Stafford: il Nero lascia il pedone e5.",
                       8: "Il Nero riprende verso il centro e apre le linee per i pezzi.",
                       10: "L'alfiere punta su f2.",
                       11: "Ag5? sembra naturale ma perde.",
                       12: "Il cavallo prende e4 e lascia la donna!",
                       14: "Scacco: il re bianco è costretto ad avanzare.",
                       16: "Scacco matto con tre pezzi minori!"}},
        ],
    },
    {
        "id": "budapest", "name": "Gambetto Budapest", "en": "Budapest Gambit", "side": "black", "group": "gambits",
        "match": ["budapest"],
        "summary": "Contro 1.d4 2.c4 il Nero offre subito un pedone con 2...e5 per avere gioco "
                   "attivo. Di solito recupera il pedone.",
        "lines": [
            {"id": "budapest-main", "name": "Linea principale con 4.Af4",
             "moves": "d4 Nf6 c4 e5 dxe5 Ng4 Bf4 Nc6 Nf3 Bb4+ Nbd2 Qe7 a3 Ngxe5 Nxe5 Nxe5 e3 Bxd2+ Qxd2 d6",
             "notes": {4: "Il Gambetto Budapest: 2...e5!?",
                       6: "Il cavallo attacca subito il pedone e5.",
                       10: "Scacco di alfiere: il Nero sviluppa con tempo.",
                       14: "Il Nero ha recuperato il pedone.",
                       20: "Materiale pari e posizione solida per il Nero."}},
        ],
    },
    {
        "id": "albin", "name": "Controgambetto Albin", "en": "Albin Countergambit", "side": "black", "group": "gambits",
        "match": ["albin"],
        "summary": "Contro il Gambetto di Donna il Nero risponde con un contro-gambetto: il pedone d4 "
                   "diventa una spina nel fianco del Bianco. Stockfish preferisce il Bianco, ma in "
                   "partita pratica è pericoloso.",
        "lines": [
            {"id": "albin-main", "name": "Linea principale",
             "moves": "d4 d5 c4 e5 dxe5 d4 Nf3 Nc6 g3 Be6 Nbd2 Qd7 Bg2 O-O-O O-O",
             "notes": {4: "Il Controgambetto Albin: 2...e5!?",
                       6: "Il pedone d4 restringe lo sviluppo bianco.",
                       14: "Arrocco lungo: il Nero attaccherà sul lato di re con ...h5 e ...Ah3."}},
            {"id": "albin-lasker", "name": "Trappola di Lasker",
             "moves": "d4 d5 c4 e5 dxe5 d4 e3 Bb4+ Bd2 dxe3 Bxb4 exf2+ Ke2 fxg1=N+ Ke1 Qh4+",
             "notes": {7: "3.e3? sembra logica ma cade in trappola.",
                       11: "Il Bianco prende l'alfiere...",
                       12: "...ma il pedone avanza con scacco!",
                       14: "Promozione a cavallo con scacco: una delle trappole più famose.",
                       16: "Il Nero vince materiale decisivo."}},
        ],
    },
    {
        "id": "benko", "name": "Gambetto Benko", "en": "Benko Gambit", "side": "black", "group": "gambits",
        "match": ["benko"],
        "summary": "Il Nero sacrifica un pedone per aprire le colonne a e b sul lato di donna. "
                   "Compenso a lungo termine: pressione costante, anche nei finali.",
        "lines": [
            {"id": "benko-main", "name": "Accettato",
             "moves": "d4 Nf6 c4 c5 d5 b5 cxb5 a6 bxa6 Bxa6 Nc3 d6 e4 Bxf1 Kxf1 g6 g3 Bg7 Kg2 O-O Nf3 Nbd7",
             "notes": {6: "Il Gambetto Benko: 3...b5!",
                       8: "Il Nero offre anche il pedone a.",
                       14: "Il Nero cambia l'alfiere: il Bianco perde l'arrocco.",
                       18: "Fianchetto: l'alfiere g7 preme sul lato di donna.",
                       22: "Piano tipico: torri in a8 e b8, pressione su a2 e b2."}},
        ],
    },
]

for _oid, _lines in EXTRA_LINES.items():
    next(o for o in OPENINGS if o["id"] == _oid)["lines"].extend(_lines)
OPENINGS.extend(NEW_OPENINGS + GAMBITS)
_ORDER = {g: k for k, (g, _) in enumerate(GROUPS)}
OPENINGS.sort(key=lambda o: _ORDER[o["group"]])


# ======================================================================
# Third batch: 12 more openings and 8 more variations
EXTRA_LINES_2 = {
    "siciliana": [
        {"id": "siciliana-taimanov", "name": "Taimanov",
         "moves": "e4 c5 Nf3 e6 d4 cxd4 Nxd4 Nc6 Nc3 Qc7 Be2 a6 O-O Nf6 Be3 Bb4 Na4 Be7",
         "notes": {4: "...e6: struttura flessibile, l'alfiere f8 può uscire in b4, c5 o e7.",
                   10: "La donna in c7 controlla e5 e la colonna c.",
                   16: "L'alfiere inchioda il cavallo c3 e preme su e4.",
                   18: "Il Nero è solido: giocherà ...d6 o ...b5."}},
        {"id": "siciliana-kan", "name": "Kan (Paulsen)",
         "moves": "e4 c5 Nf3 e6 d4 cxd4 Nxd4 a6 Bd3 Bc5 Nb3 Ba7 Qe2 Nc6 Be3 Bxe3 Qxe3 d6",
         "notes": {8: "...a6 subito: la Kan tiene aperte tutte le opzioni.",
                   10: "L'alfiere esce attivo e attacca il cavallo d4.",
                   12: "L'alfiere in a7 preme sulla diagonale verso f2.",
                   18: "Struttura a 'riccio': ...d6, ...e6, ...a6, il Nero aspetta il momento per ...b5 o ...d5."}},
        {"id": "siciliana-dragone-accelerato", "name": "Dragone Accelerato (Maroczy)",
         "moves": "e4 c5 Nf3 Nc6 d4 cxd4 Nxd4 g6 c4 Bg7 Be3 Nf6 Nc3 O-O Be2 d6 O-O Bd7",
         "notes": {8: "...g6 prima di ...d6: il Nero spera di giocare ...d5 in un colpo solo.",
                   9: "c4: la morsa Maroczy, il Bianco impedisce ...d5.",
                   16: "Il Nero accetta una posizione più chiusa e manovra.",
                   18: "Piano tipico: ...Cxd4, ...Ac6, ...a5 e pressione sulle case scure."}},
        {"id": "siciliana-vs-rossolimo", "name": "Contro la Rossolimo (3.Ab5)",
         "moves": "e4 c5 Nf3 Nc6 Bb5 g6 O-O Bg7 Re1 e5 Bxc6 dxc6 d3 Qc7 a4 Nf6",
         "notes": {5: "La Rossolimo: il Bianco evita la Siciliana aperta.",
                   6: "Fianchetto: l'alfiere premerà sulla grande diagonale.",
                   10: "...e5 controlla d4.",
                   12: "Pedoni doppiati, ma il Nero ha la coppia degli alfieri.",
                   16: "Il Nero completa lo sviluppo: posizione equilibrata."}},
    ],
    "carokann": [
        {"id": "ck-due-cavalli", "name": "Due Cavalli",
         "moves": "e4 c6 Nc3 d5 Nf3 Bg4 h3 Bxf3 Qxf3 e6 d3 Nf6 Be2 Nbd7 O-O Bd6",
         "notes": {5: "Il Bianco sviluppa i cavalli invece di giocare d4.",
                   6: "L'alfiere inchioda il cavallo f3.",
                   8: "Il Nero cede la coppia degli alfieri per una struttura solida.",
                   16: "Struttura compatta: il Nero sta bene, il Bianco ha i due alfieri."}},
    ],
    "francese": [
        {"id": "francese-rubinstein", "name": "Rubinstein",
         "moves": "e4 e6 d4 d5 Nc3 dxe4 Nxe4 Nd7 Nf3 Ngf6 Nxf6+ Nxf6 Bd3 c5 dxc5 Bxc5 O-O O-O",
         "notes": {6: "La Rubinstein: il Nero cede il centro per uno sviluppo semplice.",
                   8: "Il cavallo d7 prepara ...Cgf6 per sfidare il cavallo e4.",
                   14: "...c5: il Nero libera la posizione.",
                   18: "Posizione aperta e solida, poco teorica."}},
    ],
    "estindiana": [
        {"id": "ei-fianchetto", "name": "Variante del Fianchetto",
         "moves": "d4 Nf6 c4 g6 Nf3 Bg7 g3 O-O Bg2 d6 O-O Nc6 Nc3 a6 d5 Na5 Nd2 c5",
         "notes": {7: "Anche il Bianco fa il fianchetto: la grande diagonale è contesa.",
                   12: "Il cavallo preme su d4 (Variante Panno).",
                   14: "...a6 prepara ...Tb8 e ...b5.",
                   18: "Il cavallo a5 sembra fuori gioco, ma attacca c4 e sostiene ...b5."}},
    ],
    "italiana": [
        {"id": "italiana-centrale", "name": "Giuoco Piano con 4.c3 e 5.d4",
         "moves": "e4 e5 Nf3 Nc6 Bc4 Bc5 c3 Nf6 d4 exd4 cxd4 Bb4+ Bd2 Bxd2+ Nbxd2 d5 exd5 Nxd5 Qb3 Nce7 O-O O-O",
         "notes": {9: "d4 subito: il Bianco costruisce un centro di pedoni.",
                   12: "Scacco intermedio prima di cambiare.",
                   16: "...d5! il colpo liberatorio: il Nero attacca il centro.",
                   18: "Al Bianco resta un pedone isolato in d4.",
                   19: "La donna attacca d5 e b7.",
                   22: "Posizione equilibrata: pedone isolato contro gioco attivo."}},
    ],
}

NEW_OPENINGS_2 = [
    {
        "id": "quattrocavalli", "name": "Partita dei Quattro Cavalli", "en": "Four Knights Game", "side": "white", "group": "white",
        "match": ["four knights"],
        "summary": "Sviluppo simmetrico e naturale: tutti e quattro i cavalli escono subito. Solida e "
                   "semplice, ottima per imparare i principi di base.",
        "lines": [
            {"id": "qc-spagnola", "name": "Variante Spagnola",
             "moves": "e4 e5 Nf3 Nc6 Nc3 Nf6 Bb5 Bb4 O-O O-O d3 d6 Bg5 Bxc3 bxc3",
             "notes": {5: "Il terzo cavallo esce: la Partita dei Quattro Cavalli.",
                       7: "L'alfiere va in b5 come nella Spagnola.",
                       8: "Il Nero copia: posizione simmetrica.",
                       13: "L'alfiere inchioda il cavallo f6.",
                       15: "Il Bianco ha la coppia degli alfieri, il Nero una struttura migliore."}},
        ],
    },
    {
        "id": "reti", "name": "Apertura Réti", "en": "Réti Opening", "side": "white", "group": "white",
        "match": ["reti"],
        "summary": "1.Cf3 e 2.c4: il Bianco controlla il centro a distanza con i pezzi e i fianchetti. "
                   "Ipermoderna e flessibile.",
        "lines": [
            {"id": "reti-main", "name": "Con doppio fianchetto",
             "moves": "Nf3 d5 c4 e6 g3 Nf6 Bg2 Be7 O-O O-O b3 c5 Bb2 Nc6",
             "notes": {1: "1.Cf3: niente impegni di pedoni centrali.",
                       3: "c4 attacca d5 dal lato.",
                       11: "b3 prepara il secondo fianchetto.",
                       13: "Due alfieri in fianchetto puntano al centro: tipico della Réti."}},
        ],
    },
    {
        "id": "ponziani", "name": "Partita Ponziani", "en": "Ponziani Opening", "side": "white", "group": "white",
        "match": ["ponziani"],
        "summary": "3.c3 prepara d4 per avere due pedoni al centro. Poco giocata ai massimi livelli, "
                   "ma insidiosa per chi non la conosce.",
        "lines": [
            {"id": "ponziani-main", "name": "Contro 3...Cf6",
             "moves": "e4 e5 Nf3 Nc6 c3 Nf6 d4 Nxe4 Bd3 d5 Nxe5 Nxe5 dxe5 Bc5 O-O O-O",
             "notes": {5: "c3 prepara d4.",
                       6: "...Cf6: il Nero attacca subito e4, la risposta più forte.",
                       8: "Il Nero prende e4: il centro bianco non è ancora pronto.",
                       9: "Ad3 sfida il cavallo e4 e prepara l'arrocco.",
                       10: "...d5 sostiene il cavallo centralizzato.",
                       14: "L'alfiere punta su f2: sviluppo rapido.",
                       16: "Posizione equilibrata e aperta, con sviluppo pari."}},
        ],
    },
    {
        "id": "alfiere", "name": "Partita d'Alfiere", "en": "Bishop's Opening", "side": "white", "group": "white",
        "match": ["bishop's opening", "bishops opening"],
        "summary": "2.Ac4: l'alfiere punta subito su f7 e il Bianco tiene aperte molte strade "
                   "(Italiana, Viennese, strutture con d3).",
        "lines": [
            {"id": "alfiere-main", "name": "Con 3.d3",
             "moves": "e4 e5 Bc4 Nf6 d3 c6 Nf3 d5 Bb3 Bd6 Nc3",
             "notes": {3: "L'alfiere esce prima del cavallo.",
                       4: "...Cf6 attacca e4.",
                       5: "d3 protegge e4 in modo solido.",
                       8: "Il Nero occupa il centro con ...c6 e ...d5.",
                       11: "Il Bianco preme su d5: gioco posizionale."}},
        ],
    },
    {
        "id": "colle", "name": "Sistema Colle", "en": "Colle System", "side": "white", "group": "white",
        "match": ["colle"],
        "summary": "Come il Londra, un sistema: d4, Cf3, e3, Ad3, c3, Cbd2 e poi la spinta e4. "
                   "Facile da imparare, buon attacco sul lato di re.",
        "lines": [
            {"id": "colle-main", "name": "Colle-Zukertort classico",
             "moves": "d4 d5 Nf3 Nf6 e3 e6 Bd3 c5 c3 Nc6 Nbd2 Bd6 O-O O-O dxc5 Bxc5 e4",
             "notes": {5: "e3 chiude l'alfiere c1, ma prepara Ad3 e la spinta e4.",
                       7: "L'alfiere punta su h7.",
                       11: "Cbd2 sostiene la spinta e4.",
                       15: "Il Bianco cambia in c5 per guadagnare tempo.",
                       17: "e4: il piano del Colle. Ora il centro si apre e il Bianco attacca."}},
        ],
    },
    {
        "id": "alekhine", "name": "Difesa Alekhine", "en": "Alekhine's Defense", "side": "black", "group": "black-e4",
        "match": ["alekhine"],
        "summary": "1...Cf6 provoca il Bianco ad avanzare i pedoni: il Nero li attaccherà dopo. "
                   "Ipermoderna e sorprendente.",
        "lines": [
            {"id": "alekhine-moderna", "name": "Variante Moderna (4.Cf3)",
             "moves": "e4 Nf6 e5 Nd5 d4 d6 Nf3 Bg4 Be2 e6 O-O Be7 c4 Nb6 h3 Bh5 Nc3 O-O Be3 d5",
             "notes": {2: "Il cavallo invita il pedone e4 ad avanzare.",
                       6: "...d6 attacca subito il pedone e5.",
                       8: "L'alfiere esce prima di ...e6 e inchioda il cavallo.",
                       14: "Il cavallo si ritira in b6, da dove preme su c4.",
                       20: "...d5: il Nero fissa il centro bianco e lo attaccherà con ...c5 o ...f6."}},
        ],
    },
    {
        "id": "moderna", "name": "Difesa Moderna", "en": "Modern Defense", "side": "black", "group": "black-e4",
        "match": ["modern defense"],
        "summary": "1...g6: il Nero fa subito il fianchetto e lascia il centro al Bianco, per "
                   "attaccarlo con ...c5 o ...e5. Molto flessibile.",
        "lines": [
            {"id": "moderna-main", "name": "Contro l'attacco 'pipistrello'",
             "moves": "e4 g6 d4 Bg7 Nc3 d6 Be3 a6 Qd2 Nd7 f4 b5 Nf3 Bb7 Bd3 c5",
             "notes": {2: "1...g6: il fianchetto prima di tutto.",
                       8: "...a6 prepara ...b5 sul lato di donna.",
                       12: "Il Nero espande sul lato di donna mentre il Bianco costruisce il centro.",
                       16: "...c5 colpisce d4: il Nero contrattacca il centro."}},
        ],
    },
    {
        "id": "philidor", "name": "Difesa Philidor", "en": "Philidor Defense", "side": "black", "group": "black-e4",
        "match": ["philidor"],
        "summary": "2...d6 difende e5 con un pedone: struttura solida ma un po' passiva, con piani "
                   "chiari. Variante moderna con ...Cf6, ...Cbd7 ed ...Ae7.",
        "lines": [
            {"id": "philidor-hanham", "name": "Hanham",
             "moves": "e4 e5 Nf3 d6 d4 Nf6 Nc3 Nbd7 Bc4 Be7 O-O O-O Re1 c6 a4",
             "notes": {4: "...d6 difende e5 con un pedone.",
                       8: "...Cbd7 tiene il pedone e5 (struttura Hanham).",
                       10: "Attenzione a f7: l'alfiere c4 la punta.",
                       14: "...c6 prepara ...b5 e ...Dc7: il Nero è solido."}},
        ],
    },
    {
        "id": "benoni", "name": "Difesa Benoni Moderna", "en": "Modern Benoni", "side": "black", "group": "black-d4",
        "match": ["benoni"],
        "summary": "Squilibrio fin dall'inizio: il Bianco ha la maggioranza al centro, il Nero quella "
                   "sul lato di donna e un alfiere g7 fortissimo. Per giocare per vincere.",
        "lines": [
            {"id": "benoni-classica", "name": "Variante Classica",
             "moves": "d4 Nf6 c4 c5 d5 e6 Nc3 exd5 cxd5 d6 e4 g6 Nf3 Bg7 Be2 O-O O-O Re8 Nd2 Na6",
             "notes": {6: "...e6 per aprire la colonna e.",
                       9: "Struttura Benoni: il Bianco ha un pedone in d5, il Nero la maggioranza c/b.",
                       14: "L'alfiere in g7 è il pezzo chiave del Nero.",
                       18: "La torre preme sul pedone e4.",
                       20: "Il cavallo va in c7 per sostenere ...b5."}},
        ],
    },
    {
        "id": "bogoindiana", "name": "Difesa Bogo-Indiana", "en": "Bogo-Indian Defense", "side": "black", "group": "black-d4",
        "match": ["bogo"],
        "summary": "Lo scacco 3...Ab4+ sviluppa con tempo e semplifica. Solida e poco teorica, "
                   "ottima contro chi evita la Nimzo-Indiana con 3.Cf3.",
        "lines": [
            {"id": "bogo-main", "name": "Con 4...De7",
             "moves": "d4 Nf6 c4 e6 Nf3 Bb4+ Bd2 Qe7 g3 Nc6 Nc3 Bxc3 Bxc3 Ne4 Rc1 O-O Bg2 d6",
             "notes": {6: "Scacco di alfiere: sviluppo con tempo.",
                       8: "La donna difende l'alfiere e prepara ...e5.",
                       12: "Il Nero cede l'alfiere per raddoppiare i cavalli al centro.",
                       14: "Il cavallo in e4 è molto attivo.",
                       18: "...d6 prepara ...e5: struttura solida."}},
        ],
    },
    {
        "id": "tarrasch", "name": "Difesa Tarrasch", "en": "Tarrasch Defense", "side": "black", "group": "black-d4",
        "match": ["tarrasch defense"],
        "summary": "Contro il Gambetto di Donna il Nero gioca ...c5 subito e accetta un pedone isolato "
                   "in d5 in cambio di pezzi liberi e attivi.",
        "lines": [
            {"id": "tarrasch-main", "name": "Variante Svedese/classica",
             "moves": "d4 d5 c4 e6 Nc3 c5 cxd5 exd5 Nf3 Nc6 g3 Nf6 Bg2 Be7 O-O O-O",
             "notes": {6: "...c5: la mossa della Tarrasch, il Nero lotta per il centro.",
                       8: "Il Nero avrà spesso un pedone isolato in d5.",
                       11: "Il fianchetto colpisce proprio il pedone d5.",
                       16: "In cambio della debolezza il Nero ha sviluppo rapido e gioco attivo."}},
        ],
    },
    {
        "id": "chigorin", "name": "Difesa Chigorin", "en": "Chigorin Defense", "side": "black", "group": "black-d4",
        "match": ["chigorin", "tchigorin"],
        "summary": "2...Cc6 contro il Gambetto di Donna: il Nero rinuncia ai principi classici per "
                   "avere pezzi attivi e una lotta tattica.",
        "lines": [
            {"id": "chigorin-main", "name": "Con 3.Cf3 Ag4",
             "moves": "d4 d5 c4 Nc6 Nf3 Bg4 cxd5 Bxf3 gxf3 Qxd5 e3 e5 Nc3 Bb4 Bd2 Bxc3 bxc3",
             "notes": {4: "La Chigorin: il cavallo blocca il pedone c, ma preme su d4.",
                       8: "Il Nero cede l'alfiere per rovinare la struttura bianca.",
                       10: "La donna centralizzata attacca f3.",
                       12: "...e5: tutti i pezzi neri colpiscono d4.",
                       17: "Il Bianco ha la coppia degli alfieri, il Nero una struttura migliore."}},
        ],
    },
]

for _oid, _lines in EXTRA_LINES_2.items():
    next(o for o in OPENINGS if o["id"] == _oid)["lines"].extend(_lines)
OPENINGS.extend(NEW_OPENINGS_2)
OPENINGS.sort(key=lambda o: _ORDER[o["group"]])

_BUILT: Optional[Dict[str, dict]] = None


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z ]", "", s.lower().replace("-", " "))


def build() -> Dict[str, dict]:
    """Validate every line and precompute SAN, UCI and FEN for each ply."""
    global _BUILT
    if _BUILT is not None:
        return _BUILT
    out = {}
    for op in OPENINGS:
        lines = []
        for ln in op["lines"]:
            board = chess.Board()
            sans, ucis, fens = [], [], [board.fen()]
            for san in ln["moves"].split():
                mv = board.parse_san(san)   # raises if the line is wrong
                sans.append(board.san(mv))
                ucis.append(mv.uci())
                board.push(mv)
                fens.append(board.fen())
            lines.append({"id": ln["id"], "name": ln["name"], "sans": sans, "ucis": ucis,
                          "fens": fens, "notes": {str(k): v for k, v in ln.get("notes", {}).items()}})
        out[op["id"]] = {**{k: v for k, v in op.items() if k != "lines"}, "lines": lines}
    _BUILT = out
    return out


def match_opening(family: str, color: str, encyclopedia_too: bool = False) -> Optional[str]:
    """Library id for one of the user's opening families (as played with `color`)."""
    f = _norm(family)
    for op in OPENINGS:
        if op["side"] != color or op["group"] == "traps":
            continue
        if any(_norm(k) in f for k in op["match"]):
            return op["id"]
    if encyclopedia_too and f:
        fams = encyclopedia()["families"]
        for fid, fam in fams.items():
            if _norm(fam["name"]) == f:
                return fid
        for fid, fam in fams.items():
            if _norm(fam["name"]).startswith(f):
                return fid
    return None


# ======================================================================
# Encyclopedia: every named opening and variation from the Lichess open
# database (about 3,900 lines, ECO codes A00-E99). Families are parsed
# lazily: the catalogue needs only names, the moves are built on demand.

ECO_DIR = os.path.join(os.path.dirname(__file__), "eco")
ECO_GROUPS = [
    ("A", "Aperture di fianco e altre difese a 1.d4 (A)"),
    ("B", "Semiaperte: 1.e4 senza 1...e5 (B)"),
    ("C", "Aperte: 1.e4 e5, e la Francese (C)"),
    ("D", "Chiuse: 1.d4 d5, e la Grünfeld (D)"),
    ("E", "Indiane: 1.d4 Cf6 2.c4 e6/g6 (E)"),
]
_ENC: Optional[dict] = None
_ENC_BUILT: Dict[str, dict] = {}
_MOVE_NO = re.compile(r"^\d+\.+$")


def _slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def _side_of(name: str) -> str:
    n = name.lower()
    return "black" if any(w in n for w in ("defense", "defence", "countergambit", "counter-gambit")) else "white"


def encyclopedia() -> dict:
    global _ENC
    if _ENC is not None:
        return _ENC
    families: Dict[str, dict] = {}
    prefix: Dict[tuple, tuple] = {}
    used_ids = set()
    for letter in "abcde":
        path = os.path.join(ECO_DIR, letter + ".tsv")
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                name, eco = row["name"].strip(), row["eco"].strip()
                toks = tuple(t for t in row["pgn"].split() if not _MOVE_NO.match(t))
                fam_name, _, var = name.partition(":")
                fam_name = fam_name.strip()
                fid = "eco-" + _slug(fam_name)
                fam = families.setdefault(fid, {"id": fid, "name": fam_name, "side": _side_of(fam_name),
                                                "group": "eco-" + eco[0], "rows": []})
                lid = "eco-" + _slug(name) + "-" + eco.lower()
                k = 2
                while lid in used_ids:
                    lid = f"eco-{_slug(name)}-{eco.lower()}-{k}"
                    k += 1
                used_ids.add(lid)
                fam["rows"].append({"id": lid, "name": var.strip() or "Linea principale", "eco": eco, "toks": toks})
                prefix.setdefault(toks, (eco, name))
    for fam in families.values():
        ecos = sorted(r["eco"] for r in fam["rows"])
        fam["eco_range"] = ecos[0] if ecos[0] == ecos[-1] else f"{ecos[0]}–{ecos[-1]}"
        fam["group"] = "eco-" + ecos[0][0]
    _ENC = {"families": families, "prefix": prefix}
    return _ENC


def encyclopedia_summary() -> List[dict]:
    out = []
    for fam in encyclopedia()["families"].values():
        out.append({"id": fam["id"], "name": fam["name"], "side": fam["side"], "group": fam["group"],
                    "eco": fam["eco_range"], "count": len(fam["rows"]),
                    "lines": [[r["id"], r["name"], r["eco"]] for r in fam["rows"]]})
    out.sort(key=lambda f: (f["eco"], f["name"]))
    return out


def build_family(fid: str) -> Optional[dict]:
    if fid in _ENC_BUILT:
        return _ENC_BUILT[fid]
    enc = encyclopedia()
    fam = enc["families"].get(fid)
    if not fam:
        return None
    lines = []
    for r in sorted(fam["rows"], key=lambda r: (len(r["toks"]), r["eco"], r["name"])):
        board = chess.Board()
        sans, ucis, fens, notes = [], [], [board.fen()], {}
        last = None
        for k, tok in enumerate(r["toks"], start=1):
            mv = board.parse_san(tok)
            sans.append(board.san(mv))
            ucis.append(mv.uci())
            board.push(mv)
            fens.append(board.fen())
            hit = enc["prefix"].get(r["toks"][:k])
            if hit and hit[1] != last:
                notes[str(k)] = f"Posizione: {hit[1]} ({hit[0]})"
                last = hit[1]
        lines.append({"id": r["id"], "name": f"{r['name']} ({r['eco']})", "sans": sans, "ucis": ucis,
                      "fens": fens, "notes": notes})
    built = {"id": fid, "name": fam["name"], "en": f"ECO {fam['eco_range']} · {len(lines)} varianti",
             "side": fam["side"], "group": fam["group"], "eco": True,
             "summary": "Tutte le varianti con nome dal database aperto di Lichess. Per ogni mossa vedi "
                        "come si chiama la posizione raggiunta; alcune linee sono volutamente dubbie "
                        "(gambetti e trappole): la barra di valutazione ti dice come stanno le cose.",
             "lines": lines}
    _ENC_BUILT[fid] = built
    return built


def get_opening(oid: str) -> Optional[dict]:
    return build().get(oid) or build_family(oid)


def opening_mistakes(analyses: List[dict], limit: int = 15) -> List[dict]:
    """First real error the user made in the opening (first 12 moves) of each game."""
    out = []
    for a in analyses:
        g = a.get("game", {})
        me = g.get("my_color")
        if not me:
            continue
        for i, m in enumerate(a["moves"]):
            if m["ply"] > 24:
                break
            if m["color"] == me and m["cls"] in ("inaccuracy", "mistake", "blunder", "miss"):
                out.append({"game": g["id"], "ply": m["ply"], "san": m["san"], "best": m.get("best_san"),
                            "cls": m["cls"], "opening": g.get("opening"), "end_time": g.get("end_time"),
                            "label": f"{g.get('white')} – {g.get('black')}", "color": me,
                            "move_no": (m["ply"] + 1) // 2})
                break
    out.sort(key=lambda x: x.get("end_time") or 0, reverse=True)
    return out[:limit]
