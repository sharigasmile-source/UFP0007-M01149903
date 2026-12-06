# Campus Device Monitor — Test Plan

| Test | Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| T01 | Create and display Temperature Sensor, Printer and Computer objects | Each object displays its correct ID, name, location and specific device information | Device details displayed correctly for all three device types | Pass |
| T02 | Set temperature to 150 | Temperature is rejected because it is outside the allowed range | ValueError: Temperature must be between -50 and 100 | Pass |
| T03 | Set temperature to 35°C and 36°C | No alert at 35°C; high-temperature alert at 36°C | No alert at 35°C; high-temperature alert at 36°C | Pass |
| T04 | Set printer toner level to 150 | Toner level is rejected because it is outside the allowed range | ValueError: Toner level must be between 0 and 100 | Pass |
| T05 | Set toner level to 15% and 14% | No alert at 15%; low-toner alert at 14% | No alert at 15%; low-toner alert at 14% | Pass |
| T06 | Set computer CPU usage to -10 | CPU usage is rejected because it is outside the allowed range | ValueError: CPU usage must be between 0 and 100 | Pass |
| T07 | Set CPU usage to 90% and 91% | No alert at 90%; high-CPU alert at 91% | No alert at 90%; high-CPU alert at 91% | Pass |
| T08 | Add a valid general device with ID D004, name Test Device and location Test Lab | Device is added successfully | Device added successfully | Pass |
| T09 | Add a device using an ID that already exists (T002) | Duplicate ID is rejected | Error: A device with this ID already exists | Pass |
| T10 | Add a device with an empty name | Input is rejected with an error message | Invalid input: Device name cannot be empty | Pass |
| T11 | Add a device with an empty location | Input is rejected with an error message | Invalid input: Location cannot be empty | Pass |
| T12 | Enter `hot` as a temperature | Non-numeric temperature is rejected | Invalid input: Temperature must be a number | Pass |
| T13 | Enter 0 at the main menu | Invalid menu choice is reported | Invalid choice message displayed | Pass |
| T14 | Search for device ID ZZ999 | Device-not-found message is displayed | Device not found | Pass |
| T15 | Add T002 to the maintenance queue twice, then queue D004 and process twice | Duplicate queue entry is rejected; T002 is processed before D004 (FIFO) | Duplicate entry rejected; T002 processed first, then D004 | Pass |
| T16 | Update T002 location to Science Laboratory, save devices, exit, restart and view devices | Updated location is displayed and saved devices are loaded after restarting | Science Laboratory displayed; T002 and D004 loaded and displayed after restarting | Pass |
| T17 | Enter 9 when choosing a device type | Invalid device type selection message is displayed, and the program returns to the main menu without requesting device details | Invalid device type selection message displayed; returned to main menu | Pass |
| T18 | Enter hello at the main menu | Invalid choice message is displayed, and the program continues running | Invalid choice message displayed; main menu shown again | Pass |
| T19 | Start the program when devices.csv does not exist | Program displays a message that no saved device file was found and starts with an empty device list | No saved device file found. Starting fresh. | Pass |
| T20 | Press Enter without entering a choice at the main menu | Invalid choice message is displayed and the program continues running | Invalid choice message displayed; main menu shown again | Pass |
| T21 | Search for existing device ID T002 | Device found message and correct device details displayed | Device found; T002 details displayed correctly | Pass |