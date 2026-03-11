#!/bin/bash

clear

# Define color codes
orange_color="\033[1;33m"  # Orange
purple_color="\033[1;35m"  # Purple
default="\033[1;0m"        # Reset to default

# Function to print colored text
print_colored_text() {
    printf "$1$2$default\n"
}

# Arch Hyprland banner
print_colored_text "$purple_color" "    _             _       _   _                 _                 _ "
print_colored_text "$purple_color" "   / \   _ __ ___| |__   | | | |_   _ _ __  _ __| | __ _ _ __   __| |"
print_colored_text "$purple_color" "  / _ \ | '__/ __| '_ \  | |_| | | | | '_ \| '__| |/ _\` | '_ \ / _\` |"
print_colored_text "$purple_color" " / ___ \| | | (__| | | | |  _  | |_| | |_) | |  | | (_| | | | | (_| |"
print_colored_text "$purple_color" "/_/   \_\_|  \___|_| |_| |_| |_|\__, | .__/|_|  |_|\__,_|_| |_|\__,_|"
print_colored_text "$purple_color" "                                  |___/|_|                             "

# Use orange for version and social links
print_colored_text "$orange_color" "Version: 2.0"
