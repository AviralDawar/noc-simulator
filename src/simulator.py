class Simulator():

    # Set:
    #   routers             = []
    #   processing_elements = []
    #   cycle_speed         = 1
    #   sim_mode            = "PVA"  , should be one of PVA or PVS
    #   routing_mode        = "XY"   , should be one of XY or YX
    #   max_sim_ticks       = 10**6  , should be an integer
    # Create two arrays of processing elements and routers with 
    # 9 ProcessingElements and 9 routers respectively.
    # Interconnect the processing elements and routers with each other.
    # Parse the traffic file and add flits to the flit_buffer of the processing
    # elements. 
    # Parse the delays file and set the cycle_speed of the simulator
    def __init__(
            self, traffic_file_path, delays_file_path, 
            sim_mode="PVA", routing_mode="XY", max_sim_cycles=10**6
        ):
        raise NotImplementedError

    # Prase the traffic file called from init 
    def parse_traffic_file(self, traffic_file_path):
        raise NotImplementedError

    # Parse the delays file called from init
    def parse_delay_file(self, delays_file_path):
        raise NotImplementedError

    def run(self):
        simulator_context = {
            "sim_mode": self.sim_mode,
            "routing_mode": self.routing_mode,
            "cycle_number": 0
        }
        for cycle in range(0, self.max_sim_cycles):
            simulator_context["cycle_number"] = cycle
            for processing_element in self.processing_elements:
                processing_element.run(simulator_context)
            for router in self.routers:
                router.run(simulator_context)