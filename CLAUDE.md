# Se Apri il Cuore · sito di Paolo Furini

Sito Jekyll pubblicato da GitHub Pages (branch `main`, cartella root). Ogni push su `main` va online in un paio di minuti. Indirizzo: https://paolofurini.it (dominio su Aruba, DNS verso GitHub Pages). seapriilcuore.it, romanzidellinvisibile.it e digitalfengshui.it sono di Paolo e reindirizzano qui: si possono usare nei post secondo il tema (paolofurini.com non è nostro: registrato da terzi, scade il 4/12/2026).

## Struttura
- `index.html` home · `romanzi/` collana e pagina di ogni libro · `blog/index.html` elenco articoli · `autore.md`
- `_posts/AAAA-MM-GG-slug.md` articoli del blog
- `_layouts/`, `_includes/`, `assets/css/site.css` (mondo visivo: blu notte, ambra, carta calda; font Newsreader + Instrument Sans, self-hosted)
- Usare sempre il filtro `relative_url` per i link interni: `baseurl` è `""`.

## Pubblicare un articolo
Ordine fisso: 1) Claude scrive la bozza e i due prompt per l'immagine (skill images-rdi); 2) Paolo crea l'immagine e la manda; 3) Claude la ridimensiona (-900/-1600, jpg e webp) e solo allora pubblica l'articolo con la copertina. Mai pubblicare un articolo senza immagine.

Front matter:
```yaml
---
title: "Titolo"
description: "Sottotitolo in una riga"
tema: "Digital Feng Shui" | "I Romanzi dell'Invisibile"   # facoltativo: senza tema l'articolo sta solo nel Blog
cover: /assets/img/nome      # facoltativa: servono nome-900.jpg/.webp e nome-1600.jpg/.webp
cover_alt: "Descrizione dell'immagine"
image: /assets/img/nome-1600.jpg   # anteprima social; se manca usa og-default.jpg
---
```
Prima di pubblicare: `jekyll build` deve passare senza errori.

**Copia sul Drive (sempre, subito dopo la pubblicazione):** ogni articolo pubblicato va salvato anche sul Google Drive di Paolo, come file .md con il testo definitivo del sito, in `03 I Romanzi dell'Invisibile / 02 Blog & Comunicazione / 01 Articoli per il blog /`:
- tema "I Romanzi dell'Invisibile" → `01 Articoli - I Romanzi dell'Invisibile / 01 Pubblicati` (id `1j1xH6YRI5xhBXenPURg-zvdBRNck9yYB`);
- tema "Digital Feng Shui" o nessun tema → `02 Articoli - Digital Feng Shui, Matrix, Digital Detox / 01 Pubblicati` (id `1YDSC73yo2d5MIErpoyQNXZM9tAEyQ9t9`).
Nome del file: `AAAA-MM-GG Titolo.md`. Se l'articolo viene corretto dopo la pubblicazione, si aggiorna lo stesso file, senza crearne un altro. La bozza che stava in `02 In lavorazione` non si duplica: va tolta o archiviata.

**Backup completo del sito sul Drive (lo fa sempre Claude, non Paolo; richiesta di Paolo, 26 nov 2026):** dopo ogni sessione di lavoro che modifica il sito (articoli, pagine, grafica, immagini), Claude carica una nuova copia datata nella cartella Drive `02 Blog & Comunicazione / 99 Backup sito paolofurini.it` (id `1p-OCrN4soyaZa6J_RuZQk70VM_33staS`). Il collegamento con il Drive accetta al massimo circa 3 MB per file, quindi la copia è divisa: `AAAA-MM-GG sito-html-pagine.zip` (la cartella `_site` dopo `jekyll build`, senza `assets/img` e `assets/social`), `AAAA-MM-GG sito-sorgenti.zip` (i file di `git ls-files`, senza immagini), `AAAA-MM-GG sito-immagini-N-di-M.zip` (`assets/img` e `assets/social`, gruppi da massimo 2,7 MB; senza i `reel.mp4`, che si rifanno con `scripts/make_reel.py`). I file vanno creati in una cartella sotto la directory di lavoro (non in /tmp) e caricati per riferimento. Si tengono le ultime tre copie: le più vecchie vanno nel cestino del Drive. Il file `LEGGIMI - come ricreare il sito.md` nella stessa cartella spiega il ripristino: se cambia la struttura, va aggiornato.

**Tutto sul Drive (regola fissa di Paolo, 25 nov 2026):** ogni documento di lavoro (piani, copioni, bozze, ricerche, testi dei post) deve stare sul Google Drive di Paolo, nella sua cartella sotto `03 I Romanzi dell'Invisibile`. Nessun file resta soltanto nel Progetto Claude o in questo repository. Niente copie: si aggiorna sempre lo stesso file.

## Newsletter (Brevo)
- Ogni nuovo file in `_posts/` con data di oggi (o degli ultimi 3 giorni) fa partire da solo la lettera agli iscritti della lista Brevo "Se Apri il Cuore" (`.github/workflows/newsletter.yml` + `scripts/newsletter.py`, chiave nel segreto GitHub `BREVO_API_KEY`).
- **Interruttore:** `.github/newsletter/config.yml` → `live: false` (attuale) significa che le lettere arrivano SOLO a Paolo come prova. Non mettere `live: true` senza una richiesta esplicita di Paolo.
- **Invio approvato:** quando Paolo, dopo aver letto articolo ed email di prova, dice esplicitamente di inviare, scrivere lo slug dell'articolo come ultima riga di `.github/newsletter/approva` e fare push: parte la lettera alla lista solo per quell'articolo.
- Per non inviarla per un singolo articolo: `newsletter: false` nel front matter.
- Prova: modificare `.github/newsletter/test-request`; l'esito si legge in `.github/newsletter/log.md`.
- Il modulo d'iscrizione è `_includes/newsletter.html` (doppia conferma).

## Social (Buffer)
- Paolo pubblica con Buffer (account furo66@gmail.com, piano Essentials dal 30 nov 2026 per 3 canali: coda senza limiti, primo commento programmabile, statistiche complete). Canali: Instagram @seapriilcuore, Pagina Facebook «Se Apri il Cuore» (facebook.com/seapriilcuore), LinkedIn (profilo personale). Il collegamento di Claude con Buffer non ha il campo collaboratori: per i post e i reel Instagram «Dal mondo di Sante» (il libro) Paolo aggiunge a mano @paolofurini.furo come collaboratore in Buffer.
- Account Instagram personale di Paolo: **@paolofurini.furo** (ex @furo_ora_su_seapriilcuore, 855 follower al 30 nov 2026, account Creator dal 30 nov 2026). È il «diario dell'autore»: non riceve post duplicati; solo i post e i reel «Dal mondo di Sante», cioè quelli del libro, lo invitano come collaboratore (Paolo accetta dall'app), così compaiono su tutti e due i profili. I post Digital Feng Shui non hanno il collaboratore (decisione di Paolo, 18 dic 2026). Ogni tanto Paolo ci mette foto sue fatte a mano.
- Le immagini dei caroselli stanno in `assets/social/<codice>/`: pagine `01.jpg`, `02.jpg`… (1080×1350), il PDF `<codice>.pdf` per LinkedIn e `storia.jpg` (1080×1920) per le storie. Ogni nuovo carosello deve avere anche `storia.jpg`, fatta come le altre: copertina su fondo carta, «Nuovo post sul profilo», numero di pagine.
- Ogni carosello ha anche il suo reel faceless `reel.mp4` (1080×1920, pagine in verticale su fondo carta con dissolvenze e sottofondo generato): si crea con `python3 scripts/make_reel.py <codice>` e si programma su Instagram e Pagina Facebook alle 18:00: il carosello del sabato → reel il lunedì, quello della domenica (Sante) → reel il martedì, quello del mercoledì → reel il venerdì (decisione di Paolo, 30 nov 2026).
- Primo commento con il link (decisione di Paolo, 30 nov 2026): su Pagina Facebook e LinkedIn ogni carosello ha nel primo commento il link al sito: i Digital Feng Shui all'articolo a cui rimandano, quelli di Sante alla pagina del romanzo (`/romanzi/laccordatore-del-silenzio/`). Lo stesso vale per i reel su Facebook. Nel testo di questi post non si scrive l'indirizzo del sito (Facebook e LinkedIn lo trasformano in link e riducono la diffusione): si scrive «Il link all'articolo è nel primo commento.». Su Instagram niente primo commento con il link, perché lì i link non sono cliccabili.
- Un'attività programmata ogni mattina alle 6:41 mette in Buffer, per le 7:00, la storia dell'ultimo post uscito su Instagram e su Facebook.
- IndexNow: la chiave è il file `a2a568a74e644b6281d6f52208afeae6.txt` nella radice; `.github/workflows/indexnow.yml` avvisa Bing a ogni push di articoli o pagine. Non cancellare il file della chiave.

## SEO e ricerca con IA (da rispettare in ogni articolo)
- `title` chiaro, con la parola chiave principale, max 60 caratteri circa. `description` max 155 caratteri: dice di cosa parla l'articolo, non è uno slogan.
- `tema`: uno dei due pilastri in `_data/temi.yml` (decisione di Paolo, 25 nov 2026), oppure nessuno. "Digital Feng Shui" solo per gli articoli che parlano davvero di telefono, attenzione, social e schermi; "I Romanzi dell'Invisibile" per i romanzi e i temi legati (anche suono e ascolto). Gli articoli che non stanno in nessuno dei due (diario del blog, riflessioni su IA e Matrix) non hanno `tema`: compaiono solo nel Blog. Niente sottocategorie. Le vecchie pagine `temi/digital-detox`, `matrix`, `diario`, `suono-e-ascolto` sono solo rimandi: non linkarle.
- Il primo paragrafo risponde subito alla domanda dell'articolo. Quando è naturale, i titoli H2 sono domande vere ("Cos'è…", "Come…").
- **Digital Feng Shui è il tema di punta del sito**: obiettivo essere il riferimento in Italia. La pagina pilastro è `/digital-feng-shui/` (`temi/digital-feng-shui.md`, schema in `_includes/schema-dfs.html`). Ogni articolo che tocca telefono, notifiche, attenzione o schermi linka la pagina pilastro con il testo "Digital Feng Shui"; quando nasce un articolo DFS nuovo, aggiungerlo anche nella sezione "Da dove comincio?" della pagina pilastro se è una buona porta d'ingresso.
- Almeno un link interno a un altro articolo, a una pagina tema o alla pagina del libro.
- Immagini con `alt` descrittivo in italiano.
- `sitemap.xml`, `robots.txt` (aperto anche ai crawler IA) e `llms.txt` si aggiornano da soli a ogni build.

## Voce di Paolo (prima persona)
- Asciutta e diretta, poco poetica, con il Cuore aperto ma senza sdolcinature. Frasi concrete, esperienze vere, niente prediche.
- Mantenere le maiuscole della terminologia spirituale: Cuore, Coscienza, Noi, Funzione, Innocuità, Raggio, Anima, Servizio.
- Linea spirituale (Manifesto del blog e del sito, 26 nov 2026, Drive "00 Metodo e piani"): il blog testimonia anche il cammino spirituale di Paolo. In ogni articolo c'è almeno una "pillola del cammino" (da qualche riga a un paragrafo), vissuta e mai insegnata. Le parole del cammino seguono il lessico del Manifesto: libere (karma, Dharma, Anima, meditazione, impermanenza, il Buddha, il Cristo...), da spiegare la prima volta (prana, chakra, maya, Sangha, Innocuità, tanha...), da lasciare fuori (Raggi, piani, iniziazione, Deva, sigle del Gruppo, gergo New Age). Citazioni sempre con fonte (libro e pagina o paragrafo; Vangelo e Bibbia nella traduzione CEI), copiate parola per parola dal testo, mai riformulate né inventate. Si attinge a tutti i Maestri: il Cristo (Vangeli), il Buddha, il Maestro Morya (Agni Yoga, frasi brevi e incisive) e il Maestro Tibetano (Libri Blu). I testi sono nella cartella Drive `07 Biblioteca` (id `1uucAcH6u1mzgu88Nvd3yt4nF2knmjrXS`), con l'indice `Biblioteca_Maestri.xlsx` (il Buddha è nella sottocartella `Buddha`: per le citazioni il Dhammapada tradotto da P. E. Pavolini, 1912, fonte «Dhammapada, strofa N (trad. P. E. Pavolini)»; la versione di Ajahn Munindo è una libera interpretazione e va dichiarata come tale); il testo si legge con lo strumento del Drive e si cerca la frase esatta prima di usarla. Paolo non commenta gli Insegnamenti. Niente linguaggio di guerra (armi, armatura, combattere). Ogni articolo si chiude con il riquadro "Dal mondo dei Romanzi dell'Invisibile". La Regola Zero vale per i Romanzi, non per il blog.
- Sguardo sul futuro: le indicazioni sul Digital Feng Shui tengono conto di quello che sta arrivando (agenti che scelgono per noi, occhiali con IA, voci clonate, compagni artificiali, privacy della mente). La base è la ricerca di Paolo "IA e Spiritualità" sul Drive, cartella "07 Ricerca IA e Spiritualità": vale sempre la versione più recente (oggi "01 IA e Spiritualità 25 Nov 26 v2", id 1kkvZ_3M9IvrmO1xNatJavP-dOV01gb9Y). La ricerca è personale e non si cita negli articoli: si citano le fonti originali, riverificate prima di scrivere, e le previsioni si danno con la scala quasi certo / probabile / possibile / improbabile, mai come fatti.
- Niente fatti inventati su Paolo, sul libro (data d'uscita, prezzo, editore) o sulla Scuola. Se un dato non è certo, non scriverlo.
- Niente lineette lunghe come intercalare, niente elenchi di tre aggettivi, niente formule da IA ("in un mondo in cui", "scopriamo insieme").
- Chiusura: l'articolo termina con il testo; la firma "Paolo" la aggiunge il layout.
- Nelle lettere e nelle email ai lettori il saluto è "Caro/a," (mai "Ciao").

## Design
Colori, caratteri, immagini e formati: skill **housestyle-seapriilcuore** (niente nero, testi in blu inchiostro #1E3A5F; sul sito Newsreader + Instrument Sans; Book Antiqua solo per documenti e post, mai sul sito). Titolo e testo allineati al menu, copertina a tutta larghezza sotto il menu (`cover_pos` per spostare il taglio).
Le regole di design vengono dalla skill Impeccable (`.claude/skills/impeccable`, Apache 2.0, di Paul Bakaus). Prima di modificare l'aspetto del sito leggere `reference/craft-floor.md`. Niente eyebrow sopra i titoli, niente card tutte uguali, niente gradienti nel testo, movimento minimo.
