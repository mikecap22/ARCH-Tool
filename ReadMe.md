# ARCH Systemic L&D Framework Diagnostic

The ARCH Framework (Aligned Resource & Capability Hierarchy) is a diagnostic engine designed to move Learning and Development from a "service desk" model to a "system design" model. This tool identifies the binding constraints within an organization's capability ecosystem and provides a logical sequence for intervention.

## The Logic
Most L&D failures occur because organizations try to solve foundational problems with top-layer solutions; for example, buying an AI platform to fix a strategy problem. This tool enforces a foundational priority:

1. **Alignment:** Strategic; Business goals.
2. **Governance:** Intake and decision rights.
3. **Architecture:** Work-to-capability mapping.
4. **Experience:** Behavior change in the flow of work.
5. **Enablement:** Tech; Data; and AI acceleration.

## Project Structure
* `arch.py`: The Streamlit-based user interface and data persistence layer.
* `engine.py`: The core logic engine containing the diagnostic rules and recovery protocols.
* `requirements.txt`: The dependency list for deployment.
* `arch_diagnostic_log.csv`: (Generated) A local dataset that logs every diagnostic run for future analysis.

## Technical Setup
To run this project locally, ensure you have Python 3.8+ installed.

1. **Clone the repository:**
   ```bash
   git clone <your-repo-link>
   cd <your-repo-folder>

2. **Install dependancies:**
   ```bash
   pip install -r requirements.txt
   
3. **Launch the application:**
    ```bash
    streamlit run arch.py

The Four Lenses
The diagnostic output follows a strict sequential logic:

Outcome Lens: What business metric must move?

Constraint Lens: Is the bottleneck actually a skill gap?

Leverage Lens: Where is the smallest move with the biggest impact?

Amplification Lens: What will AI accelerate (clarity or chaos)?

Author: Michael Cappello

***Designed for system designers who prefer grit over fluff. Use it as a guide; not a cage.***
