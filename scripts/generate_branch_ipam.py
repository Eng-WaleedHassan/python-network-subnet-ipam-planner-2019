#!/usr/bin/env python3
import ipaddress, csv

def plan_site(cidr='10.10.0.0/16', out='site_ipam.csv'):
    net = ipaddress.ip_network(cidr)
    subs = list(net.subnets(new_prefix=24))[:10]
    with open(out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['VLAN', 'Subnet', 'Gateway', 'Broadcast', 'UsableHosts'])
        for i, s in enumerate(subs, start=1):
            w.writerow([i*10, str(s), str(s[1]), str(s.broadcast_address), s.num_addresses-2])
