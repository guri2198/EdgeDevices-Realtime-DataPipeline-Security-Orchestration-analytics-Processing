# ZooKeeper Ensemble Setup

## Overview

This repository contains the setup configuration for a ZooKeeper ensemble. ZooKeeper is an open-source, high-performance coordination service for distributed applications. It plays a key role in managing distributed systems by providing various synchronization primitives like configuration management, name services, distributed synchronization, and group services. Setting up a ZooKeeper ensemble is essential for high availability and fault tolerance in distributed systems.


<img width="719" alt="cluster" src="https://github.com/user-attachments/assets/8e9d14b7-436c-4fac-8f47-290db55206d7">


## Features

- **Coordination Service:** Ensures synchronization between distributed applications and services.
- **High Availability:** A ZooKeeper ensemble provides redundancy by distributing instances across multiple servers, ensuring that the system can continue to function if individual nodes fail.
- **Fault Tolerance:** With multiple ZooKeeper nodes running in an ensemble, a quorum-based system ensures that the cluster can withstand node failures without impacting overall functionality.
- **Leader Election:** Automatically elects a leader node from the ensemble, which manages write operations, while others serve read requests.
- **Scalability:** ZooKeeper is capable of managing and scaling distributed systems with minimal overhead.

## Why Use ZooKeeper Ensemble?

1. **Consistency Across Distributed Systems:**
   ZooKeeper provides a consistent view of the state across distributed applications, ensuring that they operate in harmony.

2. **Leader Election and Failover:**
   If the current leader fails, ZooKeeper automatically elects a new one from the ensemble, ensuring uninterrupted operations.

3. **Monitoring and Coordination:**
   ZooKeeper's watch mechanism enables applications to monitor changes in configurations or application states, making it easy to coordinate different processes.

4. **Fault Tolerance with Quorum:**
   ZooKeeper operates on a quorum-based system, meaning the ensemble can continue functioning even if a minority of nodes fail, adding a layer of fault tolerance.

5. **Distributed Locks and Synchronization:**
   ZooKeeper helps to implement distributed locks, ensuring multiple services do not execute conflicting tasks at the same time.

## Setup

### Prerequisites

- **Java:** ZooKeeper requires Java to run. Ensure that the Java Runtime Environment (JRE) is installed on your machine.
- **Three or more nodes:** For a ZooKeeper ensemble, you need at least three nodes to ensure quorum-based consensus.

### Step-by-Step Setup

1. **Download and Install ZooKeeper:**
   Download ZooKeeper from the [official website](https://zookeeper.apache.org/releases.html). Extract the files into your desired directory on each machine.

2. **Configure ZooKeeper Nodes:**
   In the `zoo.cfg` file (found in the `conf/` directory), add the configuration for your ensemble.

   ```properties
   tickTime=2000
   dataDir=/var/lib/zookeeper
   clientPort=2181
   initLimit=10
   syncLimit=5
   server.1=zoo1:2888:3888
   server.2=zoo2:2888:3888
   server.3=zoo3:2888:3888
