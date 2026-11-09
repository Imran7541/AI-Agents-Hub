# Hermes Multi-Agent Autonomous Swarm: Operator's Manual

## Overview
Hermes Agent Hub (`/home/emran/Documents/AI-Agents-Hub/hermes`) is powered by a decentralized multi-agent architecture with four specialized autonomous engines:

```mermaid
graph TD
    Operator["👤 Operator (Emran)"] --> Dispatcher["🏛️ hermes-dispatch"]
    Dispatcher --> Sentinel["🛡️ Sentinel-REA\n(Security & Reverse Engineering)"]
    Dispatcher --> CineStudio["🎬 CineStudio\n(Video & Motion Graphics)"]
    Dispatcher --> SpecDev["💻 SpecDevCore\n(Software & SpecKit)"]
    Dispatcher --> Curator["🔭 TrendCurator\n(Silicon Valley AI Scout)"]
    
    Sentinel -.->|"Zero-Trust Interceptor"| Operator
    Curator -.->|"Installation Proposal Card"| Operator
```

---

## 1. Unified Dispatcher CLI (`hermes-dispatch`)

The central router is located at `/home/emran/Documents/AI-Agents-Hub/hermes/bin/hermes-dispatch`.

### Listing Agents
```bash
hermes-dispatch --list
```

### Smoke Test Verification
```bash
hermes-dispatch --check-all
```

---

## 2. Agent Usage & Commands

### 🛡️ Sentinel-REA (Security & Reverse Engineering)
Analyzes target web applications, APKs, firmware, or binary files.
```bash
# Passive reconnaissance & bundle extraction:
hermes-dispatch sentinel_rea "https://target-domain.com"

# Active surface probing (Triggers Zero-Trust human permission gate):
hermes-dispatch sentinel_rea "https://target-domain.com" --active
```

### 🎬 CineStudio (Video & Multimedia Studio)
Coordinates scriptwriting, neural audio voiceover, Remotion/HyperFrames motion code, and FFmpeg video assembly.
```bash
# Generate automated 5-second video:
hermes-dispatch cinestudio --duration 5 --topic "Next-Gen AI Agents"
```

### 💻 SpecDevCore (Spec-Driven Software Development)
Enforces SpecKit methodology (Spec -> Plan -> Tasks -> TDD -> Verify).
```bash
hermes-dispatch spec_devcore --status
```

### 🔭 TrendCurator (Silicon Valley AI Scout)
Scans trending repositories created in the last 30 days, filters the top 1 to 3 breakthrough tools, and presents proposal cards for approval before installation.
```bash
hermes-dispatch trend_curator
```

---

## 3. Zero-Trust Permission Gate & Audit Logging

- Any high-risk or active scanning operation prompts the operator:
  ```text
  🛡️ HERMES ZERO-TRUST PERMISSION INTERCEPTOR [HIGH RISK]
  Agent: Sentinel-REA
  Operation: Active Parameter Fuzzing & API Discovery
  Do you approve this action? (y/N): 
  ```
- All authorization decisions are logged persistently in:
  `/home/emran/Documents/AI-Agents-Hub/hermes/logs/permission_audit.jsonl`
