import re

def parse_ftp_input_pass_command(ftp_input_data):
    pass_command_pattern = r'^(PASS)\s+([a-zA-Z0-9_.-]+)\r\n$'

    match = re.match(pass_command_pattern, ftp_input_data, re.IGNORECASE)

    if match:
        password = match.group(2)
        return True, "230 Guest login OK.\r\n"
    return False, "501 Syntax error in parameter.\r\n"