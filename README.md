# Raspberry Pi System Monitor & PWM Fan Controller

A real-time system monitoring and temperature-based cooling application developed in Python for the Raspberry Pi 4.

The project monitors system performance, displays live statistics through a terminal dashboard, and controls a cooling fan using pulse-width modulation (PWM).

## FEATURES:
- Real-time CPU utilization monitoring
- CPU temperature tracking
- RAM and disk usage monitoring
- System uptime display
- Live terminal dashboard with colored progress bars
- Temperature-based PWM fan-speed control
- Personalized program shutdown and GPIO cleanup
## TECHNOLOGIES USED

### Hardware:
- Raspberry Pi 4 Model B
- GPIO-controlled cooling fan and compatible control interface
- fan used: [52Pi/ Ultra Thin Ice Tower Cooler Cooling Fan for Raspberry Pi 4 Model B CPU Fan]
- CPU heatsinks
  
### Software:
- Python 3
- Linux system utilities (top,awk,df)
- Rich - terminal dashboard rendering
- RPi.GPIO - GPIO and PWM control
- Git and GitHub - version control

## REFERENCES
-[52pi Fan Documentation](https://wiki.52pi.com/index.php?title=EP-0163)

## Project Structure
- monitor.py - Collects system statistics
- dashboard.py - Basic live dashboard
- fancontrol.py - Calculates fan speed from CPU temperature
- barstats.py - Dashboard with percentage bars and fan implementation
- .gitignore

### dashboard.py preview:
<img width="172" height="115" alt="image" src="https://github.com/user-attachments/assets/ca176c38-bc8e-4a73-8242-1e18d877528f" />

### barstats.py preview:
<img width="637" height="126" alt="image" src="https://github.com/user-attachments/assets/7942e7bd-7d98-4190-85f6-d8fc416f219b" />

### fanless:
<img width="637" height="113" alt="image" src="https://github.com/user-attachments/assets/04f363ac-b265-4b04-acd9-e861605b9b3e" />

## How It Works:

### System Monitoring
- Python uses Linux system utilities through the subprocess module to collect information about the Raspberry Pi's performance.
- The collected information is displayed in a continuously updating terminal dashboard using Rich.

### Temperature-Based Fan Control
- The fan controller determines the PWM duty cycle based on CPU temperature.
- The controller reads the current CPU temperature, selects the corresponding duty cycle, and updates the fan control signal. # Note: PWM duty cycle represents the commanded output, not necessarily the fan's actual RPM.

## Installation and Usage:

### Prerequisites
- Raspberry Pi running a compatible Linux operating system.
- Python 3
- Required Python libraries: Rich and RPi.GPIO.
- Linux utilities used by the monitoring commands.
- Compatible fan control hardware for PWM operation.

## Running the Application:

### Clone the repository
git clone https://github.com/alexxtham/raspberry-pi-system-monitor.git
cd raspberry-pi-system-monitor

## Launch the basic dashboard
python3 dashboard.py

## Launch the dashboard with the percentage bars
python3 barstats.py (for pi without CPU fan) python3 fanless_barstats.py

- The fan_integrated version requires compatible, correctly connected GPIO hardware. Verify pin assignments, PWM frequency, and power requirements before operating it.
- Press Ctrl+C to exit the application.

## Future Improvements
- Performance graphs
- Smoother fan control instead of fixed thresholds
- Improved dashboard interface

## Project Goals
- This project was developed to gain hands-on experience with Linux, Python, and hardware monitoring.
- It combines system-level programming with embedded hardware control.
