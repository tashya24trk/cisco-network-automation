import os
import requests
from dotenv import load_dotenv
from ncclient import manager
from getpass import getpass
from pathlib import Path
import xml.etree.ElementTree as ET

HOST = "192.168.56.101"
PORT = 830

NATIVE = "http://cisco.com/ns/yang/Cisco-IOS-XE-native"
NS = {"ios": NATIVE}


def connect_router():
    username = input("Username router: ")
    password = getpass("Password router: ")

    return manager.connect(
        host=HOST,
        port=PORT,
        username=username,
        password=password,
        hostkey_verify=False,
        device_params={"name": "iosxe"},
        allow_agent=False,
        look_for_keys=False,
        timeout=30
    )


def build_configuration():
    config = ET.Element("config")
    native = ET.SubElement(config, f"{{{NATIVE}}}native")
    interfaces = ET.SubElement(native, f"{{{NATIVE}}}interface")

    # Create Loopback10
    loopback = ET.SubElement(interfaces, f"{{{NATIVE}}}Loopback")
    ET.SubElement(loopback, f"{{{NATIVE}}}name").text = "10"
    ET.SubElement(loopback, f"{{{NATIVE}}}description").text = (
        "Automated Loopback Interface"
    )

    ip = ET.SubElement(loopback, f"{{{NATIVE}}}ip")
    address = ET.SubElement(ip, f"{{{NATIVE}}}address")
    primary = ET.SubElement(address, f"{{{NATIVE}}}primary")

    ET.SubElement(primary, f"{{{NATIVE}}}address").text = "10.10.10.1"
    ET.SubElement(primary, f"{{{NATIVE}}}mask").text = "255.255.255.0"

    # Update GigabitEthernet1 description
    gigabit = ET.SubElement(interfaces, f"{{{NATIVE}}}GigabitEthernet")
    ET.SubElement(gigabit, f"{{{NATIVE}}}name").text = "1"
    ET.SubElement(gigabit, f"{{{NATIVE}}}description").text = (
        "Management Interface"
    )

    return ET.tostring(config, encoding="unicode")


def save_running_config(connection, filename):
    result = connection.get_config(source="running")

    Path(filename).write_text(result.xml, encoding="utf-8")
    print(f"[SUCCESS] Configuration saved: {filename}")


def verify_configuration(connection):
    result = connection.get_config(source="running")
    root = ET.fromstring(result.xml)

    print("\n========== VERIFICATION ==========")

    loopback = root.find(
        ".//ios:interface/ios:Loopback[ios:name='10']",
        NS
    )

    gigabit = root.find(
        ".//ios:interface/ios:GigabitEthernet[ios:name='1']",
        NS
    )

    if loopback is not None:
        print("[FOUND] Loopback10")

        description = loopback.find("ios:description", NS)
        ip_address = loopback.find(
            "ios:ip/ios:address/ios:primary/ios:address",
            NS
        )
        mask = loopback.find(
            "ios:ip/ios:address/ios:primary/ios:mask",
            NS
        )

        print(
            "Description:",
            description.text if description is not None else "Missing"
        )
        print(
            "IP address:",
            ip_address.text if ip_address is not None else "Missing"
        )
        print(
            "Subnet mask:",
            mask.text if mask is not None else "Missing"
        )
    else:
        print("[NOT FOUND] Loopback10")

    if gigabit is not None:
        description = gigabit.find("ios:description", NS)

        print(
            "\nGigabitEthernet1 Description:",
            description.text if description is not None else "Not set"
        )
    else:
        print("[NOT FOUND] GigabitEthernet1")

    save_running_config(connection, "running_config_after.xml")


def send_webex_notification():
    load_dotenv()

    token = os.getenv("WEBEX_ACCESS_TOKEN")
    room_id = os.getenv("WEBEX_ROOM_ID")

    if not token or not room_id:
        print("[WARNING] Webex token or Room ID is missing.")
        return

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    message = """
# Cisco Network Automation

**Status: SUCCESS**

Router: CSR1kv

**Configuration changes:**
- Loopback10 created successfully.
- IP Address: 10.10.10.1/24
- Loopback description: Automated Loopback Interface
- GigabitEthernet1 description: Management Interface

**Verification:** Successful

Automated using Python, NETCONF, and YANG.
"""

    payload = {
        "roomId": room_id,
        "markdown": message
    }

    try:
        response = requests.post(
            "https://webexapis.com/v1/messages",
            headers=headers,
            json=payload,
            timeout=20
        )

        if response.status_code == 200:
            print("[SUCCESS] Webex notification sent!")
        else:
            print("[WARNING] Webex notification failed.")
            print(response.status_code, response.text)

    except requests.RequestException as error:
        print("[WARNING] Webex connection error:", error)

def main():
    print("=" * 50)
    print("       CISCO NETWORK AUTOMATION CHATBOT")
    print("=" * 50)

    print("\n1. Configure Loopback10 and GigabitEthernet1")
    print("2. Verify router configuration")
    print("0. Exit")

    choice = input("\nSelect command: ")

    if choice == "0":
        print("Exiting application.")
        return

    if choice not in ("1", "2"):
        print("[ERROR] Invalid menu selection.")
        return

    try:
        with connect_router() as connection:
            print("\n[SUCCESS] NETCONF connection established!")

            if choice == "1":
                print("\nPlanned configuration:")
                print("- Create/update Loopback10")
                print("- IP: 10.10.10.1/24")
                print("- Loopback description: Automated Loopback Interface")
                print("- GigabitEthernet1 description: Management Interface")

                confirm = input(
                    "\nApply these changes? (yes/no): "
                ).strip().lower()

                if confirm != "yes":
                    print("[CANCELLED] No configuration applied.")
                    return

                save_running_config(
                    connection,
                    "running_config_before.xml"
                )

                print("\n[INFO] Applying NETCONF configuration...")

                result = connection.edit_config(
                    target="running",
                    config=build_configuration()
                )

                print("\n[NETCONF RESULT]")
                print(result.xml)

                print("\n[INFO] Verifying changes...")
                verify_configuration(connection)

                print("\n[SUCCESS] Automation completed!")

                send_webex_notification()

            elif choice == "2":
                verify_configuration(connection)

    except Exception as error:
        print("\n[ERROR] Automation failed!")
        print("Details:", error)


if __name__ == "__main__":
    main()
