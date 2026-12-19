# UNSW-NB15 Data Dictionary (project subset)

Source: [official UNSW-NB15 dataset](https://research.unsw.edu.au/projects/unsw-nb15-dataset). The repository commits only `sample_inputs.csv`; the full data is downloaded from the official page (or loaded with `datasets` at training time).

## Feature contract used by the model

The model expects **26 input columns**: 23 numeric + 3 categorical. Order matters for the Flask service, but the PHP API and UI send named JSON keys.

### Numeric features (23)

| Feature | Meaning |
|---|---|
| `dur` | Total duration of the connection |
| `rate` | Connection rate (bytes/s) |
| `sbytes` / `dbytes` | Source-to-destination / destination-to-source bytes |
| `sttl` / `dttl` | Source / destination TTL |
| `sload` / `dload` | Source / destination bits per second |
| `sloss` / `dloss` | Source / destination retransmitted or lost packets |
| `smeansz` / `dmeansz` | Mean packet size sent by source / destination |
| `Sintpkt` / `Dintpkt` | Inter-packet arrival time at source / destination |
| `Sjit` / `djit` | Jitter at source / destination |
| `tcprtt` | TCP handshake round-trip time |
| `synack` | SYN-to-SYN/ACK handshake time |
| `ackdat` | SYN/ACK-to-ACK handshake time |
| `ct_state_ttl` | Connection count with same state and TTL |
| `ct_srv_src` | Connection count with same service and source address |
| `ct_srv_dst` | Connection count with same service and destination address |
| `ct_dst_sport_ltm` | Count of connections to same destination port in last 100 records |
| `ct_dst_src_ltm` | Count of connections between same destination and source in last 100 |
| `ct_src_dport_ltm` | Count of connections from same source to same dest port in last 100 |

### Categorical features (3)

| Feature | Example values |
|---|---|
| `proto` | `tcp`, `udp`, `icmp`, `arp`, `ospf`, `igmp`, `sctp` |
| `service` | `-`, `http`, `ftp`, `ftp-data`, `smtp`, `ssh`, `dns`, ... |
| `state` | `FIN`, `CON`, `INT`, `REQ`, `RST`, `ECO`, `ACC`, `CLO` |

### Target (not sent at inference)

| Column | Values |
|---|---|
| `attack_cat` | Normal, Generic, Exploits, Fuzzers, DoS, Reconnaissance in the trained 6-class model. The rare classes `Analysis`, `Backdoor`, `Shellcode`, `Worms` are excluded. |
| `label` | 0 = Normal, 1 = Attack (binary indicator supplied by the dataset) |

## Preprocessing contract

1. Median imputation + standard scaling for numeric features.
2. Most-frequent imputation + one-hot encoding (`handle_unknown='ignore'`) for categorical features.
3. **SMOTE is fitted on training data only** (`imblearn.pipeline.Pipeline`) — never applied to the test set or inference payloads.
4. `MLPClassifier(hidden_layer_sizes=(128,128), activation='relu', solver='adam', learning_rate_init=0.0003, batch_size=64, max_iter=300, early_stopping=True, random_state=42)`.
