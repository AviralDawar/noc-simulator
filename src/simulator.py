from flit import *
from router import Router
from processing_element import *
import matplotlib.pyplot as plt

class Logger():
    def __init__(self, sim_mode):
        self.log_file = open(f"./log-{sim_mode}.txt", "w")
        self.report_file = open(f"./report-{sim_mode}.txt", "w")

    def __del__(self):
        self.log_file.close()
        self.report_file.close()

    def log(self, string):
        # print(string)
        self.log_file.write(f"{string}\n")

    def report(self, string):
        self.report_file.write(f"{string}\n")


class Simulator():
    def __init__(
        self, traffic_file_path, delays_file_path,
        sim_mode="PVA", routing_mode="XY", max_sim_cycles=10**6
    ):
        if sim_mode not in ["PVA", "PVS"]:
            raise Exception("Unsupported simulation mode")
        if routing_mode not in ["XY", "YX"]:
            raise Exception("Unsupported routing mode")

        self.sim_mode       = sim_mode
        self.routing_mode   = routing_mode
        self.max_sim_cycles = int(max_sim_cycles)
        self.sa_delay       = 1 
        self.xbar_delay     = 1 
        self.buffer_delay   = 1
            
        self.parse_delay_file(delays_file_path)
        self.routers = [Router(id, self.buffer_delay, self.sa_delay, self.xbar_delay, sim_mode) for id in range(9)]
        self.processing_elements = [ProcessingElement(id) for id in range(9)]
        if(traffic_file_path == "./examples/traffic.txt"):
            self.parse_traffic_file(traffic_file_path)
        else:
            self.parse_modified_traffic_file(traffic_file_path)

        for router, processing_element in zip(self.routers, self.processing_elements):
            processing_element.out_port = router.cross_bar.input_buffers["pe"]
            router.cross_bar.out_ports["pe"] = processing_element.input_buffer
        for x in range(3):
            for y in range(3):
                if x > 0:
                    self.routers[x + y*3].cross_bar.out_ports["west"] = \
                        self.routers[(x - 1) + y *
                                     3].cross_bar.input_buffers["east"]
                if x < 2:
                    self.routers[x + y*3].cross_bar.out_ports["east"] = \
                        self.routers[(x + 1) + y *
                                     3].cross_bar.input_buffers["west"]
                if y > 0:
                    self.routers[x + y*3].cross_bar.out_ports["south"] = \
                        self.routers[x + (y - 1) *
                                     3].cross_bar.input_buffers["north"]
                if y < 2:
                    self.routers[x + y*3].cross_bar.out_ports["north"] = \
                        self.routers[x + (y + 1) *
                                     3].cross_bar.input_buffers["south"]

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

                flit_head = Flit(raw_flit_head, int(cycle_num), f"pe-{int(src_str)}")
                flit_body = Flit(raw_flit_body, int(cycle_num) + 1, f"pe-{int(src_str)}")
                flit_tail = Flit(raw_flit_tail, int(cycle_num) + 2, f"pe-{int(src_str)}")

                if src not in used_cycles_per_src:
                    used_cycles_per_src[src] = set()
                # if (cycle_num or cycle_num + 1 or cycle_num + 2) in used_cycles_per_src[src]: ## TODO: Check if this is correct
                #     raise ValueError(f"Duplicate flit cycle detected for source {src} at cycle {cycle_num}.")
                used_cycles_per_src[src].add(cycle_num)

                self.processing_elements[src].flit_buffer.append((int(cycle_num), flit_head))
                self.processing_elements[src].flit_buffer.append((int(cycle_num) + 1, flit_body))
                self.processing_elements[src].flit_buffer.append((int(cycle_num) + 2, flit_tail))

    def parse_traffic_file(self, traffic_file_path):
        with open(traffic_file_path, 'r') as traffic_file:
            next(traffic_file)

            lines = [line.strip('\n') for line in traffic_file]
            # Sort the lines by cycle number and source
            lines.sort(key=lambda line: (
                int(line.split()[0]), int(line.split()[1])))

            expected_flit_type_per_src = {}
            next_flit_type = {"head": "body", "body": "tail", "tail": "head"}
            used_cycles_per_src = {}

            for line in lines:
                cycle_num_str, src_str, _, raw_flit = line.strip('\n').split()
                cycle_num = int(cycle_num_str)
                src = int(src_str)
                flit_obj = Flit(raw_flit, int(cycle_num), f"pe-{int(src_str)}")

                if src not in used_cycles_per_src:
                    used_cycles_per_src[src] = set()
                if cycle_num in used_cycles_per_src[src]:
                    raise ValueError(
                        f"Duplicate flit cycle detected for source {src} at cycle {cycle_num}.")
                used_cycles_per_src[src].add(cycle_num)

                if src not in expected_flit_type_per_src:
                    expected_flit_type_per_src[src] = "head"

                if flit_obj.type != expected_flit_type_per_src[src]:
                    raise ValueError(
                        f"Unexpected flit type for source {src}. Expected {expected_flit_type_per_src[src]}, got {flit_obj.type}.")

                expected_flit_type_per_src[src] = next_flit_type[flit_obj.type]
                self.processing_elements[src].flit_buffer.append(
                    (int(cycle_num), flit_obj))

            for src, expected_type in expected_flit_type_per_src.items():
                if expected_type != "head":
                    raise ValueError(
                        f"Incomplete flit sequence for source {src}. Last flit was not a 'tail'.")

    def parse_delay_file(self, delays_file_path):

        with open(delays_file_path, 'r') as delays_file:
            next(delays_file)
            self.sa_delay, self.xbar_delay, self.buffer_delay = list(
                map(int, delays_file.readline().strip('\n').split()))
            self.cycle_delay = max(self.sa_delay, self.xbar_delay, self.buffer_delay)

    def plot_flits_over_connections(self, flit_travel_record):
        plt.figure(figsize=(10, 8))
        plt.title('Number of Flits over each connection')
        plt.xlabel('Connections')
        plt.ylabel('Number of Flits Sent')
        plt.title('Flits Sent Over Connections')
        plt.xticks(range(len(flit_travel_record)), list(flit_travel_record.keys()), rotation=90)
        plt.bar(range(len(flit_travel_record)), list(flit_travel_record.values()), align='center')
        plt.tight_layout()
        plt.savefig(f"flit-graph-{self.sim_mode}.png")

    def plot_flit_latencies(self, arrived_flit_buffer):
        latencies = [flit.latency for flit in arrived_flit_buffer]
        plt.figure(figsize=(10, 8))
        plt.title('Packet Transfer Latency')
        plt.xlabel('Packets Sent')
        plt.ylabel('Latency (Clock Cycles)')
        plt.grid(True)
        plt.plot(latencies, label=self.sim_mode, marker='o')
        plt.tight_layout()
        plt.savefig(f"latency-graph-{self.sim_mode}.png")

    def generate_graphs(self, simulator_context):
        self.plot_flits_over_connections(simulator_context["flit_travel_record"])
        self.plot_flit_latencies(simulator_context["arrived_flit_buffer"])

    def run(self):
        simulator_context = {
            "sim_mode": self.sim_mode,
            "routing_mode": self.routing_mode,
            "cycle_number": 0,
            "cycle_delay": self.cycle_delay,
            "arrived_flit_buffer": [],           # all flits that have reached their target pe
            "flit_travel_record": {},            # the number of flits that travelled through a connection
            "was_idle": True,
            "logger": Logger(self.sim_mode)
        }
        
        for element_id in range(9):
            if (element_id + 3) < 9:
                simulator_context["flit_travel_record"][f"r-{element_id}---r-{element_id + 3}"] = 0
            if (element_id + 1) % 3 != 0:
                simulator_context["flit_travel_record"][f"r-{element_id}---r-{element_id + 1}"] = 0
            simulator_context["flit_travel_record"][f"pe-{element_id}---r-{element_id}"] = 0

        for cycle in range(0, self.max_sim_cycles):
            simulator_context["cycle_number"] = cycle
            simulator_context["was_idle"] = True

            for processing_element in self.processing_elements:
                processing_element.run(simulator_context)
            for router in self.routers:
                router.run(simulator_context)
            if simulator_context["was_idle"]:
                simulator_context["logger"].log(
                        f"Current cycle was idle @{simulator_context['cycle_number']}")
                    

        self.generate_graphs(simulator_context)
        simulator_context["logger"].log(
            f"Max cycle count reached. Stopping simulator.")
