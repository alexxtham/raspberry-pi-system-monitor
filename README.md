Raspberry Pi System Monitor & PWM Fan Controller

A real-time system monitoring and temperature-based cooling application developed in Python for the Raspberry Pi 4.

The project monitors system performance, displays live statistics through a terminal dashboard, and controls a cooling fan using pulse-width modulation (PWM).

FEATURES:
- Real-time CPU utilization monitoring
- CPU temperature tracking
- RAM and disk usage monitoring
- System uptime display
- Live terminal dashboard with colored progress bars
- Temperature-based PWM fan-speed control
- Personalized program shutdown and GPIO cleanup
TECHNOLOGIES USED

Hardware:
- Raspberry Pi 4 Model B
- GPIO-controlled cooling fan and compatible control interface
- CPU heatsinks
  
Software:
- Python 3
- Linux system utilities (top,awk,df)
- Rich - terminal dashboard rendering
- RPi.GPIO - GPIO and PWM control
- Git and GitHub - version control

Project Structure:
- monitor.py - Collects system statistics
- dashboard.py - Basic live dashboard
- fancontrol.py - Calculates fan speed from CPU temperature
- barstats.py - Dashboard with percentage bars and fan implementation
- .gitignore

Dashboard Preview:


How It Works:

System Monitoring
- Python uses Linux system utilities through the subprocess module to collect information about the Raspberry Pi's performance.
- The collected information is displayed in a continuously updating terminal dashboard using Rich.

Temperature-Based Fan Control
- The fan controller determines the PWM duty cycle based on CPU temperature.
- The controller reads the current CPU temperature, selects the corresponding duty cycle, and updates the fan control signal. # Note: PWM duty cycle represents the commanded output, not necessarily the fan's actual RPM.

Installation and Usage:

Prerequisites
- Raspberry Pi running a compatible Linux operating system.
- Python 3
- Required Python libraries: Rich and RPi.GPIO.
- Linux utilities used by the monitoring commands.
- Compatible fan control hardware for PWM operation.
