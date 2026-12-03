[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · [🇪🇸 Español](README.es.md) · 🇫🇷 **Français** · [🇩🇪 Deutsch](README.de.md)

# COSE-PRESTATE — à qui as-tu prêté quoi

`★ Nouvelle génération, à vérifier.`

Qui a ta perceuse, et quand aviez-vous dit de la rendre ? Registre de prêts avec dates, hors-ligne. Sans comptes.

![demo](docs/demo-fr.gif)

![screenshot](docs/screenshot-fr.png)

## Comment ça marche

Essaie :

```
prestiti lend trapano paolo --due 2026-12-20
prestiti outstanding
prestiti back trapano paolo
```

## Les versions

- **PC** (`pc/`) : vrai moteur Python + CLI, testé en CI.
- **Mac** (`mac/`), **iOS** (`ios/`), **Android** (`android/`) : coquilles natives hors-ligne sur la même logique.

Moteurs copiés de `BODUARELABS-STAR-KIT` : store, inventory.
Test complet : `python -m pytest pc/ -q`.

## Démarrage rapide (PC)

```
prestiti lend trapano paolo --due 2026-12-20
```

## Limites honnêtes

Calculé en local depuis tes règles. Sans réseau, sans compte, sans cloud.

## Licence

MIT — voir `LICENSE`.

<p align="center">BoduareLabs ©</p>
