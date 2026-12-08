# Airdrop: Superb Warfare

<img src="art/logo/sbw-airdrop-logo-v1.png" alt="Military parachute carrying an armored vehicle" width="320">

Independent **Forge 1.20.1** addon for [Airdrop: Supply Drops](https://www.curseforge.com/minecraft/mc-mods/airdrop-supply-drops) and [Superb Warfare](https://www.curseforge.com/minecraft/mc-mods/superb-warfare). It delivers vehicles and weapon supply crates beneath military-green parachutes.

This addon supplies the SBW-specific delivery types. It has its own mod ID (`sbw_airdrops`), version and required dependencies.

## Installation

Install these on both client and server:

1. Airdrop: Supply Drops **1.0.16 or newer**.
2. Superb Warfare **0.8.9.2** and its normal dependencies.
3. This addon's `sbw_airdrops-forge-1.20.1.jar` (**1.0.2**).

Put all mod JARs in `mods/`. No separate datapack or resource pack is needed. If an existing vehicle datapack overrides the same type IDs, remove it to use the addon's defaults or update its `appearance` to `sbw_airdrops:military`.

## Deliveries

The addon adds `sbw_airdrops:pickup` and `sbw_airdrops:armored_car` to natural airdrops and random signal tubes. Vehicles descend under a military-green domed parachute with twelve radial fabric sections and twelve suspension lines connected to the configured lifting points. On landing, the parachute disappears and the SBW vehicle can be used normally. Both arrive with full energy and no additional ammunition. A flat, dry, open landing area is required.

`sbw_airdrops:weapon_supply` adds a standard supply crate under the same military-green parachute. Each crate contains one of three SBW kits (Glock 17, AK-47 or M870) with matching ammunition. The crate joins natural airdrops and random signal tubes and has its own bound signal tube. It works without TaCZ and has its own delivery ID for packs that also install TaCZ airdrops.

```mcfunction
/airdrop_supply_drops validate
/airdrop_supply_drops spawn sbw_airdrops:pickup
/airdrop_supply_drops spawn sbw_airdrops:armored_car
/airdrop_supply_drops spawn sbw_airdrops:weapon_supply
/airdrop_supply_drops signal sbw_airdrops:weapon_supply
```

Wait for the current aircraft to depart before requesting another event. The default landing distance is 64–150 blocks from the player.

## Screenshots

Actual game captures from an isolated grass showcase world, saved at native 2560×1440 fullscreen resolution.

| LAV-150 delivery | Pickup delivery |
| --- | --- |
| ![LAV-150 beneath its military parachute](art/screenshots/lav-airdrop.png) | ![Pickup beneath its military parachute](art/screenshots/pickup-airdrop.png) |
| ![LAV-150 after landing](art/screenshots/lav-landed.png) | ![Pickup after landing](art/screenshots/pickup-landed.png) |

## Customization

Override `data/sbw_airdrops/airdrop_types/pickup.json` or `armored_car.json` through a world datapack to change weights, initial NBT, clearance, canopy scale and suspension points. Run `/reload` after changes. Changes apply to future deliveries; in-flight payloads retain their saved snapshot.

For weapon supplies, override `data/sbw_airdrops/airdrop_types/weapon_supply.json` to change the delivery weight or conditions. Override `data/sbw_airdrops/loot_tables/airdrop/weapon_supply.json` for kit weights. Each kit under `loot_tables/airdrop/weapon_kits/` rolls its weapon and matching ammunition together.

## Build

Use Gradle 8.14 and Java 17:

```text
.\gradlew.bat build releaseJar releaseSources
```

On Linux or macOS, use `./gradlew build releaseJar releaseSources`.

The upload-ready JAR is `build/release/sbw_airdrops-forge-1.20.1.jar`; the source archive is in `build/libs/`. GitHub Actions builds both on pushes and pull requests.

The addon uses Forge's `lowcodefml` loader to distribute its data as a separate mod. It contains no SBW code or vehicle models. The canopy uses [Forge's OBJ loader](https://github.com/MinecraftForge/MinecraftForge/blob/1.20.x/src/main/java/net/minecraftforge/client/model/obj/ObjLoader.java); `tools/export_military_parachute.py` regenerates its geometry and rig from `art/model-source/` using only Python's standard library. The original collaboration texture is copied unchanged.

The generated project cover is `art/logo/sbw-airdrop-logo-v1.png`, with its built-in imagegen prompt saved alongside it. The same PNG is used for the in-game mod-list logo.

## Compatibility

Validated target: Forge 47.3.0, Superb Warfare 0.8.9.2. Version 1.0.2 passed 58 server-side GameTests, including a full weapon crate delivery and all three matched kits without TaCZ. Vehicle delivery, landing and driving were also verified in a client for 1.0.1. CI checks packaging.

## Feedback and license

Report compatibility problems through [GitHub Issues](https://github.com/FrostLeafKEE/Airdrop-Superb-Warfare/issues), including Minecraft, Forge, base mod, addon and SBW versions and the relevant log excerpt. Thanks for your feedback!

Licensed under **LGPL-3.0-only**; see [LICENSE](LICENSE).
