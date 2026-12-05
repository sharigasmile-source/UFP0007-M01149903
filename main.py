
import csv
import os

from devices import Device, TempSensor, Printer, Computer


# Main storage for all registered devices
devices = []

# Stack to store recent activities (Last In, First Out)
activity_stack = []

# Queue to store devices waiting for maintenance (First In, First Out)
maintenance_queue = []

# CSV file used to save device information
DATA_FILE = "devices.csv"


def record_activity(message):
    """Add a new activity to the activity stack."""
    activity_stack.append(message)
    print("Activity recorded.")

def add_device(device):
    """Add a device to the registered devices list."""
    
    # Check whether the device ID already exists
    for existing_device in devices:
        if existing_device.get_device_id() == device.get_device_id():
            print("Error: A device with this ID already exists.")
            return False

    devices.append(device)
    record_activity(f"Added device: {device.get_device_id()}")
    print("Device added successfully!")
    return True

def view_devices():
    """Display all registered devices."""

    if not devices:
        print("No devices have been registered yet.")
        return

    print("\n===== REGISTERED CAMPUS DEVICES =====")

    for device in devices:
        print(device.get_details())

        alert = device.get_alert()
        if alert:
            print(alert)

    print("=====================================")


def search_device(device_id):
    """Search for a device using its ID."""

    for device in devices:
        if device.get_device_id() == device_id:
            print("\nDevice found!")
            print(device.get_details())
            return device

    print("Device not found.")
    return None

def update_device(device_id, new_location):
    """Update the location of a registered device."""

    device = search_device(device_id)

    if device is None:
        return False

    try:
        device.set_location(new_location)
        record_activity(f"Updated location of device: {device_id}")
        print("Device location updated successfully!")
        return True

    except ValueError as error:
        print(f"Error: {error}")
        return False

def add_to_maintenance_queue(device_id):
    """Add a device to the maintenance queue."""

    device = search_device(device_id)

    if device is None:
        return False

    for queued_device in maintenance_queue:
        if queued_device.get_device_id() == device_id:
            print("This device is already in the maintenance queue.")
            return False

    maintenance_queue.append(device)
    record_activity(f"Added {device_id} to maintenance queue")
    print("Device added to maintenance queue!")
    return True


def process_maintenance_queue():
    """Process the oldest device in the maintenance queue."""

    if not maintenance_queue:
        print("The maintenance queue is empty.")
        return None

    device = maintenance_queue.pop(0)

    print("\nProcessing maintenance for:")
    print(device.get_details())

    record_activity(
        f"Processed maintenance for {device.get_device_id()}"
    )

    return device


def view_recent_activity():
    """Display and remove the most recent activity."""

    if not activity_stack:
        print("No activities have been recorded.")
        return None

    latest_activity = activity_stack.pop()

    print("\n===== MOST RECENT ACTIVITY =====")
    print(latest_activity)
    print("================================")

    return latest_activity


def save_devices():
    """Save all registered devices to a CSV file."""

    with open(DATA_FILE, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "device_type",
            "device_id",
            "name",
            "location",
            "value"
        ])

        for device in devices:
            if isinstance(device, TempSensor):
                device_type = "TempSensor"
                value = device.get_temperature()

            elif isinstance(device, Printer):
                device_type = "Printer"
                value = device.get_toner_level()

            elif isinstance(device, Computer):
                device_type = "Computer"
                value = device.get_cpu_usage()

            else:
                device_type = "Device"
                value = ""

            writer.writerow([
                device_type,
                device.get_device_id(),
                device.get_name(),
                device.get_location(),
                value
            ])

    print("Devices saved successfully!")


def load_devices():
    """Load saved devices from the CSV file."""

    if not os.path.exists(DATA_FILE):
        print("No saved device file found. Starting fresh.")
        return

    devices.clear()

    try:
        with open(DATA_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                device_type = row["device_type"]
                device_id = row["device_id"]
                name = row["name"]
                location = row["location"]
                value = row["value"]

                if device_type == "TempSensor":
                    device = TempSensor(
                        device_id, name, location, value
                    )

                elif device_type == "Printer":
                    device = Printer(
                        device_id, name, location, value
                    )

                elif device_type == "Computer":
                    device = Computer(
                        device_id, name, location, value
                    )

                elif device_type == "Device":
                    device = Device(device_id, name, location)

                else:
                    print(f"Unknown device type: {device_type}")
                    continue

                devices.append(device)

        print("Devices loaded successfully!")

    except (ValueError, KeyError, OSError, csv.Error) as error:
        print(f"Error loading devices: {error}")


def display_menu():
    """Display the main program menu."""

    print("\n========== CAMPUS DEVICE MONITOR ==========")
    print("1. Add a device")
    print("2. View all devices")
    print("3. Search for a device")
    print("4. Update device location")
    print("5. Add device to maintenance queue")
    print("6. Process maintenance queue")
    print("7. View recent activity")
    print("8. Save devices")
    print("9. Exit")
    print("===========================================")

def create_device():
    """Ask the user for details and create a new device."""

    print("\nChoose device type:")
    print("1. Temperature Sensor")
    print("2. Printer")
    print("3. Computer")
    print("4. General Device")

    choice = input("Enter your choice: ").strip()
    if choice not in ("1", "2", "3", "4"):
      print("Invalid device type selection.")
      return

    try:
        device_id = input("Enter device ID: ").strip()
        name = input("Enter device name: ").strip()
        location = input("Enter device location: ").strip()

        if choice == "1":
            temperature = input("Enter temperature: ")
            device = TempSensor(
                device_id, name, location, temperature
            )

        elif choice == "2":
            toner = input("Enter toner level: ")
            device = Printer(
                device_id, name, location, toner
            )

        elif choice == "3":
            cpu_usage = input("Enter CPU usage: ")
            device = Computer(
                device_id, name, location, cpu_usage
            )

        elif choice == "4":
            device = Device(device_id, name, location)

        else:
            print("Invalid device type selection.")
            return

        add_device(device)

    except ValueError as error:
        print(f"Invalid input: {error}")

def main():
    """Run the Campus Device Monitor."""

    load_devices()

    while True:
        display_menu()

        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            create_device()

        elif choice == "2":
            view_devices()

        elif choice == "3":
            device_id = input("Enter device ID to search: ").strip()
            search_device(device_id)

        elif choice == "4":
            device_id = input("Enter device ID: ").strip()
            new_location = input("Enter new location: ").strip()
            update_device(device_id, new_location)

        elif choice == "5":
            device_id = input("Enter device ID: ").strip()
            add_to_maintenance_queue(device_id)

        elif choice == "6":
            process_maintenance_queue()

        elif choice == "7":
            view_recent_activity()

        elif choice == "8":
            save_devices()

        elif choice == "9":
            save_devices()
            print("Thank you for using Campus Device Monitor!")
            break

        else:
            print("Invalid choice. Please select a number from 1 to 9.")


if __name__ == "__main__":
    main()

