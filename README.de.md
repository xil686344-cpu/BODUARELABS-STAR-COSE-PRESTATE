[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · 🇩🇪 **Deutsch**

# COSE-PRESTATE — wer hat was geliehen

`★ Neue Generation, zu prüfen.`

Wer hat deine Bohrmaschine, und wann wolltet ihr sie zurückgeben? Leihregister mit Terminen, offline. Keine Konten.

![demo](docs/demo-de.gif)

![screenshot](docs/screenshot-de.png)

## Wie es funktioniert

Probiere es:

```
prestiti lend trapano paolo --due 2026-12-20
prestiti outstanding
prestiti back trapano paolo
```

## Die Versionen

- **PC** (`pc/`): echte Python-Engine + CLI, getestet in CI.
- **Mac** (`mac/`), **iOS** (`ios/`), **Android** (`android/`): native Offline-Hüllen über derselben Logik.

Engines kopiert aus `BODUARELABS-STAR-KIT`: store, inventory.
Vollständiger Test: `python -m pytest pc/ -q`.

## Schnellstart (PC)

```
prestiti lend trapano paolo --due 2026-12-20
```

## Ehrliche Grenzen

Lokal aus deinen Regeln berechnet. Kein Netz, kein Konto, keine Cloud.

## Lizenz

MIT — siehe `LICENSE`.

<p align="center">BoduareLabs ©</p>
