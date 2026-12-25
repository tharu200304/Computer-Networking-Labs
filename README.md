# Computer Networking Labs

A collection of practical computer networking lab exercises, reports, packet captures, Cisco Packet Tracer files, screenshots, and Python socket programming examples.

## Repository Structure

- `Fundementals/` - Core networking lab work, divided into numbered lab folders.
- `Advanced/` - Advanced continuous lab tasks and reports.

### Fundamental Labs

| Lab | Topics / Materials |
|---|---|
| Lab 1 | Wireshark and networking fundamentals |
| Lab 2 | DNS and HTTP packet analysis |
| Lab 3 | Socket programming with TCP and UDP |
| Lab 4 | TCP analysis and Wireshark packet traces |
| Lab 5 | IP protocol analysis |
| Lab 6 | Cisco Packet Tracer network configuration |
| Lab 7 | IP addressing and static routing |
| Lab 8 | MAC address tables and network topology |

The lab folders contain PDF instructions and reports, `.pcapng` captures, `.pkt` Packet Tracer projects, screenshots, and source code where applicable.

## Socket Programming Examples

The Python examples in `Fundementals/3/` demonstrate TCP and UDP client-server communication.

### Requirements

- Python 3
- Two terminal windows for client-server exercises
- A firewall configuration that permits local Python network connections

### TCP Example

Open a terminal and start a server:

```powershell
cd "Fundementals\3\Part 2\Task01"
python server.py
```

In a second terminal, start the client:

```powershell
cd "Fundementals\3\Part 2\Task01"
python client.py
```

### UDP Example

Start a UDP server:

```powershell
cd "Fundementals\3\Part 3\Task01"
python server.py
```

In another terminal, run the client:

```powershell
cd "Fundementals\3\Part 3\Task01"
python client.py
```

Several folders also contain additional task variants and modified implementations. Stop a running server with `Ctrl+C`.

## Viewing Lab Files

- Open `.pdf` files with a PDF reader.
- Open `.pcapng` files in Wireshark.
- Open `.pkt` files in Cisco Packet Tracer.
- Open `.png` screenshots with an image viewer or directly on GitHub.

## Getting Started

Clone the repository:

```powershell
git clone https://github.com/tharu200304/Computer-Networking-Labs.git
cd Computer-Networking-Labs
```
