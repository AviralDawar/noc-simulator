from simulator import Simulator

simulator = Simulator("./examples/traffic.txt", "./examples/delays.txt")
simulator.run()