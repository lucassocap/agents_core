# Agents Core: The Execution Engine

## Purpose
This project houses the autonomous agents that power the Netora Protocol. It is distinct from the Web (Frontend) and Business Logic (Docs). This is the **Code** that runs on Google Cloud.

## Tech Stack (Proposed)
-   **Language**: Python (for AI/ML libraries) or TypeScript (for speed/compatibility).
-   **Framework**: LangGraph or CrewAI.
-   **Infrastructure**: Docker -> Google Cloud Run.

## Modules
1.  **Orchestrator**: The "API Gateway" that receives signals (Webhooks from Netora Web).
2.  **Optimizer (Netora Green)**: Analyzes operational data (Staffing, Inventory).
3.  **Liquidator (Netora Amber)**: Connects to Marketplaces (eBay, Shopify) to sell assets.
4.  **Sentinel (Cicuma Red)**: Intelligence gathering module.
