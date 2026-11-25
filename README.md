# LoGraph AI - Autonomous GNN Self-Healing Operations Platform

LoGraph AI is an autonomous self-healing operational system that monitors, predicts, and remediates distributed microservice failures using a trainable PyTorch Graph Neural Network (GNN) and spatial-temporal convolution models.

The system is completely self-contained, requiring no external infrastructure, and runs entirely inside Docker Compose.

---

## 1. Logical Architecture & Data Flow

```text
                    OBSERVE
                       │
                       ▼
                 Microservice
                       │
                     LGCA
                       │
                       ▼
                   TELEMETRY
                       │
                       ▼
              CLEAN & CONVERT
                       │
                       ▼
                    ANALYZE
                       │
                       ▼
                REAL ML MODEL
                 ┌─────┴─────┐
                 │           │
                GNN        Conv Model
                 │           │
                 └─────┬─────┘
                       ▼
              PREDICTION + SCORE
                       │
                       ▼
                 VALIDATION
                       │
             ┌─────────┴─────────┐
             │                   │
        AUTOMATED           USER-DEFINED
             │                   │
             └─────────┬─────────┘
                       ▼
                USER-CREATED
               APPROVED SCRIPT
                       │
                       ▼
                     LGCA
                       │
                       ▼
                  SANDBOXED
                  EXECUTION
                       │
                       ▼
                 MICROSERVICE
                       │
                       ▼
                   RECOVERY
                       │
                       └──────────► TELEMETRY
```

### Components:
1. **Microservices (`ms-fe`, `ms-be`, `ms-db`)**: Three independent microservices exposing live performance telemetry and handling real HTTP traffic.
2. **LGCA (LoGraph Guard & Control Agent)**: One agent per microservice. Continuously transmits telemetry and executes sandboxed remediation actions.
3. **Central Backend**: FastAPI application that ingests telemetry, coordinates live request traffic, runs the decision engine, and manages models and scripts.
4. **AI Service**: PyTorch Graph Neural Network (GNN) with edge convolution and temporal message passing, executing live root-cause inference.
5. **Script Sandbox**: Runs remediation scripts as a restricted non-root user (`sandbox`, UID 10001) under strict CPU/memory limits and execution timeouts.
6. **Frontend Experience**:
   - **Expo 3D Spatial Studio** (`/expo.html`): Interactive Three.js cluster topology with multi-body collision repulsion physics for remediation logs, visual GNN training studio, and local LLM assistant integration.
   - **Aura Tech Store** (`/store.html`): Consumer showcase with 124 bespoke, description-matched hardware illustrations, corner circular latency widget, and chaos triggers.
   - **Real-Time Traffic Controller** (`/traffic.html`): Variable live request engine allowing real-time modulation of cluster traffic rates (5 to 300 RPS) and target CPU load (10% to 95%).
   - **Operations Dashboard** (`/index.html`): Classic telemetry visualization, script and rule authoring, and background training controls.
7. **Database**: PostgreSQL storing telemetry snapshots, model metadata, scripts, rules, and autonomous action logs.

---

## 2. Interactive Web Portals

| Portal / Studio | Endpoint | Key Capabilities |
| :--- | :--- | :--- |
| **Expo 3D Spatial Studio** | `http://localhost:8080/expo.html` | Real-time Three.js graph topology, multi-body card repulsion physics, visual GNN training animation, stress simulator, and autonomous self-healing. |
| **Aura Hardware Store** | `http://localhost:8080/store.html` | 124 bespoke luxury tech products (100% matched local vector cache), corner minimized latency widget (56px FAB), and chaos triggers. |
| **Real-Time Traffic Controller** | `http://localhost:8080/traffic.html` | Live HTTP request generator with variable RPS slider, target CPU load modulator (~23% baseline tuning), presets, and real-time dispatch log stream. |
| **Classic Operations Dashboard** | `http://localhost:8080` | Real-time Chart.js telemetry, rule creation, Python sandbox script management, and model accuracy metrics. |
| **Central Backend APIs** | `http://localhost:8000/docs` | FastAPI Swagger documentation for telemetry, rules, scripts, traffic control, and actions. |
| **AI Service APIs** | `http://localhost:8004/docs` | PyTorch GNN inference and model training endpoints. |

---

## 3. GNN Graph Topology & Inference

The three microservices are represented as graph nodes connected in a cyclic mesh:

```text
       ms-fe (Frontend :8001)
        /                  \
       /                    \
ms-db (Database :8003) ──── ms-be (Backend :8002)
```

### Model Architecture:
- **Node Features**: Telemetry window $X \in \mathbb{R}^{3 \times 5 \times 7}$ containing the last 5 ticks of normalized CPU, memory, request rate, latency, error rate, active requests, and queue depth.
- **Adjacency Matrix**:
  $$A = \begin{pmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}$$
- **Message Passing**: Normalized convolutional propagation $\tilde{D}^{-1/2} \tilde{A} \tilde{D}^{-1/2} = \frac{1}{3} \tilde{A}$ capturing inter-service backpressure and cascading latency propagation.
- **Classification Output**: Independent state classification for each node (`NORMAL`, `DEGRADED`, `HIGH_LOAD`).

---

## 4. Security Containment & Sandboxing

User-submitted remediation scripts run inside an isolated runner container (`script-sandbox`):
- **User Permission**: Runs as `sandbox` (UID/GID 10001), a non-root, non-privileged user.
- **Resource Constraints**: Container CPU limited to `0.25` cores, memory limited to `64M` via Docker Compose.
- **Execution Limits**: Hard timeout of 10s enforced by python subprocess controller, truncating output buffer size to 50KB.
- **Isolation**: No host directory mappings, no Docker socket access, no access to external networks.
- **Interaction**: The script interacts with the target microservice solely via HTTP requests over the internal Docker network.

---

## 5. Getting Started

### Prerequisites:
- Docker and Docker Compose installed and running.
- Python 3.10+ (for CLI manager and test runner).

### Option A: Interactive CLI Automation Manager (Recommended)
Launch the interactive terminal manager:
```bash
python manage.py
# or
python manager.py
```
From the interactive menu, you can:
- **1**: Start Stack (`docker compose up -d`)
- **4**: Rebuild & Start Stack
- **6**: View Service Logs
- **7**: Launch Web Portals (3D Studio, Aura Store, Traffic Controller, etc.)
- **8**: Connect to PostgreSQL CLI Shell
- **9**: Run E2E Verification Integration Test
- **10**: Generate & Cache Hardware Store Images

### Option B: Manual Docker Compose
From the root of the project:
```bash
# 1. Build and launch all containers
docker compose up --build -d

# 2. Verify all services are healthy
docker compose ps

# 3. Train the initial GNN model
docker compose exec ai-service python -m training.train --model-type gnn --epochs 30

# 4. Run the end-to-end integration test
python test_e2e.py
```

---

## 6. Project Structure

```text
.
├── frontend/
│   ├── expo.html            # Expo 3D Spatial Studio (Three.js & physics)
│   ├── store.html           # Aura Hardware Store (124 cached products)
│   ├── traffic.html         # Real-Time Microservice Traffic Controller
│   ├── index.html           # Classic GNN Operations Dashboard
│   ├── favicon.svg          # LoGraph AI neural graph favicon
│   ├── aura-favicon.svg     # Aura waveform favicon
│   ├── cache/               # 124 bespoke vector product illustrations (.svg & .jpg)
│   ├── nginx.conf           # Reverse proxy and MIME configuration
│   └── Dockerfile
├── backend/
│   ├── app.py               # Central backend & Live Traffic Engine
│   ├── requirements.txt
│   └── Dockerfile
├── ai-service/
│   ├── models/
│   │   ├── gnn/model.py     # PyTorch Graph Convolutional Network
│   │   └── conv/model.py    # Spatial-temporal convolution model
│   ├── training/train.py    # Pipeline training & bootstrap dataset generator
│   ├── server.py            # FastAPI inference server
│   ├── requirements.txt
│   └── Dockerfile
├── lgca/
│   ├── agent.py             # LoGraph Guard & Control Agent daemon
│   ├── requirements.txt
│   └── Dockerfile
├── microservices/
│   ├── backend-1/app.py     # Microservice Frontend (ms-fe :8001)
│   ├── backend-2/app.py     # Microservice Backend (ms-be :8002)
│   └── backend-3/app.py     # Microservice Database (ms-db :8003)
├── script-sandbox/
│   ├── server.py            # Isolated script execution sandbox (UID 10001)
│   ├── requirements.txt
│   └── Dockerfile
├── scripts/
│   ├── cache_store_images.py # Local bespoke vector illustration generator
│   └── build_cache_and_store.py
├── manage.py                # CLI Automation Manager (symlinked to manager.py)
├── docker-compose.yml
├── test_e2e.py              # Automated E2E verification test suite
└── README.md
```

---

## 7. License

MIT License. Designed for autonomous microservice reliability and intelligent self-healing operations.
