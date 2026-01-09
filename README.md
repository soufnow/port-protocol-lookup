# Port Protocol Lookup

Look up common TCP/UDP ports and services by port number or service name.

**More cybersecurity tools at [Entry To Cyber](https://entrytocyber.com)**

Tool page: https://entrytocyber.com/tools/port-protocol-lookup/

---

## Features

- Search by port, range, or comma-separated list
- Search by service name or description
- Filter by protocol (TCP/UDP)
- JSON output for scripting
- Quick list of common ports

## Installation

```bash
git clone https://github.com/soufnow/port-protocol-lookup.git
cd port-protocol-lookup
```

No dependencies - Python 3.6+ only.

## Usage

### Lookup by Port

```bash
python port_protocol_lookup.py 22
python port_protocol_lookup.py -p 80,443
python port_protocol_lookup.py -p 1-1024 --protocol tcp
```

### Lookup by Service

```bash
python port_protocol_lookup.py ssh
python port_protocol_lookup.py -s dns --protocol udp
```

### List Common Ports

```bash
python port_protocol_lookup.py --list
```

### JSON Output

```bash
python port_protocol_lookup.py 443 -j
```

## Example Output

```
=======================================================
       PORT PROTOCOL LOOKUP
=======================================================
Port   Proto  Service         Description
-------------------------------------------
443    tcp    HTTPS           Encrypted web

More tools: https://entrytocyber.com
=======================================================
```

## Options

| Flag | Description |
|------|-------------|
| `-p, --port` | Port number, range, or list |
| `-s, --service` | Service name to search |
| `--protocol` | Filter by `tcp`, `udp`, or `any` |
| `--list` | List all known ports |
| `-j, --json` | JSON output |
| `-q, --quiet` | Output rows only |

## Author

**Soufiane Taoufik** - [entrytocyber.com](https://entrytocyber.com)

## License

MIT License
