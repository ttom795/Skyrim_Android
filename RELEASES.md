# Previous releases

## Version 0.60.1

Tag: `0.60.1` · Downloads: 2695

# Skyrim for Android 0.60.1

APK: `Skyrim-0.60.1.apk` (arm64-v8a, Android 10+, OpenGL ES 3.0+).

Discord: http://discord.gg/df3cK2JCqs

<p align="center">
  <img width="768" height="432" alt="Screenshot_20261212-135221" src="https://github.com/user-attachments/assets/183aa87b-d75f-4847-9fe2-f71f48db9248" />
</p>

## 0.60.11 Hotfix
- Minor update for other HDT mod compatibility

## Performance
- New "Experimental speed-ups" section at the end of the Graphics tab:
  - Potato textures: world textures are kept at 4x4 pixels
  - Flat shading: lit surfaces are drawn as their texture at full brightness everywhere, with no sun, ambient, point lights, normal maps or shadows.
  - Mesh simplification (Off / 15% / 25% / 50%): mesh vertices are reduced.
  - Skip tiny objects: draws smaller than about a pixel are skipped.
  - Shorter terrain and tree distance: distant terrain and tree detail is capped. Your ini files are not changed.
  - Shorter light and shine distance: point lights, specular and environment maps fade out nearer. Your ini files are not changed.
  - Bilinear texture filtering: no blending between mip levels and no anisotropic filtering.
  - 16-bit shader maths: moved here from the Advanced tab. Can cause flickering.

## Fixed
- A crash while loading when the game language's text files are missing (for example, Spanish selected with only the English files in Data/Strings). Play and Continue now check the files first. If any are missing, the game doesn't start and a box lists them. "Use English" appears when the English files are all present.

## SKSE and mod support
- Support for Thetys hdt/smp (hdtSkinnedMeshPhysics + hdtPhysicsExtensions, the NO AVX version).

## Changed
- On phones whose fastest cluster has fewer than 4 cores, and is at least 25% faster than the rest, every game thread now runs on that cluster (for example, the Snapdragon 8 Elite). "All threads on all cores" in the Advanced tab turns this off.

### Note

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.60.2

Tag: `0.60.2` · Downloads: 3739

# Skyrim for Android 0.60.2

APK: `Skyrim-0.60.2.apk` (arm64-v8a, Android 10+, OpenGL ES 3.0+).

Discord: http://discord.gg/df3cK2JCqs

<div align="center">
  <img width="44%" src="https://github.com/user-attachments/assets/f2322f85-48d8-448f-9f82-eebc08ade68c" />
  <img width="54%" src="https://github.com/user-attachments/assets/a89f3031-0752-4399-9a24-d7762e9e79d6" />
  <img width="49%" src="https://github.com/user-attachments/assets/cb89836c-928a-4b39-ae08-c44730b3c60a" />
  <img width="49%" src="https://github.com/user-attachments/assets/d5e042f6-2ea0-4df8-bce5-2b5167002933" />
</div>

## New
- Touch controls:
  - Contextual visibility hides buttons that do nothing at the moment. In the world, "A" hides when there is nothing to use and "RB" hides without a shout, for example.
  - Button names under icon: shows the button's original name in a small badge.
  - Colour tint toggles whether buttons are white or retain their Xbox colour-cheme.
  - Snap to grid in Edit layout: Touch & look > Layout > "Snap to grid" draws a grid while editing. Moved controls snap their centre to it and resized controls snap their size.
  - You can use your own pictures, too. The icons are PNG files in `port/icons` in your Skyrim folder. Replace any of them and restart the game, and delete a file to get the default back.
  - All the new behaviour can be toggled off completely if you prefer the original input scheme.
  - "Allow camera movement on touch-button" (on by default). Dragging a finger that holds any button turns the camera. With it off, no button turns the camera. In game it is under Touch & look > Look.
- "CPU cores" choice in the Files tab: Automatic, All cores, Fast cores only or One fast core.

## SKSE and Mod Support
- Skyrim Community Uncapper loads: Several things in the port stopped Delphi-built SKSE plugins from starting; it now reads its ini and applies its changes.
- HDT physics costs less: When HDT-PE calls the original version of a game function it hooked, the game now runs its fast native version instead of the slow interpreted one. HDT's own code is still interpreted.
- hdtSkyrimMemPatch.dll is no longer loaded. It hooked the game's memory functions, which made every memory allocation run in the slow interpreter. The port already replaces the game's memory allocator with its own, so the patch isn't needed.

## Fixed
- Black screen underwater has a placeholder fix, meaning that you can keep it enabled and not have issues underwater.

## Performance
- Less CPU work per draw: 
  - Sampler settings are only sent when they change. 
  - The game's timers use the CPU's counter directly. 
  - Vertex inputs are matched once instead of on every draw. 
  - Setting the same render target again no longer rebinds it.
  - Fewer render-state changes trigger a full pipeline check.
- Less waiting for the Direct3D thread: The game's requests for a surface or texture-level description no longer wait for the Direct3D thread to catch up.
- Modified UI Resolution no longer runs on the main thread.
 
## Changed
- "Language files missing" message now only appears for the game's own files: Skyrim, Update, and the DLCs.
- More of the launcher is translated, including the speed-up, touch and CPU options.

### Note

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.50.5

Tag: `0.50.5` · Downloads: 1671

# Skyrim for Android 0.50.5

APK: `Skyrim-0.50.5.apk` (arm64-v8a, Android 10+, OpenGL ES 3.0+).

Discord: http://discord.gg/df3cK2JCqs

This update includes all improvements from the pre-release build, plus a number of bug/crash fixes and performance improvements.

## Performance
- Direct3D calls now run on their own thread.
- The game's per-frame task list (animation, AI, culling helpers) runs on more threads, and the main and render threads are pinned to the fastest CPU cores.
- The game's memory allocator, and the C runtime's memory, string and math functions, now run as native code. This includes memory used by SKSE plugins.
- Faster recompiled code: Functions changed by SKSE no longer fall back to the slower interpreter.
- Rendering does less per draw - unchanged constants are skipped.
- Vertex and index buffer updates no longer wait for the render thread.
- Mods should load much faster thanks to a fixed `sleep()` call in loading threads.

## SKSE and mod support
- Special Edition mods that you tick to load anyway now have their .bsa archives loaded. They are partially converted once to the Oldrim/Classic/LE format, keeping strings, scripts, interface files, sounds and textures, which is what language mods need - this is not a full conversion tool, but should increase compatibility.

## Fixed
- A crash on Take All from a big container, and on quicksave/quickload with large mod lists.
- A full-screen yellow flash when combat starts (very bright effects on some GPUs).
- Textures sometimes showing as blue normal maps.
- Stamina and magicka bars turning grey.
- Touch control settings could be reset to the defaults if the app closed while saving them.
- SkyrimPrefs.ini could get High shadow settings while the launcher showed Low.
- The game closing right after Play with no log.txt when the game folder can't be written, and the launcher now says why.

## Changed
- New "Reapply preset" button on the Base game settings screen.
- The SDL audio option moved to the new "Input/Output" tab.
- The Advanced tab is hidden by default.

## Known Issues
- NPCs sometimes have "jittery" legs. This is a consequence of the threading changes to actors, and will be fixed in a later version.

### Note

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.50.6

Tag: `0.50.6` · Downloads: 251

# Skyrim for Android 0.50.6

APK: `Skyrim-0.50.6.apk` (arm64-v8a, Android 10+, OpenGL ES 3.0+).

Discord: http://discord.gg/df3cK2JCqs

## Performance
- The game thread no longer waits up to 200 ms for the render thread when presenting a frame.
- Less memory bandwidth at high resolutions as the GPU no longer saves and reloads render targets that the next frame clears anyway; more impactful than it sounds - it's a big performance boost.

## SKSE and mod support
- powerofthree's Papyrus Extender (Classic) now loads.
- An SKSE plugin that crashes or gives up while loading is now skipped instead of closing the game. The log shows which plugin was skipped and why.

## Fixed
- A black screen on boot, freezes, saves that never finished loading, and a crash when entering the world, caused by the game's per-frame tasks running out of order on more threads.
- NPCs' "jittery" legs should be fixed, since they came from the same task ordering problem.

## Changed
- The launcher now only writes SkyrimPrefs.ini and Skyrim.ini when you change a setting, so your own edits to those files are kept. The whole preset is written only for a new preset or "Reapply preset".

### Note

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.50.7

Tag: `0.50.7` · Downloads: 1853

# Skyrim for Android 0.50.7

APK: `Skyrim-0.50.7.apk` (arm64-v8a, Android 10+, OpenGL ES 3.0+).

Discord: http://discord.gg/df3cK2JCqs

## Fixed
- A crash right after a save finished loading, on phones fast enough for the extra frame-task threads. The game's queues for small background jobs only had room for the threads of the original game, and the extra frame-task threads ran past that limit. The queues now have room for more threads.
- The game's per-frame tasks now wait for every earlier task to finish before passing a wait point.

### Note

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.50.8

Tag: `0.50.8` · Downloads: 5352

# Skyrim for Android 0.50.8

APK: `Skyrim-0.50.8.apk` (arm64-v8a, Android 10+, OpenGL ES 3.0+).

Discord: http://discord.gg/df3cK2JCqs

## Fixed
- A crash on exterior transitions: two threads could write to the queue of graphics calls at the same time and corrupt it. Only one thread writes to it now, and if a queued call is ever damaged, the game logs it and skips it instead of crashing.
- Building edges and stamina/magicka bars drawing wrongly on Samsung phones with Xclipse GPUs should be fixed: on these GPUs the game now decodes compressed textures itself.

## Changed
- The extra frame-task threads are off by default. They gave little measurable speed-up and caused most of the crashes and freezes in 0.50.5 to 0.50.7. "Frame tasks on more threads" in the Advanced tab turns them back on.
- Special Edition mods are no longer detected or greyed out in the launcher: every ticked mod loads. Special Edition archives are still converted when the game first opens them.
- Folder browser: "Up a level" stays at the top of the list, and folders are sorted A to Z.

### Note

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.50.2

Tag: `0.50.2` · Downloads: 698

# Skyrim for Android 0.50.2

APK: `Skyrim-0.50.2.apk` (arm64-v8a, Android 10+, OpenGL ES 3.0+).

Discord: http://discord.gg/df3cK2JCqs

A fairly minor update this time.

## Changed
- Added additional functions to the SKSE interpreter for wider mod support - more Kernel32 and SHLWAPI calls are now supported.
- Frame generation queuing improved to be less demanding (before it would force them in regardless of demand, now it skips if it takes away from the actual game's frames)
- Disabled SKSE when not installed.
- More accurate crash reports for modded versions.

### Note

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.50.3

Tag: `0.50.3` · Downloads: 3492

# Skyrim for Android 0.50.3

APK: `Skyrim-0.50.3.apk` (arm64-v8a, Android 10+, OpenGL ES 3.0+).

Discord: http://discord.gg/df3cK2JCqs

A big update: much wider SKSE mod support, plus a lot of rendering, input and launcher fixes.

<img width="768" height="432" alt="Screenshot_20261201-180438" src="https://github.com/user-attachments/assets/5b407bcf-3097-49bb-8e27-8d445c9b0574" />

## SKSE and mod support
- Every KERNEL32, SHLWAPI and DBGHELP function now resolves. Several hundred (948) new implementations were added including 140+ SHLWAPI string and path functions. Anything left over fails the way Windows would instead of crashing.
- hdtPhysicsExtensions now loads.
- More plugin imports supported, including semaphores, window hooks, date/time formatting and heap housekeeping.
- The loaded module limit was raised from 64 to 256.

## Fixed
- Fog, mist, smoke and clouds no longer turn bright white near fire, spells or other light sources.
- Objects no longer go missing or appear as garbage geometry on some GPUs.
- Distant trees no longer show up as stretched streaks in the sky.
- Character heads and text no longer turn black or white with asynchronous rendering on.
- Clip planes are now implemented, which fixes effects such as water reflections.
- Controllers now work properly in game: analog sticks and triggers register, wired Xbox/PlayStation/Switch pads use your launcher mappings, and button presses no longer get lost when a menu has focus.

## Changed
- New checkerboard rendering option, drawing alternating horizontal rows, with post-processing at half height for better performance.
- Cheaper frame generation crossfade.
- Better support for newer phones (16 KB memory pages), plus startup crash logging.
- The extra keys picker is now a full QWERTY keyboard.
- log.txt is much shorter: routine file activity is no longer logged.
- All debug and tweak options moved from .txt files to the launcher's Advanced tab.

### Note

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.50.4

Tag: `0.50.4` · Downloads: 1301

# Skyrim for Android 0.50.4

Discord: http://discord.gg/df3cK2JCqs

## WIP build(s) with the main goal of fixing compatibility issues that started after 0.30.xx

* **This is not recommended as a mainline version for normal users. Do not open issue reports for this build.**
* **No se recomienda utilizar esta versión como opción principal para los usuarios habituales. Por favor, no abran informes de errores para esta compilación.**
* **Эта версия не рекомендуется в качестве основного варианта для рядовых пользователей. Не отправляйте отчеты об ошибках для этой сборки.**

## 0.50.4 (build 157)
- **Fixed:**
  - LT+RT button now turns the camera when dragged
  - Special Edition mods and BSAs are detected and blocked, without flagging DLC, updates or LE mods
  - Built-in DLLs can no longer be replaced by leftover d3d9.dll files and similar
  - Full kernel32 coverage, quieter log, fixed duplicated SkyrimPrefs.ini
  - Sky-coloured terrain holes
  - Vertex spikes in the sky
  - GameSir X3 and other controller passthrough
  - Dropped `-fno-plt` and `-fomit-frame-pointer`, which fixes most Samsung and Snapdragon black-screen/crash issues.
- **New:**
  - Language picker (EN/ES/PT/ZH/JA) in the launcher

## 0.50.41 (build 158)
- **Fixed:**
  - With SKSE off, only mods that need SKSE are disabled
  - Plugins with missing masters are skipped and named, instead of crashing on launch
  - Fixed the startup crash in eglMakeCurrent on Mali
  - Fixed the crash during werewolf/vampire lord transforms and flying
  - On-screen keys can be bound in mod menus
- **New:**
  - The launcher writes a more detailed launch log, and freezes now log where every thread is stuck
  - Polish launcher translation
  
## 0.50.42 (build 159)
- **Fixed:**
  - log.txt is now always created: the app starts it before the game's native code loads and saves every line straight to storage, so phones that crash immediately still leave a log. If the Skyrim folder can't be written, it goes to `Android/data/com.tj.skyrim/files/log.txt` instead
- **New:**
  - The in-game touch menus are restyled to match the launcher
  - Russian launcher translation

## 0.50.43 (build 160)

<img align="right" width="640" height="360" alt="Screenshot" src="https://github.com/user-attachments/assets/b52a2d99-6c10-4cfd-84cc-bea775c81698" />

- **Fixed:**
   - The launcher now asks for the Storage permission the game actually needs, checks it every time it opens, and won't start the game without it. This is the main suspect of the crashes on hitting "Play", as on some devices the log.txt was never generated, which meant the app didn't have permission to create a new file. On other versions of Android, permission is granted automatically, which is why some people on identical devices and/or chipsets had the port work while others didn't.
   - Mod files with [brackets] in their names now load
   - PS4 and other controllers' sticks, triggers and d-pad now reach the game
   - JContainers no longer crashes at startup
   - (Hopefully) rectangular holes and bars on Snapdragon 695 and other Adreno 6xx phones - fixed a depth/stencil buffer issue that might be the cause of it which affected fog and water
   - With SKSE off, USLEEP and similar mods are no longer wrongly flagged as needing SKSE
   - SE archives relabelled as LE are now refused instead of crashing
- **New:**
   - hdtSMP and similar plugins should load
   - "Needs SKSE" and SE mods can be ticked to load anyway
   
## 0.50.44 (build 161)

- **Fixed:**
   - Skyrim.esm (and the other base game files) wrongly shown as "Special Edition mod detected" when an SE "Skyrim - *.bsa" archive was in Data. The SE archive itself is still skipped, so remove SE "Skyrim - *.bsa" files from Data to fix it. Base and DLC masters can no longer be flagged.

## Version 0.50.1

Tag: `0.50.1` · Downloads: 1506

# Skyrim for Android 0.50.1

APK: `Skyrim-0.50.1.apk` (arm64-v8a, Android 10+, OpenGL ES 3.0+).

Discord: http://discord.gg/df3cK2JCqs

## New
- **SKSE support:** When enabled, SKSE and related files run through an x86 interpreter, so it may be slightly more demanding than without using mods. Obviously it hasn't been tested with all mods in existence; I only used the following:

  | Mod | Uses .esp? | Uses .bsa? | Uses .dll? | Uses scripts? | Uses other files? |
  |---|:---:|:---:|:---:|:---:|:---:|
  | SkyUI | ✔️ | ✔️ | ❌ | ✔️ | ❌ |
  | iHUD | ✔️ | ✔️ | ❌ | ❌ | ❌ |
  | RaceMenu | ✔️ | ✔️ | ✔️ | ❌ | ❌ |
  | TrueHud LE | ✔️ | ❌ | ❌ | ✔️ | ✔️ |

  Again, every SKSE mod *should* work - the ones above were only to test the file layout and loading methods. However, if you get any errors, crash messages, or find that a mod isn't working as intended:
  <ol type="1">
  <li>Check the mod's page to make sure it's Classic/Legendary Edition compatible</li>
  <li>Check the load order and make sure mods are in the correct positions</li>
  <li>If both of those are correct and the mod still isn't working, open a new GitHub Issue Report with the `port/log.txt` from your Skyrim folder.</li>
  </ol>

- **New renderer:** The game now runs on a bespoke OpenGL graphics backend instead of DXVK/Vulkan, so custom drivers are no longer needed. This should also remove numerous visual issues and increase device compatibility and performance.

## Changed
- Shaders are saved to `port/save/shadercache.bin` and loaded at start-up, with a progress bar, so after the first run they don't need compiling again. This is now enabled on Mali devices, as the custom implementation shouldn't crash anymore.
- On phones without DXT texture support, textures are converted to ASTC on the GPU instead of being unpacked, using far less memory.
 - FPS counter: Off, Enabled (frame rate only) or Full (also CPU, GPU and RAM), in the launcher and in the in-game touch settings.
- Occlusion queries have improved accuracy and should result in better GPU performance.
- CPU reorganisation and optimsation, particularly on the x87 side of things.
- Removed because they were DXVK/Vulkan-only: GPU driver picker, dual-screen map mode, antialiasing, vertex-cache and mesh optimisers, and the per-call lock.

### Note

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.40.5

Tag: `0.40.5` · Downloads: 5959

# Skyrim for Android 0.40.5

~~APK: Skyrim-0.40.5.apk (arm64-v8a, Android 9+, Vulkan 1.1).~~
~~APK: Skyrim-0.40.51.apk (arm64-v8a, Android 9+, Vulkan 1.1).~~
APK: `Skyrim-0.40.53.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

Discord: http://discord.gg/df3cK2JCqs

## Hotfix (0.40.53)
- Compilation flags returned to what was used on 0.40.1. Should fix crashes after selecting Play.

## ~~Hotfix (0.40.51)~~
- Aspect ratio regression has been fixed. Not worth an entirely new release.

## New
- Frame generation (Experimental, off by default). Inserts extra interpolated frames to raise the apparent frame rate. In the Graphics settings pick:
  - 2x CF or 3x CF (crossfade) or 2x MCI (motion-compensated interpolation). 
- 15 fps cap added to the frame-rate-cap options.
- Particle quality levels (Off / Low / Medium / High) in place of the old on/off particle toggle.
- A weather particle effects toggle

## Changed
- "Modified UI resolution" replaces "Native UI" with variable scaling (including native resolution).
- Localized (non-English) voices are decoded through a reworked path and now come out clean; English voices, music and sound effects are unchanged.
- Graphics back-end refinements, now back to a working previous version to avoid visual issues and artifacting.

## Fixed
- Localized voices that were still staticky or garbled now play correctly.
- Controller world-map panning - panning the world map with a controller (stuck, or only from a corner) is fixed.
- Controller input mapping corrected.

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.30.15

Tag: `0.30.15` · Downloads: 3047

# Skyrim for Android 0.30.15

APK: `Skyrim-0.30.15.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

## New
- Basic controller support has been added to the launcher. The launcher was designed with touchscreens in mind, so future versions may refine this further.

## Fixed
- Water rendering was broken due to float emulation being disabled, it has since been fixed.
- Screen aspect ratio now uses your phone's native resolution. This may also prevent black bars on certain devices.
- WIP: Audio in other languages - currently working on implementing the decoder. English languages are stored as 48khz surround while languages like Spanish are 32khz mono with some additional data.

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.40.1

Tag: `0.40.1` · Downloads: 10681

# Skyrim for Android 0.40.1

APK: `Skyrim-0.40.1.apk` (arm64-v8a, Android 9+, Vulkan 1.1).
SHA-1 `8c3e92cbcbe633b5f02b85d2d756aa05e5f97359`

Discord: http://discord.gg/df3cK2JCqs

## New
- Redesigned launcher. A cleaner tabbed layout, with the base-game video settings (preset, resolution, aspect, shadows, AA, etc.) moved onto their own screen so the port's own options are easier to find.
- Custom touch hotkeys. In the touch-layout editor you can now add your own buttons for the favourites hotkeys 1-8, place them anywhere, and they persist across updates. The editor was overhauled with cleaner controls and reliable layout saving.
- No-analog-stick control modes: For handhelds/controllers without usable sticks, choose Tank controls or Face buttons in the launcher to drive movement and the camera without an analog stick.
- You can now bind the individual controller keys to actions in the controller mapper.
- Disable grass and Disable particles, each on by default on the Extra low preset.
- A 45 fps cap was added alongside the existing caps, plus an optional on-screen FPS counter.
- With Dual-screen map mode on, a second display shows a live overhead minimap centred on you. The bottom of the slider is the default zoomed-out view. This requires a device with a second display; without one, the game behaves exactly as before.
- CPU function re-organising to improve performance.

## Changed
- Graphics back-end with shader compilation to cut the first-time stutter as new effects appear, and a shader pipeline cache that is saved and restored between sessions. This was previously removed for stability on Mali devices, but has been re-added with Mali devices excluded from this feature.

## Fixed
- Black map rendering issue
- Localized (non-English) voices now play. Voice lines that previously came out silent or garbled are decoded through a dedicated path. English voices and all music and sound effects are unchanged and never take that path. Some voice lines are long and fail to decode properly - it's still a work in progress.
- (Hopefully) fixed messed up Adreno graphics for certain chipsets, and potentially the black-faces glitch too.
- Widescreen displays no longer report "your display doesn't support the selected resolution" and ultra-wide / tall screens use their true aspect with no stretching.
- A crash after roughly 15 minutes on some drivers, a crash when the app window/surface changed size, a null-dereference in game code, and audio crackle under CPU load have all been addressed.

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.30.4

Tag: `0.30.4` · Downloads: 333

# Skyrim for Android 0.30.4

APK: `Skyrim-0.30.4.apk` (arm64-v8a, Android 9+, Vulkan 1.1).
SHA-1 `f4fa3f61cc472031cc996116db26e343a947bdd6`

## New
- Disable tree animations option, under Disable shadows.
  - Writes `fUpdateBudget=0` in Skyrim.ini and `bRenderSkinnedTrees=0` in SkyrimPrefs.ini, which stops the per-frame animation on trees.
- Restyled launcher.
  - Two columns on 16:9 screens: game folder and graphics options on the left, effects, language and controls on the right. Wider screens keep two columns, capped to a readable width and centred. Screens narrower than 16:9 (4:3, square, portrait) get a single scrolling column.
  - The options list and long dropdowns such as Resolution scroll on their own, with a scroll indicator.
- The launcher now reads your real `SkyrimPrefs.ini` and `Skyrim.ini` when it opens, so every option shows what the game will actually use. Pressing Play only rewrites the settings you changed, and hand-edits to the rest are kept.
- Launcher settings save as soon as you change them, so options like Show FPS counter stick even if you leave without pressing Play.
- `dxvk.conf` is no longer overwritten at launch. The launcher only updates the three keys it manages (float emulation, present interval and the FPS cap) and leaves every other line as you wrote it.
- Optional mesh simplification, **off by default**. Put a number from 1 to 90 in `port/save/meshlod.txt` to remove that percentage of triangles from large static meshes (characters and small props are skipped). This costs CPU, so it usually makes things slower; best to be used for GPU limited devices.

## Performance
- The renderer is now based on DXVK 1.10.3 instead of 1.9.2, with all the Android-specific fixes carried over (background surface loss, window-sized swap chain, cutout/nav-bar black bar fix, persistent pipeline cache).
- Shaders always compile on background threads (`dxvk-async`). 
- Shaders no longer recompile on every launch. The driver's pipeline cache only saved when the app went to the background, and closing the app from recents raced past that save, so it loaded 0 bytes every start. It now also saves every 20 seconds when it has grown.
- Skyrim creates its D3D9 device as multithreaded, which made the renderer take a lock on every call, about 22,000 times per frame on the main thread. That lock is now off. To put it back, create an empty file `port/save/devicelock.txt`.
- Calls between game functions are direct branches instead of going through a lookup stub, which cuts overhead on roughly 38,000 calls.
- Static index buffers are reordered once, when they're loaded, for better GPU vertex-cache use.
- Unchanged transform updates are skipped.
- Audio uses OpenSL ES at 48 kHz instead of AAudio, which fixes the sound delay.

## Fixed
- Launcher options could show the wrong state, for example Depth of field unticked while it was actually on. They now read directly from the ini files.

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.30.5

Tag: `0.30.5` · Downloads: 1852

# Skyrim for Android 0.30.5

APK: `Skyrim-0.30.5.apk` (arm64-v8a, Android 9+, Vulkan 1.1).
SHA-1 `6cb3995aa8cdf36d859f0473dd116f3496c4bf9e`

## New
- The loader now decrypts the retail Steam `TESV.exe` directly on the device. You no longer need to run Steamless or supply a `TESV_unpacked.exe`. The redistributable DLLs (`d3dx9_42.dll`, `X3DAudio1_7.dll`, `binkw32.dll`) are still required beside the game for this build.

## Fixed
- Non-standard aspect ratio "failed to initialize renderer". The launcher's screen aspect wrote a resolution the renderer's adapter-mode list didn't contain. The launcher now picks that same nearest named ratio for screen, so the chosen resolution is always one the renderer offers.

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.30.6

Tag: `0.30.6` · Downloads: 10776

# Skyrim for Android 0.30.6

APK: `Skyrim-0.30.6.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

## New
- "Disable end-of-frame image space (post-processing)" option. It does the same as the TEOFIS console command at every launch. It fixes the black world map and solid-colour underwater screen, but it also turns off all end-of-frame post-processing (tonemapping, bloom, colour grading and depth of field), so the game looks more naturally lit.
- "Asynchronous rendering" option. It's off by default and when it's on, shaders compile on background threads. New effects may pop in for a frame or two instead of causing a hitch. 

## Fixed
- Shader caching is removed. The DXVK state cache rebuilt every saved pipeline on 5 extra threads at startup, which took CPU away from the game's main thread and caused crashes on Mali devices. Nothing is cached between launches now, and the game runs better overall.
- Traps triggering freezes was due to failed lookups with vertex optimization. The function has been turned off for now.
- Audio in other languages - the decoder was reading each WMA bitstream but with the wrong block-size config. Should be working now.

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.25.1

Tag: `0.25.1` · Downloads: 2418

# Skyrim for Android 0.25.1

APK: `Skyrim-0.25.apk` (arm64-v8a, Android 9+, Vulkan 1.1).
SHA-1 `888bcf7fba67834578829b7112d3fddab52b3417`.

## Crash fix (the ~15-minute crash)
- Fixed a crash caused after 10–15 minutes right after a shader-cache save.
- The shader cache no longer saves every 45 seconds during play. It now saves only when you background the app or close it, and a save can no longer run at the same time as the game building a new shader.

## Smoother loading (async shader compile)
- New scenery, effects and enemies no longer stall the frame while their shaders compile. The shaders now build on background threads, and the object appears a frame or two later instead of freezing the whole frame.

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.27.2

Tag: `0.27.2` · Downloads: 874

# Skyrim for Android 0.27.2

APK: `Skyrim-0.27.2.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

## Launcher fixes and polish
- Text and buttons are larger, in 0.27.2 everything grew another 25%. The column of options is centered on wide screens.
- The launcher's frame rate now follows the screen's refresh rate.

## Draw UI at native resolution (experimental, off by default)
<img width="960" height="540" alt="guy" src="https://github.com/user-attachments/assets/2e40c0cb-b525-4328-8318-a8becf34688f" />

A new launcher checkbox. With it on, the 3D world renders at the resolution you picked, and the menus, HUD and text render at your screen's full resolution. With it off, nothing changes from before.
  - Scaleform, the game's UI engine, is told the screen is full resolution while each menu draws, so text is rendered sharp rather than just stretched. It's set back afterwards, so touch and cursor input still line up.
- Fixes from testing earlier 0.27.1 build: the world looking pixelated is no longer an issue.
- The launcher notes that post-processing may look a little different with the option on as it's still experimental.


Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.27.3

Tag: `0.27.3` · Downloads: 1533

# Skyrim for Android 0.27.3

APK: `Skyrim-0.27.3.apk` (arm64-v8a, Android 9+, Vulkan 1.1).
SHA-1 `f43d5c418d40a4fc169f4c6f8b759682ff656e99`

## Fixes
- Aspect ratio setting restored. The picture was stretched to fill the whole screen whatever aspect you chose. The output now always matches the screen. "Draw UI at native resolution" now letterboxes the same way, with the menus drawn sharp inside the same area.
- SD cards and USB drives now show in the file browser. The Storage list asks Android directly for every mounted storage volume, so removable cards and drives appear as "SD / USB: name/" next to Internal storage. The list refreshes every couple of seconds, so a card you insert while the browser is open shows up.
- Your own SkyrimPrefs.ini edits are kept. The launcher now edits the file in place, leaving every other line, comment and the line order alone, and only writes a setting when you changed that option in the launcher, the setting is missing from the file, or you picked a different quality preset (the preset's own file is applied in full then, as before).
- Swipe-look is even on both axes. Vertical swipes are now scaled by the screen's shape (short edge ÷ long edge), so swiping the same share of the screen turns the same amount either way. The vertical-ratio and invert-Y settings still apply on top of this.

## New option
- Disable shadows, under Depth of field. It sets `fShadowDistance=0.0000`, `fInteriorShadowDistance=0.0000` and `iShadowMapResolution=0` in SkyrimPrefs.ini. Untick it and the shadow distances and resolution go back to your preset's values.

Please attach `port/log.txt` from your Skyrim folder to any bug report.



## Version 0.27.5

Tag: `0.27.5` · Downloads: 3713

# Skyrim for Android 0.27.5

APK: `Skyrim-0.27.5.apk` (arm64-v8a, Android 9+, Vulkan 1.1).
SHA-1 `543a78244eafa9881369de47aafa048158702103`

## New
- "Extra low" detail preset at the top of the Detail list.
  - Sets the options to their lowest: low textures (mip skip 2), shadows disabled, no decals, no antialiasing or anisotropic filtering, depth of field off, and the "Very short" object fade.
  - Writes your extra-low SkyrimPrefs.ini values: shorter mesh, tree, light and specular LOD distances, shorter terrain and tree draw distances, 100 particles, no skinned trees, no deferred or land shadows, and cheap water.
  - Turns grass off (`bAllowCreateGrass`, `bAllowLoadGrass`, `bDrawShaderGrass` = 0). Any other preset turns grass back on.
- "Very short" object fade (actors 2.0, items 1.0, objects 2.0). What Extra low uses and you can pick it on its own too.
- Language dropdown that sets `sLanguage` in Skyrim.ini. The options are English, French, German, Italian, Spanish, Polish, Czech, Russian and Japanese. **You must have language's files in the game directory - namely `Skyrim/Data` and subfolders.**

## Performance
- Windows thread priorities are honored. Skyrim asks for higher priority on its main and render work and lower priority on streaming, IO and background jobs. These requests used to be ignored and now map to Linux nice values (time-critical -10 … idle +15). The log shows the first 40 requests (`SetThreadPriority` lines).
- The old logic counted a core as "fast" only if it had at least 3/4 of the biggest core's capacity. On chips with one much faster prime core (Snapdragon 8 Gen 1-3 and similar), only the prime core passed. The code then decided there were "fewer than 2 fast cores", gave up, and let the main thread run on little cores too. That's why high-end phones did worse than lower- to mid- range devices.
- Skyrim's job and Havok threads poll with `Sleep(0)`, which ran as `sched_yield` and made up about a quarter of all CPU samples in a profile. To the scheduler those threads looked fully busy, so they were put on the big cores and clocked up, competing with the main thread and heating the phone. After about 32 back-to-back `Sleep(0)` calls, a worker now sleeps 50 µs instead. The main thread still yields immediately.
- Finding the real D3D9 object behind each of the game's calls took a global mutex, several times per call and thousands of times per frame but is now a lock-free lookup.

## Fixed
- Disable shadows no longer runs slower than shadows on. In 0.27.3, the option only set the shadow map size and both shadow distances to 0. Skyrim's deferred shadow pass, a full-screen pass plus a blur, still ran every frame, and a map size of 0 isn't a value the engine expects. Untick it and the preset's values come back, or the game's defaults where the preset doesn't set them. Extra low turns this option on.

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.27.6

Tag: `0.27.6` · Downloads: 4963

# Skyrim for Android 0.27.6

APK: `Skyrim-0.27.6.apk` (arm64-v8a, Android 9+, Vulkan 1.1).
SHA-1 `ea75be239908f510bd6d9be0634ea146f4ce3b8d`

This build fixes the stutter that 0.27.4 and 0.27.5 introduced on phones with several fast cores.

## Fixed
- Game threads stay on the fast cores when there are 4 or more of them. In 0.27.5, every thread except the main one was allowed onto the little cores. On chips with plenty of fast cores, Skyrim's job and Havok threads then landed on little cores, and the main thread waited on them every frame. Now:
  - With 4 or more fast cores, the game's threads stay on the fast cores, as in 0.25.1. Only threads that Skyrim itself marks as below normal priority (streaming, IO and background work) can use every core.
- Gentler back-off for spin-waiting workers. 0.27.5 made a worker sleep 50 µs after 32 back-to-back `Sleep(0)` calls. A worker now sleeps only after 256 back-to-back calls, and then for 20 µs.
- Switching away from the game could crash it while DXVK recreated the screen surface with no window. DXVK now checks whether the game window still has its Android surface and waits for it to come back instead.
- On some phones the screen surface is a different size from the window size that SDL reports, for example because of the camera cutout or the navigation-bar area. The picture was drawn at SDL's size into the larger surface, which left a black strip. The picture is now mapped onto the surface's real size.

## New
- Create an empty file `port/save/noasync.txt` in the game folder, and shaders compile during the frame instead of on a background thread. That gives constant rendering with the occasional hitch the first time each shader is seen, instead of objects popping in.

### Testing switches
These go in `port/save`. Each one is an empty file.
| File | Effect |
|---|---|
| `fastcores.txt` | Every game thread on the fast cores (as 0.25.1) |
| `allcores.txt` | Every thread on every core |
| `singlecore.txt` | Pin to one core |
| `noasync.txt` | Shaders compile in-frame (new) |

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.25

Tag: `0.25` · Downloads: 1160

# Skyrim for Android 0.25

APK: `Skyrim-0.25.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

## Display
- **New frame rate cap dropdown:** Uncapped, 30, 60 or 120 fps. It's a plain frame limiter in DXVK (`d3d9.maxFrameRate`) and not the old somewhat slow display-mode pacing.

## Touch controls (rebuilt settings)
- **Layout change**: Settings panel has been streamlined slightly.
- **Look is one dropdown:** Swipe or Right stick. The sensitivity and smoothing sliders for touch only show when Swipe is picked.
- **Gyro aim is one dropdown** (Off / Always / While touching) instead of three buttons.
- **Editing the layout:** each control has its own enable checkbox in its centre - tap to turn it on or off. Disabled controls just fade more for visibility. Drag to move, pinch to resize..

## Rendering
- **Mali GPU fix.** On GPUs without certain functions (Mali: Exynos, Dimensity, Tensor, Kirin), vertex shaders are rewritten so the geometry no longer explodes into streaks. Adreno GPUs (including the Pocket Duo Lite's 610) have the feature and never take this path, so nothing changes there. If there are other issues, see the bottom of the release notes. Special thanks to REALGHO5TLY for identifying the issue and implementing a fix.
- **Depth-of-field / NaN fix.** `d3d9.floatEmulation` is now on, which clamps the few D3D9 instructions (1/0, log(0), pow(0,0)) that produce NaNs. Those NaNs reached the HDR and blur passes (depth of field, the world map) and showed as black dots or a black map. The shaders rebuild once on the first launch after updating.
- **Widescreen fix (Enderal-style).** On a display wider than 16:9, the item, barter, container, crafting, dialogue, magic, lockpicking, stats and message menus now fit the whole screen instead of being cropped at the top and bottom (so the gold and carry-weight bar is visible).

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.22

Tag: `0.22` · Downloads: 242

# Skyrim For Android 0.22

APK: `Skyrim-0.22.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

<img width="480" height="270" alt="gamepad" src="https://github.com/user-attachments/assets/25951dd7-e567-4f3b-afd1-6c9c149bd75c" />

## New
- **Full on-screen controller.** Left stick (move) and right stick (camera), with L3/R3 buttons beside them. LB and LT are rectangular buttons in the top-left corner, with RB and RT in the top-right. Back, the keyboard button and Start are along the top centre. Touching anywhere on the left half drives the left stick and the right stick responds to touches on or near it.
- **Full file access prompt.** On Android 11 and later, the launcher asks for "All files access" on start until you grant it or tap "Not now". A button in the launcher asks again. Choosing a folder that isn't on internal storage (an SD card or USB drive) also brings up the prompt. 

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.23

Tag: `0.23` · Downloads: 3523

# Skyrim For Android 0.23

APK: `Skyrim-0.23.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

<img width="480" height="270" alt="Screenshot_20261027-115023" src="https://github.com/user-attachments/assets/00b816de-d1c0-4c8d-b7f3-bfdbbabe5f41" />

## New
- **Custom GPU drivers.** The launcher's GPU driver section installs driver zips in the format emulators use (Turnip, Mr. Purple's Adreno builds, or anything with a `meta.json`). Pick a driver or the system driver before pressing Play. The drivers are loaded with [libadrenotools](https://github.com/bylaws/libadrenotools). Should provide a fix for Mediatek/Mali users that use custom drivers.

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.24.2

Tag: `0.24.2` · Downloads: 1955

# Skyrim for Android 0.24.2

APK: `Skyrim-0.24.2.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

## New
- **New overlay.** The touch controls have been much improved thanks to REALGHO5TLY. It features customisable controls, gyro aiming, and more.
- **Audio mixer.**
  - xWMA voice and music means that all audio from the game should work now.
  - It keeps going instead of going silent for the rest of the session if Android stops taking audio for a moment (e.g. closing and re-opening app).
- **Pipeline cache.**
  - Compiled GPU pipelines are now saved and reused on the next launch.
- **Frame rate cap.** New launcher option: Off (vsync), 30, 40 or 60 fps. A cap sets the screen to a refresh rate it divides evenly. Also new: a Sustained performance mode toggle and a Show FPS counter toggle.

Please attach `port/log.txt` from your Skyrim folder to any bug report.


## Version 0.19.1

Tag: `0.19.1` · Downloads: 44

# Skyrim for Android 0.19.1

APK: `Skyrim-0.19.1.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

## New
- **Aspect ratio dropdown.** The launcher no longer takes the shape from the screen. Pick 16:9, 16:10, 4:3, 21:9 or Screen, and the Resolution list shows sizes at that aspect ratio. When it doesn't match the screen (for example 16:9 on a 20:9 phone), the game is shown centred with black bars. The touch controls are drawn inside the picture and touches are mapped to it.
- **File check.** The launcher checks the SHA-1 of `TESV.exe`, against the version the port was built from, and names any file that doesn't match. If only the Steam `TESV.exe` is there, it says to unpack it with Steamless.
- **Keyboard button.** A small button in the top-left corner opens the phone's keyboard, for the few places that need typing (character name, save names, console). It is shown even when the touch controls are off.

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.20

Tag: `0.20` · Downloads: 126

# Skyrim for Android 0.20

APK: `Skyrim-0.20.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

## Performance
- **Fast cores only.** The game's threads, and the renderer, driver and audio threads they start, now stay on the phone's fast CPU cores. Before, Android moved the main game thread onto the slow cores at times, and those frames took much longer. The log line "guest threads on the fast cores" shows which cores are used. Create `port/save/allcores.txt` to allow all cores again.
- **Fewer wake-ups.** Signalling an event, semaphore or mutex now wakes only the threads waiting on it. Before, one shared condition variable woke every waiting thread each time, and made a system call even when nobody was waiting. The game's job system signals about 100,000 times a second.
- **BSA archives are opened once.** The game opens `Skyrim - Sounds.bsa` again for every sound. Each open on Android's shared storage goes through the FUSE daemon. Now all handles share one open file.

## Known issues
- xWMA music and voices are still silent (the log now notes this once per 100 sounds).

Please attach `port/log.txt` from your Skyrim folder to any bug report.

## Version 0.21

Tag: `0.21` · Downloads: 1402

# Skyrim Android 0.21

APK: `Skyrim-0.21.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

## Changes (major performance increase)
- **Cached indirect calls.** About 99,000 call sites that go through vtables and function pointers now keep their last target in a per-site cache. On a hit, the call is one compare plus a direct call, not a hash lookup in the dispatcher.
- **Relaxed memory ordering.** In 0.17, TSO emulation made every non-stack guest load and store an `ldar`/`stlr`. They're now plain (volatile) accesses, which the CPU can reorder and pipeline freely.

## If it crashes
- Put an empty file `port/save/singlecore.txt` in the Skyrim folder. All game threads then run on one core, which is safe with any memory ordering.
- A source build with `-DLB_STRICT_ORDER=ON` brings back the 0.20 ordering.

## Version 0.17

Tag: `0.17` · Downloads: 61

# Skyrim for Android 0.17

APK: `Skyrim-0.17.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

- The game's threads run on all cores again, with x86 memory ordering kept by load-acquire/store-release.
- Fixed the call-dispatcher race that crashed multi-core builds.
- UI images (menu backgrounds, message boxes, logos, button icons) render again.
- If you see crashes, create `port/save/singlecore.txt` in your Skyrim folder and attach `port/log.txt` to your report.

Known issues: xWMA music and voices are silent; performance on an Adreno 610 is low.


## Version 0.18

Tag: `0.18` · Downloads: 1133

# Skyrim for Android 0.18

APK: `Skyrim-0.18.apk` (arm64-v8a, Android 9+, Vulkan 1.1).

## Fixed
- **Loading a save no longer crashes.** The port's Windows conversion layer only had 64 thread-local storage slots, while actual Windows has 1088. Loading a save makes the game create more per-thread pools than that. Each pool after the 64th got an invalid slot, filled up after about 10 uses, and gave the main thread a null pointer. There are now 576 slots.
- A newly allocated thread-local slot now reads as empty in every thread, as on Windows, even when an old index is reused.

## Changed
- The game sees up to 4 CPU cores instead of 1, like a normal PC. It sizes its job system from this.

## Still in 0.18 (from 0.17)
- The game's threads run on all cores, with x86 memory ordering kept by load-acquire/store-release.
- UI images (menu backgrounds, message boxes, logos, button icons) render.
- `port/save/singlecore.txt` in your Skyrim folder pins the game to one core if you want to rule out threading problems.

## Known issues
- xWMA music and voices are silent.
- Performance on an Adreno 610 is low; use the Low preset and a low resolution.

Please attach `port/log.txt` from your Skyrim folder to any bug report.

