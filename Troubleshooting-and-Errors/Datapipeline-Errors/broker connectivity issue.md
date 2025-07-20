# Kafka Cluster Setup on SLES 15.7 with Multiple Brokers

This repo documents the production-ready Kafka cluster setup for SLES 15.7 with multiple brokers, using ZooKeeper.

## 🧱 Architecture

- 4 Kafka Brokers:  
  `10.1.40.43`, `10.1.40.44`, `10.1.40.45`, `10.1.41.14`

- 1 ZooKeeper node (3 ports):  
  `10.1.41.14:2181,2182,2183`

- Each Kafka broker uses dedicated NVMe storage

## 🪛 Issue Faced

> **Broker 2 (10.1.40.45) could not connect to Broker 0 (10.1.40.43)**

### 🔍 Root Cause
Mismatch between `broker.id` and the stale `meta.properties` file inside Kafka `log.dirs`.

### ✅ Fix
Delete the old Kafka logs directory before starting the broker:

```bash
sudo rm -rf /data/Bk2-kafka-logs-2/*
