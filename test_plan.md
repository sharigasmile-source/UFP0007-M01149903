 # Campus Device Monitor — Test Plan

| Test | Input / Action | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| T01 | Add a valid general device with ID D004, name Test Device and location Test Lab | Device is added successfully | Device added successfully | Pass |
| T02 | Add a device using an ID that already exists (T002) | Duplicate ID is rejected | Error: A device with this ID already exists | Pass |
| T03 | Add a device with an empty name | Input is rejected with an error message | Invalid input: Device name cannot be empty | Pass |
| T04 | Add a device with an empty location | Input is rejected with an error message | Invalid input: Location cannot be empty | Pass |
| T05 | Enter temperature 150 | Temperature is rejected as outside the allowed range | Invalid input: Temperature must be between -50 and 100 | Pass |
| T06 | Enter `hot` as a temperature | Non-numeric temperature is rejected | Invalid input: Temperature must be a number | Pass |
| T07 | Enter 0 at the main menu | Invalid menu choice is reported | Invalid choice message displayed | Pass |
| T08 | Search for device ID ZZ999 | Device-not-found message is displayed | Device not found | Pass |
| T09 | Add T002 to the maintenance queue twice | Second addition is rejected as already queued | Already-in-queue message displayed | Pass |
| T10 | Queue T002, then D004, and process twice | T002 is processed before D004 (FIFO) | T002 processed first, then D004 | Pass |
| T11 | Save devices, exit, restart, and view devices | Saved devices are loaded and displayed | T002 and D004 loaded and displayed | Pass |
| T12 | Update T002 location to Science Block, then search for it | Updated location is displayed | Science Block displayed | Pass |