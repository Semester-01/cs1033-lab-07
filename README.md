# Lab 07 - Beams and Cars

CS1033 Programming Fundamentals  
Department of Computer Science and Engineering, University of Moratuwa

## Overview

Two engineering file-processing exercises with SI unit conversions, modular functions, and data visualization:

1. **L7.E1** - Beam maximum deflection and bending stress (`src/beam_analysis.py`)
2. **L7.E2** - EcoMotion Autos acceleration analysis and plotting (`src/car_acceleration.py`)

## Repository Layout

```text
.
├── data/
│   ├── beam_data.txt          # L7.E1 beam input parameters
│   ├── model1.txt             # L7.E2 Model 1 speed profile
│   ├── model2.txt             # L7.E2 Model 2 speed profile
│   ├── model3.txt             # L7.E2 Model 3 speed profile
│   └── max_acceleration.txt   # L7.E2 computed maximum accelerations
├── plots/
│   └── acceleration_vs_time.svg
├── src/
│   ├── beam_analysis.py
│   └── car_acceleration.py
├── requirements.txt
└── README.md
```

---

## Exercise L7.E1 - Beam Deflection and Bending Stress

Reads each beam line (`Length[m] YoungsModulus[GPa] MomentOfInertia[m^4] Load[kN]`), converts $E$ to pascals ($\times 10^9$) and $P$ to newtons ($\times 10^3$), and evaluates:

$$D_{\max} = \frac{P L^3}{48 E I}, \qquad S_{\max} = \frac{P L}{4 I}$$

```mermaid
flowchart TD
    A([Start]) --> B[/Open beam_data.txt/]
    B --> C{More non-empty lines?}
    C -- No --> Z([Stop])
    C -- Yes --> D["Parse L, E_GPa, I, P_kN"]
    D --> E["P = P_kN * 1000<br/>E = E_GPa * 1e9"]
    E --> F["Dmax = (P * L^3) / (48 * E * I)<br/>Smax = (P * L) / (4 * I)"]
    F --> G[/Print formatted beam metrics/]
    G --> C
```

### Sample Output (`data/beam_data.txt`)

```text
Beam 1: Length: 5.0 m, Max Deflection: 0.001240 m, Max Bending Stress: 125000000.00 Pa
Beam 2: Length: 6.0 m, Max Deflection: 0.001350 m, Max Bending Stress: 90000000.00 Pa
Beam 3: Length: 4.0 m, Max Deflection: 0.000374 m, Max Bending Stress: 53333333.33 Pa
Beam 4: Length: 7.0 m, Max Deflection: 0.004287 m, Max Bending Stress: 262500000.00 Pa
Beam 5: Length: 8.0 m, Max Deflection: 0.003879 m, Max Bending Stress: 160000000.00 Pa
```

---

## Exercise L7.E2 - Car Acceleration Analysis

Implements `get_speed(filename)`, `convert_kmph_to_ms(filename)`, and `get_acceleration(filename)` over 100 ms intervals, writes maximum accelerations to `data/max_acceleration.txt`, and plots all three models on one Acceleration vs. Time chart (`matplotlib` PNG when installed via `requirements.txt`, plus standalone SVG).

```mermaid
flowchart TD
    A([Start]) --> B["models = ['model1', 'model2', 'model3']"]
    B --> C{Next model?}
    C -- Yes --> D["get_speed(file): read km/h column"]
    D --> E["convert_kmph_to_ms(file): v * 5 / 18 (4 dp)"]
    E --> F["get_acceleration(file):<br/>acc[0] = 0.0<br/>acc[i] = (v[i] - v[i-1]) / 0.1 (2 dp)"]
    F --> G["Record max(acc) for model"]
    G --> C
    C -- No --> H[/Write max_acceleration.txt/]
    H --> I[/Plot Acceleration vs Time for all 3 models/]
    I --> Z([Stop])
```

### Acceleration Plot

![Acceleration vs Time](plots/acceleration_vs_time.svg)

### Computed Maximum Accelerations (`data/max_acceleration.txt`)

```text
model1 77.78
model2 88.89
model3 55.56
```
