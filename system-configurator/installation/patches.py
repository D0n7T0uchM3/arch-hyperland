import os

from installation.installation_tools import Executer
from logger import Logger, LoggerStatus

logger = Logger()

class PatchSystemBugs:
    @staticmethod
    def enable_all_patches():
        """
        Apply all system patches and fixes.
        """
        PatchSystemBugs.__fix_xterm_error_in_thunar()
        PatchSystemBugs.__make_zsh_the_default()
        PatchSystemBugs.__assign_permissions_to_configs()
        PatchSystemBugs.__yazi_set_catppuccin_theme()
        PatchSystemBugs.__configure_hyprland_environment()

    @staticmethod
    def __fix_xterm_error_in_thunar():
        """
        Fixes the xterm error in Thunar by symlinking Alacritty to xterm.
        """
        command = ["sudo", "ln", "-sf", "/usr/bin/alacritty", "/usr/bin/xterm"]
        Executer.execute_command(command, "Fixing xterm error in Thunar")

    @staticmethod
    def __make_zsh_the_default():
        """
        Sets zsh as the default shell for the user.
        """
        command = ["chsh", "-s", "/usr/bin/zsh"]
        Executer.execute_command(command, "Setting zsh as the default shell")

    @staticmethod
    def __assign_permissions_to_configs():
        """
        Recursively assigns permissions (700) to all files in ~/.config.
        Uses bash -c so ~ and * are expanded by the shell.
        """
        command = ["bash", "-c", "sudo chmod -R 700 ~/.config/*"]
        Executer.execute_command(command, "Assigning permissions to config files")

    @staticmethod
    def __yazi_set_catppuccin_theme():
        """
        Sets yazi catppuccin macchiato theme via the ya plugin manager.
        """
        command = ["ya", "pack", "-a", "yazi-rs/flavors:catppuccin-macchiato"]
        Executer.execute_command(command, "Changing yazi theme")

    @staticmethod
    def __configure_hyprland_environment():
        """
        Enables XDG portal systemd user units so they persist across reboots.
        Note: portals require an active user session — Hyprland triggers them
        automatically on login via systemd user targets, so this just ensures
        they are enabled for the current user.
        Uses loginctl to run systemctl --user in the correct user context.
        """
        user = os.environ.get("SUDO_USER") or os.environ.get("USER") or ""
        if not user:
            logger.add_record("Could not determine user for XDG portal setup — run manually after login.", status=LoggerStatus.ERROR)
            return

        for unit in ["xdg-desktop-portal-hyprland", "xdg-desktop-portal-gtk"]:
            Executer.execute_command(
                ["sudo", "-u", user, "systemctl", "--user", "enable", unit],
                f"Enabling {unit} for user {user}"
            )
