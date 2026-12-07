import socket

print("================================")
print("       PORT SCANNER")
print("================================")

target = input("Enter your own device IP address: ")

ports = [21, 22, 23, 80, 443, 3306, 8080]

print("\nScanning started...\n")

for port in ports:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        result = s.connect_ex((target, port))

        if result == 0:
            print(f"Port {port}: OPEN")
        else:
            print(f"Port {port}: CLOSED")

        s.close()

    except socket.error:
        print("Connection error")

print("\nScanning completed!")