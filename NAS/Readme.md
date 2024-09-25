# Synology NAS Project

This project demonstrates how to use a Synology NAS for storage solutions, particularly for managing and storing Kafka logs. 

## Table of Contents

- [Introduction](#introduction)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## Introduction

Synology NAS provides a versatile storage solution that can be utilized for various applications, including data storage, backup, and media streaming. In this project, we will focus on using Synology NAS as an external storage for Kafka logs, ensuring efficient data management and accessibility.

## Prerequisites

- A Synology NAS device with DSM installed.
- Access to the Synology DSM interface.
- Basic knowledge of Kafka and Docker,linux 

## Installation

1. **Set Up Your NAS**: 
   - Ensure your Synology NAS is powered on and connected to the network.
   - Create a shared folder (e.g., `kafka_logs`) on your NAS for storing logs.

2. **Enable SMB/CIFS**:
   - Go to **Control Panel** > **File Services**.
   - Ensure SMB is enabled for file sharing.

3. **Mount the NAS Shared Folder**:
   - Use the following command to mount the shared folder on your local machine:
   ```bash
   sudo mount -t cifs -o username=abc,password='123',uid=$(id -u),gid=$(id -g) //Your_Nas_IP/kafka_logs ~/folder_name


# Synology NAS Auto-Mount Setup

This guide explains how to automatically mount a Synology NAS shared folder to your Linux system at boot using the CIFS (SMB) protocol.

## Prerequisites

Before proceeding, ensure that:
- You have **root** or **sudo** access to your Linux system.
- You know the **IP address** of your Synology NAS.
- The **shared folder** on the NAS is properly configured and accessible.
- You have the **username** and **password** for accessing the NAS shared folder.

## Steps

### 1. Switch to Root User

First, switch to the root user to create the necessary configuration files:

```bash
sudo su
```

### 2. Create the Credentials File

To securely store the NAS login credentials, create a hidden file:

```bash
touch /root/.smbNasStorage
nano /root/.smbNasStorage
```

In the file, add the following (replace with your actual username and password):

```ini
username=kafka_admin
password=********  # Replace with your actual password
```

After saving the file, set its permissions to ensure only the root user can access it:

```bash
chmod 700 /root/.smbNasStorage
```

### 3. Create the Local Mount Point

Now, create the local directory where the NAS share will be mounted:

```bash
mkdir -p /home/user/NasStorage
```

### 4. Edit `/etc/fstab` for Auto-Mounting

To ensure the NAS share mounts automatically at boot, edit the `/etc/fstab` file:

```bash
sudo vim /etc/fstab
```

Add the following line at the end of the file:

```bash
//10.42.0.59/Gurpreet /home/user/NasStorage cifs credentials=/root/.smbNasStorage,uid=1000,gid=1000,rw 0 0
```

- `//10.42.0.59/Gurpreet`: NAS IP address and shared folder.
- `/home/user/NasStorage`: Local mount point.
- `cifs`: Specifies the SMB/CIFS protocol.
- `credentials=/root/.smbNasStorage`: Location of the credentials file.
- `uid=1000,gid=1000`: Assigns the mounted folder ownership to the user.
- `rw`: Read and write access to the mounted share.

### 5. Mount the NAS Share

Once you've added the configuration to `/etc/fstab`, mount the share with the following command:

```bash
sudo mount -a
```

To verify the mount, check the list of mounted filesystems:

```bash
df -h
```

You should see the NAS share mounted at `/home/user/NasStorage`.

### 6. Reboot to Test Auto-Mount

Reboot your system to confirm that the NAS share automatically mounts at boot:

```bash
sudo reboot
```

After rebooting, verify the mount again:

```bash
df -h
```

## Summary

- **NAS IP**: `10.42.0.59`
- **NAS Share**: `Gurpreet`
- **Local Mount Point**: `/home/user/NasStorage`
- **Credentials File**: `/root/.smbNasStorage`
- **fstab Entry**:
  ```bash
  //10.42.0.59/Gurpreet /home/user/NasStorage cifs credentials=/root/.smbNasStorage,uid=1000,gid=1000,rw 0 0
  ```
## watch this video
https://www.youtube.com/watch?v=RIS482WvbM4
