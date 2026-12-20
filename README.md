# mars

<!-- QuickPrompt Solutions CTA -->
<p align="center">
  <a href="https://quickprompt.solutions/plans?utm_source=github&utm_medium=readme&utm_campaign=mars&utm_content=readme_pro"><img alt="Creator Pro $19/mo" src="https://img.shields.io/badge/Creator%20Pro-%2419%2Fmo-f4bc4f?style=for-the-badge"></a>
  <a href="https://quickprompt.solutions/plans?utm_source=github&utm_medium=readme&utm_campaign=mars&utm_content=readme_team"><img alt="Team $79/mo" src="https://img.shields.io/badge/Team-%2479%2Fmo-0f0c29?style=for-the-badge"></a>
  <a href="https://quickprompt.solutions/go/api?utm_source=github&utm_medium=readme&utm_campaign=mars&utm_content=readme_api"><img alt="Metered Governed API $0.25 per run" src="https://img.shields.io/badge/Metered%20API-%240.25%2Frun-2ea44f?style=for-the-badge"></a>
</p>

> **QuickPrompt Solutions**: [Creator Pro, $19/mo](https://buy.stripe.com/14A3cp7P5gZMaNW3IQ8IU0b?client_reference_id=src_gh_mars_pro&utm_source=github&utm_medium=readme&utm_campaign=mars&utm_content=readme_pro) · [Team, $79/mo](https://buy.stripe.com/bJeaERd9pbFsg8g0wE8IU01?client_reference_id=src_gh_mars_team&utm_source=github&utm_medium=readme&utm_campaign=mars&utm_content=readme_team) · [Metered Governed API, $0.25/run](https://quickprompt.solutions/go/api?utm_source=github&utm_medium=readme&utm_campaign=mars&utm_content=readme_api) · [Public proof](https://quickprompt.solutions/proof?utm_source=github&utm_medium=readme&utm_campaign=mars&utm_content=readme_proof)


High-throughput Mars terrain + solar irradiance pipeline.

Includes:
- mars_solar_sim/ : Python components for DEM generation, memory-mapped irradiance compute, Starlink telemetry probe, and CCSDS packetizer
- cuda/ : Optimized CUDA kernel and host launcher for high-throughput execution
- LICENSE-SAEL.txt : Project license (SOVEREIGN AUTHORSHIP ENFORCED LICENSE v1.0)

Quick start (local):
1. Clone:
   git clone https://github.com/cmiller9851-wq/mars.git
   cd mars

2. Python: create a virtualenv and install numpy
   python -m venv venv
   source venv/bin/activate
   pip install numpy

3. Run the memory-mapped CPU kernel (example):
   python -m mars_solar_sim.mars_solar_kernel

4. CUDA:
   - Build the CUDA files with nvcc or CMake if you have CUDA installed.
   - Example (nvcc):
     nvcc -arch=sm_70 cuda/mars_solar_kernel.cu -o cuda/mars_solar_kernel.o
     g++ -shared -o cuda/libmars_solar.so cuda/mars_solar_kernel.o cuda/launch_kernel.cpp -lcudart

Notes and warnings:
- starlink_telemetry.py performs network probes to a Starlink transceiver IP (default 192.168.100.1:9200). Ensure you have authorization to connect to the device and comply with SpaceX/Starlink terms of service.
- The SAEL license restricts copying, redistribution, training AI systems, or creating derivative commercial works without prior written authorization. Confirm license terms and applicability for contributors and consumers.