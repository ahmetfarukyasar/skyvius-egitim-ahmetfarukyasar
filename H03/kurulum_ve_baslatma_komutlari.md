1.  `mkdir ~/distrobox-homes/ubuntu`

2.  `distrobox create --name ubuntu --image ubuntu:22.04 --home ~/distrobox-homes/ubuntu --nvidia`

3.  `distrobox enter ubuntu && cd ~`

4.  `sudo apt update && sudo apt upgrade`

5.  `sudo apt-get update`  
    `sudo apt-get install curl lsb-release gnupg`

6.  `sudo curl https://packages.osrfoundation.org/gazebo.gpg --output /usr/share/keyrings/pkgs-osrf-archive-keyring.gpg`

    `echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/pkgs-osrf-archive-keyring.gpg] https://packages.osrfoundation.org/gazebo/ubuntu-stable $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/gazebo-stable.list > /dev/null`  

    `sudo apt-get update`  

    `sudo apt-get install gz-harmonic`

7.  `git clone https://github.com/PX4/PX4-Autopilot.git --recursive`

8.  `bash ./PX4-Autopilot/Tools/setup/ubuntu.sh`

9.  `cd /PX4-Autopilot && make px4_sitl gz_x500`