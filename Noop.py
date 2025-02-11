import re

# Command 

def parse_ftp_input_noop_command(ftp_input_data):
    # Perfect NOOP command
    noop_command_pattern = r'^(NOOP)\r\n$'
    # NOOP with extra parameters
    noop_with_params_pattern = r'(?i)^\s*NOOP\s+.*\r\n$'
    
    if re.match(noop_command_pattern, ftp_input_data, re.IGNORECASE):
        return True, "200 Command OK.\r\n"
    elif re.match(noop_with_params_pattern, ftp_input_data, re.IGNORECASE):
        return False, "501 Syntax error in parameter.\r\n"
    return False, "?"