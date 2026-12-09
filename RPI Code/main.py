from ESP32ntface.ESP32ntface import ESP32ntface as ESP32 

ports =ESP32.tools.list_ports.comports()

for port in sorted(ports):
    print(f"{port.device}: {port.description} [{port.hwid}]")