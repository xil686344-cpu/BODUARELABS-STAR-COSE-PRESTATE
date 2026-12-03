[🇬🇧 English](README.md) · 🇮🇹 **Italiano** · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# COSE-PRESTATE — ricorda a chi hai prestato cosa

`★ Nuova generazione, da ricontrollare.`

Chi ha il tuo trapano, e quando ve lo siete detti di restituirlo?
Registro prestiti dati/ricevuti con scadenze, offline per PC, Mac,
iOS e Android. Niente account, niente cloud.

![demo](docs/demo-it.gif)

![screenshot](docs/screenshot-it.png)

## Come funziona

Provalo:

```
prestiti lend trapano paolo --due 2026-12-20
prestiti outstanding
prestiti back trapano paolo
```

## Le versioni

- **PC** (`pc/`): motore Python reale + CLI, testato in CI.
- **Mac** (`mac/`), **iOS** (`ios/`), **Android** (`android/`): gusci nativi offline sulla stessa logica.

Motori copiati da `BODUARELABS-STAR-KIT`: store, inventory.
Test completo: `python -m pytest pc/ -q`.

## Avvio rapido (PC)

```
prestiti lend trapano paolo --due 2026-12-20
```

## Limiti onesti

Calcolato in locale dalle tue regole. Niente rete, niente account, niente cloud.

## Licenza

MIT — vedi `LICENSE`.

<p align="center">BoduareLabs ©</p>
