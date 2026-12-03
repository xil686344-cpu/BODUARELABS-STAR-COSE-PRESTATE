🇬🇧 **English** · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# COSE-PRESTATE — remember who borrowed what

`★ New generation, to be reviewed.`

Who borrowed your drill, and when did you agree to get it back?
Lent/borrowed ledger with due dates, offline for PC, Mac, iOS
and Android. No accounts, no cloud.

![demo](docs/demo-en.gif)

![screenshot](docs/screenshot-en.png)

## How it works

Try it:

```
prestiti lend trapano paolo --due 2026-12-20
prestiti outstanding
prestiti back trapano paolo
```

## The builds

- **PC** (`pc/`): real Python engine + CLI, tested in CI.
- **Mac** (`mac/`), **iOS** (`ios/`), **Android** (`android/`): native offline shells over the same logic.

Engines vendored from `BODUARELABS-STAR-KIT`: store, inventory.
Full test: `python -m pytest pc/ -q`.

## PC quickstart

```
prestiti lend trapano paolo --due 2026-12-20
```

## Honest limits

Computed locally from your rules. No network, no account, no cloud.

## License

MIT — see `LICENSE`.

<p align="center">BoduareLabs ©</p>
