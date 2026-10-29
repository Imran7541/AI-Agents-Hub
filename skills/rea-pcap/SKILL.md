---
name: rea-pcap
description: Inspect and summarize recorded network packet captures (.pcap, .pcapng), extract DNS queries, TLS SNI hosts, protocol breakdowns, and filter specific packet fields using Wireshark/TShark.
---

# REA Network Packet & PCAP Analysis

Use this skill when analyzing network packet captures (.pcap, .pcapng), IoT network communication, protocol decodes, DNS requests, or TLS connections.

## Superpowers & Engines
- **Wireshark / TShark 4.6.4**: Deep protocol dissection and field filtering.
- **Capinfos**: Capture file statistics, packet counts, duration, and metadata.
- **prlimit Sandboxing**: Address-space bounded packet analysis on Linux.

## Primary Workflows & Tools

1. **PCAP Summary & Endpoint Overview**:
   - `inspect_pcap_capture`: Analyzes PCAP captures and returns structured summaries of endpoints, protocols, and TLS handshakes.
     ```bash
     rea inspect-pcap-capture /path/to/capture.pcapng --json
     ```
   - Facets available via `inspect_analysis_view`:
     * `dns-queries` & `dns-addresses`: List all queried domains and resolved IPs.
     * `tls-sni`: List encrypted server names requested during TLS handshakes.
     * `protocols`: Breakdown of packet protocols (TCP, UDP, HTTP, DNS, etc.).
     * `endpoints`: Top communicating hosts and IP pairs.

2. **Specific Field & Protocol Filtering**:
   - `inspect_packet_capture`: Custom TShark field extraction with display filters.
     ```json
     {
       "path": "/path/to/traffic.pcap",
       "fields": ["ip.src", "ip.dst", "http.request.uri", "dns.qry.name"],
       "display_filter": "dns or http"
     }
     ```
   - `inspect_packet_fields`: Discovers protocol names and available field identifiers before running a capture query.

## Best Practices
- Start with `detail: "summary"` on large packet captures to avoid blowing the context window.
- Use `display_filter` to target specific ports or protocols (e.g. `tcp.port == 443` or `dns`).
