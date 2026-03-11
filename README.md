# Arch Hyprland

![Demo Screenshot](./screenshots/screenshot1.png)
![Demo Screenshot](./screenshots/screenshot2.png)

Personalized Arch Linux setup with Hyprland — a dynamic tiling Wayland compositor. Catppuccin Macchiato theme throughout, 3-monitor support, fully automated installer.

---

## Stack

| Category | Tool |
|---|---|
| Compositor | Hyprland |
| Bar | Waybar (3-monitor) |
| Launcher | Wofi |
| Terminal | Alacritty + Zsh |
| Notifications | Dunst |
| Power menu | Wlogout |
| Lock screen | Hyprlock |
| Idle daemon | Hypridle |
| Wallpaper | Hyprpaper |
| File manager | Thunar |
| Theme | Catppuccin Macchiato |
| Icons | Papirus-Dark |
| Cursor | catppuccin-macchiato-dark-cursors |
| Font | CaskaydiaMono Nerd Font |
| WiFi | impala |
| Bluetooth | bluetui |
| Docker | lazydocker |
| Files (TUI) | yazi |

---

## Installation

**Requirements:** Fresh Arch Linux install with internet access. Run as a regular user (sudo access required).

### 1. Clone the repository

```bash
git clone https://github.com/D0n7T0uchM3/arch-hyperland.git
cd arch-hyperland
```

### 2. Run the installer

```bash
python3 system-configurator/main.py
```

### 3. Answer the 4 prompts

| Prompt | Recommended | What it does |
|---|---|---|
| Install dotfiles? | `y` | Copies all configs, scripts, wallpapers to `~` |
| Update Arch DB? | `y` | Runs `pacman -Sy` |
| Install Hyprland dependencies? | `y` | Installs all packages + AUR via yay |
| Install NVIDIA & Intel drivers? | `y` / `n` | Configures NVIDIA DRM, multilib, GRUB |

### 4. Reboot and select Hyprland in SDDM

```bash
reboot
```

### 5. After first login — apply GTK4 theme

Run once after Hyprland starts:

```bash
nwg-look
```

Apply and close. This writes the GTK4 gsettings that require a live display session.

---

## Monitors

To change monitors edit the `monitor =` and `workspace =` lines in `.config/hypr/hyprland.conf`.

---

## Keybindings

| Key | Action |
|---|---|
| `Super + Return` | Terminal (Alacritty) |
| `Ctrl + Space` | App launcher (Wofi) |
| `Super + Q` | Close window |
| `Super + T` | File manager (Thunar) |
| `Super + X` | Power menu (Wlogout) |
| `Super + P` | Audio (Pavucontrol) |
| `Super + I` | WiFi (impala) |
| `Super + B` | Bluetooth (bluetui) |
| `Super + Y` | Files (yazi) |
| `Super + D` | Docker (lazydocker) |
| `Super + W` | Random wallpaper |
| `Super + Ctrl + L` | Lock screen |
| `Super + V` | Clipboard history |
| `Super + 1–9` | Switch workspace |
| `Super + Left / Right` | Previous / next workspace |
| `Super + Ctrl + 1–9` | Move window to workspace |
| `Super + H/J/K/L` | Focus window |
| `Super + Alt + H/J/K/L` | Swap window |
| `Super + Alt + F` | Fullscreen |
| `Super + Alt + T` | Toggle floating |
| `Super + Ctrl + H/J/K/L` | Expand window |
| `Super + Ctrl + Shift + H/J/K/L` | Shrink window |
| `Super + Shift + 3` | Screenshot — full output |
| `Super + Shift + 4` | Screenshot — region select |
| `Super + Tab` | Last focused window |
| `Super + R` | Reload Hyprland config |
| `Super + Ctrl + Shift + Q` | Quit Hyprland |
| `Super + Space` | Toggle keyboard layout (EN / RU) |

