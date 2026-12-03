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

## Monterey su Mac Pro 2013 (Trashcan): TIPS e WORKAROUND

Pensato per questo Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — Xeon 6-core, 64 GB di RAM, doppia AMD FirePro D500 — con macOS Monterey (12.x)**, l'ultimo macOS ufficiale per questa macchina. Catalina resta supportata: sotto trovi note aggiuntive per Monterey.

- **PC/Mac su Monterey**: CLI e test con Python python.org Intel (`python -m pytest pc/ -q`); i gusci `mac/`/`ios/` si compilano con Xcode max 14.2, `android/` con Android Studio.
- **Tutto offline**: nessun account, nessun cloud — ideale per il Trashcan anche senza rete.
- **WORKAROUND iOS**: per firmare `ios/` serve Xcode 14.2 (sideload personale); in alternativa usa `pc/` o `mac/`.

## Licenza

MIT — vedi `LICENSE`.

<p align="center">BoduareLabs ©</p>
