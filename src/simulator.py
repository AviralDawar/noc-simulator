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

        self.parse_traffic_file(traffic_file_path)
        self.parse_delay_file(delays_file_path)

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


    def run(self):
        simulator_context = {
            "sim_mode": self.sim_mode,
            "routing_mode": self.routing_mode,
            "cycle_number": 0,
            "cycle_delay": self.cycle_delay,
            "logger": Logger()
        }
        for cycle in range(0, self.max_sim_cycles):
            simulator_context["cycle_number"] = cycle

            for processing_element in self.processing_elements:
                processing_element.run(simulator_context)
            for router in self.routers:
                router.run(simulator_context)

        simulator_context["logger"].log(f"Max cycle count reached. Stopping simulator.")
