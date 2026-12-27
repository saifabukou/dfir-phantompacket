# Project PhantomPacket: Digital Forensics & Incident Response Lab

**Author:** Saifaldeen Abukou (University ID: 202211850)  
**Course:** Digital Forensics — Semester Project  

## Overview
This repository contains a hands-on Digital Forensics & Incident Response (DFIR) lab simulating a trojanized utility data exfiltration and file-deletion incident. Using **Wireshark**, **FTK Imager**, **Autopsy**, and **PECmd**, analysts verify evidence integrity, carve exfiltrated archives from network traffic, and validate forensic hashes.

## Verified Evidence Hash (SHA-256)
| Artifact | Location | SHA-256 Hash |
| :--- | :--- | :--- |
| `extracted_from_pcap.zip` | `evidence_logs/` | `2E797990B378D356FAB0C90AD5EC025A29173F789B2BDBF012CD0EC97A7C4369` |
| `phantom_staging.zip` | `received_uploads/` | `2E797990B378D356FAB0C90AD5EC025A29173F789B2BDBF012CD0EC97A7C4369` |

## Repository Structure
* `app.py` — Flask C2 server hosting decoy PDF and receiving HTTP POST uploads on port `5001`.
* `payload_sim.py` — Safe simulation script that archives dummy files, exfiltrates via HTTP POST, and deletes local copies.
* `deliverables/` — 15-slide presentation deck and 3-page written report.
* `evidence_logs/` — Extracted `.zip` archive, recovered files, and Chain of Custody log.
* `screenshots/` — Step-by-step verification captures.