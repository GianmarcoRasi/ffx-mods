# FFX mods

A collection of mods and modding tools for the Final Fantasy X/X-2 HD Remaster, started on 2026-12-24.

- **`submodules/`** has the source code of all 87 projects from GitHub and GitLab, each a git submodule pinned to the version collected. They belong to their authors, under their own licences.
- **`mods/`** has the files to install, from the newest release of the 45 projects that publish one, kept as their authors made them. Git ignores it, so a fresh clone starts without them.
- **[282 Nexus Mods entries](catalogue/nexus.md)**, as a catalogue with links. The files themselves need a Nexus account.

Fan remakes and engine ports are in a repository of their own, `ffx-remakes`.

## Names and updates

Every folder is named `author-name`, in lowercase with hyphens. [registry.json](registry.json) links each of those names to the official one, its address and its category (loader, mod, tool and so on).

```
python scripts/update.py                  # what has a newer version
python scripts/update.py --apply          # fetch the new versions
python scripts/fetch_mods.py              # download the files that aren't in mods/ yet
```

`--apply` changes the folders but doesn't commit, so `git status` then shows which projects moved. To add a project, add it to `registry.json`, run `update.py --apply` with its name, then `git submodule add <url> submodules/<name>`.

## Before installing anything

- Windows Defender found no threats in the projects or release files on 2026-12-24. That lowers the risk but doesn't prove they are safe, and it doesn't cover later updates. Nothing here has been run or tested, and almost none of the programs are signed by their authors.
- The mods can't all be installed together, so choose one loader first. Fahrenheit's [compatibility guide](submodules/fahrenheit-crew-fahrenheit/docs/guides/guide-compat.md) covers Untitled Project X (UnX) and ffgriever's External File Loader, whose mods can usually be converted to Fahrenheit's format.
- "None" under Licence means GitHub recognises no licence. Ask the author before passing those files on.

## Getting everything on another PC

```
git -c core.longpaths=true submodule update --init --depth 1 --jobs 8
python scripts/update.py --apply
python scripts/fetch_mods.py
```

`fetch_mods.py` checks each file against the checksum GitHub publishes, where there is one, and never unpacks or starts anything. A new version goes beside the old one.

The second command moves every project to its newest version.

## Loaders and mod managers

| Folder | Official name | Licence | Files to install | Description |
|---|---|---|---|---|
| [fahrenheit-crew-fahrenheit](submodules/fahrenheit-crew-fahrenheit) | [fahrenheit-crew/fahrenheit](https://github.com/fahrenheit-crew/fahrenheit) | LGPL-3.0 | v1.1.0 (1) | The reverse-engineering project and mod framework for the Final Fantasy X/X-2 HD Remasters. |
| [ffgriever-ffx-x-2-hd-external-file-loader](submodules/ffgriever-ffx-x-2-hd-external-file-loader) | [ffgriever/ffx-x-2-hd-external-file-loader](https://gitlab.com/ffgriever/ffx-x-2-hd-external-file-loader) | See project |  |  |
| [nfgodin-spira-mod-manager](submodules/nfgodin-spira-mod-manager) | [NfgOdin/Spira_Mod_Manager](https://github.com/NfgOdin/Spira_Mod_Manager) | None | v3.3.2 (1) | A clean, fast, and secure standalone mod manager for Final Fantasy X / X-2 HD Remaster (Steam) |
| [wanxtitanx-ffx-external-file-loader](submodules/wanxtitanx-ffx-external-file-loader) | [WanxTitanx/ffx-external-file-loader](https://github.com/WanxTitanx/ffx-external-file-loader) | BSD-2-Clause | v1.1.3-steam-20261001.1 (2) | BSD-2-Clause compatibility fork of ffgriever's FFX/X-2 external file loader for Steam BuildID 25501027 |
| [wanxtitanx-ffx-mod-hooks](submodules/wanxtitanx-ffx-mod-hooks) | [WanxTitanx/ffx-mod-hooks](https://github.com/WanxTitanx/ffx-mod-hooks) | None | v0.9.0-beta.2 (1) | FFX Mod Hooks — DLL downloads, release packages and release notes. BETA. |
| [wanxtitanx-ffx-mod-launcher-releases](submodules/wanxtitanx-ffx-mod-launcher-releases) | [WanxTitanx/ffx-mod-launcher-releases](https://github.com/WanxTitanx/ffx-mod-launcher-releases) | See project | v1.0.20 (2) | Official public downloads for the free FFX Mod Launcher |

## Mods

| Folder | Official name | Licence | Files to install | Description |
|---|---|---|---|---|
| [bladestorm360-ffx-x2-screen-reader](submodules/bladestorm360-ffx-x2-screen-reader) | [bladestorm360/FFX-X2-Screen-Reader](https://github.com/bladestorm360/FFX-X2-Screen-Reader) | None | v1.0.4 (1) | Native screen-reader accessibility for Final Fantasy X HD Remaster on Steam. FFX-2 support is planned. |
| [clankercode-ffx-bossbars](submodules/clankercode-ffx-bossbars) | [clankercode/ffx-bossbars](https://github.com/clankercode/ffx-bossbars) | See project | v0.2.0 (1) | Boss Bars: a Fahrenheit mod for FINAL FANTASY X HD Remaster that draws a boss HP bar with titles, forms, Overdrive gauge and kill floats, plus health plates over ordinary enemies |
| [clankercode-ffx-cloisterskip](submodules/clankercode-ffx-cloisterskip) | [clankercode/ffx-cloisterskip](https://github.com/clankercode/ffx-cloisterskip) | See project | v0.1.0 (1) | Cloister Skip: a Fahrenheit mod for FINAL FANTASY X HD Remaster that offers to skip the Cloister of Trials puzzles (with or without the Destruction Sphere chest) |
| [clankercode-ffx-draw3d](submodules/clankercode-ffx-draw3d) | [clankercode/ffx-draw3d](https://github.com/clankercode/ffx-draw3d) | Unlicense | v0.1.0 (2) | draw3d: a Fahrenheit mod for FINAL FANTASY X HD Remaster that lets other mods draw markers, tags, shapes, text and textured meshes in the game's 3D world |
| [clankercode-ffx-softreset](submodules/clankercode-ffx-softreset) | [clankercode/ffx-softreset](https://github.com/clankercode/ffx-softreset) | See project | v0.2.1 (1) | Soft Reset: a Fahrenheit mod for FINAL FANTASY X HD Remaster that brings back soft reset (L1+R1+Start / R+S+T) and adds a Soft Reset button to the Esc menu and the game-over screen |
| [clankercode-ffx-widerscreen](submodules/clankercode-ffx-widerscreen) | [clankercode/ffx-widerscreen](https://github.com/clankercode/ffx-widerscreen) | Unlicense | v0.9.0 (2) |  |
| [coderwilson-ffx-blind-access](submodules/coderwilson-ffx-blind-access) | [coderwilson/ffx_blind_access](https://github.com/coderwilson/ffx_blind_access) | GPL-3.0 |  |  |
| [evelyntsmg-ffx-mods-fantasia](submodules/evelyntsmg-ffx-mods-fantasia) | [EvelynTSMG/ffx-mods-fantasia](https://github.com/EvelynTSMG/ffx-mods-fantasia) | MIT |  | Assorted changes and interesting modifications for Fahrenheit. |
| [exoridus-ffx-parry-mod](submodules/exoridus-ffx-parry-mod) | [Exoridus/ffx-parry-mod](https://github.com/Exoridus/ffx-parry-mod) | MIT | v0.5.4 (2) |  |
| [exoridus-ffx-qol-mod](submodules/exoridus-ffx-qol-mod) | [Exoridus/ffx-qol-mod](https://github.com/Exoridus/ffx-qol-mod) | None | v0.2.0 (2) | Experimental quality-of-life mods for Final Fantasy X HD Remaster, powered by Fahrenheit |
| [exoridus-ffx-vrr-mod](submodules/exoridus-ffx-vrr-mod) | [Exoridus/ffx-vrr-mod](https://github.com/Exoridus/ffx-vrr-mod) | None | v0.1.0 (2) | Experimental frame timing, VRR and interpolation research for Final Fantasy X HD Remaster |
| [fahrenheit-crew-fh-mods-csr](submodules/fahrenheit-crew-fh-mods-csr) | [fahrenheit-crew/fh-mods-csr](https://github.com/fahrenheit-crew/fh-mods-csr) | MIT |  | A cutscene remover mod for FF X/X-2 HD. |
| [fahrenheit-crew-fh-mods-debug](submodules/fahrenheit-crew-fh-mods-debug) | [fahrenheit-crew/fh-mods-debug](https://github.com/fahrenheit-crew/fh-mods-debug) | MIT |  | Fahrenheit's Debug Mod for Final Fantasy X/X-2. |
| [fahrenheit-crew-fh-mods-efp](submodules/fahrenheit-crew-fh-mods-efp) | [fahrenheit-crew/fh-mods-efp](https://github.com/fahrenheit-crew/fh-mods-efp) | MIT | v1.0.0 (1) | An assortment of optional, but highly recommended fixes for FF X/X-2 HD. |
| [fahrenheit-crew-fh-mods-truerng](submodules/fahrenheit-crew-fh-mods-truerng) | [fahrenheit-crew/fh-mods-truerng](https://github.com/fahrenheit-crew/fh-mods-truerng) | MIT |  | A mod to suppress RNG trackability for FF X/X-2 HD. |
| [hannibalsnekter-ffx-encounters](submodules/hannibalsnekter-ffx-encounters) | [HannibalSnekter/FFX_Encounters](https://github.com/HannibalSnekter/FFX_Encounters) | None |  |  |
| [hannibalsnekter-ffxspeedrunmod](submodules/hannibalsnekter-ffxspeedrunmod) | [HannibalSnekter/FFXSpeedrunMod](https://github.com/HannibalSnekter/FFXSpeedrunMod) | None | v1.8.1 (1) |  |
| [johan4863-ffx-hp-restore](submodules/johan4863-ffx-hp-restore) | [Johan4863/ffx-hp-restore](https://github.com/Johan4863/ffx-hp-restore) | None |  | FFX HD Remaster mod that restores the party's HP to full after every battle. |
| [jshethbright-ffx-60fps](submodules/jshethbright-ffx-60fps) | [jshethbright/FFX-60fps](https://github.com/jshethbright/FFX-60fps) | Apache-2.0 |  | 60 fps mod for ffx |
| [jshethbright-ffxlipsync](submodules/jshethbright-ffxlipsync) | [jshethbright/FFXLipSync](https://github.com/jshethbright/FFXLipSync) | None |  | Voice-driven procedural lip sync for Final Fantasy X HD Remaster on Windows. |
| [jshethbright-ffxoptimizations](submodules/jshethbright-ffxoptimizations) | [jshethbright/FFXOptimizations](https://github.com/jshethbright/FFXOptimizations) | None |  | Performance mods and texture-loading diagnostics for Final Fantasy X HD Remaster |
| [kaldaien-unx](submodules/kaldaien-unx) | [Kaldaien/UnX](https://github.com/Kaldaien/UnX) | MIT | unx_091 (9) | "Untitled" Project X - Technical Fixes and Enhancements for Final Fantasy X / X-2 HD Remaster |
| [lawhsia-pbirdman-ffx-the-challenge-hd-v2.6f](submodules/lawhsia-pbirdman-ffx-the-challenge-hd-v2.6f) | [lawhsia/pbirdman-FFX-The-Challenge-HD-v2.6F](https://github.com/lawhsia/pbirdman-FFX-The-Challenge-HD-v2.6F) | None |  | pbirdman's "The Challenge" difficulty overhaul, ported from PS2 to the FFX HD Remaster (Steam/PC). Rebuilt enemy stats, formations, and AI, plus the Challenge sphere grid, renamed abilities and items, a reworked Monster Arena, and pbirdman's event dialogue. Patches into FFX_Data.vbf. Based on "pbirdman FFX_The Challenge_v2.6F.rar". |
| [mencelot-ffx-rtx](submodules/mencelot-ffx-rtx) | [mencelot/ffx-rtx](https://github.com/mencelot/ffx-rtx) | MIT |  | Path tracing for FINAL FANTASY X HD Remaster through RTX Remix: a 32-bit Direct3D 11 hook and a 64-bit Remix API host |
| [mrpapa987-ffx-vr](submodules/mrpapa987-ffx-vr) | [mrpapa987/ffx-vr](https://github.com/mrpapa987/ffx-vr) | MIT | v0.2.0-alpha.2 (3) | A vibe-coded VR mod for the PC version of FFX HD Remaster |
| [ricky-james-ffxcss](submodules/ricky-james-ffxcss) | [Ricky-James/FFXCSS](https://github.com/Ricky-James/FFXCSS) | None |  | Final Fantasy X Cutscene Skip Mod [Obsolete] |
| [roblesi-ffx-lsfg-fast-loads](submodules/roblesi-ffx-lsfg-fast-loads) | [roblesi/ffx-lsfg-fast-loads](https://github.com/roblesi/ffx-lsfg-fast-loads) | MIT |  | Keep FFX HD Remaster at 120 FPS with lsfg-vk frame generation on Linux without ~10 s battle loads |
| [theshro-ffx-true-break-damage-limit](submodules/theshro-ffx-true-break-damage-limit) | [TheShro/FFX-True-Break-Damage-Limit](https://github.com/TheShro/FFX-True-Break-Damage-Limit) | GPL-3.0 | v1.0 (1) | Configurable Break Damage Limit for FFX HD Remaster |
| [wanxtitanx-ffx-spira-reforged](submodules/wanxtitanx-ffx-spira-reforged) | [WanxTitanx/ffx-spira-reforged](https://github.com/WanxTitanx/ffx-spira-reforged) | GPL-3.0 | 0.3.1-beta.1 (3) | Spira Reforged source and releases for Final Fantasy X HD |
| [wwwroot-ffx-cutscene-skip-turbo](submodules/wwwroot-ffx-cutscene-skip-turbo) | [wwwroot/FFX-Cutscene-Skip-Turbo](https://github.com/wwwroot/FFX-Cutscene-Skip-Turbo) | MIT |  | Fast-forward cutscenes & dialogues with 8.0x Turbo, instant intro logo skip, clean OSD badge, battle & movie protection, full controller/keyboard support, and an experimental 60 FPS presentation unlock! |
| [xenusvale-seymour-reborn](submodules/xenusvale-seymour-reborn) | [XenusVale/seymour-reborn](https://github.com/XenusVale/seymour-reborn) | None | v1.0.2 (1) | A Final Fantasy X mod that replaces Yuna with Seymour. |
| [xenusvale-sin-reborn](submodules/xenusvale-sin-reborn) | [XenusVale/sin-reborn](https://github.com/XenusVale/sin-reborn) | None | v1.0.1 (1) | A difficulty mod for Final Fantasy X. |
| [xenusvale-sin-unleashed](submodules/xenusvale-sin-unleashed) | [XenusVale/sin-unleashed](https://github.com/XenusVale/sin-unleashed) | None | v1.0.1 (1) | A Final Fantasy X mod suite that manages difficulty and can replace Kimahri with Seymour. |
| [yutamago-ffx-demaster](submodules/yutamago-ffx-demaster) | [yutamago/ffx-demaster](https://github.com/yutamago/ffx-demaster) | None |  |  |
| [yutamago-ffx-mods](submodules/yutamago-ffx-mods) | [yutamago/ffx-mods](https://github.com/yutamago/ffx-mods) | None | v0.1.0 (16) | All of Yutamago's Fahrenheit mods for Final Fantasy X HD Remaster: the PS2 mods (parts of the PS2 original, built from your own disc) and others |

## Randomizers

| Folder | Official name | Licence | Files to install | Description |
|---|---|---|---|---|
| [bitpatty-ffxrandomizer](submodules/bitpatty-ffxrandomizer) | [BitPatty/FFXRandomizer](https://github.com/BitPatty/FFXRandomizer) | None |  | A save file randomizer for everyone's favorite game: Final Fantasy X HD Remaster |
| [fenrir329-ffx-randomizer](submodules/fenrir329-ffx-randomizer) | [Fenrir329/FFX-Randomizer](https://github.com/Fenrir329/FFX-Randomizer) | None |  | Copy and addons |
| [shea093-ffx-2-remaster-randomizer](submodules/shea093-ffx-2-remaster-randomizer) | [shea093/FFX-2-Remaster-Randomizer](https://github.com/shea093/FFX-2-Remaster-Randomizer) | None | 0.1.51 (1) | Final Fantasy X-2 Randomizer / Hard Mode |
| [ybadragon-ffx-randomizer](submodules/ybadragon-ffx-randomizer) | [ybadragon/ffx-randomizer](https://github.com/ybadragon/ffx-randomizer) | MIT | v0.3.1 (1) | One-click randomizer for FINAL FANTASY X HD (Steam). C# port of FFXRando with a dark WPF app, presets, seed history and JSON spoilers. |

## Translations

| Folder | Official name | Licence | Files to install | Description |
|---|---|---|---|---|
| [deymon28-ffx-trans](submodules/deymon28-ffx-trans) | [deymon28/FFX-trans](https://github.com/deymon28/FFX-trans) | MIT | v1.0.0 (1) | Offline Windows installer for the AlchemistLab Russian text translation of Final Fantasy X HD Remaster, with verified backups and restore. |
| [manoxande-ffx-2-traducao-pt-br](submodules/manoxande-ffx-2-traducao-pt-br) | [ManoXande/FFX-2-Traducao-PT-BR](https://github.com/ManoXande/FFX-2-Traducao-PT-BR) | See project | v1.2 (2) | Tradução PT-BR (não oficial) do FINAL FANTASY X-2 HD Remaster — Windows e Steam Deck |
| [wanxtitanx-ffx-translation-ptbr](submodules/wanxtitanx-ffx-translation-ptbr) | [WanxTitanx/ffx-translation-ptbr](https://github.com/WanxTitanx/ffx-translation-ptbr) | See project | v0.2.0-beta.1 (2) | Brazilian Portuguese text translation for Final Fantasy X HD Remaster. Separate Hooks language pack and Launcher FMX distribution. |

## Trainers and minigame helpers

| Folder | Official name | Licence | Files to install | Description |
|---|---|---|---|---|
| [alvops-ffx-wayland-lightning-dodger-x2speed](submodules/alvops-ffx-wayland-lightning-dodger-x2speed) | [AlvOps/ffx-wayland-lightning-dodger-x2speed](https://github.com/AlvOps/ffx-wayland-lightning-dodger-x2speed) | MIT |  | A high-performance, low-latency auto lightning dodger for Final Fantasy X HD Remaster on Linux/Wayland. Leverages grim for raw pixel polling and evdev (uinput) to bypass Proton's input layer. Supports x2 game speed. |
| [aurasphere-ffx-thunder-dodger](submodules/aurasphere-ffx-thunder-dodger) | [aurasphere/ffx-thunder-dodger](https://github.com/aurasphere/ffx-thunder-dodger) | MIT |  | Application for automatically dodging thunders in FFX. |
| [carlos026-ffxtrainer](submodules/carlos026-ffxtrainer) | [carlos026/ffxTrainer](https://github.com/carlos026/ffxTrainer) | None |  |  |
| [dsabre-ffx-lighting-dodger](submodules/dsabre-ffx-lighting-dodger) | [dsabre/ffx-lighting-dodger](https://github.com/dsabre/ffx-lighting-dodger) | None |  | Final Fantasy X Thunder Plains lighting dodger. |
| [fniss-ffxlightningdodge](submodules/fniss-ffxlightningdodge) | [Fniss/FFXLightningDodge](https://github.com/Fniss/FFXLightningDodge) | None |  | A brute force solution on how to dodge 200+ lightning bolts in Final fantasy X HD Remaster |
| [kaldaien-farplane](submodules/kaldaien-farplane) | [Kaldaien/Farplane](https://github.com/Kaldaien/Farplane) | None |  | A memory editing suite for Final Fantasy X/X-2 HD Remaster |
| [philiparmstead-ffx-trainer](submodules/philiparmstead-ffx-trainer) | [PhilipArmstead/FFX-Trainer](https://github.com/PhilipArmstead/FFX-Trainer) | GPL-3.0 | v0.9.0 (1) | A collection of cheats for Final Fantasy X on Steam. |

## Modding tools, editors and guides

| Folder | Official name | Licence | Files to install | Description |
|---|---|---|---|---|
| [bitpatty-ffx-checksum-repair-tool](submodules/bitpatty-ffx-checksum-repair-tool) | [BitPatty/ffx-checksum-repair-tool](https://github.com/BitPatty/ffx-checksum-repair-tool) | AGPL-3.0 | 1.0.0 (1) | Repairs checksums of corrupted Final Fantasy X (HD-Remaster) save files |
| [bplu4t2f-ffx-save-editor](submodules/bplu4t2f-ffx-save-editor) | [bplu4t2f/ffx-save-editor](https://github.com/bplu4t2f/ffx-save-editor) | None |  | Final Fantasy X save editor (browser based) |
| [cheyckhildebrand-spira-modifier](submodules/cheyckhildebrand-spira-modifier) | [CheyckHildebrand/Spira-Modifier](https://github.com/CheyckHildebrand/Spira-Modifier) | GPL-3.0 | SpiraModifier (1) | Bilingual modding tool for Final Fantasy X HD Remaster. |
| [das-misc-ffx-hd-save-editor](submodules/das-misc-ffx-hd-save-editor) | [Das_Misc/FFX_HD_Save_Editor](https://gitlab.com/Das_Misc/FFX_HD_Save_Editor) | See project |  |  |
| [evelyntsmg-fh-tools-atelier](submodules/evelyntsmg-fh-tools-atelier) | [EvelynTSMG/fh-tools-atelier](https://github.com/EvelynTSMG/fh-tools-atelier) | MIT |  | Fahrenheit ATEL Compiler |
| [evelyntsmg-fh-tools-step](submodules/evelyntsmg-fh-tools-step) | [EvelynTSMG/fh-tools-step](https://github.com/EvelynTSMG/fh-tools-step) | MIT |  | A symbol table parser used to generate Fahrenheit call delegates. |
| [fahrenheit-crew-fh-mods-template](submodules/fahrenheit-crew-fh-mods-template) | [fahrenheit-crew/fh-mods-template](https://github.com/fahrenheit-crew/fh-mods-template) | MIT |  | A mod template for Fahrenheit, the mod framework for FF X/X-2 HD. |
| [ffgriever-dds-phyre-tool](submodules/ffgriever-dds-phyre-tool) | [ffgriever/dds-phyre-tool](https://gitlab.com/ffgriever/dds-phyre-tool) | See project |  |  |
| [heartlessseph-ffx-ebp-model-replacer](submodules/heartlessseph-ffx-ebp-model-replacer) | [HeartlessSeph/FFX_EBP_Model_Replacer](https://github.com/HeartlessSeph/FFX_EBP_Model_Replacer) | None | 1.0 (1) | A simple tool to swap out models in the script (ebp) files of FFX/FFX-2. |
| [heartlessseph-ffx2-010-templates](submodules/heartlessseph-ffx2-010-templates) | [HeartlessSeph/FFX2-010-Templates](https://github.com/HeartlessSeph/FFX2-010-Templates) | None |  | A collection of 010 Editor templates for Final Fantasy X-2 |
| [jshethbright-ffxperfected](submodules/jshethbright-ffxperfected) | [jshethbright/FFXPerfected](https://github.com/jshethbright/FFXPerfected) | None |  | Spoiler-free Windows Steam setup guide for a modded Final Fantasy X HD Remaster |
| [kaldaien-vbfextract](submodules/kaldaien-vbfextract) | [Kaldaien/VBFExtract](https://github.com/Kaldaien/VBFExtract) | None |  | A tool to extract files from Final Fantasy X/X-2 HD Remaster on Steam |
| [karifean-ffxdataparser](submodules/karifean-ffxdataparser) | [Karifean/FFXDataParser](https://github.com/Karifean/FFXDataParser) | MIT |  |  |
| [michivi-vbf-fs](submodules/michivi-vbf-fs) | [michivi/vbf-fs](https://github.com/michivi/vbf-fs) | BSD-3-Clause | v1.0.0-alpha (1) | Tools for VBF archive file manipulation. |
| [nathan771-ffx-2-binary-editor](submodules/nathan771-ffx-2-binary-editor) | [Nathan771/FFX-2_binary_editor](https://github.com/Nathan771/FFX-2_binary_editor) | None |  | Ferramenta para extração e injeção de textos nos arquivos binários de Final Fantasy X-2 (HD Remaster) . Desenvolvida para o projeto de tradução PT-BR |
| [nfgodin-ffx-ai-tool](submodules/nfgodin-ffx-ai-tool) | [NfgOdin/FFX_AI_Tool](https://github.com/NfgOdin/FFX_AI_Tool) | None | v1.2.0 (1) |  |
| [nfgodin-ffx-audio-tool](submodules/nfgodin-ffx-audio-tool) | [NfgOdin/FFX_Audio_Tool](https://github.com/NfgOdin/FFX_Audio_Tool) | None | v1.0.0 (1) |  |
| [nfgodin-ffx-phyre-tool](submodules/nfgodin-ffx-phyre-tool) | [NfgOdin/FFX-Phyre-Tool](https://github.com/NfgOdin/FFX-Phyre-Tool) | None | v3.0.0 (1) | A clean, modern, utility to seamlessly extract and repack 3D models and textures for Final Fantasy X/X-2 HD Remaster using the modern glTF 2.0 standard. |
| [nfgodin-ffx-shop-tool](submodules/nfgodin-ffx-shop-tool) | [NfgOdin/FFX_Shop_Tool](https://github.com/NfgOdin/FFX_Shop_Tool) | MIT | v1.0.0 (1) |  |
| [nfgodin-ffx-sphere-grid-tool](submodules/nfgodin-ffx-sphere-grid-tool) | [NfgOdin/FFX_Sphere_Grid_Tool](https://github.com/NfgOdin/FFX_Sphere_Grid_Tool) | None | v1.0.0 (1) |  |
| [nfgodin-spira-text-tool](submodules/nfgodin-spira-text-tool) | [NfgOdin/Spira_Text_Tool](https://github.com/NfgOdin/Spira_Text_Tool) | None | v1.2.0 (1) |  |
| [osdanova-ffxprojecteditor](submodules/osdanova-ffxprojecteditor) | [osdanova/FFXProjectEditor](https://github.com/osdanova/FFXProjectEditor) | None | Release_1.2 (1) |  |
| [pika15959-blitzball-editor-workinprogress](submodules/pika15959-blitzball-editor-workinprogress) | [Pika15959/Blitzball_Editor_workInProgress](https://github.com/Pika15959/Blitzball_Editor_workInProgress) | None |  | Let's you modify the player growth curves, and player levels in save files; effectively stat editting. |
| [roblesi-ffx-steamos-setup](submodules/roblesi-ffx-steamos-setup) | [roblesi/ffx-steamos-setup](https://github.com/roblesi/ffx-steamos-setup) | MIT |  | Claude Code playbook to reproduce a modded FFX HD Remaster (textures, cutscenes, 120 FPS frame gen, fast loads) on SteamOS-style Linux |
| [the1corrupted-ffx-save-editor-all-platform](submodules/the1corrupted-ffx-save-editor-all-platform) | [the1corrupted/ffx-save-editor-all-platform](https://github.com/the1corrupted/ffx-save-editor-all-platform) | Apache-2.0 | v0.2.0 (1) | A rust-based rewrite of a Final Fantasy X save editor with emphasis on the HD Remaster and steam version |
| [trowgundam-untitled-project-x-config](submodules/trowgundam-untitled-project-x-config) | [trowgundam/Untitled-Project-X-Config](https://github.com/trowgundam/Untitled-Project-X-Config) | None | 0.1.2 (1) | Configuration Utility for Kaldaien's Untitled Project X. |
| [wanxtitanx-ffx-editor-releases](submodules/wanxtitanx-ffx-editor-releases) | [WanxTitanx/ffx-editor-releases](https://github.com/WanxTitanx/ffx-editor-releases) | GPL-3.0 | v2.248.0.0 (3) | Official binary downloads for Spira Reforge Studio / FFX Editor. |
| [wanxtitanx-ffx-magic-re](submodules/wanxtitanx-ffx-magic-re) | [WanxTitanx/ffx-magic-re](https://github.com/WanxTitanx/ffx-magic-re) | MIT |  |  |
| [xenusvale-ffx-decompression-project](submodules/xenusvale-ffx-decompression-project) | [XenusVale/ffx-decompression-project](https://github.com/XenusVale/ffx-decompression-project) | None |  | A tool for compressing and decompressing files related to Final Fantasy X. |
| [yutamago-ffx-atel-sharp](submodules/yutamago-ffx-atel-sharp) | [yutamago/ffx-atel-sharp](https://github.com/yutamago/ffx-atel-sharp) | MIT | v0.1.0-alpha.1 (4) | Atel#: FFX's event and battle scripts in C# |
| [yutamago-ffx-mod-skills](submodules/yutamago-ffx-mod-skills) | [yutamago/ffx-mod-skills](https://github.com/yutamago/ffx-mod-skills) | MIT |  | Skills for AI coding agents making Final Fantasy X/X-2 HD mods with the Fahrenheit framework (unofficial) |
| [yutamago-ffx-music-studio](submodules/yutamago-ffx-music-studio) | [yutamago/ffx-music-studio](https://github.com/yutamago/ffx-music-studio) | See project |  | Player and editor for the PS2 music of your own Final Fantasy X disc, with MIDI/SoundFont export for DAWs |
