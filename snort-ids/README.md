# Snort Network Intrusion Detection System (NIDS)

A beginner-friendly setup of [Snort 3](https://snort.org/) as a Network Intrusion Detection System (NIDS) on Kali Linux. This project monitors live network traffic, detects suspicious activity using custom and default rules, and logs alerts in real time.

## Overview

This IDS passively watches network traffic on a specified interface and raises alerts when traffic matches defined rules (e.g., ICMP pings, port scans, brute-force attempts). It does not block traffic by default — it observes and reports, like a security camera for your network.

## Environment

- **OS:** Kali Linux
- **IDS Engine:** Snort++ 3.12.2.0
- **Interface monitored:** `eth0`
- **Local network (HOME_NET):** `192.168.179.0/24`

## Project Structure

```
snort-ids/
├── README.md
└── notes/              # (optional) setup notes, screenshots, logs
```

Snort itself is installed system-wide; the files that matter are:

| File | Purpose |
|---|---|
| `/etc/snort/snort.lua` | Main Snort 3 configuration (network variables, rule includes) |
| `/etc/snort/rules/local.rules` | Custom detection rules written for this project |

## Setup Steps

### 1. Install Snort
```bash
sudo apt update
sudo apt install snort -y
snort -V   # confirm installation
```

### 2. Identify network interface and IP range
```bash
ip a
```
Used to determine the active interface (`eth0`) and local subnet.

### 3. Configure HOME_NET
Edited `/etc/snort/snort.lua`:
```lua
HOME_NET = '192.168.179.0/24'
EXTERNAL_NET = 'any'
```

### 4. Validate configuration
```bash
sudo snort -T -c /etc/snort/snort.lua -i eth0
```
Confirms the config loads without errors before running live.

### 5. Add a custom rules file
Created `/etc/snort/rules/local.rules`:
```
alert icmp any any -> $HOME_NET any (msg:"ICMP Ping Detected"; sid:1000001; rev:1;)
```

Linked it inside the `ips` block of `snort.lua`:
```lua
ips =
{
    variables = default_variables,
    include = '/etc/snort/rules/local.rules'
}
```

### 6. Run Snort live
```bash
sudo snort -c /etc/snort/snort.lua -i eth0 -A alert_fast -q
```

### 7. Test detection
From a second terminal:
```bash
ping -c 4 192.168.179.2
```

Result — Snort successfully detected and logged the traffic:
```
08/01-18:30:11.206643 [**] [1:1000001:1] "ICMP Ping Detected" [**] [Priority: 0] {ICMP} 192.168.179.128 -> 192.168.179.2
08/01-18:30:11.206902 [**] [1:1000001:1] "ICMP Ping Detected" [**] [Priority: 0] {ICMP} 192.168.179.2 -> 192.168.179.128
```

## Rules Implemented

| SID | Rule | Detects |
|---|---|---|
| 1000001 | `alert icmp any any -> $HOME_NET any` | Any ICMP (ping) traffic to the local network |

## Roadmap

- [ ] Log alerts to file (persistent logging instead of console-only)
- [ ] Add rules for port scan detection (e.g., Nmap SYN scans)
- [ ] Add rule for SSH brute-force detection
- [ ] Run Snort as a persistent background service (systemd)
- [ ] Basic automated response (e.g., auto-block offending IPs via `iptables`)
- [ ] Visualize alerts with a dashboard (e.g., Elastic Stack / Kibana)

## Notes

- Snort 3 uses `snort.lua` (Lua syntax) for configuration, **not** the legacy `snort.conf`/`ipvar` format used by Snort 2.
- This is a learning/lab project — rules and thresholds are intentionally simple and should be tuned before use on any production network.

## Disclaimer

This project is for educational purposes in a controlled lab/home environment. Do not deploy monitoring or blocking tools on networks you do not own or have explicit permission to monitor.
