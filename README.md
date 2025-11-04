# hypraod

a lightweight always-on-display (AOD) for hyprland. 

##  Table of contents
- [Installation](#installation)
  - [Prerequisites](#prerequisites)
- [Usage](#usage)

## Installation

```bash
git clone --depth 1 https://github.com/xeaft/hypraod
cd hypraod
chmod +x hypraod
```
optionally, you can make a symlink for `hypraod` somewhere in your PATH
```bash
# for example, linking to it in ~/.local/bin (if thats in your PATH)
ln -s $(pwd)/hypraod ~/.local/bin/hypraod
```

### Prerequisites
- a python interpreter in /usr/bin (python <= 3.6)
- hyprlock (does not need to be your actual system lock, or even have a config)
- brightnessctl (optional)

## Usage

```bash
./hypraod
# or if installed in PATH, just
hypraod
```
hypraod automatically stops when you press any key or move the mouse more than 5px.
