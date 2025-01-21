import re

def parse_ftp_input_noop_command(ftp_input_data):
    noop_command_pattern = r'^(NOOP)\r\n$'

    match = re.match(noop_command_pattern, ftp_input_data, re.IGNORECASE)

    if match:
        return True, "200 Command OK.\r\n"
    return False, "500 Syntax error, command unrecognized.\r\n"