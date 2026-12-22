
from ncclient import manager
from getpass import getpass
from pathlib import Path

# ==========================================
# ROUTER CONFIGURATION
# ==========================================

HOST = "192.168.56.101"
PORT = 830

# ==========================================
# LOGIN
# ==========================================

username = input("Username router: ")
password = getpass("Password router: ")

# ==========================================
# NETCONF CONNECTION
# ==========================================

try:
    print("\n[ INFO ] Connecting to Cisco Router...")

    with manager.connect(
        host=HOST,
        port=PORT,
        username=username,
        password=password,
        hostkey_verify=False,
        device_params={"name": "iosxe"},
        allow_agent=False,
        look_for_keys=False,
        timeout=30
    ) as connection:

        print("\n[ SUCCESS ] NETCONF connection established!")

        # ==========================================
        # DISPLAY YANG CAPABILITIES
        # ==========================================

        print("\n========== ROUTER YANG CAPABILITIES ==========")

        for capability in connection.server_capabilities:
            if "yang" in capability.lower():
                print(capability)

        # ==========================================
        # RETRIEVE RUNNING CONFIGURATION
        # ==========================================

        print("\n[ INFO ] Retrieving running configuration...")

        result = connection.get_config(
            source="running"
        )

        print("\n[ SUCCESS ] Running-config retrieved!")

        # ==========================================
        # SAVE INITIAL CONFIGURATION
        # ==========================================

        output_file = Path("running_config_before.xml")

        output_file.write_text(
            result.xml,
            encoding="utf-8"
        )

        print("\n[ SUCCESS ] Configuration saved!")
        print(f"[ FILE ] {output_file.resolve()}")

        # ==========================================
        # DISPLAY CONFIGURATION PREVIEW
        # ==========================================

        print("\n========== RUNNING CONFIGURATION PREVIEW ==========")

        print(result.xml[:5000])

        print("\n==============================================")
        print("[ SUCCESS ] NETCONF TEST COMPLETED!")
        print("==============================================")

except Exception as error:

    print("\n[ ERROR ] NETCONF operation failed!")
    print(f"Details: {error}")
