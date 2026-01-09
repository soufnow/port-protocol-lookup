"""
Port Protocol Lookup - Quick reference for common TCP/UDP ports.
"""

import argparse
import json
import sys
from typing import Dict, List, Tuple


COMMON_PORTS: List[Dict[str, str]] = [
    {"port": "20", "protocol": "tcp", "service": "FTP-Data", "description": "File transfer data channel"},
    {"port": "21", "protocol": "tcp", "service": "FTP", "description": "File transfer control"},
    {"port": "22", "protocol": "tcp", "service": "SSH", "description": "Secure shell"},
    {"port": "23", "protocol": "tcp", "service": "Telnet", "description": "Remote terminal"},
    {"port": "25", "protocol": "tcp", "service": "SMTP", "description": "Mail transfer"},
    {"port": "53", "protocol": "udp", "service": "DNS", "description": "Domain name system"},
    {"port": "53", "protocol": "tcp", "service": "DNS", "description": "Zone transfers"},
    {"port": "67", "protocol": "udp", "service": "DHCP", "description": "Server"},
    {"port": "68", "protocol": "udp", "service": "DHCP", "description": "Client"},
    {"port": "69", "protocol": "udp", "service": "TFTP", "description": "Trivial file transfer"},
    {"port": "80", "protocol": "tcp", "service": "HTTP", "description": "Web traffic"},
    {"port": "110", "protocol": "tcp", "service": "POP3", "description": "Mail retrieval"},
    {"port": "123", "protocol": "udp", "service": "NTP", "description": "Time synchronization"},
    {"port": "135", "protocol": "tcp", "service": "MS RPC", "description": "Microsoft RPC"},
    {"port": "137", "protocol": "udp", "service": "NetBIOS", "description": "Name service"},
    {"port": "138", "protocol": "udp", "service": "NetBIOS", "description": "Datagram service"},
    {"port": "139", "protocol": "tcp", "service": "NetBIOS", "description": "Session service"},
    {"port": "143", "protocol": "tcp", "service": "IMAP", "description": "Mail access"},
    {"port": "161", "protocol": "udp", "service": "SNMP", "description": "Network management"},
    {"port": "162", "protocol": "udp", "service": "SNMPTRAP", "description": "SNMP traps"},
    {"port": "179", "protocol": "tcp", "service": "BGP", "description": "Routing"},
    {"port": "389", "protocol": "tcp", "service": "LDAP", "description": "Directory services"},
    {"port": "389", "protocol": "udp", "service": "LDAP", "description": "Directory services"},
    {"port": "443", "protocol": "tcp", "service": "HTTPS", "description": "Encrypted web"},
    {"port": "445", "protocol": "tcp", "service": "SMB", "description": "Windows file sharing"},
    {"port": "465", "protocol": "tcp", "service": "SMTPS", "description": "SMTP over SSL"},
    {"port": "514", "protocol": "udp", "service": "Syslog", "description": "System logging"},
    {"port": "587", "protocol": "tcp", "service": "SMTP", "description": "Mail submission"},
    {"port": "631", "protocol": "tcp", "service": "IPP", "description": "Printing"},
    {"port": "636", "protocol": "tcp", "service": "LDAPS", "description": "LDAP over SSL"},
    {"port": "993", "protocol": "tcp", "service": "IMAPS", "description": "IMAP over SSL"},
    {"port": "995", "protocol": "tcp", "service": "POP3S", "description": "POP3 over SSL"},
    {"port": "1433", "protocol": "tcp", "service": "MSSQL", "description": "Microsoft SQL Server"},
    {"port": "1521", "protocol": "tcp", "service": "Oracle", "description": "Oracle DB"},
    {"port": "1701", "protocol": "udp", "service": "L2TP", "description": "VPN tunneling"},
    {"port": "1723", "protocol": "tcp", "service": "PPTP", "description": "VPN tunneling"},
    {"port": "2049", "protocol": "tcp", "service": "NFS", "description": "Network file system"},
    {"port": "3306", "protocol": "tcp", "service": "MySQL", "description": "Database"},
    {"port": "3389", "protocol": "tcp", "service": "RDP", "description": "Remote desktop"},
    {"port": "5060", "protocol": "udp", "service": "SIP", "description": "VoIP signaling"},
    {"port": "5060", "protocol": "tcp", "service": "SIP", "description": "VoIP signaling"},
    {"port": "5432", "protocol": "tcp", "service": "PostgreSQL", "description": "Database"},
    {"port": "5900", "protocol": "tcp", "service": "VNC", "description": "Remote desktop"},
    {"port": "6379", "protocol": "tcp", "service": "Redis", "description": "Data store"},
    {"port": "8080", "protocol": "tcp", "service": "HTTP-Alt", "description": "Alternate HTTP"},
]


def parse_port_spec(spec: str) -> List[int]:
    ports = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start_str, end_str = part.split("-", 1)
            start = int(start_str)
            end = int(end_str)
            if start > end:
                start, end = end, start
            for port in range(start, end + 1):
                ports.add(port)
        else:
            ports.add(int(part))
    filtered = [p for p in sorted(ports) if 1 <= p <= 65535]
    return filtered


def filter_by_protocol(rows: List[Dict[str, str]], protocol: str) -> List[Dict[str, str]]:
    if protocol == "any":
        return rows
    return [row for row in rows if row["protocol"] == protocol]


def lookup_by_ports(ports: List[int], protocol: str) -> List[Dict[str, str]]:
    port_set = set(str(p) for p in ports)
    rows = [row for row in COMMON_PORTS if row["port"] in port_set]
    return filter_by_protocol(rows, protocol)


def lookup_by_service(service: str, protocol: str) -> List[Dict[str, str]]:
    service_lower = service.lower()
    rows = [
        row
        for row in COMMON_PORTS
        if service_lower in row["service"].lower()
        or service_lower in row["description"].lower()
    ]
    return filter_by_protocol(rows, protocol)


def print_table(rows: List[Dict[str, str]], quiet: bool = False) -> None:
    if not quiet:
        print("=" * 55)
        print("       PORT PROTOCOL LOOKUP")
        print("=" * 55)

    if not rows:
        print("No matches found.")
        if not quiet:
            print("\nMore tools: https://entrytocyber.com")
            print("=" * 55)
        return

    header = f"{'Port':<6} {'Proto':<6} {'Service':<15} Description"
    print(header)
    print("-" * len(header))
    for row in rows:
        line = f"{row['port']:<6} {row['protocol']:<6} {row['service']:<15} {row['description']}"
        print(line)

    if not quiet:
        print("\nMore tools: https://entrytocyber.com")
        print("=" * 55)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Port Protocol Lookup - Find common services by port or name."
    )
    parser.add_argument("query", nargs="?", help="Port, range, list, or service name")
    parser.add_argument("-p", "--port", help="Port number, range (1-1024), or list (22,80)")
    parser.add_argument("-s", "--service", help="Service name (e.g., ssh, http)")
    parser.add_argument(
        "--protocol",
        choices=["tcp", "udp", "any"],
        default="any",
        help="Filter by protocol",
    )
    parser.add_argument("--list", action="store_true", help="List all known ports")
    parser.add_argument("-j", "--json", action="store_true", help="Output JSON")
    parser.add_argument("-q", "--quiet", action="store_true", help="Output rows only")

    args = parser.parse_args()

    if args.list:
        rows = filter_by_protocol(COMMON_PORTS, args.protocol)
    else:
        port_spec = args.port
        service_query = args.service

        if args.query and not port_spec and not service_query:
            if any(ch.isdigit() for ch in args.query) and any(
                ch in args.query for ch in [",", "-"]
            ):
                port_spec = args.query
            elif args.query.isdigit():
                port_spec = args.query
            else:
                service_query = args.query

        if port_spec:
            try:
                ports = parse_port_spec(port_spec)
            except ValueError:
                print("Error: Invalid port format.", file=sys.stderr)
                return 1
            rows = lookup_by_ports(ports, args.protocol)
        elif service_query:
            rows = lookup_by_service(service_query, args.protocol)
        else:
            parser.print_help()
            return 1

    if args.json:
        print(json.dumps(rows, indent=2))
    else:
        print_table(rows, quiet=args.quiet)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
