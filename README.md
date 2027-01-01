<p align="center">
  <img src="assets/readme/banner.webp" width="100%" alt="Material 3 components on zrowui. A lamp with a switch and a slider, and a song with a wavy progress line, in the dark and the light theme.">
</p>

<p align="center">
  Material 3 components for native apps, written in <a href="https://github.com/anomalyco/blood">Blood</a> and drawn on the GPU by <a href="https://ui.zrow.dev">zrowui</a>.<br>
  38 of them, with the shapes, the colours and the motion of Material Components for Android.
</p>

<p align="center">
  <a href="https://ui.zrow.dev/material/"><b>Try all of them in the browser</b></a> &nbsp;·&nbsp;
  <a href="#get-started"><b>Get started</b></a> &nbsp;·&nbsp;
  <a href="#components"><b>Components</b></a> &nbsp;·&nbsp;
  <a href="https://ui.zrow.dev/docs/"><b>Docs of zrowui</b></a>
</p>

## Get started

You need Blood 0.0.29 in `PATH`. In the `app` folder of a project made with `zrowui new`:

```sh
blood pkg add github:StringNick/zrowui-material@latest --name zrowui_material --path pkg/material --caps Clock,Env,Fs,Scheduler,Stdio --allow-ffi
blood pkg lock
```

`latest` is the newest release, built with the newest zrowui. `package.lock` keeps your commit until you run `blood pkg update`.

Blood wants one name for one package, so your app has to say `latest` for `zrowui_ui` too. If it names a version, take the pair that belongs together:

| zrowui-material | zrowui | Blood |
|---|---|---|
| `main` (`@latest`) | `v0.4.2` | 0.0.29 |
| `v0.1.2` | `v0.3.0` | 0.0.26 |
| `v0.1.1` | `v0.2.4` | 0.0.25 |

## A whole app

This is [`app/hello`](app/hello/main.blood). A component is a function: it takes the theme, what to show, and the message to send.

```blood
namespace zrowui_material_hello

pub struct Water { pub glasses: u32 }

pub enum Msg { Drink, Reset }

pub fn update(mut s: Water, move msg: Msg) {
    match msg {
        .Drink => s.glasses = std.num.min(s.glasses + 1u32, 8u32)
        .Reset => s.glasses = 0u32
    }
}

pub fn view(s: Water) -> zrowui_ui.View<Msg> {
    let th = zrowui_material.MaterialTheme.dark()
    let part = s.glasses.to_f32() / 8.0f32
    let wavy = zrowui_material.ProgressIndicatorProps.new().with_label("Water today").with_value(part)
        .with_linear_width(280.0f32).with_wave(3.0f32, 40.0f32, 40.0f32)
    let drink = zrowui_material.ButtonProps.new("Drink a glass").with_test_id("drink").with_disabled(s.glasses == 8u32)
    let reset = zrowui_material.ButtonProps.new("Start again").with_test_id("reset").with_variant(.Text)
    zrowui_ui.col<Msg>(
        zrowui_ui.Style.new().flex_grow(1.0f32).gap(24.0f32).align_items(.Center).justify_content(.Center).background_color(th.colors.surface),
        [
            zrowui_material.m3_text<Msg>(th, "${s.glasses} of 8 glasses", .HeadlineMedium, th.colors.on_surface),
            zrowui_material.linear_progress_indicator<Msg>(th, wavy, zrowui_material.ProgressState.determinate(part)),
            zrowui_ui.row<Msg>(zrowui_ui.Style.new().gap(8.0f32), [
                zrowui_material.material_button<Msg>(th, reset, .None, .Reset),
                zrowui_material.material_button<Msg>(th, drink, .None, .Drink),
            ]),
        ],
    )
}

pub fn main() -> u8 {
    provide { zrowui_ui.Native, std.sys.Host } {
        let window = zrowui_ui.AppConfig.default_with("Water", 480u32, 320u32).with_ui_font_in("Roboto", ["fonts"])
        zrowui_ui.run<Water, Msg>(window, Water { glasses: 3u32 }, view, update).to_u8()
    }
}
```

```sh
blood run app/hello
```

## What is in it

<table>
  <tr>
    <td width="50%" valign="top"><img src="assets/readme/actions.webp" width="100%" alt="A button group whose buttons press each other aside, a split button with a menu, and a floating button that opens a menu."><br><b>Buttons that react to each other</b><br>Groups, split buttons, floating buttons and their menus.</td>
    <td width="50%" valign="top"><img src="assets/readme/range.webp" width="100%" alt="Sliders are dragged, a wavy progress line grows, and the loading indicator changes its shape."><br><b>Wavy progress, sliders, shapes that morph</b><br>One handle or two, steps, any direction.</td>
  </tr>
  <tr>
    <td valign="top"><img src="assets/readme/pickers.webp" width="100%" alt="The hand of a clock is dragged, then a day is picked in a calendar."><br><b>Date and time</b><br>A dial or typed numbers, 12 and 24 hours, one day or a range.</td>
    <td valign="top"><img src="assets/readme/navigation.webp" width="100%" alt="The mark of the tabs glides to another tab, a rail opens, a drawer shows folders."><br><b>Navigation for every width</b><br>Tabs, bar, rail and drawer.</td>
  </tr>
  <tr>
    <td valign="top"><img src="assets/readme/surfaces.webp" width="100%" alt="A carousel turns, a sheet is pulled down, a dialog asks a question."><br><b>Sheets, dialogs, carousels</b><br>They follow the hand and close by themselves.</td>
    <td valign="top"><img src="assets/readme/themes.webp" width="100%" alt="The same buttons in the light and the dark theme, with high contrast, from right to left, and with larger text."><br><b>One theme for all</b><br>Light and dark, three contrasts, right to left, text up to twice as large.</td>
  </tr>
</table>

## Components

| | |
|---|---|
| **Actions** | Buttons, icon buttons, button groups, split buttons, segmented buttons, floating buttons, extended floating buttons, menu of a floating button, toolbars |
| **Selection and input** | Checkboxes, chips, date pickers, menus, radio buttons, sliders, switches, time pickers, text fields, search |
| **Navigation** | App bar, bottom app bar, navigation bar, navigation drawer, navigation rail, tabs |
| **Containment** | Cards, carousel, dialogs, bottom sheets, side sheets, dividers, lists |
| **Feedback** | Badges, loading indicator, progress indicators, snackbars, tooltips |
| **Text** | The type scale, plain and emphasized |

The gallery shows each of them with its options and its API.

## The gallery

```sh
blood run app/material_gallery
```

<kbd>⌘K</kbd> or <kbd>Ctrl</kbd>+<kbd>K</kbd> searches it. The same views run in the browser at [ui.zrow.dev/material](https://ui.zrow.dev/material/).

It can also check itself without a window. The first command draws every demo and looks for text that cannot be read, controls without a name and things that overlap. The second makes pictures of all screens.

```sh
blood build app/material_gallery -o target/material_gallery
target/material_gallery --headless --all-audit
target/material_gallery --look --shots shots --dark --phone
```

## What is where

| | |
|---|---|
| `pkg/material` | The components, `zrowui_material` |
| `pkg/material_gallery_views` | The demos, shared by the window and the browser |
| `app/hello` | The smallest app |
| `app/material_gallery` | The gallery in a window |
| `app/material_web` | The gallery for the browser |
| `app/material_bench` | What a frame of it costs, with `zrowui_measure` |
| `app/material_film` | Plays the demos for the pictures above |

<details>
<summary><b>Work on it</b></summary>

<br>

```sh
blood test pkg/material pkg/material_gallery_views
python3 tools/gen_api.py              # after a change of a public type or function: the API the gallery shows
python3 tools/engine_version.py latest  # another version of zrowui in all manifests, then `blood pkg lock`
tools/readme_media.sh                 # the pictures of this page
```

The gallery for the browser:

```sh
blood build app/material_web --target wasm32-unknown-unknown --emit cdylib --opt z -o target/zrowui_material.wasm
```

</details>

## Licence

[Apache 2.0](LICENSE), Copyright 2026 Nikita Orlov.

The colours, sizes, shapes and motion come from [Material Components for Android](https://github.com/material-components/material-components-android) and [AndroidX](https://github.com/androidx/androidx) by The Android Open Source Project, Apache 2.0 as well. [`NOTICE`](NOTICE) says which files. Roboto is under the SIL Open Font License, see [`fonts/OFL.txt`](fonts/OFL.txt). This is not a product of Google.
