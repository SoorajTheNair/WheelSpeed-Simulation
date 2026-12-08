# Wheel Speed Measurement and Simulation using MATLAB Simulink
Team Members:

-Sooraj Nair

-Arya Kubde

-Atharva Pardeshi

A hardware-based wheel speed simulation and measurement system using an Arduino Uno, Raspberry Pi Pico and MATLAB Simulink. The project emulates the digital pulse output of an automotive Hall-effect wheel speed sensor and calculates wheel rotational speed (RPM) and linear speed (km/h) from the measured pulse frequency.

## Overview

The Raspberry Pi Pico generates a pulse train representing the output of a rotating wheel's speed sensor. The Arduino Uno measures the frequency of this signal using its input capture interface. A Simulink model converts the measured frequency into wheel RPM and vehicle speed, and visualizes the results using Scope and Display blocks.

This setup allows the wheel speed measurement logic to be tested without a physical rotating wheel or Hall-effect sensor.

## System architecture

```mermaid
flowchart LR
    A[Raspberry Pi Pico] -->|Simulated Hall sensor pulses| B[Arduino Uno - Pin 8]
    B -->|Measured frequency| C[Simulink wheel speed calculation]
    C --> D[Wheel RPM]
    C --> E[Speed in km/h]
    D --> F[Scope and Display]
    E --> G[Scope and Display]
```

## Simulink model

![Simulink Model](./Images/simulink-model.png)

The model consists of:

- An Arduino frequency/duty-cycle measurement block configured for digital pin 8.
- A constant block defining the number of pulses per wheel revolution.
- A constant block defining the wheel radius in metres.
- A MATLAB Function block (`wheel_speed`) that calculates RPM and speed in km/h.
- Scope and Display blocks for monitoring the calculated outputs.

## Hardware and software

| Hardware | Software |
| --- | --- |
| Arduino Uno | MATLAB |
| Raspberry Pi Pico (RP2040) | Simulink |
| Jumper wires | Simulink Support Package for Arduino Hardware |
| USB cables | Pico firmware development environment (as used for the pulse generator) |

## Hardware connections

| Raspberry Pi Pico | Arduino Uno |
| --- | --- |
| GPIO configured as pulse output | Digital pin 8 (frequency input) |
| GND | GND |

Power the boards through their respective USB connections. The boards must share a common ground. The Pico uses 3.3 V GPIO; do not feed a 5 V Arduino output into a Pico GPIO. Use only the Pico GPIO configured in your pulse generator firmware.

## Mathematical model

Let:

- `f` = measured pulse frequency (Hz)
- `N` = number of pulses per wheel revolution
- `r` = wheel radius (m)

Wheel rotational speed:

$$
\mathrm{RPM} = \frac{60f}{N}
$$

Wheel linear speed (assuming rolling without slip):

$$
v_{\mathrm{m/s}} = \frac{2\pi r f}{N}
$$

Vehicle speed in km/h:

$$
v_{\mathrm{km/h}} = \frac{2\pi r f}{N} \times 3.6
$$

## Results

The uploaded Simulink model screenshot shows the following operating point:

| Parameter | Value |
| --- | ---: |
| Measured pulse frequency | 428 Hz |
| Pulses per revolution | 50 |
| Wheel radius | 0.30 m |
| Calculated wheel RPM | 513.6 RPM |
| Calculated vehicle speed | 58.09 km/h |

The displayed values agree with the theoretical calculations for the configured wheel parameters. These results demonstrate frequency-based wheel speed calculation using an emulated sensor signal, rather than validation against an actual vehicle speed measurement.

## Getting started

1. Install MATLAB, Simulink and the Simulink Support Package for Arduino Hardware.
2. Load the pulse generator firmware onto the Raspberry Pi Pico.
3. Connect the Pico pulse output to Arduino Uno digital pin 8 and connect the grounds.
4. Connect the Arduino Uno to the computer via USB.
5. Open the wheel speed Simulink model in the `simulink/` directory.
6. Select Arduino Uno as the target hardware and configure the appropriate serial connection.
7. Run the model using the supported hardware monitoring mode (Monitor & Tune / External mode, as applicable to your MATLAB release and model configuration).
8. Change the Pico pulse frequency and observe the corresponding RPM and speed values on the Simulink scopes.

## Repository structure

```text
wheel-speed-simulink/
├── README.md
├── .gitignore
├── simulink/
│   └── wheel_speed.slx
├── firmware/
│   └── pico/
│       └── pulse generator source files
└── docs/
    └── images/
        └── simulink-model.png
```

The source filenames in this layout are suggested; use the actual model and Pico firmware filenames when adding the project files. The Arduino measurement logic is configured through the Simulink model, so a separate Arduino sketch is not needed if Simulink handles deployment.

## Applications

- Automotive wheel speed sensing and signal emulation
- Embedded systems and model-based development
- Testing frequency-to-speed conversion algorithms
- Educational prototyping for ABS and traction control systems

## Future improvements

- Test with a physical Hall-effect sensor and rotating wheel.
- Emulate acceleration and deceleration by varying pulse frequency over time.
- Evaluate measurement accuracy, latency and low-speed performance.
- Extend the model to multiple wheels for wheel slip and ABS algorithm development.
