# Computer Networking Labs

[![Python](https://img.shields.io/badge/Python-3-blue.svg)](https://www.python.org/)
[![Wireshark](https://img.shields.io/badge/Wireshark-Packet_Analysis-1679A7.svg)](https://www.wireshark.org/)
[![Cisco Packet Tracer](https://img.shields.io/badge/Cisco-Packet_Tracer-1BA0D7.svg)](https://www.netacad.com/courses/packet-tracer)

A practical collection of computer networking laboratory work, reports, network diagrams, packet captures, Cisco Packet Tracer projects, screenshots, and Python socket programming exercises.

This repository is designed as a reference for learning networking concepts through both theoretical instructions and hands-on implementation.

## Table of Contents

- [Overview](#overview)
- [Repository Layout](#repository-layout)
- [Fundamental Labs](#fundamental-labs)
- [Advanced Continuous Lab](#advanced-continuous-lab)
- [Socket Programming Lab](#socket-programming-lab)
- [Running the Python Examples](#running-the-python-examples)
- [Packet and Network Analysis](#packet-and-network-analysis)
- [Prerequisites](#prerequisites)
- [Getting Started](#getting-started)
- [Working with the Lab Files](#working-with-the-lab-files)
- [Troubleshooting](#troubleshooting)
- [Learning Outcomes](#learning-outcomes)
- [Contributing](#contributing)
- [License](#license)

## Overview

The repository contains course laboratory deliverables organized around common computer networking topics:

- Network protocol and packet analysis
- DNS and HTTP behavior
- TCP and UDP communication
- Socket programming in Python
- IP addressing and packet forwarding
- Static routing
- Cisco network simulation
- MAC address table behavior
- Network topology and switch-level troubleshooting

Most labs include an original instruction sheet or lab handout, completed report, and supporting evidence such as packet captures or screenshots. `Fundementals` is retained as the repository's folder name even though "Fundamentals" is the conventional spelling.

## Repository Layout

```text
Computer-Networking-Labs/
├── Advanced/
│   ├── CO2080_Continuous_Lab.pdf
│   ├── Continuous Lab_Task1_E22154.pdf
│   ├── Continuous Lab_Task2_E22154.pdf
│   ├── Continuous Lab_Task3_E22154.pdf
│   ├── Continuous Lab_Task4_E22154.pdf
│   └── Continuous Lab_Task5_E22154.pdf
├── Fundementals/
│   ├── 1/
│   ├── 2/
│   ├── 3/
│   │   ├── Part 1/
│   │   ├── Part 2/
│   │   └── Part 3/
│   ├── 4/
│   ├── 5/
│   ├── 6/
│   ├── 7/
│   └── 8/
└── README.md
```

## Fundamental Labs

| Lab | Directory | Main Focus | Included Materials |
|---|---|---|---|
| 1 | `Fundementals/1` | Networking and Wireshark introduction | Lab sheet and completed report |
| 2 | `Fundementals/2` | DNS, HTTP, and Wireshark packet analysis | Lab PDFs, packet captures, and Cisco Packet Tracer task files |
| 3 | `Fundementals/3` | TCP/UDP socket programming | Lab sheets, reports, captures, and Python client/server examples |
| 4 | `Fundementals/4` | TCP analysis | Lab sheet, report input file, TCP packet capture |
| 5 | `Fundementals/5` | IP protocol analysis | Lab sheet, report, and IP packet captures |
| 6 | `Fundementals/6` | Cisco Packet Tracer networking | Lab sheet, report, and three `.pkt` configurations |
| 7 | `Fundementals/7` | IP routing and static routing | Lab sheet, report, normal/fault Packet Tracer files |
| 8 | `Fundementals/8` | MAC address tables and network topology | Lab sheet, report, topology, and switch-event screenshots |

### Lab 1: Introduction

Lab 1 introduces basic network observation and Wireshark concepts. Its PDF report records the completed work.

### Lab 2: DNS and HTTP

Lab 2 includes multiple Wireshark parts:

- Introduction to Wireshark
- HTTP packet analysis
- DNS packet analysis

The `Cisco Packet Files` directory contains `.pcapng` captures for the lab tasks. Packet Tracer may also be used to reconstruct or validate the relevant network behavior.

### Lab 3: Socket Programming

Lab 3 contains packet capture exercises and multiple Python TCP/UDP tasks:

```text
Fundementals/3/
├── Part 1/        Packet capture exercise
├── Part 2/        TCP socket tasks
│   ├── Task01/    Basic TCP connection
│   ├── Task02/    Server welcome message
│   └── Task03/    Echo server and client
└── Part 3/        UDP socket tasks
    ├── Task01/    Basic UDP request and response
    ├── Task02/    Two UDP servers
    ├── Task03/    Connected UDP sockets
    └── Task04/    Sequential UDP echo and delivery testing
```

The TCP examples progress from opening a connection to sending and receiving application data. The UDP examples demonstrate datagrams, server endpoints, `send()`/`recv()` versus `sendto()`/`recvfrom()`, and loss or throughput testing.

### Lab 4: TCP Analysis

Lab 4 uses a TCP trace from `tcp-wireshark-trace1-1.pcapng`. The supporting `file.txt` is an additional artifact used with the lab exercises. Open the capture in Wireshark to inspect TCP streams, sequence behavior, acknowledgments, and packet timing.

### Lab 5: IP Analysis

Lab 5 combines a report with packet captures for the IP-related tasks. Compare packet headers, addressing, forwarding behavior, and protocol fields in Wireshark.

### Lab 6: Packet Tracer Configuration

Lab 6 contains three Packet Tracer topologies or configurations in numbered `.pkt` files. Open these in Cisco Packet Tracer and use simulation mode to inspect the flow of packets through the network.

### Lab 7: Static Routing

Lab 7 includes the routing lab handout, report, and several Packet Tracer scenarios:

- `Task1.pkt` - primary task topology
- `FaultA.pkt`
- `FaultB.pkt`
- `FaultC.pkt`

The fault variants can be used to locate misconfigured addresses, routes, or connectivity problems.

### Lab 8: Switching and MAC Tables

Lab 8 contains:

- A lab sheet and completed report
- A topology screenshot
- Screenshots from three switch/MAC-table events

Use the event screenshots together with the report to correlate network topology, frame forwarding, and MAC address learning.

## Advanced Continuous Lab

The `Advanced/` directory contains the advanced continuous lab handout and five task report PDFs:

- `CO2080_Continuous_Lab.pdf` - lab specification
- `Continuous Lab_Task1_E22154.pdf`
- `Continuous Lab_Task2_E22154.pdf`
- `Continuous Lab_Task3_E22154.pdf`
- `Continuous Lab_Task4_E22154.pdf`
- `Continuous Lab_Task5_E22154.pdf`

Open the handout first to identify the requirements and then use the task reports as reference deliverables.

## Socket Programming Lab

All Python socket programs use only the standard library. They do not require third-party Python packages.

### TCP

TCP examples demonstrate:

- Creating an IPv4 TCP socket
- Binding a server socket
- Listening for incoming connections
- Accepting client connections
- Sending welcome or echo data
- Closing completed client connections

The echo task uses port `1234` on the machine's hostname. For a simple local test, both server and client should run on the same computer.

### UDP

UDP examples demonstrate:

- Creating a datagram socket
- Binding to `127.0.0.1`
- Sending and receiving datagrams
- Communicating with multiple server ports
- Using connected UDP sockets
- Measuring successful replies across sequential requests

The basic UDP tasks use port `20001`. The two-server example uses ports `20001` and `20002`.

## Running the Python Examples

### Prerequisites

- Python 3
- Windows PowerShell or Command Prompt
- Local firewall access for Python
- Two terminal windows for server/client examples

Check Python:

```powershell
python --version
```

### Basic TCP Connection

Start the server in one terminal:

```powershell
cd "Fundementals\3\Part 2\Task01"
python server.py
```

Start the client in a second terminal:

```powershell
cd "Fundementals\3\Part 2\Task01"
python client.py
```

The server should print the address of the accepted connection.

### TCP Welcome Message

```powershell
# Terminal 1
cd "Fundementals\3\Part 2\Task02"
python server.py

# Terminal 2
cd "Fundementals\3\Part 2\Task02"
python client.py
```

### TCP Echo

```powershell
# Terminal 1
cd "Fundementals\3\Part 2\Task03"
python server.py

# Terminal 2
cd "Fundementals\3\Part 2\Task03"
python client.py
```

The client sends `Hello, Server!`, and the server echoes the received bytes back.

### Basic UDP Request and Reply

```powershell
# Terminal 1
cd "Fundementals\3\Part 3\Task01"
python server.py

# Terminal 2
cd "Fundementals\3\Part 3\Task01"
python client.py
```

### Two UDP Servers

Start the first and second servers in separate terminals:

```powershell
cd "Fundementals\3\Part 3\Task02"
python server1.py
```

```powershell
cd "Fundementals\3\Part 3\Task02"
python server2.py
```

Then run the client:

```powershell
cd "Fundementals\3\Part 3\Task02"
python client.py
```

### UDP Connected Socket APIs

```powershell
# Terminal 1
cd "Fundementals\3\Part 3\Task03"
python server.py

# Terminal 2
cd "Fundementals\3\Part 3\Task03"
python client.py
```

This example demonstrates that a datagram socket can be associated with a server endpoint using `connect()`, but datagram API calls can still be used afterward.

### Sequential UDP Echo Test

```powershell
# Terminal 1
cd "Fundementals\3\Part 3\Task04"
python server.py

# Terminal 2
cd "Fundementals\3\Part 3\Task04"
python client.py
```

Enter the number of sequential messages to send when prompted. The client reports the number sent, the number received, and an estimated success rate.

For the modified buffered test:

```powershell
# Terminal 1
python modified_server.py

# Terminal 2
python modified_client.py
```

Stop any running server or client with `Ctrl+C`.

## Packet and Network Analysis

### Wireshark

Open a `.pcapng` file with Wireshark:

```powershell
wireshark "Fundementals\4\tcp-wireshark-trace1-1.pcapng"
```

Useful investigations include:

- Filtering by protocol, for example `tcp`, `udp`, `dns`, `http`, or `ip`
- Following an individual TCP stream
- Inspecting source and destination addresses
- Reviewing DNS query and response packets
- Comparing HTTP request and response timing
- Checking TCP sequence numbers and acknowledgments
- Reviewing packet lengths and capture timing

### Cisco Packet Tracer

1. Install Cisco Packet Tracer.
2. Open the repository `.pkt` files directly from the relevant lab folder.
3. Switch from real-time mode to simulation mode.
4. Use simple-packet or scenario-specific traffic to observe forwarding behavior.
5. Inspect devices, interfaces, addressing, routing tables, and MAC address tables.

## Getting Started

Clone the repository:

```powershell
git clone https://github.com/tharu200304/Computer-Networking-Labs.git
cd Computer-Networking-Labs
```

No build step or Python dependency installation is required for the socket exercises.

## Working with the Lab Files

| File Type | Purpose | Recommended Tool |
|---|---|---|
| `.pdf` | Lab instructions and submitted reports | PDF reader |
| `.pcapng` | Captured network packets | Wireshark |
| `.pkt` | Cisco network topology/configuration | Cisco Packet Tracer |
| `.py` | TCP/UDP client and server programs | Python 3 |
| `.png` | Topology and event screenshots | Image viewer or browser |
| `.txt` | Supporting lab data | Text editor |

When comparing reports or evidence, keep the original lab handout, capture, and output in the same lab folder to preserve the task context.

## Troubleshooting

### Port is already in use

Only one server can bind to the same IP and port at the same time. Stop the existing server, or change the `localPort` and matching client address.

### Client cannot connect

- Confirm that the server is running first.
- Ensure the server and client use the same IP address and port.
- Check Windows Firewall permissions.
- For TCP on `socket.gethostname()`, ensure the returned hostname resolves correctly on the current machine.
- Use `127.0.0.1` for a local loopback test when possible.

### UDP reply is not received

UDP does not guarantee delivery. The sequential test allows loss to occur and reports it through a timeout or lower success rate. Confirm that the server is running and that both programs use the same port.

### Packet Tracer files do not open

Check that Cisco Packet Tracer is installed and that its version can open the supplied `.pkt` file. Packet Tracer versions can be incompatible across different releases.

### Wireshark captures appear empty

Check the packet capture time range and active display filter. Clear or adjust filters such as `tcp`, `udp`, `dns`, or `http`, and confirm that Wireshark is capturing on the correct interface.

## Learning Outcomes

By working through this repository, a student can practice:

- Applying the TCP/IP model to real network examples
- Comparing connection-oriented and connectionless communication
- Using Python sockets for basic network applications
- Interpreting packet headers and protocol fields
- Building and testing virtual network topologies
- Identifying routing, switching, and connectivity faults
- Recording and explaining laboratory evidence

## Contributing

Contributions should preserve the existing lab structure:

1. Fork the repository.
2. Create a focused branch.
3. Add or update relevant lab files.
4. Keep report identifiers and submitted PDFs unchanged unless explicitly updating them.
5. Test Python examples locally.
6. Submit a pull request describing the lab and files changed.

Avoid placing generated virtual environments, build artifacts, or temporary packet captures in the repository unless they are required lab evidence.

## License

No license file is currently included. Do not reuse or redistribute submitted reports or course materials outside this repository's stated educational context without confirming the relevant course and copyright requirements.
