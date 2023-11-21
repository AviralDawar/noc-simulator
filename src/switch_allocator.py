import numpy as np

class SwitchAllocator():
    def __init__(self, delay, sim_mode):
        if sim_mode == 'PVA':
            self.delay = delay
        else:
            sigma = delay * 0.1
            self.delay = np.clip(np.random.normal(
                delay, sigma), delay - 3 * sigma, delay + 3 * sigma)

    def run(self, simulator_context, cross_bar, router_id):
        for port_name in cross_bar.port_in_use:
            cross_bar.port_in_use[port_name].update()

        for buffer_name, buffer in cross_bar.input_buffers.items():
            if buffer.peek() is None:
                continue
            simulator_context["was_idle"] = False
            simulator_context["logger"].log(
                f"Switch allocator processed {buffer.peek()} from input buffer {buffer_name} @{simulator_context['cycle_number']}")
            simulator_context["logger"].report(
                f"SwitchAllocator | Router: {router_id} | {buffer.peek()} | Delay: {(simulator_context['cycle_number'] - buffer.peek().insertion_cycle) * simulator_context['cycle_delay']}")
            if buffer.peek().type == "head":
                destination = buffer.peek().dest
                x_curr = router_id % 3
                y_curr = router_id // 3
                x_dest = destination % 3
                y_dest = destination // 3

                # XY routing
                if(simulator_context["routing_mode"] == "XY"):
                    target_port_name = None
                    if x_curr < x_dest:
                        target_port_name = "east"
                    elif x_curr > x_dest:
                        target_port_name = "west"
                    elif y_curr < y_dest:
                        target_port_name = "north"
                    elif y_curr > y_dest:
                        target_port_name = "south"
                    else:
                        target_port_name = "pe"
                
                # YX routing
                else:
                    target_port_name = None
                    if y_curr < y_dest:
                        target_port_name = "north"
                    elif y_curr > y_dest:
                        target_port_name = "south"
                    elif x_curr < x_dest:
                        target_port_name = "east"
                    elif x_curr > x_dest:
                        target_port_name = "west"
                    else:
                        target_port_name = "pe"


                if not cross_bar.port_in_use[target_port_name]:
                    cross_bar.port_in_use[target_port_name].imm_set(True)
                    cross_bar.connections[buffer_name] = target_port_name
                else:
                    simulator_context["logger"].log(
                        f"Switch allocator in router {router_id} detected out of order flit {buffer.peek()} from input buffer {buffer_name} @{simulator_context['cycle_number']}")
                    simulator_context["logger"].log(
                        f"\tFlit will be dropped and simulation will continue!")

            elif buffer.peek().type == "tail":
                if cross_bar.port_in_use[cross_bar.connections[buffer_name]]:
                    cross_bar.port_in_use[cross_bar.connections[buffer_name]].set(
                        False)
                else:
                    simulator_context["logger"].log(
                        f"Switch allocator in router {router_id} detected out of order flit {buffer.peek()} from input buffer {buffer_name} @{simulator_context['cycle_number']}")
                    simulator_context["logger"].log(
                        f"\tFlit will be dropped and simulation will continue!")
            elif not cross_bar.port_in_use[cross_bar.connections[buffer_name]]:
                    simulator_context["logger"].log(
                        f"Switch allocator in router {router_id} detected out of order flit {buffer.peek()} from input buffer {buffer_name} @{simulator_context['cycle_number']}")
                    simulator_context["logger"].log(
                        f"\tFlit will be dropped and simulation will continue!")