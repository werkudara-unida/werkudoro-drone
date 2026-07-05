# Installation

## Prerequisites

- Arch Linux (or Ubuntu 24.04 via Distrobox)
- Docker or Podman (for Distrobox)
- Git
- 8GB+ RAM recommended
- GPU with OpenGL 3.3+ support

## Option A: Distrobox (Recommended for Arch)

```bash
# Install Distrobox
sudo pacman -S distrobox

# Create Ubuntu container
distrobox create --name drone --image ubuntu:24.04
distrobox enter drone

# Inside container: install ROS 2 Jazzy
sudo apt update
sudo apt install -y ros-jazzy-desktop

# Install Gazebo Harmonic
sudo apt install -y gz-harmonic

# Install ROS-Gazebo bridge
sudo apt install -y ros-jazzy-ros-gz

# Install build tools
sudo apt install -y python3-colcon-common-extensions xacro

# Install Python deps
pip install numpy scipy

# Source ROS 2
echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

## Option B: Native Arch (AUR)

```bash
# Install from AUR (may have issues)
yay -S ros2-jazzy
yay -S gz-harmonic
```

## Option C: Ubuntu 24.04 Native

```bash
sudo apt install -y ros-jazzy-desktop gz-harmonic ros-jazzy-ros-gz
sudo apt install -y python3-colcon-common-extensions xacro
```

## Mac Setup (Code Editor Only)

1. Install [VS Code](https://code.visualstudio.com/)
2. Install extensions:
   - `ms-vscode-remote.remote-ssh` (Remote SSH)
   - `ms-python.python` (Python)
   - `ms-vscode.cpptools` (C/C++)
   - `ms-vscode.cmake-tools` (CMake)
3. Connect to Arch via SSH

## Verify Installation

```bash
# Check ROS 2
ros2 --version

# Check Gazebo
gz sim --version

# Check colcon
colcon --version

# Check xacro
xacro --version
```

## Next Steps

- [Quick Start](quick-start.md)
- [Workspace Setup](workspace-setup.md)
