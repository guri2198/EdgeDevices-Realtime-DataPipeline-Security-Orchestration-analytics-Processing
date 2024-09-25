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

