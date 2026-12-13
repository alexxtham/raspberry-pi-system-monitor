#This function is made to work within barstats.py
#Simply for controlling fan speed.
#Reads in temp values from get_stats() function.

def fan(temp):
	if temp < 48:
		return 30
	elif temp <60:
		return 50
	elif temp <70:
		return 80
	else:
		return 100

