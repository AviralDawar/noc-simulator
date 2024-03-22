# NoC Simulator Usage:
A cycle accurate simulator for network-on-chip(NoC) router and mesh with provision to study the impact of process variations.
It models routers, processing elements (PEs), and flit-based communication. 
The simulator supports different simulation and routing modes, and can generate detailed logs and reports for analysis.

# Working of the Simulator
- Routers and Processing Elements: Simulates a 3x3 grid of routers and PEs.
- Flit-based Communication: Supports head, body, and tail flits for packetized data transfer.
- Customizable Simulation Modes: Includes 'PVA' (Peak Value Analysis) and 'PVS' (Probabilistic Value Simulation) modes.
- Routing Algorithms: Supports 'XY' and 'YX' routing algorithms.
- Extensive Logging: Generates logs and reports for detailed analysis of the simulation.

# Building Instructions
- The simulator is written in Python
- Requires no specific building or compilation steps.
- Ensure that Python (version 3.x) is installed on your system.

# Usage Instructions
usage: main.py [-h] -t TRAFFIC_FILE -d DELAYS_FILE -r {XY,YX}

Simulator for evaluating traffic with routing algorithms

Options: 
- -t TRAFFIC_FILE, --traffic-file TRAFFIC_FILE: path to traffic file, containing cycle, source, destination, and flit (traffic conditions):
- -d DELAYS_FILE or --delays-file DELAYS_FILE: path to the delays file containing switch allocato delayr, crossbar delay, and buffer delay
- -r {XY,YX} or --routing-algorithm {XY,YX}: specifies choice of routing algorithm, whether XY routing or YX routing


## Dependencies 
Install required modules using the requirements.txt file

``` pip install -r requirements.txt ```