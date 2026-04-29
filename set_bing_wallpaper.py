#! /usr/bin/python3
# Author: Maximilian Muth <mail@maxi-muth.de>
# https://github.com/mammuth/bing-wallpaper
# Modified by Antoine Couprie ,antoine@couprie.dev>
# Version: 1.0
# License: GPL-2.0
# Description: Downloads the Bing picture of the Day and sets it as wallpaper (Linux / Windows).

import os, random

def join_path(*args):
    if isinstance(args[0], list):
        path_list = args[0]
    else:
        path_list = args
    val = [str(v).strip(' ') for v in path_list]
    return os.path.normpath('/'.join(val))

save_dir = '/home/ether/Pictures/BingWallpaper/'

if not os.path.exists(save_dir):
    print('Error folder does not exists:' + save_dir)
    exit()

def set_linux_wallpaper():
    import subprocess
    wallpaper = random.choice(os.listdir(save_dir))
    print('Selected wallpaper: ' + wallpaper)
    uri = 'file://' + join_path(save_dir, wallpaper)
    subprocess.run(['gsettings', 'set', 'org.gnome.desktop.background', 'picture-uri', uri])
    subprocess.run(['gsettings', 'set', 'org.gnome.desktop.background', 'picture-uri-dark', uri])
    print('Wallpaper is set.')

if __name__ == "__main__":
    set_linux_wallpaper()
