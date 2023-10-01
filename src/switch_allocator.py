class SwitchAllocator():
	# Set:
	# 	is_switched = False
	# will be used to maintain switching state 
	def __init__(self):
		pass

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
		raise NotImplementedError