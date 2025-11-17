# Hacker Tool Simulator

A command-line application to simulate the output of common penetration testing tools for video shoots, presentations, or training purposes. The output is designed to look realistic with appropriate timings and visual elements.

## Features

- Realistic, dynamic output for various hacking tools.
- Command-line interface to select the tool to simulate.
- A loop mode to run simulations continuously.
- Easy to install and run.

## Available Tools

- `nmap`
- `sqlmap`
- `hashcat`
- `john` (John the Ripper)
- `metasploit`
- `responder`
- `airodump`

## Installation

This project uses `uv` for package management and installation.

1.  **Create and activate a virtual environment:**
    ```bash
    # Navigate to the project directory
    cd /path/to/hacker-simulator

    # Create the virtual environment
    uv venv
    
    # Activate it
    source .venv/bin/activate
    ```

2.  **Install the package:**
    Once the virtual environment is activated, install the package using `uv`.
    ```bash
    uv pip install .
    ```

## Usage

The simulator is run from the command line, specifying the tool you wish to simulate.

### Running a Single Simulation

To run a simulation once, use the following command, replacing `<toolname>` with the name of the desired tool.

```bash
hacker-simulator <toolname>
```

**Example:**
```bash
hacker-simulator airodump
```

### Running in a Loop

To run a simulation continuously, add the `-l` or `--loop` flag. The simulation will restart automatically until you stop it with `Ctrl+C`.

```bash
hacker-simulator <toolname> --loop
```

**Example:**
```bash
hacker-simulator nmap -l
```

### Listing Available Tools

To see a list of all available tools and usage examples, run the command without any arguments:
```bash
hacker-simulator
```
