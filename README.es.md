[🇬🇧 English](README.md) · [🇮🇹 Italiano](README.it.md) · 🇪🇸 **Español** · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md)

# COSE-PRESTATE — recuerda a quién prestaste qué

`★ Nueva generación, por revisar.`

¿Quién tiene tu taladro y cuándo acordasteis devolverlo? Registro de préstamos con fechas, sin conexión. Sin cuentas.

![demo](docs/demo-es.gif)

![screenshot](docs/screenshot-es.png)

## Cómo funciona

Pruébalo:

```
prestiti lend trapano paolo --due 2026-12-20
prestiti outstanding
prestiti back trapano paolo
```

## Las versiones

- **PC** (`pc/`): motor Python real + CLI, probado en CI.
- **Mac** (`mac/`), **iOS** (`ios/`), **Android** (`android/`): interfaces nativas sin conexión sobre la misma lógica.

Motores copiados de `BODUARELABS-STAR-KIT`: store, inventory.
Prueba completa: `python -m pytest pc/ -q`.

## Inicio rápido (PC)

```
prestiti lend trapano paolo --due 2026-12-20
```

## Límites honestos

Calculado en local con tus reglas. Sin red, sin cuenta, sin nube.

## Licencia

MIT — ver `LICENSE`.

<p align="center">BoduareLabs ©</p>
