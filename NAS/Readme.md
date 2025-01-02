# the correct way to Mount a Synology NAS Shared Folder on Linux

This guide explains how to mount a shared folder from a Synology NAS on a Linux system using the CIFS protocol.

---

## Prerequisites
1. **Linux Machine**: Ensure your Linux machine has `cifs-utils` installed. Use the following command to install it:
   ```bash
   sudo apt update
   sudo apt install cifs-utils

NAS Credentials:

    Username: kafka-mount-user
    Password: Kafka@2024!Mount
    NAS IP Address: 10.42.0.59
    Shared Folder: pipelinedata

mkdir -p ~/NasStorage

below is the screnshot of CMD that worked for me
![Screenshot from 2024-12-06 23-07-38](https://github.com/user-attachments/assets/c4a3649f-91a2-42d9-8398-6d72e8d3b6c6)

## use this cmd run and mount
```bash 
sudo mount.cifs //10.42.0.59/pipelinedata ~/NasStorage -o username=kafka-mount-user,password=Kafka@2024\!Mount,uid=1000
```

Explanation:

    //10.42.0.59/pipelinedata: The shared folder path on the NAS.
    ~/NasStorage: Local directory where the shared folder will be mounted.
    -o username=kafka-mount-user,password='Kafka@2024!Mount',uid=1000: Options for the mount.
        username: Your NAS username.
        password: Your NAS password. Enclose it in quotes if it contains special characters.
        uid=1000: Maps the mounted files to your Linux user.


