# Prism 4K for Omarchy

Prism pairs [GNOME Prism’s](https://github.com/zachfeldman/gnome-prism) black canvas, lavender borders and orange highlights with pale terminal text. Errors use coral so they stand out from orange focus indicators.

![Prism 4K with Foot, Fastfetch and btop](preview.png)

## Install on Omarchy 4.6

Omarchy uses the repository name to list Prism as **Obsidian** in the theme picker. The installer replaces any existing folder at `~/.config/omarchy/themes/obsidian`, so back up any customizations there first.

```bash
omarchy-theme-install https://github.com/Paldumais/omarchy-obsidian-theme.git
```

To reapply the theme later, run `omarchy-theme-set obsidian`. To switch back, choose your previous theme in Omarchy’s theme picker.

## Wallpapers

Both PNGs are 3840 × 2160. [Facets](backgrounds/00-facets.png) is the default on a clean install. [Umbra](backgrounds/01-umbra.png) is an eclipse. Omarchy can remember the last background used or cycle when you reapply Prism. Switch between them with `omarchy-theme-bg-next`. The theme leaves your monitor resolution and scale alone.

## Apps

- Foot is Omarchy 4.6’s default terminal. It uses the same ANSI colors as Ghostty, Kitty and Alacritty. Omarchy generates each config from colors.toml and uses white for the cursor.
- The Starship prompt inherits terminal colors. To see the optional Fastfetch card in a terminal at least 80 columns wide, run `fastfetch -c "$HOME/.config/omarchy/themes/obsidian/prism.jsonc"`. It reads live system information and leaves your Fastfetch settings alone.
- Run `btop` to see the system monitor palette. If you changed its theme manually, choose `current` in btop settings.
- Omarchy generates the Hyprland border colors, Neovim Aether palette, Helix, tmux integration and other supported app colors through its normal theme system. Shell overrides style the bar, controls, launcher, menu, popups, notifications and lock screen. Existing custom app settings may take precedence.

## Preview and verification

The preview is a real 4K capture of Foot, Starship, Fastfetch and btop on a headless Sway display at 2× scale. It uses JetBrainsMono Nerd Font at 12 pt, two arranged windows and btop’s CPU view. Window placement, font size and the monitor layout are for the preview only.

Checked with the official Omarchy 4.6.0, 4.6.1 and 4.6.2 headless theme switchers. The full Omarchy Shell and Hyprland session were not run. Later releases may change the supported keys.
