# NYU AV Operations Dashboard

## Overview

This project was developed as a submission for the **Cloud & API Automation Developer** position.

The application demonstrates how to connect two separate spreadsheet datasets into a single dashboard while implementing **Role-Based Access Control (RBAC)** and generating a JSON payload that simulates sending a command to an AV device.

---

## Features

- Unified dashboard displaying:
  - AV Equipment Inventory
  - Staff Shift Schedule
- Role-Based Access Control (RBAC)
  - **Technician**
    - Can view inventory and schedules
    - Cannot trigger device commands
  - **Manager**
    - Can view inventory and schedules
    - Can trigger a simulated AV device command
- JSON payload generation for simulated hardware control
- Clean and responsive Streamlit interface

---

## Technologies Used

- Python
- Streamlit
- Pandas
- JSON

---

## Project Structure

```
nyu-av-dashboard/
│
├── app.py
├── auth.py
├── json_control.py
├── inventory.csv
├── schedule.csv
├── requirements.txt
└── README.md
```

---

## Installation

Install the required packages:

```bash
python3 -m pip install -r requirements.txt
```

Run the application:

```bash
python3 -m streamlit run app.py
```

---

## Mock Data Sources

### Spreadsheet A

**AV Equipment Inventory**

Contains:

- Device ID
- Room
- Device Type
- Status
- IP Address

---

### Spreadsheet B

**Staff Shift Schedule**

Contains:

- Employee
- Shift
- Assigned Room

---

## Testing the Roles

### Technician

1. Select **Technician** in the sidebar.
2. Verify that:
   - Equipment Inventory is visible.
   - Staff Shift Schedule is visible.
   - Device Controls are disabled.
   - A message indicates that technicians cannot trigger device commands.

---

### Manager

1. Select **Manager** in the sidebar.
2. Verify that:
   - Equipment Inventory is visible.
   - Staff Shift Schedule is visible.
   - Device Controls appear.
   - A device can be selected.
   - Clicking **Trigger Device Command** generates a JSON payload.

---

## Sample JSON Output

```json
{
    "command": "power_on",
    "device": "Projector_1",
    "room": "Room 301",
    "requested_by": "Manager",
    "timestamp": "2026-07-13 23:45:00"
}
```

---

## Design Decisions

This prototype was intentionally designed to simulate an internal dashboard for AV operations.

The project demonstrates:

- Reading and displaying data from two spreadsheet sources
- Basic Role-Based Access Control (RBAC)
- JSON payload creation for device control
- Separation of application logic into multiple modules

Although the application does not communicate with physical AV hardware, the generated JSON payload represents the type of command that could be sent to a network-connected AV device through an API.
