class Device:
    """Parent class for all campus devices."""

    def __init__(self, device_id, name, location):
        self.__device_id = ""
        self.__name = ""
        self.__location = ""

        self.set_device_id(device_id)
        self.set_name(name)
        self.set_location(location)

    # Get methods
    def get_device_id(self):
        return self.__device_id

    def get_name(self):
        return self.__name

    def get_location(self):
        return self.__location

    # Set methods with validation
    def set_device_id(self, device_id):
        if not isinstance(device_id, str) or not device_id.strip():
            raise ValueError("Device ID cannot be empty.")
        self.__device_id = device_id.strip()

    def set_name(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Device name cannot be empty.")
        self.__name = name.strip()

    def set_location(self, location):
        if not isinstance(location, str) or not location.strip():
            raise ValueError("Location cannot be empty.")
        self.__location = location.strip()

    # This method will be overridden by child classes
    def get_alert(self):
        return None

    def get_details(self):
        return (
            f"ID: {self.__device_id} | "
            f"Name: {self.__name} | "
            f"Location: {self.__location}"
        )


class TempSensor(Device):
    """Child class representing a temperature sensor."""

    def __init__(self, device_id, name, location, temperature):
        super().__init__(device_id, name, location)
        self.__temperature = 0.0
        self.set_temperature(temperature)

    def get_temperature(self):
        return self.__temperature

    def set_temperature(self, temperature):
        try:
            temperature = float(temperature)
        except (ValueError, TypeError):
            raise ValueError("Temperature must be a number.")

        if not -50 <= temperature <= 100:
            raise ValueError("Temperature must be between -50 and 100.")

        self.__temperature = temperature

    def get_alert(self):
        if self.__temperature > 35:
            return "ALERT: Temperature is too high!"
        return None

    def get_details(self):
        return (
            super().get_details()
            + f" | Temperature: {self.__temperature}°C"
        )


class Printer(Device):
    """Child class representing a campus printer."""

    def __init__(self, device_id, name, location, toner_level):
        super().__init__(device_id, name, location)
        self.__toner_level = 100.0
        self.set_toner_level(toner_level)

    def get_toner_level(self):
        return self.__toner_level

    def set_toner_level(self, toner_level):
        try:
            toner_level = float(toner_level)
        except (ValueError, TypeError):
            raise ValueError("Toner level must be a number.")

        if not 0 <= toner_level <= 100:
            raise ValueError("Toner level must be between 0 and 100.")

        self.__toner_level = toner_level

    def get_alert(self):
        if self.__toner_level < 15:
            return "ALERT: Printer toner is running low!"
        return None

    def get_details(self):
        return (
            super().get_details()
            + f" | Toner Level: {self.__toner_level}%"
        )


class Computer(Device):
    """Child class representing a campus computer."""

    def __init__(self, device_id, name, location, cpu_usage):
        super().__init__(device_id, name, location)
        self.__cpu_usage = 0.0
        self.set_cpu_usage(cpu_usage)

    def get_cpu_usage(self):
        return self.__cpu_usage

    def set_cpu_usage(self, cpu_usage):
        try:
            cpu_usage = float(cpu_usage)
        except (ValueError, TypeError):
            raise ValueError("CPU usage must be a number.")

        if not 0 <= cpu_usage <= 100:
            raise ValueError("CPU usage must be between 0 and 100.")

        self.__cpu_usage = cpu_usage

    def get_alert(self):
        if self.__cpu_usage > 90:
            return "ALERT: Computer CPU usage is too high!"
        return None

    def get_details(self):
        return (
            super().get_details()
            + f" | CPU Usage: {self.__cpu_usage}%"
        )
