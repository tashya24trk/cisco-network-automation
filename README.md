# Cisco Network Automation

**Automated Cisco router configuration using Python, NETCONF, YANG, and Cisco Webex Bot.**

## 1. Project Overview

Cisco Network Automation is a Python-based application developed to automate network device configuration on a Cisco CSR1000v router.

The application uses NETCONF as its network management protocol and the Cisco IOS XE native YANG model to retrieve and modify router configurations.

It also integrates with Cisco Webex Bot to send automated notifications after configuration changes are successfully applied and verified.

## 2. Project Objectives

- Establish a NETCONF connection to a Cisco router.
- Retrieve router configuration through NETCONF.
- Use the Cisco IOS XE native YANG model.
- Automate Loopback interface creation and configuration.
- Modify an existing interface description.
- Request user confirmation before applying configuration changes.
- Verify configuration changes on the router.
- Send configuration status notifications through Cisco Webex.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| ncclient | NETCONF communication |
| NETCONF | Network device configuration protocol |
| YANG | Network configuration data modeling |
| Cisco IOS XE | Router operating system |
| Cisco CSR1000v | Virtual network device |
| Cisco Webex Bot API | Automated notifications |
| python-dotenv | Environment variable management |
| Requests | Webex API communication |

## 4. System Architecture

```text
User
  |
  v
Python Network Automation Application
  |
  v
User Confirmation
  |
  v
NETCONF (ncclient)
  |
  v
Cisco CSR1000v Router
  |
  +---- Cisco IOS XE Native YANG
  |
  v
Configuration Verification
  |
  v
Cisco Webex Bot API
  |
  v
Webex Project Space
```

## 5. Implemented Configuration

The application performs the following configuration changes.

### Loopback10

```cisco
interface Loopback10
 description Automated Loopback Interface
 ip address 10.10.10.1 255.255.255.0
```

### GigabitEthernet1

```cisco
interface GigabitEthernet1
 description Management Interface
 ip address dhcp
```

The existing DHCP configuration is preserved.

## 6. Project Structure

```text
cisco-network-automation/
│
├── .gitignore
├── README.md
│
├── network_chatbot.py
├── netconf_test.py
├── check_yang.py
├── get_webex_room.py
│
└── Cisco-IOS-XE-native.yang
```

Sensitive files such as `.env`, virtual environments, and raw router configuration backups are excluded from the public repository.

## 7. Installation

Clone the repository:

```bash
git clone https://github.com/tashya24trk/cisco-network-automation.git
cd cisco-network-automation
```

Create a Python virtual environment:

```bash
python -m venv .venv
```

Install the required dependencies:

```bash
.venv/Scripts/python.exe -m pip install ncclient requests python-dotenv
```

## 8. Environment Configuration

Create a `.env` file in the project directory:

```env
WEBEX_ACCESS_TOKEN=your_webex_bot_token
WEBEX_ROOM_ID=your_webex_room_id
```

Configure the router connection parameters in the Python application according to your lab environment.

Never publish access tokens, passwords, or other credentials.

## 9. Running the Application

Run the main application:

```powershell
.venv\Scripts\python.exe network_chatbot.py
```

Available application options:

1. Configure Loopback10 and GigabitEthernet1.
2. Verify router configuration.
0. Exit.

The application requests user confirmation before applying configuration changes.

## 10. Demonstration Results

The implementation was tested using a Cisco CSR1000v virtual router running Cisco IOS XE 16.9.5.

The following results were verified:

- NETCONF connection successfully established.
- Cisco IOS XE native YANG schema retrieved.
- Running configuration successfully retrieved.
- Loopback10 successfully created.
- Loopback10 IP address successfully configured.
- Loopback10 description successfully configured.
- GigabitEthernet1 description successfully updated.
- Router configuration successfully verified.
- Cisco Webex Bot successfully delivered a notification.

## 11. Team Members

| Name | Role |
|---|---|
| Muhammad Zihni Fawwas | Facilitator / Scrum Leader |
| Rifqi Pratama | Recorder / Documentation |
| Tashya Aulia | Technical Team Member |

## 12. Conclusion

This project demonstrates the implementation of network automation using Python, NETCONF, and YANG on a Cisco virtual router.

The integration with Cisco Webex provides automated notifications about configuration activities, making the automation process easier to monitor and document.

The project demonstrates how programmable network management can reduce repetitive manual configuration tasks and improve configuration consistency.