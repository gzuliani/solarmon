# Riduzione dei consumi di un inverter Deye

Nella discussione [Set the Deye at its lowest possible self-consumption](https://github.com/klatremis/esphome-for-deye/issues/31) viene valutato come ridurre i consumi notturni di un inverter Deye, pari a circa 80 W pur in assenza di operazioni.

La stima corrisponde alle misure effettuate sull'inverter dell'impianto monitorato.

Sono state considerate due soluzioni:

- disabilitare la batteria;
- spegnere l'inverter.

I registri Modbus 111 e 80, citati per controllare le due funzioni, indicano che la discussione riguarda inverter trifase:

> Are you sure you need to set the 98 register? I'm just switching 111 register only every day from "No Battery" to "SoC mode" and vice versa and it is working very fine.
>
> I also tried the 80 register to turn off the inverter. Unfortunately you don't get any data anymore via modbus if you do that. So I switched over using the "no battery" option which is working fine.

Per gli inverter ibridi monofase, i registri corrispondenti sono rispettivamente 213 e 43.

## 2026-12-31

### Disabilitazione delle batterie

Per disabilitare le batterie è necessario impostare il parametro **Batt Mode** su **No Batt** nella pagina **Battery Settings**.

Nel protocollo Modbus supportato dall'inverter, il parametro è controllato dal registro 213.

#### Verifiche preliminari sul registro 213

Poiché Solarmon non supporta ancora la scrittura dei registri, la modifica è stata effettuata manualmente.

Prima della modifica, il parametro **Batt Mode** era impostato su **Lithium**. Il valore del registro 213 è passato da `1` (**According to the capacity**, secondo le specifiche Modbus v.118) a `2` (**No battery**).

Gli altri parametri della batteria sono rimasti invariati. Tale comportamento indica che potrebbe non essere necessario acquisirne preventivamente i valori per ripristinarli alla riattivazione delle batterie.

Dopo pochi secondi, l'inverter ha segnalato l'errore F13 (**Grid mode changed**, secondo il manuale d'uso). Il firmware rileva quindi il cambiamento come un evento significativo.

Contemporaneamente, il SOC visualizzato è passato dal valore reale del 16% a 88%.

Il ripristino di **Batt Mode** su **Lithium** ha prodotto problemi decisamente più critici: Solarmon non è più stato in grado di comunicare con l'inverter. L'esclusione dell'inverter dall'elenco dei dispositivi monitorati ha ripristinato il normale funzionamento di Solarmon. Non ha avuto effetto il riavvio del servizio né il riavvio della scheda Raspberry Pi; la comunicazione è stata ripristinata esclusivamente tramite il riavvio dell'inverter.

**Ipotesi:** la prima transizione potrebbe non aver causato problemi perché effettuata tra un'interrogazione di Solarmon e la successiva. La seconda potrebbe invece essere avvenuta durante una lettura, lasciando il firmware Modbus dell'inverter in uno stato inconsistente.

### Spegnimento tramite Modbus

Poiché il passaggio da **Lithium** a **No Batt** determina la segnalazione F13, lo spegnimento dell'inverter può rappresentare un'alternativa più accettabile.

In [Turn on/off Deye/Sunsynk hybrid inverter via modbus protocol](https://diysolarforum.com/threads/turn-on-off-deye-sunsynk-hybrid-inverter-via-modbus-protocol.62239/) si sostiene che l'operazione sia possibile. Nei commenti viene tuttavia segnalato il comportamento seguente:

> Hey, do you know if there are any additional steps required to write to registers 43/80? I tried to modify reg 43 and observed that it changes, but after a couple of seconds, it reverts to the previous value. Any thoughts?

#### Verifiche preliminari sul registro 43

L'inverter è stato spento manualmente mediante il pulsante ON/OFF sul lato inferiore, monitorando contemporaneamente il valore del registro 43.

Si è rilevato che:

- la comunicazione Modbus non si è interrotta;
- il parametro **Run state** del registro 59 è passato da **Normal** a **Stand-by**;
- tutte le letture sono passate a `0`.

Il valore del registro 43 è rimasto fisso a `0`, anche durante la pressione del pulsante.

Gli unici altri valori che hanno indicato il passaggio in stato di standby sono associati ai registri 194 e 195:

- registro 194, **Grid relay status**: da `1` a `0`;
- registro 195, **Generator side relay status**: da `16` a `0`.
