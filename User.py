import re

def parse_ftp_input_user_command(ftp_input_data):
    """
    Parses FTP input to extract the username from the USER command (case-insensitive).
    
    Args:
        input_data (str): The raw FTP input string.
    
    Returns:
        str: Extracted username if the USER command is valid, else an error message.
    """
    # Regular expression to match the USER command (case-insensitive)
    user_command_pattern = r"^(?i:USER)(\s+)([\x21-\x7E][\x20-\x7F]*)\r\n$"

    # print(ftp_input_data)

    match = re.match(user_command_pattern, ftp_input_data, re.IGNORECASE)


    if re.search(r"(?i)USER", ftp_input_data):
        if match:
            username = match.group(2)  # Extract the username from the second capturing group
            return True, "331 Guest access OK, send password.\r\n"
        return False, "501 Syntax error in parameter.\r\n"
    else:
        return False, "?"