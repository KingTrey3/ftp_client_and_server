import re

def parse_ftp_input_type_code_command(ftp_input_data):
    type_code_command_pattern = r'^(?i:TYPE)\s+(A|I)\r\n$'

    match = re.match(type_code_command_pattern, ftp_input_data)

    if match:
        type_code = match.group(2)
        if match.group(2) == "I":
            return True, "200 Type set to I.\r\n"
        else:
            return True, "200 Type set to A.\r\n"
    return False, ""