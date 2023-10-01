def CrossBar():
	# Set:
	# 	output_ports = 	{
	# 		"north" : None,
	# 		"south" : None,
	# 		"west"  : None,
	# 		"east"  : None,
	# 	}
	#		input_buffers = {
	# 		"north" : Buffer(),
	# 		"south" : Buffer(),
	# 		"west"  : Buffer(),
	# 		"east"  : Buffer(),
	# 	}
	#		active_input_buffer = None
	#		active_output_port	= None
	# These will be used to store the connected
	# ports and the input buffers
	def __init__(self):
		raise NotImplementedError

	# If the active ports are None i.e. the cross bar
	# is not connected do nothing. Else pop a flit
	# from the active_input_buffer and push it into the 
	# active_output_port
	def run(self, simulator_context):
		raise NotImplementedError