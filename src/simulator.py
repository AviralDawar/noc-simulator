from flit import *
from processing_element import *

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
        self.traffic_file_path = traffic_file_path
        self.delays_file_path = delays_file_path
        if sim_mode is not None:
            self.sim_mode = sim_mode
        if sim_mode is not None:
            self.routing_mode = routing_mode
        if sim_mode is not None:
            self.max_sim_cycles = max_sim_cycles
        #raise NotImplementedError

    # Prase the traffic file called from init 
    def parse_traffic_file(self, traffic_file_path):

        traffic_file = open(traffic_file_path, 'r')
        traffic_list = []

        lst = traffic_file.readlines()

        for i in lst:
            # print(i.strip('\n').split())
            traffic_list.append(i.strip('\n').split())

        processingele = ProcessingElement()

        for i in traffic_list:
            cycle_num = i[0]
            if i[3][-2:] == '00':
                flit = Flit()
                flit.type = 'head'
                flit.src = i[1]
                flit.dest = i[2]

            elif i[3][-2:] == '01':
                flit = Flit()
                flit.type = 'body'
                flit.payload = sum(x * 2**i for i, x in enumerate(reversed(i[3][:-2])))

            elif i[3][-2:] == '10':
                flit = Flit()
                flit.type = 'tail'
 
            processingele.flit_buffer.append((cycle_num, flit))

        #raise NotImplementedError

    # Parse the delays file called from init
    def parse_delay_file(self, delays_file_path):

        delay_file = open(delays_file_path, 'r')
        delay_list = []

        lst = delay_file.readlines()

        for i in lst:
            # print(i.strip('\n').split())
            delay_list.append(i.strip('\n').split())


        time_period_cycle = []
        for i in delay_list:
            time_period_cycle.append(max(i))
        
        print(time_period_cycle)

        self.cycle_speed = max(time_period_cycle)

        #raise NotImplementedError

    def run(self):
        simulator_context = {
            "sim_mode": self.sim_mode,
            "routing_mode": self.routing_mode,
            "cycle_number": 0,
            "cycle_speed": self.cycle_speed
        }
        for cycle in range(0, self.max_sim_cycles):
            simulator_context["cycle_number"] = cycle

            for processing_element in self.processing_elements:
                processing_element.run(simulator_context)
            for router in self.routers:
                router.run(simulator_context)

if __name__ == '__main__':
    file = 'delay.txt'
    sim = Simulator(file, file)
    sim.parse_delay_file(file)
