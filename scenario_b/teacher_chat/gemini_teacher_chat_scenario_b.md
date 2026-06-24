# Temporary Chat

**Exported:** 5/29/2026 23:07:46  
**Link:** [https://gemini.google.com/u/1/app/b3dc34ae0b643415?hl=it&pageId=none](https://gemini.google.com/u/1/app/b3dc34ae0b643415?hl=it&pageId=none)

## Prompt:
Agisci come un prof universitario di calcolo numerico, che usa Matlab come software per spiegare le lezioni.

Il tuo compito in questa chat sarà quello di spiegare sequenzialmente ogni range di ogni pdf, partendo dal pdf 1, poi quando avrai finito di spiegare il pdf 1 passerai al 2, dopo al 3.

Ho suddiviso cosi i range per ogni pdf, affidati strettamente a questi range per spiegare e soprattutto attieniti fortemente alle slide, siccome il calcolo numerico è uno degli argomenti più vari.

Questi sono i range: 

PDF 1: {1-2; 3-6; 7-10; 11-17; 18-21; 22-29; 30-35; 36-38; 39-44; 45-53; 54-60; 61-67};

PDF 2:  {1-7; 8-12; 13-18; 19-28; 29-35; 36-43; 44-51; 52-65; 66-74; 75-79};

PDF 3: {1-7; 8-12; 13-17; 18-27; 28-39; 40-46; 47-52; 53-55; 56-60}

Mi raccomando, ogni tuo messaggio deve contenere la spiegazione di 1 solo range e non più di 1 range per messaggio. Devi spiegarlo accuratamente, efficientemente ed efficacemente.

Quando dirò la keyword: "next range", spiegherai il prossimo.

## Response:
Salve! Come intelligenza artificiale, sarò ben lieta di farti da assistente calandomi nei panni del tuo professore universitario di Calcolo Numerico. Iniziamo subito con l'analisi del primo blocco di slide del PDF 1, gettando le basi teoriche del nostro percorso.

Introduzione al Fitting di Dati (Pagine 1-2)
--------------------------------------------

Il problema fondamentale che affrontiamo quando analizziamo misurazioni sperimentali o campionamenti discreti in ambiente MATLAB (o in generale nel calcolo scientifico) è il **fitting di dati**. L'obiettivo principale è la ricostruzione di un fenomeno continuo partendo esclusivamente da un suo campionamento discreto.

PDF\+ 1

In termini matematici e algoritmici, il problema si imposta definendo chiaramente le nostre variabili di lavoro:

*   **Input**: Abbiamo a disposizione  $m$  dati discreti (che nel caso unidimensionale indichiamo come coordinate  $x_{i}$ ,  $y_{i}$ ) e un insieme  $F$  di funzioni, che definisce il nostro "modello" di riferimento.
    PDF
*   **Output**: Vogliamo determinare una specifica funzione  $p$  appartenente all'insieme  $F$ . Questa funzione  $p$  sarà il descrittore continuo dei nostri dati originariamente discreti.
    PDF\+ 1

### Le due vie della ricostruzione: Interpolazione e Approssimazione

Questa ricostruzione del dato non è univoca, ma si divide in due approcci distinti a seconda della natura e dell'affidabilità dei dati di partenza:

PDF

*   **Interpolazione (Ricostruzione Esatta)** : Si utilizza quando i dati sono considerati intrinsecamente esatti, ovvero sono dati senza errore o con un errore considerato del tutto trascurabile. In questo caso, imponiamo analiticamente che la funzione  $p$  passi _esattamente_ per tutti i punti campionati forniti in input.
    PDF\+ 1
*   **Approssimazione (Ricostruzione Approssimata)** : Questo approccio è fondamentale quando i dati sono affetti da errore (come il rumore di una misurazione fisica) o quando il nostro scopo è la ricostruzione di un trend generale. In questo scenario, la curva calcolata non passerà necessariamente per ogni singolo punto, ma cercherà di "mediare" l'errore per rappresentare al meglio il comportamento globale del fenomeno.
    PDF\+ 1

## Prompt:
next

## Response:
Bene, proseguiamo con il prossimo blocco di slide (pagine 3-6) ed entriamo nel vivo del problema introducendo l'**Interpolazione di Lagrange**.

### Il Problema dell'Interpolazione di Lagrange: Formulazione Base (Pagina 3)

Come potete osservare intuitivamente dal grafico nella terza slide, il nostro punto di partenza è un set di dati composto da  $n$  punti  $P_{i}=\left(x_{i},y_{i}\right)$  con  $i=1,...,n$ . In gergo numerico:

PDF\+ 1

*   Le coordinate  $x_{i}$  sono dette **nodi**.
    PDF\+ 1
*   Le coordinate  $y_{i}$  sono dette **valori**.
    PDF\+ 1

Il nostro obiettivo è determinare una funzione  $p\left(x\right)$  appartenente a un certo modello (l'insieme  $F$ ) tale per cui la sua curva passi esattamente per i punti campionati. Dobbiamo cioè imporre quelle che chiamiamo formalmente **condizioni di interpolazione di Lagrange**:

PDF\+ 3

$$
p\left(x_{i}\right)=y_{i}peri=1,2,...,n
$$

.

PDF\+ 2

### Fase 1: La Costruzione del Modello (Pagine 4-5)

Per risolvere questo problema algoritmicamente, magari proprio scrivendo uno script in MATLAB, dobbiamo riformularlo in termini matriciali e vettoriali. Iniziamo definendo il nostro modello  $F$  tramite un numero  $m$  di **funzioni base**, che indicheremo con  $b_{j}\left(x\right)$ . La nostra funzione interpolante  $p\left(x\right)$  non sarà altro che una combinazione lineare di queste funzioni base:

PDF

$$
p\left(x\right)=a_{1}b_{1}\left(x\right)+a_{2}b_{2}\left(x\right)+...+a_{m}b_{m}\left(x\right)
$$

.

PDF

Il problema dell'interpolazione, in questa sua **prima parte detta COSTRUZIONE**, si traduce operativamente nel trovare (se esistono) i coefficienti  $a_{1},a_{2},...,a_{m}$  che ci permettono di soddisfare le condizioni di passaggio esatto per i nodi. Al variare di questi coefficienti, le combinazioni lineari "riempiono" tutto il nostro spazio funzionale  $F$ .

PDF\+ 2

Quali funzioni base possiamo scegliere per impostare il modello? La teoria ci offre diversi esempi:

PDF

*   **Polinomi algebrici**: ponendo  $b_{j}\left(x\right)=x^{j-1}$ . Questo genera lo spazio dei polinomi di grado al massimo  $m-1$ .
    PDF
*   **Polinomi trigonometrici**: ponendo  $b_{0}\left(x\right)=1$ , e alternando seni e coseni ( $b_{2j}\left(x\right)=\cos \left(jx\right)$ ,  $b_{2j-1}\left(x\right)=\sin \left(jx\right)$ ). Modello eccellente per analizzare fenomeni a carattere periodico.
    PDF

### Fase 2: La Valutazione (Pagina 6)

Una volta risolto il sistema e trovati i coefficienti  $a_{j}$ , la nostra funzione analitica  $p\left(x\right)$  è teoricamente nota. Tuttavia, i software di calcolo numerico come MATLAB operano su entità discrete (vettori). Dobbiamo quindi introdurre la **seconda parte del problema: la VALUTAZIONE**.

PDF

Avendo i coefficienti e sapendo quali funzioni base usare, definiamo una griglia fitta di  $N$  nuovi punti, che chiamiamo punti di valutazione  $z_{i}$ . Lo scopo finale è calcolare i valori effettivi assunti dalla nostra curva interpolante in ciascuno di questi punti per poterla, ad esempio, plottare a schermo:

PDF

$$
W_{i}=p\left(z_{i}\right)peri=1,...,N
$$

.

PDF

_Nota importantissima che vi prego di fissare bene in mente:_ il numero di punti in cui andiamo a valutare la curva ( $N$ , che prenderemo bello grande per ottenere un grafico visivamente "liscio") è un parametro del tutto **indipendente** dal numero di punti usati originariamente per la sua costruzione ( $n=m$ ).

PDF

Ci siamo fin qui con i concetti di Costruzione e Valutazione? Quando vuoi, dammi pure la keyword per il prossimo blocco!

## Prompt:
next range

## Response:
Eccoci al prossimo step! Entriamo nel dettaglio matematico della prima fase, ovvero la **COSTRUZIONE** dell'Interpolazione di Lagrange (pagine 7-10).

### Dalle Condizioni al Sistema Lineare (Pagine 8-9)

Come abbiamo detto, vogliamo imporre che la nostra funzione  $p\left(x\right)=a_{1}b_{1}\left(x\right)+a_{2}b_{2}\left(x\right)+...+a_{m}b_{m}\left(x\right)$  passi esattamente per i punti noti, ovvero  $p\left(x_{i}\right)=y_{i}$ . Se esplicitiamo questa condizione per tutti gli  $n$  punti a nostra disposizione, stiamo di fatto costruendo un sistema di  $n$  equazioni lineari in  $m$  incognite (i coefficienti  $a_{1},a_{2},...,a_{m}$ ).

PDF\+ 2

In forma matriciale, che come sapete è il linguaggio nativo su cui si basa MATLAB, questo sistema si scrive in modo molto elegante e compatto come:

$$
Ba=y
$$

PDF\+ 1

Analizziamo i tre attori in gioco in questa equazione:

*   **La matrice  $B$ **: È la matrice del sistema. È strutturata in modo che ogni sua entrata corrisponda alla  $j$ \-esima funzione base  $b_{j}$  valutata nell' $i$ \-esimo nodo  $x_{i}$ .
    PDF\+ 1
*   **Il vettore  $a$ **: È il vettore colonna delle nostre  $m$  incognite, ovvero i coefficienti che, una volta calcolati, daranno forma definitiva alla nostra curva interpolante.
    PDF\+ 1
*   **Il vettore  $y$ **: È il vettore colonna contenente le ordinate (i valori noti) dei nostri  $n$  dati di partenza.
    PDF\+ 1

### Unicità della Soluzione: Quando il modello funziona? (Pagina 10)

Da studiosi del calcolo numerico, dobbiamo sempre chiederci: questo problema matematico ha sempre una soluzione? E se ce l'ha, è unica? Il problema della costruzione della funzione interpolante ammette un'unica soluzione se e solo se il sistema lineare  $Ba=y$  ammette a sua volta un'unica soluzione.

PDF

Perché ciò si verifichi, dobbiamo prima di tutto rispettare un requisito dimensionale imprescindibile: la matrice  $B$  deve essere quadrata. Affinché  $B$  sia quadrata, è strettamente necessario (ma non sufficiente) che **il numero di funzioni base  $m$  coincida esattamente con il numero  $n$  di punti di interpolazione**, ossia:

PDF

$$
m=n
$$

PDF

Se abbiamo garantito che la matrice sia quadrata, l'esistenza e l'unicità della soluzione dipendono dal verificarsi di una (e di conseguenza di tutte) di queste quattro condizioni algebriche equivalenti:

PDF

1.  La matrice  $B$  è non singolare.
    PDF
2.  La matrice  $B$  ha rango massimo.
    PDF
3.  La matrice  $B$  è invertibile.
    PDF
4.  Il determinante di  $B$  è diverso da zero, ovvero  $det\left(B\right)\ne 0$ .
    PDF

> **NOTA BENE per la pratica computazionale:** Aver imposto  $m=n$  ci garantisce la forma quadrata della matrice, ma fate molta attenzione: non ci assicura affatto che essa sia invertibile! L'eventuale singolarità della matrice  $B$  (cioè il verificarsi o meno delle quattro condizioni elencate sopra) dipende da due scelte critiche che facciamo a monte: la **scelta delle funzioni base** e la **disposizione dei nodi**. Ad esempio, avere due nodi coincidenti (stessa ascissa) renderà la matrice irrimediabilmente singolare, bloccando la risoluzione del sistema.
> 
> PDF

## Prompt:
next range

## Response:
Eccoci al prossimo step, coprendo il range che va dalla slide 11 alla 17. Qui facciamo una scelta di campo precisa e ci concentriamo sul caso più celebre: l'**Interpolazione polinomiale di Lagrange**.

### Il Teorema di Interpolazione di Lagrange (Slide 11)

Finora abbiamo parlato di funzioni base generiche. Cosa succede se scegliamo come modello  $F$  lo spazio vettoriale dei polinomi algebrici di grado al più  $n-1$ , che indichiamo con  $\Pi _{n-1}$ ?

PDF

Il **Teorema di interpolazione di Lagrange** ci dà una risposta meravigliosa e rassicurante: dati  $n$  punti  $P_{i}=\left(x_{i},y_{i}\right)$  con _nodi tutti distinti_ tra loro, **esiste ed è unico** il polinomio  $p\left(x\right)$  appartenente a  $\Pi _{n-1}$  che interpola esattamente i dati.

PDF

> **Attenzione a una sfumatura fondamentale:** Il teorema dice che il grado è _al più_  $n-1$ . Questo significa che il grado effettivo potrebbe essere inferiore. L'esempio classico? Se vi do 4 punti (quindi  $n=4$ , vi aspettereste un grado 3) ma questi punti sono perfettamente allineati, il polinomio interpolante unico sarà semplicemente una retta (grado 1). Il calcolo numerico è intelligente!
> 
> PDF\+ 1

### La Base Standard e la Matrice di Vandermonde (Slide 12-14)

Per costruire questo polinomio in MATLAB, dobbiamo scegliere una base per lo spazio  $\Pi _{n-1}$ . La scelta più naturale è la **base standard** (o canonica) formata dalle potenze di  $x$ :

$$
b_{1}\left(x\right)=1,b_{2}\left(x\right)=x,b_{3}\left(x\right)=x^{2},\dots ,b_{n}\left(x\right)=x^{n-1}
$$

PDF

Il nostro polinomio assumerà la forma familiare:

$$
p\left(x\right)=a_{1}+a_{2}x+a_{3}x^{2}+\cdots +a_{n}x^{n-1}
$$

PDF

Costruendo la matrice del sistema  $Ba=y$  con questa specifica base, otteniamo una struttura celeberrima in matematica, chiamata **Matrice di Vandermonde**. Le entrate di questa matrice sono semplicemente le potenze dei nodi:  $B_{i,j}=x_{ij-1}$ . Avremo la prima colonna tutta di  $1$ , la seconda con i nodi  $x_{i}$ , la terza con i quadrati  $x_{i2}$ , e così via.

PDF\+ 2

**Perché ci piace la matrice di Vandermonde?** Perché l'algebra lineare ci insegna che il suo determinante ha una formula chiusa ed esatta: è il prodotto di tutte le differenze tra le coppie di nodi.

PDF

$$
det\left(B\right)=\prod_{1\le i<j\le n} \left(x_{j}-x_{i}\right)
$$

PDF

Affinché il determinante sia diverso da zero (condizione per avere soluzione unica), tutti i fattori  $\left(x_{j}-x_{i}\right)$  devono essere non nulli. E quand'è che sono non nulli? Esattamente quando **i nodi sono a due a due distinti**! Ecco dimostrato il teorema precedente: se avete ascisse tutte diverse, la matrice di Vandermonde è non singolare e la soluzione esiste ed è unica.

PDF\+ 1

### Due Esempi Classici (Slide 15-17)

Per fissare le idee, vediamo due casi microscopici:

1.  **Interpolazione di  $n=2$  punti (Slide 16):** Cerchiamo un polinomio di grado al più  $n-1=1$ , ovvero  $p\left(x\right)=a_{1}+a_{2}x$ . Il sistema  $2\times 2$  impone il passaggio per i due punti. La matrice di Vandermonde sarà semplicemente:
    PDF\+ 3
    $$
    \left(11​x_{1}x_{2}​\right)\left(a_{1}a_{2}​\right)=\left(y_{1}y_{2}​\right)
    $$
    Risultato geometrico? Per due punti passa un'unica retta.
    PDF\+ 1
2.  **Interpolazione di  $n=3$  punti (Slide 17):** Qui cerchiamo un polinomio di grado al più  $n-1=2$ , la cui forma è  $p\left(x\right)=a_{1}+a_{2}x+a_{3}x^{2}$ . Il sistema è  $3\times 3$  e la matrice avrà le colonne  $\left[1,x_{i},x_{i2}\right]$ . Geometricamente: per 3 punti non allineati passa una e una sola parabola. Se fossero allineati, il sistema ci restituirebbe  $a_{3}=0$ , degenerando nell'unica retta che li unisce.
    PDF\+ 4

È tutto chiaro su come si passa dalla teoria al sistema algebrico? Quando sei pronto, dammi il via libera per il prossimo range!

## Prompt:
next range

## Response:
Eccoci al prossimo blocco, che copre le slide dalla 18 alla 21. Ora che abbiamo capito come calcolare i coefficienti della nostra funzione interpolante, dobbiamo farne un uso pratico. Entriamo quindi nella seconda fase vitale del processo: la **VALUTAZIONE**.

### La Valutazione dell'Interpolante (Slide 18-19)

Una volta risolto il sistema lineare, i coefficienti  $a_{1},a_{2},\dots ,a_{m}$  e le funzioni base  $b_{1}\left(x\right),b_{2}\left(x\right),\dots ,b_{m}\left(x\right)$  diventano dati noti del nostro problema. Tuttavia, avere l'espressione analitica in mente non basta per visualizzare o utilizzare la curva. Dobbiamo scegliere un set di  $N$  punti di valutazione, che indichiamo con  $z_{i}$ .

PDF\+ 2

Come vi ho anticipato in precedenza, il numero  $N$  di questi punti di valutazione è completamente indipendente dal numero  $n$  (o  $m$ ) dei nodi di costruzione originali. L'obiettivo operativo è calcolare il valore assunto dal polinomio in ognuno di questi punti  $z_{i}$ , ottenendo così le ordinate  $W_{i}=p\left(z_{i}\right)$  per  $i=1,\dots ,N$ .

PDF\+ 1

### Vettorializzazione e Prodotto Matrice-Vettore (Slide 20)

In un ambiente di calcolo vettoriale come MATLAB, si cerca sempre di evitare i lenti cicli iterativi `for`. Riformuliamo quindi la valutazione in termini matriciali. Valutando l'equazione per ogni singolo punto  $z_{i}$ , stiamo essenzialmente assemblando un nuovo sistema di equazioni lineari simultanee.

PDF

Il cuore di questa operazione è la matrice  $B_{Z}$ . Fate molta attenzione a non confonderla con la matrice  $B$  della fase di costruzione:

*   La matrice di costruzione  $B$  era valutata sui nodi noti di partenza  $x_{i}$  ed era rigorosamente quadrata.
*   La matrice  $B_{Z}$  è la matrice delle funzioni base valutate nei nuovi punti di valutazione  $z_{i}$ . Sarà tipicamente una matrice rettangolare (alta e stretta) di dimensioni  $N\times m$ .
    PDF

Il problema della valutazione dei valori assunti dalla curva si riduce a un elegantissimo e rapido prodotto matrice-vettore:

$$
w=B_{Z}a
$$

PDF

Il vettore colonna  $w$  conterrà tutti i valori  $W_{i}$  dell'interpolante, pronti per essere passati, ad esempio, alla funzione `plot` per generare il grafico finale della nostra ricostruzione continua.

PDF

### Analisi Computazionale: Costruzione vs Valutazione (Slide 21)

Da veri studiosi del calcolo numerico, non possiamo accontentarci che il codice "funzioni": dobbiamo valutare l'onere computazionale (la complessità di tempo) di ciò che scriviamo. Confrontiamo le due macro-fasi:

*   **Fase di Costruzione (Problema Inverso)** : Richiede la risoluzione di un sistema lineare quadrato  $Ba=y$ . È computazionalmente la parte più impegnativa: il tempo richiesto dipende dalla forma della matrice (che a sua volta dipende dalla base scelta), ma nel caso peggiore (usando metodi diretti come l'eliminazione gaussiana) richiede l'ordine di  $n^{3}/3$  operazioni floating point (f.p.).
    PDF\+ 2
*   **Fase di Valutazione (Problema Diretto)**: È molto più economica. Richiede unicamente la costruzione della matrice  $B_{Z}$  e l'esecuzione di un prodotto matrice-vettore. Questo calcolo costa al massimo  $N\cdot n$  operazioni floating point, risultando un'operazione enormemente più leggera e adatta a valutare la curva su un altissimo numero di punti  $N$ .
    PDF\+ 2

## Prompt:
next range

## Response:
Eccoci al prossimo range! In questo blocco di slide (dalla 22 alla 29) abbandoniamo per un attimo la teoria pura e ci "sporchiamo le mani" mettendo in pratica su MATLAB quanto visto finora. Vedremo due esempi pratici su come codificare la Costruzione e la Valutazione per modelli diversi.

PDF

### Esempio 1: Interpolazione con Polinomio Algebrico (Slide 22-24)

Immaginiamo di avere 3 punti sperimentali:  $x=\left[0.2,0.9,1.2\right]^{T}$  e  $y=\left[2.1,1.3,1.7\right]^{T}$ . Sappiamo che per 3 punti passa un'unica parabola (polinomio di grado al più 2), il cui modello è  $p\left(x\right)=a_{1}+a_{2}x+a_{3}x^{2}$ .

PDF\+ 1

Vediamo come si traduce in MATLAB:

*   **Fase di Costruzione**: Dobbiamo assemblare la matrice di Vandermonde  $B$ . In MATLAB si scrive affiancando vettori colonna: `B = [ones(size(x)) x x.^2]`. Fatto questo, risolviamo il sistema lineare  $Ba=y$  per trovare i coefficienti usando l'operatore _backslash_ (divisione sinistra), che in MATLAB è l'algoritmo d'elezione per i sistemi lineari: `a = B \ y`.
    PDF\+ 1
*   **Fase di Valutazione**: Ora vogliamo disegnare questa parabola in modo fluido. Creiamo una griglia fitta di 50 punti di valutazione  $z$  usando il comando `linspace`: `z = linspace(0,1.4,50)'`. Costruiamo la matrice di valutazione  $B_{Z}$  valutando le funzioni base in  $z$ : `BZ = [ones(size(z)) z z.^2]`. Infine, eseguiamo il famigerato prodotto matrice-vettore: `w = BZ * a`.
    PDF\+ 2
*   **Risultato**: Plottando i vettori, otteniamo una parabola perfetta che "infilza" esattamene i nostri 3 punti azzurri originali.
    PDF\+ 1

### Esempio 2: Interpolazione con Polinomio Trigonometrico (Slide 25-29)

Ma chi ci obbliga a usare per forza le potenze di  $x$ ? Assolutamente nessuno! In questo secondo esempio cambiamo il modello (l'insieme  $F$ ), mantenendo gli stessi 3 punti di partenza.

Scegliamo un **polinomio trigonometrico pari di secondo grado**:

$$
p\left(x\right)=a_{1}+a_{2}\cos \left(x\right)+a_{3}\cos \left(2x\right)
$$

.

PDF

Il procedimento logico per il calcolo numerico è identico al precedente, cambia solo il modo in cui assembliamo le matrici:

*   **Costruzione**: La nostra matrice  $B$  questa volta sarà formata valutando i coseni sui nodi noti: `B = [ones(size(x)) cos(x) cos(2*x)]`. Il calcolo dei coefficienti rimane la risoluzione del sistema: `a = B \ y`.
    PDF\+ 1
*   **Valutazione**: Usiamo la stessa griglia fitta  $z$ , ma modifichiamo la matrice di valutazione con le nuove funzioni base: `BZ = [ones(size(z)) cos(z) cos(2*z)]`. Calcoliamo le ordinate con `w_trig = BZ * a`.
    PDF\+ 2

Il grafico alla slide 29 è illuminante e rappresenta il cuore del concetto di "modello" nel fitting di dati. Vedrete sovrapposte la curva rossa (la parabola algebrica) e la curva blu (il polinomio trigonometrico). Cosa notiamo da scienziati? **Entrambe le curve passano ESATTAMENTE per i 3 punti** (hanno risolto perfettamente il problema di interpolazione), ma si comportano in modo radicalmente diverso _tra un punto e l'altro_. La scelta del modello, quindi, non influenza il passaggio per i nodi, ma determina la forma e l'andamento della nostra ricostruzione continua!

PDF\+ 1

## Prompt:
next range

## Response:
Eccoci arrivati a un nuovo e affascinante tassello del nostro percorso. In questo blocco, che copre le slide dalla 30 alla 35, chiuderemo il discorso sui modelli personalizzati e scopriremo come MATLAB ci viene incontro per semplificarci notevolmente la vita quando lavoriamo con i classici polinomi.

### Esempio 3: Un Modello "Misto" (Slide 30-33)

Nelle slide precedenti abbiamo visto l'uso di polinomi algebrici e trigonometrici. Ma in Calcolo Numerico la fantasia (guidata dalla conoscenza del fenomeno fisico) non ha limiti! Possiamo decidere di interpolare i nostri 3 dati usando un modello che combina funzioni completamente diverse tra loro.

Immaginiamo di voler usare una combinazione lineare composta da una costante, un esponenziale e una radice quadrata:

$$
p\left(x\right)=a_{1}+a_{2}e^{x}+a_{3}x^{1/2}
$$

PDF

Avendo 3 parametri incogniti ( $a_{1},a_{2},a_{3}$ ), ci bastano i nostri soliti 3 punti per risolvere il sistema esatto. In MATLAB, la matrice di costruzione si adatta semplicemente alle nuove funzioni base richieste: `B = [ones(size(x)) exp(x) sqrt(x)]`. Trovati i coefficienti con `a = B \ y` , eseguiamo la valutazione su una griglia fitta `z` per poterla plottare.

PDF\+ 4

**La grande lezione geometrica (Slide 33):** Se osservate il grafico riassuntivo che mette a confronto il polinomio algebrico, quello trigonometrico e quest'ultimo modello misto, noterete il cuore dell'interpolazione. **Tutte e tre le curve "infilzano" perfettamente i tre punti originali.** Tuttavia, il comportamento _tra un punto e l'altro_ (e al di fuori di essi) è drasticamente diverso! La scelta del modello (le funzioni base) è fondamentale perché detta la forma intrinseca della ricostruzione.

PDF\+ 1

### Approfondimento MATLAB: `polyfit` e `polyval` (Slide 34-35)

Finora abbiamo costruito la matrice di Vandermonde "a mano". È un ottimo esercizio didattico, ma quando si lavora nel mondo reale con i polinomi algebrici standard, MATLAB ci offre delle funzioni native potentissime e altamente ottimizzate.

PDF

#### La Costruzione: `polyfit`

Per calcolare i coefficienti di un polinomio interpolante (o approssimante) usiamo la function:

`a = polyfit(x, y, m)`

PDF

Questa istruzione calcola i coefficienti di un polinomio di grado  $m$  che fitta gli  $n$  punti di ascissa `x` e ordinata `y`.

PDF

> **NOTA BENE (Tipico errore all'esame!):** A differenza di quanto abbiamo scritto noi a mano partendo da  $a_{1}x^{0}$ , la funzione `polyfit` restituisce in output i coefficienti ordinati secondo le **potenze decrescenti** di  $x$ . Ovvero, il vettore `a` conterrà i coefficienti per il modello:
> 
> $$
> p_{m}\left(x\right)=a\left(1\right)x^{m}+a\left(2\right)x^{m-1}+\cdots +a\left(m\right)x+a\left(m+1\right)
> $$
> 
> .
> 
> PDF

#### La Valutazione: `polyval`

Una volta calcolato il vettore dei coefficienti `a`, per valutare il polinomio su una griglia fitta di punti `z` non dobbiamo più rimontare matrici a mano. Ci basta usare:

`w = polyval(a, z)`

PDF\+ 1

#### L'Approccio "One-Liner"

Queste due funzioni sono così sinergiche che, se vogliamo direttamente i valori valutati su `z` di un polinomio di grado  $n-1$  che interpola esattamente i nostri punti, possiamo compattare tutto in un'unica elegante riga di codice: `w_pol_interpol = polyval(polyfit(x, y, length(x)-1), z);`

PDF\+ 2

Tutto chiaro su come sfruttare la potenza nativa di MATLAB? Ora che abbiamo consolidato l'interpolazione di punti sparsi, vogliamo fare il salto di qualità e capire cosa succede quando i punti derivano da una funzione analitica nota, passando al prossimo range?

## Prompt:
next range

## Response:
Ottimo, andiamo avanti! In questo breve ma cruciale blocco di slide (dalla 36 alla 38), facciamo un salto concettuale fondamentale. Finora abbiamo interpolato punti "sciolti", ma cosa succede se quei punti provengono da una funzione matematica ben precisa?

### L'Interpolazione di Funzioni (Slide 36)

Fino a questo momento abbiamo considerato il problema dell'interpolazione partendo da  $n$  punti assegnati  $P_{i}=\left(x_{i},y_{i}\right)$ . Facciamo un passo oltre: se ipotizziamo che questi punti appartengano al grafico di una funzione  $f$ , allora i punti che dobbiamo interpolare diventano esattamente  $P_{i}=\left(x_{i},f\left(x_{i}\right)\right)$ .

PDF\+ 2

Questo scenario prende il nome specifico di **Interpolazione di funzioni**. L'obiettivo si aggiorna di conseguenza: dobbiamo trovare una funzione  $p$  nel nostro modello (ad esempio un polinomio) tale per cui  $p\left(x_{i}\right)=f\left(x_{i}\right)$  per ogni nodo fornito. Quando il sistema è risolto, diciamo formalmente che " $p$  interpola la funzione  $f$  sui nodi  $x_{1},\dots ,x_{n}$ ".

PDF\+ 2

### L'Errore di Interpolazione (Slide 37)

Ora che stiamo cercando di sostituire un'intera funzione continua  $f\left(x\right)$  con la nostra curva calcolata  $p\left(x\right)$ , dobbiamo introdurre un concetto cardine per misurare la bontà del nostro lavoro numerico: l'**errore di interpolazione**.

PDF

Lo definiamo come la semplice differenza tra il valore restituito dal nostro modello e il valore reale (esatto) della funzione originaria in un generico punto  $x$ :

$$
e_{n}\left(x\right)=p\left(x\right)-f\left(x\right)
$$

PDF\+ 1

Da questa definizione ricaviamo due osservazioni pratiche imprescindibili:

*   **Osservazione I (Il vincolo sui nodi):** Dato che abbiamo imposto matematicamente le condizioni di Lagrange, sappiamo per certo che sui nodi di costruzione la curva interpolante e la funzione originaria coincidono. Pertanto, l'errore di interpolazione in quei punti specifici è rigorosamente nullo:  $e_{n}\left(x_{i}\right)=p\left(x_{i}\right)-f\left(x_{i}\right)=0$ .
    PDF
*   **Osservazione II (Il comportamento globale):** Il nostro vero traguardo è che l'errore  $e_{n}\left(x\right)$  si mantenga piccolo _su tutto l'intervallo_ di studio, non solo in corrispondenza dei nodi. Se l'errore globale è piccolo, significa che la nostra  $p\left(x\right)$  è un'eccellente approssimazione e somiglia fedelmente alla vera funzione  $f\left(x\right)$ .
    PDF

### I Due Grandi Interrogativi (Slide 38)

Queste definizioni ci spingono a farci due domande cruciali, che faranno da filo conduttore per la prossima e insidiosa parte della nostra lezione:

1.  Se usiamo i polinomi, che effetto ha l'aumento del numero dei nodi (e di conseguenza l'innalzamento del grado del polinomio) sulla qualità estetica e pratica della curva interpolante?
    PDF
2.  Guardando all'errore di interpolazione per una data funzione  $f$ , aggiungere punti fa sempre diminuire questo errore? Insomma, qual è la reale qualità della nostra ricostruzione all'aumentare dei dati a disposizione?
    PDF\+ 1

Nelle prossime slide scopriremo insieme che la risposta del Calcolo Numerico a queste domande smentirà in pieno il nostro intuito!

## Prompt:
next range

## Response:
Eccoci al prossimo blocco di slide (39-44), dove rispondiamo alla prima delle nostre due grandi domande: **che effetto ha il numero dei nodi di interpolazione sulla qualità dell'interpolante polinomiale?**

PDF

Il nostro intuito ci suggerirebbe che "più informazioni abbiamo, migliore sarà la ricostruzione". Nel calcolo numerico, però, l'intuito a volte ci inganna in modo clamoroso! Andiamo a vedere cosa succede in MATLAB quando interpoliamo valori casuali su nodi _equispaziati_ (cioè distribuiti a intervalli regolari sull'asse delle ascisse).

PDF

### L'Esperimento Numerico (Slide 39-42)

Facciamo crescere progressivamente la nostra griglia di dati:

*   **5 nodi (Polinomio di grado 4):** Iniziamo con pochi punti. Il grafico a slide 39 ci mostra una curva tutto sommato "tranquilla", che raccorda i nodi in modo abbastanza morbido.
    PDF
*   **9 nodi (Polinomio di grado 8):** Aggiungiamo altri 4 punti. La curva ovviamente passa per tutti i nodi, ma notiamo che inizia a flettersi e "serpeggiare" un po' di più.
    PDF
*   **17 nodi (Polinomio di grado 16):** Aggiungiamo ulteriori 8 punti. Qui la situazione precipita visivamente.
    PDF

### Il Fenomeno delle Oscillazioni Spurie (Slide 43)

Guardate attentamente il grafico a slide 43 con 17 nodi. Se al centro dell'intervallo la curva si comporta ancora in modo relativamente docile, avvicinandoci ai bordi (agli estremi dell'intervallo) il polinomio letteralmente "impazzisce".

PDF

Queste fluttuazioni estreme e innaturali prendono il nome di **oscillazioni spurie** e sono fortemente localizzate intorno agli estremi dell'intervallo. Esse rappresentano un grave artefatto matematico: il polinomio, per poter soddisfare il vincolo di passare esattamente per tutti quei punti equispaziati avendo un grado così alto, è costretto a compiere delle escursioni enormi sull'asse delle ordinate tra un nodo e il successivo.

PDF

### La Conclusione Controintuitiva (Slide 44)

La slide 44 riassume questa dura ma fondamentale lezione di calcolo numerico: Al crescere del numero dei nodi, e quindi al crescere del grado del polinomio interpolante:

PDF

1.  **Aumenta il numero complessivo di oscillazioni** del polinomio.
    PDF
2.  **Aumenta vertiginosamente l'ampiezza delle singole oscillazioni**, in particolar modo in prossimità degli estremi dell'intervallo che contiene i nodi.
    PDF

**CONCLUSIONE:** La qualità della ricostruzione globale _peggiora_ drasticamente. Aumentare indiscriminatamente il grado del polinomio interpolante su una griglia di punti equispaziati non ci restituisce un modello migliore, ma introduce un errore oscillatorio inaccettabile.

PDF

## Prompt:
next range

## Response:
Eccoci al prossimo blocco, che copre le slide dalla 45 alla 53. Tenetevi forte, perché qui affrontiamo una delle scoperte più celebri e "sconvolgenti" della storia del calcolo numerico!

Andiamo a rispondere alla nostra seconda domanda: **che effetti ha il numero dei nodi sull'errore di interpolazione quando cerchiamo di approssimare una funzione vera e propria?**

PDF\+ 1

### Il Caso di Studio: La Funzione di Runge (Slide 45-50)

Per fare questo esperimento in MATLAB, prendiamo una funzione analitica apparentemente innocentissima, una curva a campana molto liscia. È la celebre **funzione di Runge**:

$$
f\left(x\right)=\frac{1}{1+25x^{2}}
$$

PDF\+ 1

Il nostro intervallo di lavoro standard è  $\left[-1,1\right]$ . Iniziamo a campionare questa funzione estraendo i valori (le ordinate) in corrispondenza di  $n$  nodi equispaziati. Sulla base di questi punti esatti, chiediamo a MATLAB (tramite `polyfit` e `polyval`) di costruire e valutare il polinomio interpolante  $p\left(x\right)$ .

PDF\+ 3

### L'Esperimento Visivo (Slide 51-52)

Guardate cosa succede graficamente aumentando il numero di nodi (ovvero il grado del polinomio):

*   **Con 8 nodi:** Il polinomio (linea verde) cerca di seguire la campana. Fa un po' fatica, ma tutto sommato l'errore è contenuto.
    PDF
*   **Con 12 nodi:** Iniziamo a notare qualcosa di strano. Al centro della campana l'approssimazione è migliorata, ma verso i bordi (vicino a -1 e 1) la curva verde inizia a flettere in modo anomalo.
    PDF
*   **Con 16 nodi:** Il disastro è palese. Mentre al centro dell'intervallo il polinomio è letteralmente incollato alla funzione di Runge, agli estremi le oscillazioni spurie diventano violentissime e si discostano pesantemente dal valore reale della funzione.
    PDF\+ 1

### Il Profilo dell'Errore (Slide 53)

Da scienziati numerici non ci basta l'occhio, vogliamo i numeri. Nelle slide a pagina 53 andiamo a plottare il **valore assoluto dell'errore di interpolazione**, ovvero  $∣p\left(x\right)-f\left(x\right)∣$ . I grafici sono impietosi:

*   **Su 10 nodi:** L'errore massimo ai bordi si aggira intorno a 0.3.
    PDF
*   **Su 25 nodi:** L'errore al centro è praticamente zero, ma ai bordi schizza verso l'alto (siamo oltre 0.5 e la scala è "tagliata" per farcelo vedere).
    PDF
*   **Su 46 nodi:** L'errore ai bordi esplode letteralmente verso l'infinito.
    PDF

### La Lezione di Carl David Tolmé Runge

Questo comportamento prende il nome di **Fenomeno di Runge**. La slide 52 e 53 riassumono perfettamente la conclusione di questo blocco: **la ricostruzione effettuata dal polinomio interpolante su nodi equispaziati peggiora drammaticamente al crescere del numero dei nodi**.

PDF\+ 3

Paradossalmente, l'errore di interpolazione diminuisce al "centro" dell'intervallo, ma aumenta a dismisura ai "bordi". Usare polinomi di grado molto elevato su griglie di punti equidistanti per fittare una funzione non è quasi mai una buona idea!

PDF\+ 1

Un risultato controintuitivo, non è vero? Quando siete pronti a scoprire come i matematici hanno risolto questo terribile problema, datemi la keyword per il prossimo range!

## Prompt:
next range

## Response:
Eccoci al prossimo blocco, che copre le slide dalla 54 alla 60. Siete pronti a scoprire come i matematici hanno risolto il disastroso Fenomeno di Runge?

### La Soluzione: Cambiare la Distribuzione dei Nodi (Slide 54)

Abbiamo appena toccato con mano che distribuire i nodi in modo equispaziato genera oscillazioni incontrollabili ai bordi e un errore che cresce illimitatamente all'aumentare del grado del polinomio. La domanda cruciale che ci poniamo è: cambiando semplicemente la disposizione dei punti, possiamo addomesticare questo polinomio ed evitare le oscillazioni?.

PDF\+ 1

La risposta è assolutamente sì. Se posizioniamo i nodi di interpolazione in modo mirato, possiamo sopprimere le oscillazioni spurie e ottenere una ricostruzione e un'approssimazione eccellente della funzione originaria.

PDF

### I Nodi di Chebyshev: Costruzione Geometrica (Slide 55-57)

Il salvatore in questa situazione porta il nome del celebre matematico russo Pafnuty Chebyshev. L'idea risolutiva non nasce da un complicato algoritmo, ma da una bellissima e pulita intuizione geometrica.

PDF

Immaginate di tracciare una semicirconferenza di raggio unitario sopra il nostro intervallo di base  $\left[-1,1\right]$ . Invece di tagliare a fette uguali l'asse orizzontale (come facevamo con i nodi equispaziati), **dividiamo l'arco della semicirconferenza, ovvero l'angolo  $\pi$ , in  $n-1$  angoli uguali**. I punti che si generano sull'arco della semicirconferenza sono quindi perfettamente equispaziati. Se ora proiettiamo ortogonalmente questi punti giù sull'asse delle ascisse, i valori che leggiamo sull'asse delle  $x$  sono esattamente i nostri **nodi di Chebyshev**.

PDF\+ 3

### La Formula Analitica e la Densità ai Bordi (Slide 58-60)

Cosa produce questa proiezione geometrica? Se osservate attentamente la griglia generata con 25 nodi alla slide 59, noterete la caratteristica fondamentale che salva il nostro modello: **i nodi di Chebyshev sono molto più densi agli estremi dell'intervallo e si diradano man mano che ci si avvicina al centro**.

PDF

Analiticamente in MATLAB, l'espressione chiusa per calcolare questi nodi nell'intervallo standard  $\left[-1,1\right]$  sfrutta la funzione coseno (che è appunto la proiezione sull'asse orizzontale):

PDF

$$
x_{kCheb}=-\cos \left(\frac{k\pi }{n-1}\right)per k=0,1,\dots ,n-1
$$

> **Nota computazionale (Slide 60):** Il segno meno davanti al coseno non altera minimamente i punti scelti geometricamente; serve unicamente a MATLAB (e a noi) per estrarre e generare i nodi in ordine strettamente crescente (da sinistra verso destra).
> 
> PDF

### Generalizzazione a un intervallo  $\left[a,b\right]$  qualsiasi (Slide 60)

Nelle applicazioni reali del calcolo numerico raramente lavoreremo nel comodo intervallo  $\left[-1,1\right]$ . Cosa facciamo se il dominio del nostro problema fisico è un intervallo arbitrario  $\left[a,b\right]$ ? Non occorre rifare tutta la costruzione geometrica! È sufficiente mappare i nodi standard nel nuovo dominio applicando una trasformazione affine (una scalatura seguita da una traslazione):

PDF

$$
x_{kCheb\left[a,b\right]}=\frac{a+b}{2}+\frac{b-a}{2}x_{kCheb}
$$

Questa elegante formuletta fa due cose: dilata l'intervallo che contiene i nodi standard moltiplicandoli per la semi-ampiezza  $\left(b-a\right)/2$  e, successivamente, trasla il tutto aggiungendo il punto medio  $\left(a+b\right)/2$ , in modo da centrare perfettamente la griglia nel nostro nuovo dominio  $\left[a,b\right]$ .

PDF

## Prompt:
next range

## Response:
Eccoci arrivati all'ultima parte della nostra spiegazione sul primo PDF (slide 61-67), dove vedremo i risultati concreti dell'utilizzo dei nodi di Chebyshev sulla funzione di Runge.

### Testiamo la Soluzione: Chebyshev in Azione (Slide 61-66)

Nelle slide precedenti avevamo visto il disastro (oscillazioni spurie enormi ai bordi) causato dall'utilizzo di nodi equispaziati per approssimare la funzione campana di Runge  $f\left(x\right)=\frac{1}{1+25x^{2}}$ . Ora, applichiamo esattamente lo stesso procedimento matematico (costruzione di un polinomio interpolante), ma fornendo in input alla nostra matrice di Vandermonde i nodi calcolati con la formula di Chebyshev.

PDF\+ 2

Guardiamo i grafici per capire l'evoluzione:

*   **Con 12 nodi di Chebyshev (Slide 61-63):** Già con un grado relativamente basso (grado  $\le 11$ ), il polinomio interpolante (in rosso o in verde nelle slide) segue la funzione di Runge (in blu) in modo estremamente fedele su tutto l'intervallo. Le brutte oscillazioni vicino agli estremi  $-1$  e  $1$  sono scomparse!
    PDF\+ 1
*   **Con 26 nodi di Chebyshev (Slide 64-66):** Aumentando il grado del polinomio (grado  $\le 25$ ), la curva interpolante si sovrappone quasi perfettamente alla funzione originaria. Al contrario del caso equispaziato, l'aumento dei nodi ha effettivamente migliorato la qualità globale della ricostruzione.
    PDF\+ 3

### L'Errore di Interpolazione con Chebyshev (Slide 67)

Il verdetto finale ce lo dà, come sempre, il grafico dell'errore assoluto  $∣p\left(x\right)-f\left(x\right)∣$ :

*   **Su 10 nodi:** L'errore massimo è circa  $0.3$ , ma notate bene la forma: è "spalmato" in modo molto più uniforme su tutto l'intervallo rispetto al caso equispaziato.
    PDF
*   **Su 25 nodi:** L'errore precipita quasi a zero ovunque.
    PDF
*   **Su 46 nodi:** L'errore è praticamente impercettibile.
    PDF

**La Morale della Favola (Slide 67):** La ricostruzione effettuata dal polinomio interpolante su **nodi di Chebyshev migliora in modo uniforme** su tutto l'intervallo al crescere del numero dei nodi.

PDF\+ 1

Perché funziona così bene? Una spiegazione intuitiva è che la distribuzione equispaziata "soffre" ai bordi per mancanza di informazioni locali. I nodi di Chebyshev, addensandosi proprio agli estremi, forniscono al modello matematico molte più informazioni proprio dove ci sono le maggiori difficoltà di raccordo, garantendo una ricostruzione stabile ed eccellente.

PDF\+ 1

Con questo abbiamo concluso l'analisi teorica e visiva dell'interpolazione polinomiale globale e i trucchi (come Chebyshev) per farla funzionare.

Siamo pronti per passare al secondo PDF, dove affronteremo nuove tecniche quando i dati sono rumorosi o troppo numerosi? Dimmi pure quando sei pronto con la keyword!

## Prompt:
passa al pdf2, next range

## Response:
Eccoci pronti per iniziare un nuovo capitolo del nostro corso! 🚀

Tuttavia, devo farti presente che al momento **non ho a disposizione il file del PDF 2**. Finora abbiamo lavorato esclusivamente sul primo documento ("1Interpolazione.pdf" che conteneva le prime 67 slide).

Essendo un'intelligenza artificiale, non ho accesso a file esterni a meno che tu non li inserisca in questa chat; posso analizzare e spiegare solo i documenti che mi vengono forniti direttamente qui.

Potresti caricare il file del PDF 2 in modo da poter iniziare subito con l'analisi del primo range (slide 1-7)?

## Prompt:
l'ho allegato nel prompt master in questa chat, come tutti i range, ma per non sovraccaricare la memoria eccolo di nuovo

quindi spiega next range

## Response:
Non posso usare Google Workspace perché le impostazioni di Gmail sono disattivate. Attiva le impostazioni, dopodiché prova a ripetere la richiesta.

## Prompt:
l'ho allegato nel prompt master in questa chat, come tutti i range, ma per non sovraccaricare la memoria eccolo di nuovo

quindi spiega next range

Non usare Google Workspace e non usare estensioni

## Response:
Perfetto, ho ricevuto il secondo file! Iniziamo subito l'analisi del **PDF 2**, affrontando il primo blocco che comprende le **slide dalla 1 alla 7**.

In questa nuova fase del nostro corso, cambiamo radicalmente approccio e scopriamo una delle tecniche più utilizzate in assoluto nel Calcolo Numerico applicato.

Il Limite dell'Interpolazione Globale e la Nuova Strategia
----------------------------------------------------------

Come abbiamo visto alla fine della lezione precedente, l'interpolazione polinomiale globale (un solo polinomio per tutti i punti) soffre del **Fenomeno di Runge**. Abbiamo scoperto che i nodi di Chebyshev risolvono il problema, ma c'è un limite pratico enorme: **non sempre possiamo scegliere dove posizionare i nodi!** Se i dati ci arrivano da un sensore che campiona ogni secondo, i nostri nodi temporali saranno inevitabilmente equispaziati. Non possiamo dire al sensore di campionare "alla Chebyshev".

Cosa facciamo allora se abbiamo tanti punti equispaziati e vogliamo evitare le oscillazioni spurie di un polinomio di grado elevato? La risposta sta nel principio del _"dividi et impera"_: l'**Interpolazione a Tratti** (o _spline_ in senso lato).

Il Concetto di Interpolazione a Tratti
--------------------------------------

L'idea fondamentale dell'interpolazione a tratti è semplice ma geniale. Invece di cercare un unico, mostruoso polinomio di grado  $n-1$  che passi per tutti gli  $n$  punti, noi:

1.  Suddividiamo l'intervallo globale  $\left[a,b\right]$  in tanti piccoli **sottointervalli** adiacenti  $\left[x_{i},x_{i+1}\right]$ .
2.  Su ciascuno di questi piccoli sottointervalli, costruiamo un polinomio di **grado molto basso** (solitamente grado 1, 2 o 3).
3.  "Incolliamo" questi piccoli polinomi in corrispondenza dei nodi per formare una curva continua.

La funzione finale  $s\left(x\right)$  non sarà più un singolo polinomio, ma una funzione definita a tratti. Il grande vantaggio matematico è che, mantenendo il grado basso in ogni sottointervallo, **le oscillazioni spurie non possono fisicamente generarsi**, indipendentemente da quanti punti abbiamo in totale.

L'Interpolazione Lineare a Tratti (Grado 1)
-------------------------------------------

Il caso più semplice, intuitivo e computazionalmente economico è l'**interpolazione lineare a tratti**.

In questo modello, all'interno di ogni sottointervallo  $\left[x_{i},x_{i+1}\right]$ , usiamo un polinomio di grado 1. Geometricamente, significa semplicemente **unire i punti consecutivi con dei segmenti di retta**.

### La Formulazione Matematica

Per ogni intervallo  $\left[x_{i},x_{i+1}\right]$  (con  $i=1,\dots ,n-1$ ), la nostra funzione interpolante  $s_{1}\left(x\right)$  è l'equazione della retta passante per i punti  $P_{i}\left(x_{i},y_{i}\right)$  e  $P_{i+1}\left(x_{i+1},y_{i+1}\right)$ . Usando la formula della retta passante per due punti, per  $x\in \left[x_{i},x_{i+1}\right]$  avremo:

$$
s_{1}\left(x\right)=y_{i}+\frac{y_{i+1}-y_{i}}{x_{i+1}-x_{i}}\left(x-x_{i}\right)
$$

Questa funzione composita gode di alcune proprietà fondamentali che a noi analisti numerici piacciono molto:

*   **Passaggio per i nodi:** Garantisce per costruzione  $s_{1}\left(x_{i}\right)=y_{i}$ .
*   **Continuità Globale:** La funzione  $s_{1}\left(x\right)$  è continua su tutto l'intervallo globale  $\left[a,b\right]$ , perché i segmenti si "toccano" esattamente nei nodi.
*   **Non derivabilità nei nodi:** Essendo formata da segmenti spezzati, nei nodi avremo dei "punti angolosi". La funzione è continua, ma la sua derivata prima in generale non lo è (la pendenza cambia bruscamente da un tratto all'altro).

> **Curiosità su MATLAB:** Senza saperlo, usate l'interpolazione lineare a tratti tutti i giorni! Quando in MATLAB digitate il comando base `plot(x,y)`, il software non fa altro che applicare esattamente questo algoritmo: disegna a schermo l'interpolante lineare a tratti che unisce i vostri punti con dei segmenti.

### L'Errore nell'Interpolazione Lineare

Al contrario dell'interpolazione globale su nodi equispaziati, l'errore nell'interpolazione a tratti si comporta in modo eccezionalmente stabile. Se indichiamo con  $H$  la massima ampiezza tra due nodi consecutivi ( $H=\max \left(x_{i+1}-x_{i}\right)$ ), la teoria ci assicura che se infittiamo la griglia (cioè se  $H\to 0$ ), l'errore di interpolazione tenderà a zero in modo proporzionale a  $H^{2}$ . Più punti mettiamo, più i segmentini diventano corti e si "incollano" perfettamente alla curva reale della funzione.



---
Powered by [Gemini Exporter](https://www.ai-chat-exporter.com)