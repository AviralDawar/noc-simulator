from simulator import Simulator
import argparse

parser = argparse.ArgumentParser(description="Simulator for evaluating traffic with routing algorithms")
parser.add_argument('-t', '--traffic-file', required=True, help='Path to the traffic file')
parser.add_argument('-d', '--delays-file', required=True, help='Path to the delays file')
parser.add_argument('-r', '--routing-algorithm', choices=['XY', 'YX'], required=True, help='Choice of routing algorithm (XY or YX)')
args = parser.parse_args()

traffic_file_path = args.traffic_file
delays_file_path = args.delays_file
routing_algorithm = args.routing_algorithm

simulator = Simulator(traffic_file_path,
                      delays_file_path, max_sim_cycles=500, routing_mode=routing_algorithm)
simulator.run()
simulator = Simulator(traffic_file_path,
                      delays_file_path, max_sim_cycles=500, routing_mode=routing_algorithm, sim_mode="PVS")
simulator.run()
