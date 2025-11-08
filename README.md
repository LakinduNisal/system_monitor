# System Usage Monitor

A simple, cross-platform terminal-based system monitor that displays real-time CPU, RAM, and network usage statistics.

![System Monitor](https://img.shields.io/badge/Python-3.6+-blue.svg) ![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)

## Features

- **Real-time CPU usage** percentage
- **Memory utilization** with used/total GB display
- **Network speeds** (download/upload) in MB/s
- **Cross-platform** compatibility (Windows, Linux, macOS)
- **Lightweight** with no external dependencies beyond psutil
- **Auto-refreshing** display with clean screen updates

## Requirements

- Python 3.6 or higher
- `psutil` library

## Installation

1. **Clone or download** this script to your local machine

2. **Install the required dependency**:
   ```bash
   pip install psutil
   ```

   If you encounter issues with pip, try:
   ```bash
   python -m pip install psutil
   ```

## Usage

Run the script from your terminal/command prompt:

```bash
python system_monitor.py
```

**To exit**: Press `Ctrl + C`

## Output Example

```
==================================================
SYSTEM USAGE MONITOR
==================================================
CPU usage :  15.3 %
RAM usage :  67.8 %  (5.34 / 7.88 GB)
Download  :  0.45 MB/s
Upload    :  0.12 MB/s 

(Ctrl+C to quit)
```

## How It Works

The script continuously monitors your system by:

- **CPU**: Using `psutil.cpu_percent()` for instantaneous CPU utilization
- **RAM**: Reading `psutil.virtual_memory()` for memory statistics
- **Network**: Measuring bytes transferred over 1-second intervals to calculate real-time speeds
- **Display**: Clearing and refreshing the terminal every second for a clean, updating view

## Technical Details

- **Update Interval**: 1 second (determined by network measurement)
- **Memory Units**: GB (Gigabytes)
- **Network Units**: MB/s (Megabytes per second)
- **Compatibility**: Works on Windows (`cls`), Linux/macOS (`clear`)

## Troubleshooting

### Common Issues

1. **"psutil not found" error**:
   ```bash
   pip install psutil
   ```

2. **Permission errors** (Linux/macOS):
   ```bash
   chmod +x system_monitor.py
   ```

3. **Python not found**:
   - Ensure Python 3.6+ is installed and in your PATH
   - Try `python3` instead of `python` on some systems

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

---

**Note**: This monitor shows real-time usage. Network speeds represent current data transfer rates, not maximum connection speeds.