from flit import *
from router import Router
from processing_element import *
import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats

class Logger():
    def __init__(self):
        self.log_file = open("./log.txt", "w")
        self.report_file = open("./report.txt", "w")

    def __del__(self):
        self.log_file.close()
        self.report_file.close()

    def log(self, string):
        print(string)
        self.log_file.write(f"{string}\n")

    def report(self, string):
        self.report_file.write(f"{string}\n")

    

class Simulator():
    def __init__(
        self, traffic_file_path, delays_file_path,
        sim_mode="PVA", routing_mode="XY", max_sim_cycles=10**6
    ):
        self.routers = [Router(id) for id in range(9)]
        self.processing_elements = [ProcessingElement(id) for id in range(9)]

        for router, processing_element in zip(self.routers, self.processing_elements):
            processing_element.out_port = router.cross_bar.input_buffers["pe"]
            router.cross_bar.out_ports["pe"] = processing_element.input_buffer
        for x in range(3):
            for y in range(3):
                if x > 0:
                    self.routers[x + y*3].cross_bar.out_ports["west"] = \
                        self.routers[(x - 1) + y*3].cross_bar.input_buffers["east"]
                if x < 2:
                    self.routers[x + y*3].cross_bar.out_ports["east"] = \
                        self.routers[(x + 1) + y*3].cross_bar.input_buffers["west"]
                if y > 0:
                    self.routers[x + y*3].cross_bar.out_ports["south"] = \
                        self.routers[x + (y - 1)*3].cross_bar.input_buffers["north"]
                if y < 2:
                    self.routers[x + y*3].cross_bar.out_ports["north"] = \
                        self.routers[x + (y + 1)*3].cross_bar.input_buffers["south"]

        if sim_mode not in ["PVA", "PVS"]:
            raise Exception("Unsupported simulation mode")
        if routing_mode not in ["XY", "YX"]:
            raise Exception("Unsupported routing mode")

        self.sim_mode       = sim_mode
        self.routing_mode   = routing_mode
        self.max_sim_cycles = int(max_sim_cycles)

        if(traffic_file_path == "./examples/traffic.txt"):
            self.parse_traffic_file(traffic_file_path)
            self.parse_delay_file(delays_file_path)
        else:
            self.parse_modified_traffic_file(traffic_file_path)
            self.parse_delay_file(delays_file_path)
            

    def parse_modified_traffic_file(self, traffic_file_path):
        with open(traffic_file_path, 'r') as traffic_file:
            next(traffic_file)
            lines = [line.strip('\n') for line in traffic_file]
            # Sort the lines by cycle number and source
            lines.sort(key=lambda line: (int(line.split()[0]), int(line.split()[1])))

            used_cycles_per_src = {}

            for line in lines:
                cycle_num_str, src_str, raw_packet = line.strip('\n').split()
                cycle_num = int(cycle_num_str)
                src = int(src_str)

                part_size = len(raw_packet) // 3

                # Divide raw_packet into three equal parts
                raw_flit_head = raw_packet[:part_size]
                raw_flit_body = raw_packet[part_size:2*part_size]
                raw_flit_tail = raw_packet[2*part_size:]

                flit_head = Flit(raw_flit_head, int(cycle_num))
                flit_body = Flit(raw_flit_body, int(cycle_num) + 1)
                flit_tail = Flit(raw_flit_tail, int(cycle_num) + 2)

                if src not in used_cycles_per_src:
                    used_cycles_per_src[src] = set()
                if (cycle_num or cycle_num + 1 or cycle_num + 2) in used_cycles_per_src[src]: ## TODO: Check if this is correct
                    raise ValueError(f"Duplicate flit cycle detected for source {src} at cycle {cycle_num}.")
                used_cycles_per_src[src].add(cycle_num)

                self.processing_elements[src].flit_buffer.append((int(cycle_num), flit_head))
                self.processing_elements[src].flit_buffer.append((int(cycle_num) + 1, flit_body))
                self.processing_elements[src].flit_buffer.append((int(cycle_num) + 2, flit_tail))



    def parse_traffic_file(self, traffic_file_path):
        with open(traffic_file_path, 'r') as traffic_file:
            next(traffic_file)

            lines = [line.strip('\n') for line in traffic_file]
            # Sort the lines by cycle number and source
            lines.sort(key=lambda line: (int(line.split()[0]), int(line.split()[1])))

            expected_flit_type_per_src = {}
            next_flit_type = {"head": "body", "body": "tail", "tail": "head"}
            used_cycles_per_src = {}

            for line in lines:
                cycle_num_str, src_str, _, raw_flit = line.strip('\n').split()
                cycle_num = int(cycle_num_str)
                src = int(src_str)
                flit_obj = Flit(raw_flit, int(cycle_num))

                if src not in used_cycles_per_src:
                    used_cycles_per_src[src] = set()
                if cycle_num in used_cycles_per_src[src]:
                    raise ValueError(f"Duplicate flit cycle detected for source {src} at cycle {cycle_num}.")
                used_cycles_per_src[src].add(cycle_num)

                if src not in expected_flit_type_per_src:
                    expected_flit_type_per_src[src] = "head"
                
                if flit_obj.type != expected_flit_type_per_src[src]:
                    raise ValueError(f"Unexpected flit type for source {src}. Expected {expected_flit_type_per_src[src]}, got {flit_obj.type}.")

                expected_flit_type_per_src[src] = next_flit_type[flit_obj.type]
                self.processing_elements[src].flit_buffer.append((int(cycle_num), flit_obj))

            for src, expected_type in expected_flit_type_per_src.items():
                if expected_type != "head":
                    raise ValueError(f"Incomplete flit sequence for source {src}. Last flit was not a 'tail'.")

    def parse_delay_file(self, delays_file_path):

        if self.sim_mode == 'PVA':
            with open(delays_file_path, 'r') as delays_file:
                next(delays_file)
                sa_delay, xbar_delay, buffer_delay = list(map(int, delays_file.readline().strip('\n').split()))
                self.cycle_delay = max(sa_delay, xbar_delay, buffer_delay)
                self.router_delays = [self.cycle_delay]*9

        elif self.sim_mode == 'PVS':
                next(delays_file)
                sa_delay, xbar_delay, buffer_delay = list(map(int, delays_file.readline().strip('\n').split()))
                self.cycle_delay = max(sa_delay, xbar_delay, buffer_delay)

                mean = self.cycle_delay
                sigma = 0.1*self.cycle_delay
                
                x = np.linspace(mean - 3*sigma, mean + 3*sigma, 9)
                self.router_delays = stats.norm.pdf(x, mean, sigma)

    def flits_graph(self):
        connections = [f"{i}-{port}" for i in range(9) for port in ["north", "south", "west", "east", "pe"]]
        pva_data = [router.cross_bar.flits_sent[conn] for router in self.routers for conn in connections]
        pvs_data = [router.cross_bar.flits_sent[conn] for router in self.routers for conn in connections]
        pva_data = np.array(pva_data).reshape((9, -1))
        pvs_data = np.array(pvs_data).reshape((9, -1))
        plt.figure(figsize=(12, 6))
        index = np.arange(len(connections))
        for i, (data, label) in enumerate(zip([pva_data, pvs_data], ['PVA', 'PVS'])):
            plt.bar(index + i * 0.35, data[i], 0.35, alpha=0.7, label=label)
        plt.xlabel('Connections')
        plt.ylabel('Number of Flits Sent')
        plt.title('Flits Sent Over Connections')
        plt.xticks(index + 0.35 / 2, connections, rotation=45)
        plt.legend()
        plt.tight_layout()
        plt.savefig("graph1.png")
        plt.show()


    def latency_graph(self, pva_latencies, pvs_latencies):
        plt.figure(figsize=(10, 6))
        plt.plot(pva_latencies, label='PVA', marker='o')
        plt.plot(pvs_latencies, label='PVS', marker='x')
        plt.xlabel('Packets Sent')
        plt.ylabel('Latency (Clock Cycles)')
        plt.title('Packet Transfer Latency')
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig("graph2.png")
        plt.show()

    def run(self):
        simulator_context = {
            "sim_mode": self.sim_mode,
            "routing_mode": self.routing_mode,
            "cycle_number": 0,
            "cycle_delay": self.cycle_delay,
            "logger": Logger()
        }
        pva_latencies = []
        pvs_latencies = []
        for cycle in range(0, self.max_sim_cycles):
            simulator_context["cycle_number"] = cycle

            for processing_element in self.processing_elements:
                processing_element.run(simulator_context)
            for router in self.routers:
                router.run(simulator_context)
                for connection, flits_sent in router.cross_bar.flits_sent.items():
                    if self.sim_mode == 'PVA':
                        if isinstance(flits_sent, (list, tuple)):  
                            for flit in flits_sent: 
                                if flit.arrival_time is not None:
                                    latency = cycle - flit.arrival_time 
                                    pva_latencies.append(latency)
                    elif self.sim_mode == 'PVS':
                        if isinstance(flits_sent, (list, tuple)): 
                            for flit in flits_sent: 
                                if flit.arrival_time is not None:
                                    latency = cycle - flit.arrival_time 
                                    pvs_latencies.append(latency)

        self.flits_graph()
        self.latency_graph(pva_latencies, pvs_latencies)
        simulator_context["logger"].log(f"Max cycle count reached. Stopping simulator.")
