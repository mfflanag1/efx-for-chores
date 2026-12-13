# EFX for five agents with bi-valued chores

[Paper](five_unrestricted/output/pdf/efx-five-agents.pdf) | [Proof files and use](five_unrestricted/README.md) | [Independent verification](five_unrestricted/review/REPORT.md)

Keep both folders together. From five_unrestricted run python3 -B replay.py for the mathematical checks. The optional flags --all --regenerate also rebuild the small inputs and run the stress and rejection tests. The three large binary files are generated locally. No network service is needed. The check requires Python 3.10+ and a C++17 compiler. See the guide for full requirements.

The five_agent_2111 folder contains the checks and evidence for Sections 6 and 7. Historical reviews in that folder apply to the earlier repeated-row result. The paper above proves the result for all five-agent common positive pairs.
