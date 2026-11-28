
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




