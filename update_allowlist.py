with open("allow_list.txt", "r") as file:
    ip_addresses = file.read().split()

with open("remove_list.txt", "r") as file:
    remove_list = file.read().split()

for ip in remove_list:
    if ip in ip_addresses:
        ip_addresses.remove(ip)
        print(f"Removed: {ip}")

with open("allow_list.txt", "w") as file:
    file.write("\n".join(ip_addresses))
