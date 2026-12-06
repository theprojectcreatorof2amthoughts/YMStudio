# YMStudio

YMStudio is an experimental digital-audio-workstation application written in Y++.

## Language rules

**All YMStudio application code uses the current Y++ system**:
- `.ycpp` for the application entry point.
- `.hlypp` for application modules and reusable Y++ libraries.

Legacy Y_ identifiers, `writescrn`/`errstate` output, `void`, and the old Adequit `.yaq` import path are rejected by the build-time legacy check. Use `ytd::yout`/`ytd::yerr`, `funemp`, and `!#libinc` with `.hlypp` modules instead.

In a `.hlypp` file, `define` declarations may appear at file scope or inside a class. In a `.ysrpp` source file, `define` is only valid inside a `dodef` or `funemp` function.

There are no C or C++ application source files in this repository. Native platform services belong in the YPP compiler/runtime or a separate YPP platform host—not in YMStudio's application layer.

## Repository layout

- `main.ycpp` — application entry point and module loading.
- `msc/` — Music Studio Core modules.
- `CompilFileY.compy` — YComp build configuration.
- `tools/check_legacy.py` — rejects legacy syntax before compilation.

## Build

Install **YComp** and the **YPP toolchain** and make sure `ycomp`, `gy++`, and Python 3 are on your PATH.

Run the default build:

```sh
ycomp
```

The build configuration checks all application Y++ sources for banned legacy syntax before invoking `gy++`. It stages `main.ycpp` as `build/main.ysrpp` because the current `gy++` driver accepts the `.ysrpp` source extension; the application source remains `main.ycpp`.

Useful targets:

```sh
ycomp builddir
ycomp objcomp
ycomp maincomp
ycomp clr
ycomp ins
```

- `builddir` creates the build directory.
- `objcomp` runs the legacy check, stages the entry source and compiles it to `build/main.o`.
- `maincomp` links the object into `ymstudio.lef`.
- `clr` removes generated files and build markers.
- `ins` copies the executable to `/usr/local/bin/ymstudio` (edit `PREFIX` in `CompilFileY.compy` to change the destination).

## Application modules

- Project settings, tempo and time signature.
- Transport, recording state and loop range.
- Track selection and arrangement clip editing.
- Piano note and keyboard input state.
- Mixer controls and master channel.
- Instrument voice, envelope, tuning and polyphony settings.
- Reverb, delay and compressor parameter models.
- GUI view state, panel visibility, zoom, snap and command routing.
- Export configuration and application lifecycle.

## Current implementation status

This repository is an application/core foundation, **not yet a finished graphical DAW**. The GUI module currently models views, panels, dialogs, commands and layout preferences; it does not draw a native window or receive real mouse/keyboard events yet. Audio configuration and effect/instrument modules currently store settings; they do not yet produce sound or process audio. Export configuration does not yet write WAV files.

The next platform milestone is a YPP-native GUI host API (window creation, drawing primitives, text, input events and frame lifecycle). YMStudio will call that API from Y++ without adding C/C++ application code to this repository. Audio-device and DSP host APIs follow the same boundary.

## Development principles

1. Keep application behavior and project state in Y++.
2. Keep platform-specific implementation outside this repository, inside the YPP toolchain/runtime.
3. Validate every imported `.hlypp` module before release.
4. Do not describe state models as working audio, rendering or GUI features.
