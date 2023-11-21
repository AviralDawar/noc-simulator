from simulator import Simulator

simulator = Simulator("./examples/traffic.txt",
                      "./examples/delays.txt", max_sim_cycles=100, routing_mode="YX")
simulator.run()
simulator = Simulator("./examples/traffic.txt",
                      "./examples/delays.txt", max_sim_cycles=100, sim_mode="PVS", routing_mode="YX")
simulator.run()
