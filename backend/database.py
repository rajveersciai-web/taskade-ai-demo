import sqlite3
import json
import os
from typing import List, Dict, Any, Optional

DB_PATH = os.path.join(os.path.dirname(__file__), "spatial_studio.db")

def get_db_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS knowledge_chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tenant_id TEXT NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding TEXT,
            metadata TEXT
        )
    """)
    conn.commit()
    
    # Check chunk count; if less than 15, re-seed with both lever and legacy chunks
    cursor.execute("SELECT COUNT(*) as count FROM knowledge_chunks")
    row = cursor.fetchone()
    if not row or row["count"] < 25:
        cursor.execute("DELETE FROM knowledge_chunks")
        seed_chunks = [
            # Taskade Core Intelligence Chunks (12 comprehensive chunks)
            (
                "taskade_core",
                "Taskade Genesis: One Prompt, One App Autonomous Workspace",
                "Taskade Genesis delivers an all-in-one autonomous AI workspace, instant AI app builder, custom AI agents, and workflow automation seamlessly integrated across Web, Desktop, iOS & Android.",
                json.dumps([0.19, 0.88, 0.36, 0.75]),
                json.dumps({"category": "genesis", "platform": "all-in-one"})
            ),
            (
                "taskade_core",
                "Autonomous AI App Builder & Multi-Platform Execution",
                "Taskade Autonomous App Builder enables instant generation of fully interactive AI workflows and workspace applications from single natural language prompts, executing natively across web, desktop, and mobile devices.",
                json.dumps([0.22, 0.85, 0.39, 0.72]),
                json.dumps({"category": "app_builder", "prompt": "one_prompt_one_app"})
            ),
            (
                "taskade_core",
                "Workspace DNA Architecture (Memory, Intelligence & Motion)",
                "Taskade Workspace DNA architecture is built on three pillars: Projects as Memory, AI Agents as Intelligence, and Automations as Motion. Powering over 1.5M+ apps built and 3M+ automations executed.",
                json.dumps([0.25, 0.82, 0.41, 0.70]),
                json.dumps({"category": "workspace_dna", "apps_built": "1.5M+", "automations": "3M+"})
            ),
            (
                "taskade_core",
                "100+ Native Integrations & Ecosystem Connectivity",
                "Comprehensive ecosystem connectivity featuring 100+ native integrations connecting Slack, Stripe, HubSpot, GitHub, Discord, Notion, Telegram, and Google Workspace into unified autonomous agent pipelines.",
                json.dumps([0.28, 0.79, 0.44, 0.67]),
                json.dumps({"category": "integrations", "count": 100})
            ),
            (
                "taskade_core",
                "Hosted Model Context Protocol (MCP) Server",
                "Hosted MCP server securely connecting Claude, ChatGPT, Cursor, and Codex to workspace REST and Action APIs, enabling standardized multi-agent orchestration and tool calling.",
                json.dumps([0.31, 0.76, 0.47, 0.64]),
                json.dumps({"category": "mcp", "protocol": "Model Context Protocol"})
            ),
            (
                "taskade_core",
                "Customer-Owned Bring-Your-Own-Key (BYOK) Model Keys",
                "Flexible enterprise architecture supporting customer-owned Bring-Your-Own-Key (BYOK) model keys for Anthropic Claude, OpenAI ChatGPT, and Google Gemini with granular credit burn governance.",
                json.dumps([0.34, 0.73, 0.50, 0.61]),
                json.dumps({"category": "byok", "models": "Anthropic, OpenAI, Google Gemini"})
            ),
            (
                "taskade_core",
                "High-Performance Technical Core Stack",
                "Engineered on a robust modern stack: TypeScript, React, Next.js, Node.js, PostgreSQL, Redis, Socket.IO for real-time sync, Docker containerization, and AWS EC2 cloud infrastructure.",
                json.dumps([0.75, 0.24, 0.57, 0.91]),
                json.dumps({"category": "tech_stack", "backend": "Node.js, PostgreSQL, Redis"})
            ),
            (
                "taskade_core",
                "Real-Time WebSocket Collaboration & Sync",
                "Socket.IO powered real-time collaboration engine synchronizing multi-user edits, agent task streams, and live automation triggers across distributed global teams instantly.",
                json.dumps([0.72, 0.27, 0.54, 0.88]),
                json.dumps({"category": "realtime", "engine": "Socket.IO"})
            ),
            (
                "taskade_core",
                "Lean PLG Economics & YC S19 Pedigree",
                "Backed by Y Combinator (YC S19), raising $5M–$5.2M with a lean team of 16–24 employees, generating ~$1.6M–$1.7M estimated ARR through efficient product-led growth (PLG).",
                json.dumps([0.68, 0.31, 0.61, 0.85]),
                json.dumps({"category": "economics", "arr": "~$1.6M-$1.7M", "yc": "S19"})
            ),
            (
                "taskade_core",
                "Flat-Rate Business & Max Plans vs Per-Seat Pricing",
                "Predictable flat-rate Business ($25/mo) and Max ($100/mo) plans saving 70%–95% compared to per-seat ClickUp + standalone ChatGPT/Claude subscriptions for growing enterprise teams.",
                json.dumps([0.65, 0.34, 0.58, 0.82]),
                json.dumps({"category": "pricing", "savings": "70-95%"})
            ),
            (
                "taskade_core",
                "Google Cloud CASA & GDPR Compliance",
                "Enterprise-grade security adhering to Google Cloud CASA security standards, GDPR compliance mandates, SOC2 readiness, and AES-256 encryption at rest and in transit.",
                json.dumps([0.21, 0.87, 0.37, 0.73]),
                json.dumps({"category": "security", "compliance": "CASA, GDPR, AES-256"})
            ),
            (
                "taskade_core",
                "AI Credit Burn Governance & Usage Telemetry",
                "Granular AI credit burn governance with real-time usage meters, token budgeting per workspace, and transparent cost allocation across custom AI agents and MCP workflows.",
                json.dumps([0.23, 0.85, 0.39, 0.71]),
                json.dumps({"category": "governance", "credit_burn": "active"})
            ),
            # Lever Intelligence Chunks (12 comprehensive chunks)
            (
                "lever_core",
                "Founder Aryan Blourchian & Aerospace Pedigree",
                "Founded by Aryan Blourchian, bringing elite deep-tech expertise from Raytheon optical/satellite space hardware systems and Meta Reality Labs Project Orion AR hardware engineering. Lever builds the deterministic spatial intelligence core for aerospace and defense hardware.",
                json.dumps([0.18, 0.89, 0.35, 0.76]),
                json.dumps({"category": "pedigree", "founder": "Aryan Blourchian"})
            ),
            (
                "lever_core",
                "Edge-LLM Document AI Parsing & OCR",
                "Proprietary Edge-LLM Document AI parsing and OCR engine processes complex technical PDFs, CAD blueprints, Word documents, spreadsheets, and historical scans with 100% source provenance and exact page-line citations.",
                json.dumps([0.24, 0.82, 0.42, 0.69]),
                json.dumps({"category": "ocr", "provenance": "100%"})
            ),
            (
                "lever_core",
                "Zero-Retention Enterprise & ITAR Isolation",
                "Zero-retention enterprise architecture with rigorous ITAR isolation, cryptographically secured vector partitions, ground-truth evaluation benchmarks, and fully deterministic auditability for defense contractors.",
                json.dumps([0.20, 0.86, 0.38, 0.72]),
                json.dumps({"category": "security", "itar": "strict"})
            ),
            (
                "lever_core",
                "Deterministic Auditability & Ground-Truth Eval",
                "Guarantees 100% deterministic auditability across all engineering requirement traces, test results, and compliance verifications backed by ground-truth evaluation benchmarks.",
                json.dumps([0.22, 0.84, 0.40, 0.70]),
                json.dumps({"category": "audit", "compliance": "ground-truth"})
            ),
            (
                "aerospace_bids",
                "$161M Aerospace 2025 Bid-and-Proposal Pain Point",
                "Addresses the $161M aerospace 2025 bid-and-proposal pain point where complex hardware proposals suffer from fragmented requirements, manual spreadsheet tracking, and costly requirement drift.",
                json.dumps([0.31, 0.64, 0.82, 0.46]),
                json.dumps({"category": "bids", "contract": "Aerospace $161M"})
            ),
            (
                "aerospace_bids",
                "75% Early-Stage Hardware Cost Lock-In",
                "Over 75% of aerospace hardware lifecycle costs are locked in during the early conceptual design phase. Lever’s deterministic constraint kernel prevents costly downstream engineering re-spins.",
                json.dumps([0.29, 0.67, 0.79, 0.48]),
                json.dumps({"category": "cost", "lock_in_pct": 75})
            ),
            (
                "aerospace_bids",
                "Aerospace ARR Growth Trajectory",
                "Projected ARR growth trajectory scaling from $0.4M in 2026 to $25.6M–$88M by 2031, driven by high-ACV NewSpace satellite builders and defense primes adopting Lever's constraint engine.",
                json.dumps([0.33, 0.61, 0.85, 0.44]),
                json.dumps({"category": "arr", "trajectory_2031": "$88M"})
            ),
            (
                "aerospace_bids",
                "Defense Prime RFP & Proposal Acceleration",
                "Accelerates defense prime proposal generation by 4x, automating requirement compliance matrices, traceability verification, and cost-estimating relationships.",
                json.dumps([0.27, 0.68, 0.78, 0.50]),
                json.dumps({"category": "rfp", "acceleration": "4x"})
            ),
            (
                "optic_kernel",
                "Deterministic Physics-Aware Constraint Kernel",
                "Typed engineering graph and physics constraint propagation kernel: shifting an optical element by 1 inch deterministically recomputes coupled mass, f-number, optical thermal drift, and bill-of-materials (BOM).",
                json.dumps([0.78, 0.23, 0.58, 0.92]),
                json.dumps({"category": "physics", "kernel": "constraint_propagation"})
            ),
            (
                "optic_kernel",
                "Typed Engineering Graph & Coupled Propagation",
                "Maintains an unbroken directed acyclic graph (DAG) connecting requirements, CAD parameters, mass budgets, and manufacturing tolerances in real time.",
                json.dumps([0.74, 0.25, 0.60, 0.88]),
                json.dumps({"category": "graph", "dag": "unbroken"})
            ),
            (
                "optic_kernel",
                "Competitive Differentiation vs Legacy MBSE & Spreadsheets",
                "Comprehensive competitive differentiation against market peers: Flow Engineering $62.7M, Istari Digital $81M, Valispace/Altium $15.6M, Violet Labs $14M, and Boeing $161M proposals, replacing manual spreadsheets and legacy MBSE tools.",
                json.dumps([0.76, 0.21, 0.55, 0.90]),
                json.dumps({"category": "competition", "benchmarks": "Flow Engineering $62.7M, Istari Digital $81M, Valispace/Altium $15.6M, Violet Labs $14M, Boeing $161M"})
            ),
            (
                "optic_kernel",
                "Advanced Optical & Thermal Simulation Engine",
                "Real-time physics solvers evaluating thermal gradients, optical wavefront error, and structural stress against aerospace mission profiles instantly.",
                json.dumps([0.80, 0.20, 0.62, 0.94]),
                json.dumps({"category": "simulation", "solvers": "real_time"})
            ),
            # Legacy Tenants for test compatibility
            (
                "agentpress",
                "Vector Knowledge Index v4",
                "Primary embedding space for tenant telemetry, autonomous agent orchestration, and behavioral analytics across distributed nodes.",
                json.dumps([0.15, 0.88, 0.32, 0.74]),
                json.dumps({"category": "telemetry", "version": "4.2"})
            ),
            (
                "timple_ai",
                "Timple Neural Synthesizer",
                "Advanced spatial AI agent framework for predictive workflow automation and real-time visualization dashboards.",
                json.dumps([0.31, 0.62, 0.84, 0.45]),
                json.dumps({"category": "ai_core", "framework": "Timple-v3"})
            ),
            (
                "irukadark",
                "Irukadark Low-Latency Grid",
                "Ultra-fast edge computing mesh engineered to achieve sub-100ms micro-task execution across distributed geographic zones.",
                json.dumps([0.76, 0.21, 0.55, 0.90]),
                json.dumps({"category": "edge", "latency_target_ms": 100})
            )
        ]
        
        cursor.executemany("""
            INSERT INTO knowledge_chunks (tenant_id, title, content, embedding, metadata)
            VALUES (?, ?, ?, ?, ?)
        """, seed_chunks)
        conn.commit()
    conn.close()

def fetch_chunks_for_tenant(tenant_id: str) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    # Enforce strict row-level tenant isolation: WHERE tenant_id = ?
    cursor.execute("""
        SELECT id, tenant_id, title, content, embedding, metadata
        FROM knowledge_chunks
        WHERE tenant_id = ?
    """, (tenant_id.lower().strip(),))
    rows = cursor.fetchall()
    conn.close()
    
    results = []
    for r in rows:
        emb = []
        try:
            if r["embedding"]:
                emb = json.loads(r["embedding"])
        except Exception:
            emb = []
            
        meta = {}
        try:
            if r["metadata"]:
                meta = json.loads(r["metadata"])
        except Exception:
            meta = {}
            
        results.append({
            "chunk_id": r["id"],
            "tenant_id": r["tenant_id"],
            "title": r["title"],
            "content": r["content"],
            "embedding": emb,
            "metadata": meta
        })
    return results
