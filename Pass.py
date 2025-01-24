import re

def parse_ftp_input_pass_command(ftp_input_data):
    pass_command_pattern = r"^(?i:PASS)(\s+)([\x21-\x7E][\x20-\x7F]*)\r\n$"

    match = re.match(pass_command_pattern, ftp_input_data, re.IGNORECASE)

    if re.search(r"(?i)PASS", ftp_input_data):
        if match:
            password = match.group(2)
            return True, "230 Guest login OK.\r\n"
        return False, "501 Syntax error in parameter.\r\n"
    else:
        return False, "?"