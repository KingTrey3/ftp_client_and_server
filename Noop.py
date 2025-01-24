import re

# Command 

def parse_ftp_input_noop_command(ftp_input_data):
    noop_command_pattern = r'^(NOOP)\r\n$'

    match = re.match(noop_command_pattern, ftp_input_data, re.IGNORECASE)

    if re.search(r"(?i)NOOP", ftp_input_data):
        if match:
            return True, "200 Command OK.\r\n"
        return False, "501 Syntax error in parameter.\r\n"
    return False, "?"