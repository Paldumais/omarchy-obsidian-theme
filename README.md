# Prism 4K for Omarchy

Prism uses [GNOME Prism’s](https://github.com/zachfeldman/gnome-prism) black canvas, lavender borders and orange highlights. Dark violet panels separate toolbars from content. Selected text stays white on plum, with an 11:1 contrast ratio.

## Desktop previews

These 4K mockups use Prism’s wallpaper, fonts and themed icons. Open any image for the full 3840 × 2160 view.

![Folio floating beside the glass prism wallpaper with the dock visible](.github/previews/Prism-files.png)

| Tiled workspace | Clean desktop |
| --- | --- |
| ![Obsidian on the left with Folio and Foot tiled on the right](.github/previews/Prism-work.png) | ![Facets wallpaper with the Omarchy bar and themed dock icons](.github/previews/Prism-desktop.png) |

## Install on Omarchy 4.6

Omarchy derives the picker name **Obsidian** from this repository’s URL. The installer replaces any existing `~/.config/omarchy/themes/obsidian` directory. If you already installed this repository, use the update instructions below.

```bash
omarchy-theme-install https://github.com/Paldumais/omarchy-obsidian-theme.git
```

### Update an existing installation

```bash
git -C "$HOME/.config/omarchy/themes/obsidian" pull --ff-only &&
  omarchy-theme-set obsidian
```

If Obsidian is already active, you can replace the second command with `omarchy-theme-refresh` to keep your current background. To switch back, select your previous theme with `Super + Ctrl + T`.

## App coverage

Omarchy reads [colors.toml](colors.toml) and generates app settings on the installed system. Apps choose which colors they use. Personal themes, extensions and settings may take precedence.

| Area | What follows Prism |
| --- | --- |
| Omarchy Shell and Hyprland | Window borders, bar, controls, menus, launcher, notifications, tooltips, OSD, authentication dialogs, wallpaper picker, lock screen and screen-share picker |
| App icons | Papercraft and Arcade use the lavender gradient and orange details. The Original icon set keeps the original artwork. |
| Files and desktop tools | Folio, Plain, Omawrite, Omacalc, Disktree, Hype, Gliff, Omaview, Omasnap, Fantasi and Flowtunes read the desktop palette or a subset of it. Omacut, Signed and Monologue primarily use the accent. |
| Terminals | Foot, Ghostty, Alacritty and Kitty get the same 16 ANSI colors, white cursor and plum selections. |
| Terminal apps | Starship, bat, LazyGit, CLIamp, Fastfetch and Herdr can use terminal colors. Keep CLIamp on its default terminal theme. tmux and Gum use Omarchy’s environment settings. In btop, select `current` if you changed its theme. |
| Editors | Neovim uses the generated Aether palette. Omarchy also generates Helix and VS Code colors. For Obsidian vaults, see below. |
| Browser and web apps | Chrome and compatible Chromium browsers use a dark violet frame through Omarchy’s browser policy. Each site controls its own page colors. |
| Input and hardware | Fcitx 5 candidate and menu colors, supported keyboard backlights, boot and login accents where Omarchy permits them |
| AI tools | Omarchy generates colors for Pi, Claude Code, Hermes, T3 Code and Herdr. An app may require its Omarchy theme to be selected. |
| Qt and GTK | Qt apps using qtengine get the palette. GTK receives the system dark preference. Optional GTK colors are available below. |

An application with an independent renderer or fixed design can keep its own controls. Use the system or dark setting where available in apps such as LibreOffice and LocalSend. Documents, media, websites, and app-specific previews such as Aether’s theme editor keep their own content colors.

### Obsidian notes

In each vault, open **Settings → Appearance → Themes** and select **Omarchy**. If the vault is new, run `omarchy-theme-refresh` first. Omarchy copies [obsidian.css](obsidian.css) to each registered vault’s Omarchy theme folder. Prism styles headings, links, tags, code, sidebars, selections and the graph.

### Optional GTK 3 and GTK 4 colors

For apps such as Disks, Pinta and Papers, you can opt in to Prism widget colors. Results depend on which GTK widgets the app uses. The GTK 4 stylesheet uses GTK 4.16+ variables. Sandboxed apps may ignore user CSS.

After applying Prism, review the [helper](.extras/gtk.py) and run it as your user. It adds one import to each GTK user stylesheet and two empty fallback templates in `~/.config/omarchy/themed/`. Existing CSS stays in place. The helper skips installation if a target file is a symlink. It runs only when you invoke it.

```bash
python3 ~/.config/omarchy/themes/obsidian/.extras/gtk.py enable
```

Restart open GTK apps after enabling, disabling or changing themes. Omarchy supplies empty stylesheets on other themes. To remove the imports and fallback templates, run this before deleting the theme folder.

```bash
python3 ~/.config/omarchy/themes/obsidian/.extras/gtk.py disable
```

### Optional Fastfetch card

Run in a terminal at least 80 columns wide. This leaves your normal Fastfetch config intact.

```bash
fastfetch -c ~/.config/omarchy/themes/obsidian/prism.jsonc
```

## Wallpapers

[Facets](backgrounds/00-facets.png) and [Umbra](backgrounds/01-umbra.png) are 3840 × 2160 PNGs. Cycle with `omarchy-theme-bg-next`. The theme leaves your monitor resolution and scale alone.

## Terminal capture

![Prism 4K with Foot, Fastfetch and btop](preview.png)

This 4K screenshot shows Foot, Starship, Fastfetch and btop on a headless Sway display at 2× scale with JetBrainsMono Nerd Font at 12 pt. The theme leaves window layout and font size to the user.

## Verification

Tested the official Omarchy 4.6.0, 4.6.1 and 4.6.2 theme switchers in isolated home directories. Checks covered all 23 template outputs, four terminal palettes, Foot configuration loading, both themed icon sets, tmux, Qt colors, Obsidian vault sync, Pi, Herdr, Claude Code, T3 Code, Fcitx and GTK stylesheet parsing and removal. The theme uses [Omarchy’s supported theme format](https://github.com/basecamp/omarchy/blob/v4.6.2/manual/43-making-your-own-theme.md).

Testing did not include a full Hyprland desktop, every application UI, hardware lighting or a reboot.
