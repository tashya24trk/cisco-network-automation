
from ncclient import manager
from getpass import getpass
from pathlib import Path

HOST = "192.168.56.101"
PORT = 830
MODEL = "Cisco-IOS-XE-native"

username = input("Username router: ")
password = getpass("Password router: ")

try:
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

        print("\n[INFO] Retrieving YANG schema...")

        schema = connection.get_schema(MODEL)

        # Get the schema content from the reply object
        schema_content = schema.data

        output = Path("Cisco-IOS-XE-native.yang")
        output.write_text(schema_content, encoding="utf-8")

        print("\n[SUCCESS] YANG schema saved!")
        print("File:", output.resolve())
        print("Schema size:", len(schema_content), "characters")

except Exception as error:
    print("\n[ERROR]", error)
