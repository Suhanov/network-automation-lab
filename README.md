# Network Automation Lab

Hands-on lab by **João Suhanov**: network & security engineer building and automating networks as code.

## What this shows

| Week | Lab | Skills |
|---|---|---|
| 1 | Switching (Packet Tracer) | VLANs, 802.1Q trunks, inter-VLAN routing, STP |
| 2 | 4-router OSPF ([Containerlab](https://containerlab.dev) + FRR) | OSPF single area, troubleshooting, automated checks |
| 3 | eBGP between two ISPs + Ansible | BGP, config-as-code |
| 4 | Edge security | ACLs, SSH hardening, FortiGate, IPsec |
| 6 | Python automation | Netmiko/NAPALM, validation of `show` outputs |

## Run it

```bash
cd labs/week2-ospf && sudo containerlab deploy
python3 tools/check.py ospf      # automated pass/fail tests
sudo containerlab destroy
```

## Repo layout

- `labs/`: topologies and starting configs (Containerlab)
- `tools/`: lab checker, subnetting trainer, CCNA practice quiz
- `missions/`: one-page daily lab exercises
- `notes/`: lab diary and lessons learned
