# FFX mods

Mods and modding tools for the **Final Fantasy X/X-2 HD Remaster** on PC, gathered in one place: 87 projects from GitHub and GitLab, and a catalogue of 282 mods on Nexus Mods.

Everything here belongs to its authors. This repository links to their work and holds no copies of it.

- [Loaders and mod managers](#loaders-and-mod-managers) (6)
- [Mods](#mods) (35)
- [Randomizers](#randomizers) (4)
- [Translations](#translations) (3)
- [Trainers and minigame helpers](#trainers-and-minigame-helpers) (7)
- [Modding tools, editors and guides](#modding-tools-editors-and-guides) (32)
- [Nexus Mods catalogue](catalogue/nexus.md) (textures, outfits, difficulty, saves and more)

Looking for fan remakes, PC ports or decompilations instead? See [ffx-remakes](https://github.com/GianmarcoRasi/ffx-remakes).

## Installing a mod

You don't need to clone this repository. Find the mod below, open its **Download** link, and follow its author's instructions.

Most mods need a loader, and they can't all be installed together, so start by choosing one:

- **[Fahrenheit](https://github.com/fahrenheit-crew/fahrenheit)** is actively developed, and many of the newer mods below are made for it. It also loads replacement game files. Start with its [installation guide](https://github.com/fahrenheit-crew/fahrenheit/blob/HEAD/docs/guides/guide-install.md).
- **[External File Loader](https://www.nexusmods.com/finalfantasyxx2hdremaster/mods/150)** by ffgriever loads replacement files, and many Nexus mods are made for it. Fahrenheit replaces it when both are installed, and its [compatibility guide](https://github.com/fahrenheit-crew/fahrenheit/blob/HEAD/docs/guides/guide-compat.md) recommends converting those mods.
- **[Untitled Project X](https://github.com/Kaldaien/UnX)** (UnX) is older. Fahrenheit's authors believe it is no longer supported, but some texture mods still ask for it.

**Before you install anything,** back up your saves, and read the mod's own page. The mods haven't been tested for this list. A Windows Defender scan of the projects and most of their downloads found no threats on 2026-12-24, but that is no guarantee, and it doesn't cover later versions.

## Loaders and mod managers

| Project | What it does | Download | Licence |
|---|---|---|---|
| [fahrenheit](https://github.com/fahrenheit-crew/fahrenheit) by fahrenheit-crew | The reverse-engineering project and mod framework for the Final Fantasy X/X-2 HD Remasters. | [v1.1.0](https://github.com/fahrenheit-crew/fahrenheit/releases) | LGPL-3.0 |
| [ffx-external-file-loader](https://github.com/WanxTitanx/ffx-external-file-loader) by WanxTitanx | BSD-2-Clause compatibility fork of ffgriever's FFX/X-2 external file loader for Steam BuildID 25501027 | [v1.1.3-steam-20261001.1](https://github.com/WanxTitanx/ffx-external-file-loader/releases) | BSD-2-Clause |
| [ffx-mod-hooks](https://github.com/WanxTitanx/ffx-mod-hooks) by WanxTitanx | FFX Mod Hooks — DLL downloads, release packages and release notes. BETA. | [v0.9.0-beta.2](https://github.com/WanxTitanx/ffx-mod-hooks/releases) | None |
| [ffx-mod-launcher-releases](https://github.com/WanxTitanx/ffx-mod-launcher-releases) by WanxTitanx | Official public downloads for the free FFX Mod Launcher | [v1.0.20](https://github.com/WanxTitanx/ffx-mod-launcher-releases/releases) | See project |
| [ffx-x-2-hd-external-file-loader](https://gitlab.com/ffgriever/ffx-x-2-hd-external-file-loader) by ffgriever | Loads replacement game files from a folder instead of the game's archive. Used by many Nexus mods | On its page | See project |
| [Spira_Mod_Manager](https://github.com/NfgOdin/Spira_Mod_Manager) by NfgOdin | A clean, fast, and secure standalone mod manager for Final Fantasy X / X-2 HD Remaster (Steam) | [v3.3.2](https://github.com/NfgOdin/Spira_Mod_Manager/releases) | None |

## Mods

| Project | What it does | Download | Licence |
|---|---|---|---|
| [FFX-60fps](https://github.com/jshethbright/FFX-60fps) by jshethbright | Runs the game at 60 to 240 frames a second while its logic keeps the original speed | On its page | Apache-2.0 |
| [ffx-bossbars](https://github.com/clankercode/ffx-bossbars) by clankercode | Boss Bars: a Fahrenheit mod for FINAL FANTASY X HD Remaster that draws a boss HP bar with titles, forms, Overdrive gauge and kill floats, plus health plates over ordinary enemies | [v0.2.0](https://github.com/clankercode/ffx-bossbars/releases) | See project |
| [ffx-cloisterskip](https://github.com/clankercode/ffx-cloisterskip) by clankercode | Cloister Skip: a Fahrenheit mod for FINAL FANTASY X HD Remaster that offers to skip the Cloister of Trials puzzles (with or without the Destruction Sphere chest) | [v0.1.0](https://github.com/clankercode/ffx-cloisterskip/releases) | See project |
| [FFX-Cutscene-Skip-Turbo](https://github.com/wwwroot/FFX-Cutscene-Skip-Turbo) by wwwroot | Fast-forward cutscenes & dialogues with 8.0x Turbo, instant intro logo skip, clean OSD badge, battle & movie protection, full controller/keyboard support, and an experimental 60 FPS presentation unlock! | On its page | MIT |
| [ffx-demaster](https://github.com/yutamago/ffx-demaster) by yutamago | Research and test tools behind yutamago's PS2 mods. The mods themselves are in ffx-mods | On its page | None |
| [ffx-draw3d](https://github.com/clankercode/ffx-draw3d) by clankercode | draw3d: a Fahrenheit mod for FINAL FANTASY X HD Remaster that lets other mods draw markers, tags, shapes, text and textured meshes in the game's 3D world | [v0.1.0](https://github.com/clankercode/ffx-draw3d/releases) | Unlicense |
| [ffx-hp-restore](https://github.com/Johan4863/ffx-hp-restore) by Johan4863 | FFX HD Remaster mod that restores the party's HP to full after every battle. | On its page | None |
| [ffx-lsfg-fast-loads](https://github.com/roblesi/ffx-lsfg-fast-loads) by roblesi | Keep FFX HD Remaster at 120 FPS with lsfg-vk frame generation on Linux without ~10 s battle loads | On its page | MIT |
| [ffx-mods](https://github.com/yutamago/ffx-mods) by yutamago | All of Yutamago's Fahrenheit mods for Final Fantasy X HD Remaster: the PS2 mods (parts of the PS2 original, built from your own disc) and others | [v0.1.0](https://github.com/yutamago/ffx-mods/releases) | None |
| [ffx-mods-fantasia](https://github.com/EvelynTSMG/ffx-mods-fantasia) by EvelynTSMG | Assorted changes and interesting modifications for Fahrenheit. | On its page | MIT |
| [ffx-parry-mod](https://github.com/Exoridus/ffx-parry-mod) by Exoridus | Turns incoming attacks into a timing challenge: parry them. For Fahrenheit | [v0.5.4](https://github.com/Exoridus/ffx-parry-mod/releases) | MIT |
| [ffx-qol-mod](https://github.com/Exoridus/ffx-qol-mod) by Exoridus | Experimental quality-of-life mods for Final Fantasy X HD Remaster, powered by Fahrenheit | [v0.2.0](https://github.com/Exoridus/ffx-qol-mod/releases) | None |
| [ffx-rtx](https://github.com/mencelot/ffx-rtx) by mencelot | Path tracing for FINAL FANTASY X HD Remaster through RTX Remix: a 32-bit Direct3D 11 hook and a 64-bit Remix API host | On its page | MIT |
| [ffx-softreset](https://github.com/clankercode/ffx-softreset) by clankercode | Soft Reset: a Fahrenheit mod for FINAL FANTASY X HD Remaster that brings back soft reset (L1+R1+Start / R+S+T) and adds a Soft Reset button to the Esc menu and the game-over screen | [v0.2.1](https://github.com/clankercode/ffx-softreset/releases) | See project |
| [ffx-spira-reforged](https://github.com/WanxTitanx/ffx-spira-reforged) by WanxTitanx | Spira Reforged source and releases for Final Fantasy X HD | [0.3.1-beta.1](https://github.com/WanxTitanx/ffx-spira-reforged/releases) | GPL-3.0 |
| [FFX-True-Break-Damage-Limit](https://github.com/TheShro/FFX-True-Break-Damage-Limit) by TheShro | Configurable Break Damage Limit for FFX HD Remaster | [v1.0](https://github.com/TheShro/FFX-True-Break-Damage-Limit/releases) | GPL-3.0 |
| [ffx-vr](https://github.com/mrpapa987/ffx-vr) by mrpapa987 | A vibe-coded VR mod for the PC version of FFX HD Remaster | [v0.2.0-alpha.2](https://github.com/mrpapa987/ffx-vr/releases) | MIT |
| [ffx-vrr-mod](https://github.com/Exoridus/ffx-vrr-mod) by Exoridus | Experimental frame timing, VRR and interpolation research for Final Fantasy X HD Remaster | [v0.1.0](https://github.com/Exoridus/ffx-vrr-mod/releases) | None |
| [ffx-widerscreen](https://github.com/clankercode/ffx-widerscreen) by clankercode | Fills any screen shape, from super-ultrawide to portrait, without stretching the interface. For Fahrenheit | [v0.9.0](https://github.com/clankercode/ffx-widerscreen/releases) | Unlicense |
| [FFX-X2-Screen-Reader](https://github.com/bladestorm360/FFX-X2-Screen-Reader) by bladestorm360 | Native screen-reader accessibility for Final Fantasy X HD Remaster on Steam. FFX-2 support is planned. | [v1.0.4](https://github.com/bladestorm360/FFX-X2-Screen-Reader/releases) | None |
| [ffx_blind_access](https://github.com/coderwilson/ffx_blind_access) by coderwilson | Helps blind players play FFX, with spoken guidance. Source code only, with no instructions | On its page | GPL-3.0 |
| [FFX_Encounters](https://github.com/HannibalSnekter/FFX_Encounters) by HannibalSnekter | Estimates the time a speedrun spends in random encounters, for each seed | On its page | None |
| [FFXCSS](https://github.com/Ricky-James/FFXCSS) by Ricky-James | Skips cutscenes. Obsolete: FFXSpeedrunMod is its successor | On its page | None |
| [FFXLipSync](https://github.com/jshethbright/FFXLipSync) by jshethbright | Voice-driven procedural lip sync for Final Fantasy X HD Remaster on Windows. | On its page | None |
| [FFXOptimizations](https://github.com/jshethbright/FFXOptimizations) by jshethbright | Performance mods and texture-loading diagnostics for Final Fantasy X HD Remaster | On its page | None |
| [FFXSpeedrunMod](https://github.com/HannibalSnekter/FFXSpeedrunMod) by HannibalSnekter | Skips cutscenes and makes other changes for speedrunning the Steam version. Its authors advise against it for normal play | [v1.8.1](https://github.com/HannibalSnekter/FFXSpeedrunMod/releases) | None |
| [fh-mods-csr](https://github.com/fahrenheit-crew/fh-mods-csr) by fahrenheit-crew | A cutscene remover mod for FF X/X-2 HD. | On its page | MIT |
| [fh-mods-debug](https://github.com/fahrenheit-crew/fh-mods-debug) by fahrenheit-crew | Fahrenheit's Debug Mod for Final Fantasy X/X-2. | On its page | MIT |
| [fh-mods-efp](https://github.com/fahrenheit-crew/fh-mods-efp) by fahrenheit-crew | An assortment of optional, but highly recommended fixes for FF X/X-2 HD. | [v1.0.0](https://github.com/fahrenheit-crew/fh-mods-efp/releases) | MIT |
| [fh-mods-truerng](https://github.com/fahrenheit-crew/fh-mods-truerng) by fahrenheit-crew | A mod to suppress RNG trackability for FF X/X-2 HD. | On its page | MIT |
| [pbirdman-FFX-The-Challenge-HD-v2.6F](https://github.com/lawhsia/pbirdman-FFX-The-Challenge-HD-v2.6F) by lawhsia | pbirdman's "The Challenge" difficulty overhaul, ported from PS2 to the FFX HD Remaster (Steam/PC). Rebuilt enemy stats, formations, and AI, plus the Challenge sphere grid, renamed abilities and items, a reworked Monster Arena, and pbirdman's event dialogue. Patches into FFX_Data.vbf. Based on "pbirdman FFX_The Challenge_v2.6F.rar". | On its page | None |
| [seymour-reborn](https://github.com/XenusVale/seymour-reborn) by XenusVale | A Final Fantasy X mod that replaces Yuna with Seymour. | [v1.0.2](https://github.com/XenusVale/seymour-reborn/releases) | None |
| [sin-reborn](https://github.com/XenusVale/sin-reborn) by XenusVale | A difficulty mod for Final Fantasy X. | [v1.0.1](https://github.com/XenusVale/sin-reborn/releases) | None |
| [sin-unleashed](https://github.com/XenusVale/sin-unleashed) by XenusVale | A Final Fantasy X mod suite that manages difficulty and can replace Kimahri with Seymour. | [v1.0.1](https://github.com/XenusVale/sin-unleashed/releases) | None |
| [UnX](https://github.com/Kaldaien/UnX) by Kaldaien | "Untitled" Project X - Technical Fixes and Enhancements for Final Fantasy X / X-2 HD Remaster | [unx_091](https://github.com/Kaldaien/UnX/releases) | MIT |

## Randomizers

| Project | What it does | Download | Licence |
|---|---|---|---|
| [FFX-2-Remaster-Randomizer](https://github.com/shea093/FFX-2-Remaster-Randomizer) by shea093 | Final Fantasy X-2 Randomizer / Hard Mode | [0.1.51](https://github.com/shea093/FFX-2-Remaster-Randomizer/releases) | None |
| [FFX-Randomizer](https://github.com/Fenrir329/FFX-Randomizer) by Fenrir329 | BitPatty's FFX randomizer with additions | On its page | None |
| [ffx-randomizer](https://github.com/ybadragon/ffx-randomizer) by ybadragon | One-click randomizer for FINAL FANTASY X HD (Steam). C# port of FFXRando with a dark WPF app, presets, seed history and JSON spoilers. | [v0.3.1](https://github.com/ybadragon/ffx-randomizer/releases) | MIT |
| [FFXRandomizer](https://github.com/BitPatty/FFXRandomizer) by BitPatty | A save file randomizer for everyone's favorite game: Final Fantasy X HD Remaster | On its page | None |

## Translations

| Project | What it does | Download | Licence |
|---|---|---|---|
| [FFX-2-Traducao-PT-BR](https://github.com/ManoXande/FFX-2-Traducao-PT-BR) by ManoXande | Unofficial Brazilian Portuguese translation of FFX-2 HD Remaster, for Windows and Steam Deck | [v1.2](https://github.com/ManoXande/FFX-2-Traducao-PT-BR/releases) | See project |
| [FFX-trans](https://github.com/deymon28/FFX-trans) by deymon28 | Offline Windows installer for the AlchemistLab Russian text translation of Final Fantasy X HD Remaster, with verified backups and restore. | [v1.0.0](https://github.com/deymon28/FFX-trans/releases) | MIT |
| [ffx-translation-ptbr](https://github.com/WanxTitanx/ffx-translation-ptbr) by WanxTitanx | Brazilian Portuguese text translation for Final Fantasy X HD Remaster. Separate Hooks language pack and Launcher FMX distribution. | [v0.2.0-beta.1](https://github.com/WanxTitanx/ffx-translation-ptbr/releases) | See project |

## Trainers and minigame helpers

| Project | What it does | Download | Licence |
|---|---|---|---|
| [Farplane](https://github.com/Kaldaien/Farplane) by Kaldaien | A memory editing suite for Final Fantasy X/X-2 HD Remaster | On its page | None |
| [ffx-lighting-dodger](https://github.com/dsabre/ffx-lighting-dodger) by dsabre | Final Fantasy X Thunder Plains lighting dodger. | On its page | None |
| [ffx-thunder-dodger](https://github.com/aurasphere/ffx-thunder-dodger) by aurasphere | Application for automatically dodging thunders in FFX. | On its page | MIT |
| [FFX-Trainer](https://github.com/PhilipArmstead/FFX-Trainer) by PhilipArmstead | A collection of cheats for Final Fantasy X on Steam. | [v0.9.0](https://github.com/PhilipArmstead/FFX-Trainer/releases) | GPL-3.0 |
| [ffx-wayland-lightning-dodger-x2speed](https://github.com/AlvOps/ffx-wayland-lightning-dodger-x2speed) by AlvOps | A high-performance, low-latency auto lightning dodger for Final Fantasy X HD Remaster on Linux/Wayland. Leverages grim for raw pixel polling and evdev (uinput) to bypass Proton's input layer. Supports x2 game speed. | On its page | MIT |
| [FFXLightningDodge](https://github.com/Fniss/FFXLightningDodge) by Fniss | A brute force solution on how to dodge 200+ lightning bolts in Final fantasy X HD Remaster | On its page | None |
| [ffxTrainer](https://github.com/carlos026/ffxTrainer) by carlos026 | A small trainer that reads and changes HP in battle. Source code only, with no instructions | On its page | None |

## Modding tools, editors and guides

| Project | What it does | Download | Licence |
|---|---|---|---|
| [Blitzball_Editor_workInProgress](https://github.com/Pika15959/Blitzball_Editor_workInProgress) by Pika15959 | Let's you modify the player growth curves, and player levels in save files; effectively stat editting. | On its page | None |
| [dds-phyre-tool](https://gitlab.com/ffgriever/dds-phyre-tool) by ffgriever | Converts textures between DDS and the game's Phyre format | On its page | See project |
| [FFX-2_binary_editor](https://github.com/Nathan771/FFX-2_binary_editor) by Nathan771 | Extracts and replaces text in FFX-2's files, made for a Brazilian Portuguese translation | On its page | None |
| [ffx-atel-sharp](https://github.com/yutamago/ffx-atel-sharp) by yutamago | Atel#: FFX's event and battle scripts in C# | [v0.1.0-alpha.1](https://github.com/yutamago/ffx-atel-sharp/releases) | MIT |
| [ffx-checksum-repair-tool](https://github.com/BitPatty/ffx-checksum-repair-tool) by BitPatty | Repairs checksums of corrupted Final Fantasy X (HD-Remaster) save files | [1.0.0](https://github.com/BitPatty/ffx-checksum-repair-tool/releases) | AGPL-3.0 |
| [ffx-decompression-project](https://github.com/XenusVale/ffx-decompression-project) by XenusVale | A tool for compressing and decompressing files related to Final Fantasy X. | On its page | None |
| [ffx-editor-releases](https://github.com/WanxTitanx/ffx-editor-releases) by WanxTitanx | Official binary downloads for Spira Reforge Studio / FFX Editor. | [v2.248.0.0](https://github.com/WanxTitanx/ffx-editor-releases/releases) | GPL-3.0 |
| [ffx-magic-re](https://github.com/WanxTitanx/ffx-magic-re) by WanxTitanx | Research and tools on how the game's magic effects are built | On its page | MIT |
| [ffx-mod-skills](https://github.com/yutamago/ffx-mod-skills) by yutamago | Skills for AI coding agents making Final Fantasy X/X-2 HD mods with the Fahrenheit framework (unofficial) | On its page | MIT |
| [ffx-music-studio](https://github.com/yutamago/ffx-music-studio) by yutamago | Player and editor for the PS2 music of your own Final Fantasy X disc, with MIDI/SoundFont export for DAWs | On its page | See project |
| [FFX-Phyre-Tool](https://github.com/NfgOdin/FFX-Phyre-Tool) by NfgOdin | A clean, modern, utility to seamlessly extract and repack 3D models and textures for Final Fantasy X/X-2 HD Remaster using the modern glTF 2.0 standard. | [v3.0.0](https://github.com/NfgOdin/FFX-Phyre-Tool/releases) | None |
| [ffx-save-editor](https://github.com/bplu4t2f/ffx-save-editor) by bplu4t2f | Final Fantasy X save editor (browser based) | On its page | None |
| [ffx-save-editor-all-platform](https://github.com/the1corrupted/ffx-save-editor-all-platform) by the1corrupted | A rust-based rewrite of a Final Fantasy X save editor with emphasis on the HD Remaster and steam version | [v0.2.0](https://github.com/the1corrupted/ffx-save-editor-all-platform/releases) | Apache-2.0 |
| [ffx-steamos-setup](https://github.com/roblesi/ffx-steamos-setup) by roblesi | Claude Code playbook to reproduce a modded FFX HD Remaster (textures, cutscenes, 120 FPS frame gen, fast loads) on SteamOS-style Linux | On its page | MIT |
| [FFX2-010-Templates](https://github.com/HeartlessSeph/FFX2-010-Templates) by HeartlessSeph | A collection of 010 Editor templates for Final Fantasy X-2 | On its page | None |
| [FFX_AI_Tool](https://github.com/NfgOdin/FFX_AI_Tool) by NfgOdin | Edits monster stats, battle AI scripts and formations | [v1.2.0](https://github.com/NfgOdin/FFX_AI_Tool/releases) | None |
| [FFX_Audio_Tool](https://github.com/NfgOdin/FFX_Audio_Tool) by NfgOdin | Browses, exports and replaces audio in the game's sound banks | [v1.0.0](https://github.com/NfgOdin/FFX_Audio_Tool/releases) | None |
| [FFX_EBP_Model_Replacer](https://github.com/HeartlessSeph/FFX_EBP_Model_Replacer) by HeartlessSeph | A simple tool to swap out models in the script (ebp) files of FFX/FFX-2. | [1.0](https://github.com/HeartlessSeph/FFX_EBP_Model_Replacer/releases) | None |
| [FFX_HD_Save_Editor](https://gitlab.com/Das_Misc/FFX_HD_Save_Editor) by Das_Misc | Save editor for Final Fantasy X HD on PC, PS3 and PS Vita. Source code only | On its page | See project |
| [FFX_Shop_Tool](https://github.com/NfgOdin/FFX_Shop_Tool) by NfgOdin | Edits shop inventories, prices and equipment | [v1.0.0](https://github.com/NfgOdin/FFX_Shop_Tool/releases) | MIT |
| [FFX_Sphere_Grid_Tool](https://github.com/NfgOdin/FFX_Sphere_Grid_Tool) by NfgOdin | Visual editor for the Sphere Grid | [v1.0.0](https://github.com/NfgOdin/FFX_Sphere_Grid_Tool/releases) | None |
| [FFXDataParser](https://github.com/Karifean/FFXDataParser) by Karifean | Reads the game's data files, such as scripts, monsters and items, into readable text | On its page | MIT |
| [FFXPerfected](https://github.com/jshethbright/FFXPerfected) by jshethbright | Spoiler-free Windows Steam setup guide for a modded Final Fantasy X HD Remaster | On its page | None |
| [FFXProjectEditor](https://github.com/osdanova/FFXProjectEditor) by osdanova | Edits the game's files, with tools that work on the running game | [Release_1.2](https://github.com/osdanova/FFXProjectEditor/releases) | None |
| [fh-mods-template](https://github.com/fahrenheit-crew/fh-mods-template) by fahrenheit-crew | A mod template for Fahrenheit, the mod framework for FF X/X-2 HD. | On its page | MIT |
| [fh-tools-atelier](https://github.com/EvelynTSMG/fh-tools-atelier) by EvelynTSMG | Early, unfinished compiler for the game's ATEL scripts, for Fahrenheit | On its page | MIT |
| [fh-tools-step](https://github.com/EvelynTSMG/fh-tools-step) by EvelynTSMG | A symbol table parser used to generate Fahrenheit call delegates. | On its page | MIT |
| [Spira-Modifier](https://github.com/CheyckHildebrand/Spira-Modifier) by CheyckHildebrand | Bilingual modding tool for Final Fantasy X HD Remaster. | [SpiraModifier](https://github.com/CheyckHildebrand/Spira-Modifier/releases) | GPL-3.0 |
| [Spira_Text_Tool](https://github.com/NfgOdin/Spira_Text_Tool) by NfgOdin | Edits and translates the text and dialogue of FFX and FFX-2 | [v1.2.0](https://github.com/NfgOdin/Spira_Text_Tool/releases) | None |
| [Untitled-Project-X-Config](https://github.com/trowgundam/Untitled-Project-X-Config) by trowgundam | Configuration Utility for Kaldaien's Untitled Project X. | [0.1.2](https://github.com/trowgundam/Untitled-Project-X-Config/releases) | None |
| [vbf-fs](https://github.com/michivi/vbf-fs) by michivi | Tools for VBF archive file manipulation. | [v1.0.0-alpha](https://github.com/michivi/vbf-fs/releases) | BSD-3-Clause |
| [VBFExtract](https://github.com/Kaldaien/VBFExtract) by Kaldaien | A tool to extract files from Final Fantasy X/X-2 HD Remaster on Steam | On its page | None |

"On its page" means the project publishes no ready-made download: look for instructions on its page, or build it from its source code. "None" under Licence means GitHub recognises no licence, so ask the author before you reuse or share the files.

## Getting the whole collection

You need [Git](https://git-scm.com/) and Python 3.9 or newer.

```
git clone https://github.com/GianmarcoRasi/ffx-mods.git
cd ffx-mods
git -c core.longpaths=true submodule update --init --depth 1 --jobs 8
python scripts/fetch_mods.py
```

The third command downloads every project's source code, about 2.5 GB. The last one downloads the files to install, about 3 GB. Add names to it, such as `fetch_mods.py kaldaien-unx`, to get only those.

| Folder or file | What it holds |
|---|---|
| `submodules/` | Each project's source code, as a git submodule pinned to one version |
| `mods/` | The files to install. It appears once you run `fetch_mods.py`, and isn't part of the repository |
| `catalogue/` | The Nexus Mods catalogue and the list of downloads |
| `registry.json` | Links each folder's name, `author-name`, to the project's official name and address |
| `scripts/` | Download, update and README scripts |

To see which projects have newer versions, run `python scripts/update.py`. Add `--apply` to fetch them, which also needs the [GitHub CLI](https://cli.github.com/), signed in.

## Suggesting a mod or a correction

Is a mod missing, or a description wrong? [Open an issue](https://github.com/GianmarcoRasi/ffx-mods/issues). If you're the author of something listed here and want it changed or taken off the list, open one too.

`README.md` is written by `scripts/readme.py`, so pull requests should change `registry.json` or that script.

---

This is an unofficial fan project, not made, endorsed or supported by Square Enix. Final Fantasy is a trademark of Square Enix. You need your own copy of the game.
