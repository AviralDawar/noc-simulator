from simulator import Simulator

simulator = Simulator("./examples/traffic.txt",
                      "./examples/delays.txt", max_sim_cycles=100)
simulator.run()
