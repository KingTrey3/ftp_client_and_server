import re

# Command that returns the system type

def parse_ftp_input_system_command(ftp_input_data):
    system_command_pattern = r'^(SYST)\r\n$'

    match = re.match(system_command_pattern, ftp_input_data, re.IGNORECASE)

    if re.search(r"(?i)SYST", ftp_input_data):
        if match:
            return True, "215 UNIX Type: L8.\r\n"
        return False, "501 Syntax error in parameter.\r\n"
    else:
        return False, "?"