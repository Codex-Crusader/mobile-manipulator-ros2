# Setup

This guide installs Ubuntu 24.04, ROS 2 Jazzy, Gazebo Harmonic, MoveIt 2, and Nav2. Everyone in the team does it. It is issue #1.

The download is a few gigabytes. Use a good connection, and keep about 20 GB of free disk space.

## 1. Get Ubuntu 24.04

ROS 2 Jazzy runs on Ubuntu 24.04. Pick one way:

| Way | For whom | Speed of Gazebo |
|---|---|---|
| Ubuntu 24.04 installed next to Windows (dual boot) | Anyone who can do it | Best |
| WSL2 on Windows 11 | Windows users who do not want dual boot | Good enough for this project |
| distrobox with an `ubuntu:24.04` image | Linux users on another distribution | Good |

Do not use VirtualBox. Gazebo is too slow in it. If you use a Mac, use a lab PC or pair with a teammate.

### WSL2 on Windows 11

1. Open PowerShell as administrator.
2. Run this command:

   ```powershell
   wsl --install -d Ubuntu-24.04
   ```

3. Restart the computer when Windows asks.
4. Open "Ubuntu 24.04" from the Start menu. Make a user name and a password.

All the next commands go in the Ubuntu terminal.

## 2. Install ROS 2 Jazzy

These steps come from the [official install page](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html). If a command fails, use that page.

```bash
sudo apt update && sudo apt install -y locales software-properties-common curl
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
sudo add-apt-repository -y universe

export ROS_APT_SOURCE_VERSION=$(curl -s https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | grep -F "tag_name" | awk -F\" '{print $4}')
curl -L -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.$(. /etc/os-release && echo ${UBUNTU_CODENAME:-${VERSION_CODENAME}})_all.deb"
sudo dpkg -i /tmp/ros2-apt-source.deb

sudo apt update && sudo apt upgrade -y
sudo apt install -y ros-jazzy-desktop ros-dev-tools
```

## 3. Install the project packages

This one command installs Gazebo Harmonic and every ROS package that the project uses:

```bash
sudo apt install -y \
  ros-jazzy-ros-gz \
  ros-jazzy-gz-ros2-control \
  ros-jazzy-ros2-control ros-jazzy-ros2-controllers \
  ros-jazzy-xacro ros-jazzy-joint-state-publisher-gui \
  ros-jazzy-moveit ros-jazzy-moveit-py \
  ros-jazzy-navigation2 ros-jazzy-nav2-bringup ros-jazzy-slam-toolbox \
  ros-jazzy-teleop-twist-keyboard \
  ros-jazzy-cv-bridge python3-opencv \
  git gh
```

## 4. Load ROS in every terminal

Run these two lines once. They add ROS to every new terminal:

```bash
echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
echo "export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST" >> ~/.bashrc
```

Close the terminal and open a new one.

The second line keeps your ROS messages on your own computer. Without it, on the college WiFi, you can see the topics of other teams, and they can see yours.

## 5. Test the install

Do the three tests. Each test must work before you go on.

1. Talker and listener. In one terminal, run `ros2 run demo_nodes_cpp talker`. In a second terminal, run `ros2 run demo_nodes_py listener`. The listener prints "I heard: Hello World". Stop both with Ctrl+C.
2. Gazebo. Run this command:

   ```bash
   ros2 launch ros_gz_sim gz_sim.launch.py gz_args:="shapes.sdf -r"
   ```

   A Gazebo window opens with a box, a sphere, and a cylinder.
3. MoveIt. Run `ros2 launch moveit_setup_assistant setup_assistant.launch.py`. The Setup Assistant window opens. Close it.

## 6. Get the repository

1. Log in to GitHub from the terminal. Run `gh auth login`, pick GitHub.com, HTTPS, and log in with a web browser.
2. Tell git who you are. Use the email of your GitHub account:

   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   ```

3. Get the code:

   ```bash
   gh repo clone Codex-Crusader/mobile-manipulator-ros2 ~/mobile-manipulator-ros2
   ```

After issue #2 is done, you build the workspace like this:

```bash
cd ~/mobile-manipulator-ros2
colcon build --symlink-install
source install/setup.bash
```

## 7. Tell the team

Go to issue #1. Post a screenshot of the Gazebo window from test 2, and tick the box for your role.

## Troubleshooting

| Problem | What to do |
|---|---|
| `ros2: command not found` | Open a new terminal. If it still fails, do step 4 again. |
| The Gazebo window is black, or Gazebo closes at once (WSL2) | Run `export LIBGL_ALWAYS_SOFTWARE=1` and try again. If that works, add the line to `~/.bashrc`. |
| Gazebo is very slow (WSL2) | Run `wsl --update` in PowerShell. Update the graphics driver in Windows. Close other programs. |
| `apt` cannot find a `ros-jazzy-...` package | Check that `lsb_release -a` says Ubuntu 24.04. Do step 2 again. |
| The listener prints nothing | Check that both terminals have `ROS_AUTOMATIC_DISCOVERY_RANGE` set the same way: run `printenv ROS_AUTOMATIC_DISCOVERY_RANGE` in each. |

If you are stuck for more than an hour, write in issue #1 what you ran and the full error message.
