class SwitchAllocator():
	# Set:
	# is_switched = False
	# will be used to maintain switching state 
	def __init__(self):
		self.is_switched = False

		# Use peek to check the buffers do not pop the flits.
		
    	# if is_switched = True and the flit at the active input port
		# of the cross bar is a body flit do nothing, else if it is a
		# tail flit make is_switched = False.
		# When is_switched = False check all input buffers for a head flit
		# if a head flit is found create a connection based on the routing
		# algorithm.
		# If is_switched = True and the connected port has a head flit raise 
		# an error 
		#
		# Example XY Routing
		# - x = id % 3
		# - y = id // 3
		# - if target-x != router-x move horizontal
		# - else move verticaly  
		# - if match send to local port 
	def run(self, simulator_context, cross_bar):

		if(self.is_switched == False):
			for buffer_name, buffer in cross_bar.input_buffers.items():
				#in case of a body flit, do nothing
				if(buffer.peek().type == "head"):
					#implement the routing algorithm
					
					cross_bar.active_input_buffer = (buffer_name, buffer)

					destination = buffer.peek().dest
					x_curr = simulator_context.router_id % 3
					y_curr = simulator_context.router_id // 3
					x_dest = destination % 3
					y_dest = destination // 3

					# currently implementing XY routing

					if(x_curr == x_dest and y_curr == y_dest):
						cross_bar.active_output_port = cross_bar.output_ports["pe"]
					elif(x_curr != x_dest):
						cross_bar.active_output_port = cross_bar.output_ports["east"]
					else:
						cross_bar.active_output_port = cross_bar.output_ports["south"]
		
		else:
			buffer_name, buffer = cross_bar.active_input_buffer
			if(buffer.peek().type == "body"):   #body flit
				pass 
			
			elif(buffer.peek().type == "tail"): #tail flit
				self.is_switched = False

			else: 								#head flit
				raise NotImplementedError

		

		raise NotImplementedError
	


'''
There are 3 cycles that have to be done - 
-the flit enters the buffers, then if it is a header-flit, 
-it gets decoded by the SA unit. 
-Then, the crossbar gets switched accordingly, and the flit passes through XBAR to the next node.
'''
