# M.I.L.E.S 🌌 

Welcome to **M.I.L.E.S.** (Multi-Intelligent Logical Entity System), a dynamic and highly orchestrated Multi-Agent AI system designed to solve complex user queries autonomously. 

## 🗺️ System Architecture

This project is built around the idea of a **multiverse of agents** and specialized entities orchestrating different workflows intelligently. The structure mimics popular comic-book themes of grand design and orchestration:

- **`earth-616.py`**: The default entry point (Main). Your journey starts in this universe.
- **`beyonder.py`**: The ultimate overseer and orchestrator. It sits outside standard agent realms to observe, command, and decide the flow of tasks for sub-agents.
- **`molecule-man.py`**: A core building block and structural handler.
- **`kaven.py`**: The primary analyst who reads user queries and distributes the load to the network.
- **`EDITH.py`**: The tactical assistant (Even Dead, I'm The Hero).
- **`agents/`**: Contains specialized problem-solving entities:
  - `designer.py`
  - `researcher agent(s)`
  - `summariser.py`
  - `the-fact-checker.py`
- **`tools/`**: A versatile toolset enabling web extraction, PDF generation (Markdown to HTML/LaTeX), coherence metric measuring, and more.

## 🚀 Key Features

- **Agent Orchestration**: Handled via custom JSON flows (`flow.json`) directed by high-level agents.
- **Role-based Task Distribution**: Agents have strict domains (Research, Fact-checking, Summarizing, Design).
- **Extensible Tooling Ecosystem**: Equip agents with targeted tools covering local file operations, document conversions, and web extraction.

## 🛠️ Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/Asymptote-Horizon/M.I.L.E.S.git
   ```
2. Set up your Virtual Environment (recommended).
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure your `.env` file (Add required API keys, see `.env.example` if available).
5. Dive into the multiverse by running:
   ```bash
   python universe1/earth-616.py
   ```

---
*Created by the architects of the multiverse.*