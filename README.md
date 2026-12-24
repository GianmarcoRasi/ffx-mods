# FFX mods

A collection of mods and modding tools for the Final Fantasy X/X-2 HD Remaster, gathered on 2026-12-24.

- **87 projects** from GitHub and GitLab, each a git submodule pinned to the version collected. They belong to their authors, under their own licences.
- **134 release files**, the newest release of each project that has one. They're in `releases/`, which git ignores.
- **[282 Nexus Mods entries](catalogue/nexus.md)**, as a catalogue with links. The files themselves need a Nexus account.

## Before installing anything

- Nothing here has been run, tested or checked for malware. Many of these are programs or DLLs from individual authors.
- The mods can't all be installed together, so choose one loader first. Fahrenheit's [compatibility guide](loaders/fahrenheit-crew__fahrenheit/docs/guides/guide-compat.md) covers Untitled Project X (UnX) and ffgriever's External File Loader, whose mods can usually be converted to Fahrenheit's format.
- "None" under Licence means the author gave none that GitHub recognises. Ask the author before passing those files on.

## Getting everything on another PC

```
git -c core.longpaths=true submodule update --init --depth 1 --jobs 8
python scripts/fetch_releases.py
```

`git submodule update --remote --depth 1` moves every project to its newest version. The release list in `catalogue/releases.json` doesn't update by itself.

## Loaders and mod managers

| Project | Licence | Release | Description |
|---|---|---|---|
| [fahrenheit-crew/fahrenheit](https://github.com/fahrenheit-crew/fahrenheit) ([folder](loaders/fahrenheit-crew__fahrenheit)) | LGPL-3.0 | v1.1.0 (2) | The reverse-engineering project and mod framework for the Final Fantasy X/X-2 HD Remasters. |
| [ffgriever/ffx-x-2-hd-external-file-loader](https://gitlab.com/ffgriever/ffx-x-2-hd-external-file-loader) ([folder](loaders/ffgriever__ffx-x-2-hd-external-file-loader)) | See project |  |  |
| [NfgOdin/Spira_Mod_Manager](https://github.com/NfgOdin/Spira_Mod_Manager) ([folder](loaders/NfgOdin__Spira_Mod_Manager)) | None | v3.3.2 (1) | A clean, fast, and secure standalone mod manager for Final Fantasy X / X-2 HD Remaster (Steam) |
| [WanxTitanx/ffx-external-file-loader](https://github.com/WanxTitanx/ffx-external-file-loader) ([folder](loaders/WanxTitanx__ffx-external-file-loader)) | BSD-2-Clause | v1.1.3-steam-20261001.1 (3) | BSD-2-Clause compatibility fork of ffgriever's FFX/X-2 external file loader for Steam BuildID 25501027 |
| [WanxTitanx/ffx-mod-hooks](https://github.com/WanxTitanx/ffx-mod-hooks) ([folder](loaders/WanxTitanx__ffx-mod-hooks)) | None | v0.9.0-beta.2 (2) | FFX Mod Hooks — DLL downloads, release packages and release notes. BETA. |
| [WanxTitanx/ffx-mod-launcher-releases](https://github.com/WanxTitanx/ffx-mod-launcher-releases) ([folder](loaders/WanxTitanx__ffx-mod-launcher-releases)) | See project | v1.0.20 (12) | Official public downloads for the free FFX Mod Launcher |

## Mods

| Project | Licence | Release | Description |
|---|---|---|---|
| [bladestorm360/FFX-X2-Screen-Reader](https://github.com/bladestorm360/FFX-X2-Screen-Reader) ([folder](mods/bladestorm360__FFX-X2-Screen-Reader)) | None | v1.0.4 (1) | Native screen-reader accessibility for Final Fantasy X HD Remaster on Steam. FFX-2 support is planned. |
| [clankercode/ffx-bossbars](https://github.com/clankercode/ffx-bossbars) ([folder](mods/clankercode__ffx-bossbars)) | See project | v0.2.0 (1) | Boss Bars: a Fahrenheit mod for FINAL FANTASY X HD Remaster that draws a boss HP bar with titles, forms, Overdrive gauge and kill floats, plus health plates over ordinary enemies |
| [clankercode/ffx-cloisterskip](https://github.com/clankercode/ffx-cloisterskip) ([folder](mods/clankercode__ffx-cloisterskip)) | See project | v0.1.0 (1) | Cloister Skip: a Fahrenheit mod for FINAL FANTASY X HD Remaster that offers to skip the Cloister of Trials puzzles (with or without the Destruction Sphere chest) |
| [clankercode/ffx-draw3d](https://github.com/clankercode/ffx-draw3d) ([folder](mods/clankercode__ffx-draw3d)) | Unlicense | v0.1.0 (2) | draw3d: a Fahrenheit mod for FINAL FANTASY X HD Remaster that lets other mods draw markers, tags, shapes, text and textured meshes in the game's 3D world |
| [clankercode/ffx-softreset](https://github.com/clankercode/ffx-softreset) ([folder](mods/clankercode__ffx-softreset)) | See project | v0.2.1 (1) | Soft Reset: a Fahrenheit mod for FINAL FANTASY X HD Remaster that brings back soft reset (L1+R1+Start / R+S+T) and adds a Soft Reset button to the Esc menu and the game-over screen |
| [clankercode/ffx-widerscreen](https://github.com/clankercode/ffx-widerscreen) ([folder](mods/clankercode__ffx-widerscreen)) | Unlicense | v0.9.0 (2) |  |
| [coderwilson/ffx_blind_access](https://github.com/coderwilson/ffx_blind_access) ([folder](mods/coderwilson__ffx_blind_access)) | GPL-3.0 |  |  |
| [EvelynTSMG/ffx-mods-fantasia](https://github.com/EvelynTSMG/ffx-mods-fantasia) ([folder](mods/EvelynTSMG__ffx-mods-fantasia)) | MIT |  | Assorted changes and interesting modifications for Fahrenheit. |
| [Exoridus/ffx-parry-mod](https://github.com/Exoridus/ffx-parry-mod) ([folder](mods/Exoridus__ffx-parry-mod)) | MIT | v0.5.4 (6) |  |
| [Exoridus/ffx-qol-mod](https://github.com/Exoridus/ffx-qol-mod) ([folder](mods/Exoridus__ffx-qol-mod)) | None | v0.2.0 (6) | Experimental quality-of-life mods for Final Fantasy X HD Remaster, powered by Fahrenheit |
| [Exoridus/ffx-vrr-mod](https://github.com/Exoridus/ffx-vrr-mod) ([folder](mods/Exoridus__ffx-vrr-mod)) | None | v0.1.0 (8) | Experimental frame timing, VRR and interpolation research for Final Fantasy X HD Remaster |
| [fahrenheit-crew/fh-mods-csr](https://github.com/fahrenheit-crew/fh-mods-csr) ([folder](mods/fahrenheit-crew__fh-mods-csr)) | MIT |  | A cutscene remover mod for FF X/X-2 HD. |
| [fahrenheit-crew/fh-mods-debug](https://github.com/fahrenheit-crew/fh-mods-debug) ([folder](mods/fahrenheit-crew__fh-mods-debug)) | MIT |  | Fahrenheit's Debug Mod for Final Fantasy X/X-2. |
| [fahrenheit-crew/fh-mods-efp](https://github.com/fahrenheit-crew/fh-mods-efp) ([folder](mods/fahrenheit-crew__fh-mods-efp)) | MIT | v1.0.0 (1) | An assortment of optional, but highly recommended fixes for FF X/X-2 HD. |
| [fahrenheit-crew/fh-mods-truerng](https://github.com/fahrenheit-crew/fh-mods-truerng) ([folder](mods/fahrenheit-crew__fh-mods-truerng)) | MIT |  | A mod to suppress RNG trackability for FF X/X-2 HD. |
| [HannibalSnekter/FFX_Encounters](https://github.com/HannibalSnekter/FFX_Encounters) ([folder](mods/HannibalSnekter__FFX_Encounters)) | None |  |  |
| [HannibalSnekter/FFXSpeedrunMod](https://github.com/HannibalSnekter/FFXSpeedrunMod) ([folder](mods/HannibalSnekter__FFXSpeedrunMod)) | None | v1.8.1 (1) |  |
| [Johan4863/ffx-hp-restore](https://github.com/Johan4863/ffx-hp-restore) ([folder](mods/Johan4863__ffx-hp-restore)) | None |  | FFX HD Remaster mod that restores the party's HP to full after every battle. |
| [jshethbright/FFX-60fps](https://github.com/jshethbright/FFX-60fps) ([folder](mods/jshethbright__FFX-60fps)) | Apache-2.0 |  | 60 fps mod for ffx |
| [jshethbright/FFXLipSync](https://github.com/jshethbright/FFXLipSync) ([folder](mods/jshethbright__FFXLipSync)) | None |  | Voice-driven procedural lip sync for Final Fantasy X HD Remaster on Windows. |
| [jshethbright/FFXOptimizations](https://github.com/jshethbright/FFXOptimizations) ([folder](mods/jshethbright__FFXOptimizations)) | None |  | Performance mods and texture-loading diagnostics for Final Fantasy X HD Remaster |
| [Kaldaien/UnX](https://github.com/Kaldaien/UnX) ([folder](mods/Kaldaien__UnX)) | MIT | unx_091 (9) | "Untitled" Project X - Technical Fixes and Enhancements for Final Fantasy X / X-2 HD Remaster |
| [lawhsia/pbirdman-FFX-The-Challenge-HD-v2.6F](https://github.com/lawhsia/pbirdman-FFX-The-Challenge-HD-v2.6F) ([folder](mods/lawhsia__pbirdman-FFX-The-Challenge-HD-v2.6F)) | None |  | pbirdman's "The Challenge" difficulty overhaul, ported from PS2 to the FFX HD Remaster (Steam/PC). Rebuilt enemy stats, formations, and AI, plus the Challenge sphere grid, renamed abilities and items, a reworked Monster Arena, and pbirdman's event dialogue. Patches into FFX_Data.vbf. Based on "pbirdman FFX_The Challenge_v2.6F.rar". |
| [mencelot/ffx-rtx](https://github.com/mencelot/ffx-rtx) ([folder](mods/mencelot__ffx-rtx)) | MIT |  | Path tracing for FINAL FANTASY X HD Remaster through RTX Remix: a 32-bit Direct3D 11 hook and a 64-bit Remix API host |
| [mrpapa987/ffx-vr](https://github.com/mrpapa987/ffx-vr) ([folder](mods/mrpapa987__ffx-vr)) | MIT | v0.2.0-alpha.2 (6) | A vibe-coded VR mod for the PC version of FFX HD Remaster |
| [Ricky-James/FFXCSS](https://github.com/Ricky-James/FFXCSS) ([folder](mods/Ricky-James__FFXCSS)) | None |  | Final Fantasy X Cutscene Skip Mod [Obsolete] |
| [roblesi/ffx-lsfg-fast-loads](https://github.com/roblesi/ffx-lsfg-fast-loads) ([folder](mods/roblesi__ffx-lsfg-fast-loads)) | MIT |  | Keep FFX HD Remaster at 120 FPS with lsfg-vk frame generation on Linux without ~10 s battle loads |
| [TheShro/FFX-True-Break-Damage-Limit](https://github.com/TheShro/FFX-True-Break-Damage-Limit) ([folder](mods/TheShro__FFX-True-Break-Damage-Limit)) | GPL-3.0 | v1.0 (1) | Configurable Break Damage Limit for FFX HD Remaster |
| [WanxTitanx/ffx-spira-reforged](https://github.com/WanxTitanx/ffx-spira-reforged) ([folder](mods/WanxTitanx__ffx-spira-reforged)) | GPL-3.0 | 0.3.1-beta.1 (8) | Spira Reforged source and releases for Final Fantasy X HD |
| [wwwroot/FFX-Cutscene-Skip-Turbo](https://github.com/wwwroot/FFX-Cutscene-Skip-Turbo) ([folder](mods/wwwroot__FFX-Cutscene-Skip-Turbo)) | MIT |  | Fast-forward cutscenes & dialogues with 8.0x Turbo, instant intro logo skip, clean OSD badge, battle & movie protection, full controller/keyboard support, and an experimental 60 FPS presentation unlock! |
| [XenusVale/seymour-reborn](https://github.com/XenusVale/seymour-reborn) ([folder](mods/XenusVale__seymour-reborn)) | None | v1.0.2 (1) | A Final Fantasy X mod that replaces Yuna with Seymour. |
| [XenusVale/sin-reborn](https://github.com/XenusVale/sin-reborn) ([folder](mods/XenusVale__sin-reborn)) | None | v1.0.1 (1) | A difficulty mod for Final Fantasy X. |
| [XenusVale/sin-unleashed](https://github.com/XenusVale/sin-unleashed) ([folder](mods/XenusVale__sin-unleashed)) | None | v1.0.1 (1) | A Final Fantasy X mod suite that manages difficulty and can replace Kimahri with Seymour. |
| [yutamago/ffx-demaster](https://github.com/yutamago/ffx-demaster) ([folder](mods/yutamago__ffx-demaster)) | None |  |  |
| [yutamago/ffx-mods](https://github.com/yutamago/ffx-mods) ([folder](mods/yutamago__ffx-mods)) | None | v0.1.0 (16) | All of Yutamago's Fahrenheit mods for Final Fantasy X HD Remaster: the PS2 mods (parts of the PS2 original, built from your own disc) and others |

## Randomizers

| Project | Licence | Release | Description |
|---|---|---|---|
| [BitPatty/FFXRandomizer](https://github.com/BitPatty/FFXRandomizer) ([folder](randomizers/BitPatty__FFXRandomizer)) | None |  | A save file randomizer for everyone's favorite game: Final Fantasy X HD Remaster |
| [Fenrir329/FFX-Randomizer](https://github.com/Fenrir329/FFX-Randomizer) ([folder](randomizers/Fenrir329__FFX-Randomizer)) | None |  | Copy and addons |
| [shea093/FFX-2-Remaster-Randomizer](https://github.com/shea093/FFX-2-Remaster-Randomizer) ([folder](randomizers/shea093__FFX-2-Remaster-Randomizer)) | None | 0.1.51 (1) | Final Fantasy X-2 Randomizer / Hard Mode |
| [ybadragon/ffx-randomizer](https://github.com/ybadragon/ffx-randomizer) ([folder](randomizers/ybadragon__ffx-randomizer)) | MIT | v0.3.1 (1) | One-click randomizer for FINAL FANTASY X HD (Steam). C# port of FFXRando with a dark WPF app, presets, seed history and JSON spoilers. |

## Translations

| Project | Licence | Release | Description |
|---|---|---|---|
| [deymon28/FFX-trans](https://github.com/deymon28/FFX-trans) ([folder](translations/deymon28__FFX-trans)) | MIT | v1.0.0 (2) | Offline Windows installer for the AlchemistLab Russian text translation of Final Fantasy X HD Remaster, with verified backups and restore. |
| [ManoXande/FFX-2-Traducao-PT-BR](https://github.com/ManoXande/FFX-2-Traducao-PT-BR) ([folder](translations/ManoXande__FFX-2-Traducao-PT-BR)) | See project | v1.2 (3) | Tradução PT-BR (não oficial) do FINAL FANTASY X-2 HD Remaster — Windows e Steam Deck |
| [WanxTitanx/ffx-translation-ptbr](https://github.com/WanxTitanx/ffx-translation-ptbr) ([folder](translations/WanxTitanx__ffx-translation-ptbr)) | See project | v0.2.0-beta.1 (7) | Brazilian Portuguese text translation for Final Fantasy X HD Remaster. Separate Hooks language pack and Launcher FMX distribution. |

## Trainers and minigame helpers

| Project | Licence | Release | Description |
|---|---|---|---|
| [AlvOps/ffx-wayland-lightning-dodger-x2speed](https://github.com/AlvOps/ffx-wayland-lightning-dodger-x2speed) ([folder](trainers/AlvOps__ffx-wayland-lightning-dodger-x2speed)) | MIT |  | A high-performance, low-latency auto lightning dodger for Final Fantasy X HD Remaster on Linux/Wayland. Leverages grim for raw pixel polling and evdev (uinput) to bypass Proton's input layer. Supports x2 game speed. |
| [aurasphere/ffx-thunder-dodger](https://github.com/aurasphere/ffx-thunder-dodger) ([folder](trainers/aurasphere__ffx-thunder-dodger)) | MIT |  | Application for automatically dodging thunders in FFX. |
| [carlos026/ffxTrainer](https://github.com/carlos026/ffxTrainer) ([folder](trainers/carlos026__ffxTrainer)) | None |  |  |
| [dsabre/ffx-lighting-dodger](https://github.com/dsabre/ffx-lighting-dodger) ([folder](trainers/dsabre__ffx-lighting-dodger)) | None |  | Final Fantasy X Thunder Plains lighting dodger. |
| [Fniss/FFXLightningDodge](https://github.com/Fniss/FFXLightningDodge) ([folder](trainers/Fniss__FFXLightningDodge)) | None |  | A brute force solution on how to dodge 200+ lightning bolts in Final fantasy X HD Remaster |
| [Kaldaien/Farplane](https://github.com/Kaldaien/Farplane) ([folder](trainers/Kaldaien__Farplane)) | None |  | A memory editing suite for Final Fantasy X/X-2 HD Remaster |
| [PhilipArmstead/FFX-Trainer](https://github.com/PhilipArmstead/FFX-Trainer) ([folder](trainers/PhilipArmstead__FFX-Trainer)) | GPL-3.0 | v0.9.0 (1) | A collection of cheats for Final Fantasy X on Steam. |

## Modding tools, editors and guides

| Project | Licence | Release | Description |
|---|---|---|---|
| [BitPatty/ffx-checksum-repair-tool](https://github.com/BitPatty/ffx-checksum-repair-tool) ([folder](tools/BitPatty__ffx-checksum-repair-tool)) | AGPL-3.0 | 1.0.0 (1) | Repairs checksums of corrupted Final Fantasy X (HD-Remaster) save files |
| [bplu4t2f/ffx-save-editor](https://github.com/bplu4t2f/ffx-save-editor) ([folder](tools/bplu4t2f__ffx-save-editor)) | None |  | Final Fantasy X save editor (browser based) |
| [CheyckHildebrand/Spira-Modifier](https://github.com/CheyckHildebrand/Spira-Modifier) ([folder](tools/CheyckHildebrand__Spira-Modifier)) | GPL-3.0 | SpiraModifier (1) | Bilingual modding tool for Final Fantasy X HD Remaster. |
| [Das_Misc/FFX_HD_Save_Editor](https://gitlab.com/Das_Misc/FFX_HD_Save_Editor) ([folder](tools/Das_Misc__FFX_HD_Save_Editor)) | See project |  |  |
| [EvelynTSMG/fh-tools-atelier](https://github.com/EvelynTSMG/fh-tools-atelier) ([folder](tools/EvelynTSMG__fh-tools-atelier)) | MIT |  | Fahrenheit ATEL Compiler |
| [EvelynTSMG/fh-tools-step](https://github.com/EvelynTSMG/fh-tools-step) ([folder](tools/EvelynTSMG__fh-tools-step)) | MIT |  | A symbol table parser used to generate Fahrenheit call delegates. |
| [fahrenheit-crew/fh-mods-template](https://github.com/fahrenheit-crew/fh-mods-template) ([folder](tools/fahrenheit-crew__fh-mods-template)) | MIT |  | A mod template for Fahrenheit, the mod framework for FF X/X-2 HD. |
| [ffgriever/dds-phyre-tool](https://gitlab.com/ffgriever/dds-phyre-tool) ([folder](tools/ffgriever__dds-phyre-tool)) | See project |  |  |
| [HeartlessSeph/FFX2-010-Templates](https://github.com/HeartlessSeph/FFX2-010-Templates) ([folder](tools/HeartlessSeph__FFX2-010-Templates)) | None |  | A collection of 010 Editor templates for Final Fantasy X-2 |
| [HeartlessSeph/FFX_EBP_Model_Replacer](https://github.com/HeartlessSeph/FFX_EBP_Model_Replacer) ([folder](tools/HeartlessSeph__FFX_EBP_Model_Replacer)) | None | 1.0 (1) | A simple tool to swap out models in the script (ebp) files of FFX/FFX-2. |
| [jshethbright/FFXPerfected](https://github.com/jshethbright/FFXPerfected) ([folder](tools/jshethbright__FFXPerfected)) | None |  | Spoiler-free Windows Steam setup guide for a modded Final Fantasy X HD Remaster |
| [Kaldaien/VBFExtract](https://github.com/Kaldaien/VBFExtract) ([folder](tools/Kaldaien__VBFExtract)) | None |  | A tool to extract files from Final Fantasy X/X-2 HD Remaster on Steam |
| [Karifean/FFXDataParser](https://github.com/Karifean/FFXDataParser) ([folder](tools/Karifean__FFXDataParser)) | MIT |  |  |
| [michivi/vbf-fs](https://github.com/michivi/vbf-fs) ([folder](tools/michivi__vbf-fs)) | BSD-3-Clause | v1.0.0-alpha (5) | Tools for VBF archive file manipulation. |
| [Nathan771/FFX-2_binary_editor](https://github.com/Nathan771/FFX-2_binary_editor) ([folder](tools/Nathan771__FFX-2_binary_editor)) | None |  | Ferramenta para extração e injeção de textos nos arquivos binários de Final Fantasy X-2 (HD Remaster) . Desenvolvida para o projeto de tradução PT-BR |
| [NfgOdin/FFX-Phyre-Tool](https://github.com/NfgOdin/FFX-Phyre-Tool) ([folder](tools/NfgOdin__FFX-Phyre-Tool)) | None | v3.0.0 (1) | A clean, modern, utility to seamlessly extract and repack 3D models and textures for Final Fantasy X/X-2 HD Remaster using the modern glTF 2.0 standard. |
| [NfgOdin/FFX_AI_Tool](https://github.com/NfgOdin/FFX_AI_Tool) ([folder](tools/NfgOdin__FFX_AI_Tool)) | None | v1.2.0 (1) |  |
| [NfgOdin/FFX_Audio_Tool](https://github.com/NfgOdin/FFX_Audio_Tool) ([folder](tools/NfgOdin__FFX_Audio_Tool)) | None | v1.0.0 (1) |  |
| [NfgOdin/FFX_Shop_Tool](https://github.com/NfgOdin/FFX_Shop_Tool) ([folder](tools/NfgOdin__FFX_Shop_Tool)) | MIT | v1.0.0 (1) |  |
| [NfgOdin/FFX_Sphere_Grid_Tool](https://github.com/NfgOdin/FFX_Sphere_Grid_Tool) ([folder](tools/NfgOdin__FFX_Sphere_Grid_Tool)) | None | v1.0.0 (1) |  |
| [NfgOdin/Spira_Text_Tool](https://github.com/NfgOdin/Spira_Text_Tool) ([folder](tools/NfgOdin__Spira_Text_Tool)) | None | v1.2.0 (1) |  |
| [osdanova/FFXProjectEditor](https://github.com/osdanova/FFXProjectEditor) ([folder](tools/osdanova__FFXProjectEditor)) | None | Release_1.2 (2) |  |
| [Pika15959/Blitzball_Editor_workInProgress](https://github.com/Pika15959/Blitzball_Editor_workInProgress) ([folder](tools/Pika15959__Blitzball_Editor_workInProgress)) | None |  | Let's you modify the player growth curves, and player levels in save files; effectively stat editting. |
| [roblesi/ffx-steamos-setup](https://github.com/roblesi/ffx-steamos-setup) ([folder](tools/roblesi__ffx-steamos-setup)) | MIT |  | Claude Code playbook to reproduce a modded FFX HD Remaster (textures, cutscenes, 120 FPS frame gen, fast loads) on SteamOS-style Linux |
| [the1corrupted/ffx-save-editor-all-platform](https://github.com/the1corrupted/ffx-save-editor-all-platform) ([folder](tools/the1corrupted__ffx-save-editor-all-platform)) | Apache-2.0 | v0.2.0 (3) | A rust-based rewrite of a Final Fantasy X save editor with emphasis on the HD Remaster and steam version |
| [trowgundam/Untitled-Project-X-Config](https://github.com/trowgundam/Untitled-Project-X-Config) ([folder](tools/trowgundam__Untitled-Project-X-Config)) | None | 0.1.2 (1) | Configuration Utility for Kaldaien's Untitled Project X. |
| [WanxTitanx/ffx-editor-releases](https://github.com/WanxTitanx/ffx-editor-releases) ([folder](tools/WanxTitanx__ffx-editor-releases)) | GPL-3.0 | prerequisites (2) | Official binary downloads for Spira Reforge Studio / FFX Editor. |
| [WanxTitanx/ffx-magic-re](https://github.com/WanxTitanx/ffx-magic-re) ([folder](tools/WanxTitanx__ffx-magic-re)) | MIT |  |  |
| [XenusVale/ffx-decompression-project](https://github.com/XenusVale/ffx-decompression-project) ([folder](tools/XenusVale__ffx-decompression-project)) | None |  | A tool for compressing and decompressing files related to Final Fantasy X. |
| [yutamago/ffx-atel-sharp](https://github.com/yutamago/ffx-atel-sharp) ([folder](tools/yutamago__ffx-atel-sharp)) | MIT | v0.1.0-alpha.1 (4) | Atel#: FFX's event and battle scripts in C# |
| [yutamago/ffx-mod-skills](https://github.com/yutamago/ffx-mod-skills) ([folder](tools/yutamago__ffx-mod-skills)) | MIT |  | Skills for AI coding agents making Final Fantasy X/X-2 HD mods with the Fahrenheit framework (unofficial) |
| [yutamago/ffx-music-studio](https://github.com/yutamago/ffx-music-studio) ([folder](tools/yutamago__ffx-music-studio)) | See project |  | Player and editor for the PS2 music of your own Final Fantasy X disc, with MIDI/SoundFont export for DAWs |
