import sys

sys.stdout.write("USER jasleen\r\n")    # Valid
sys.stdout.write("user jasleen\r\n")    # Valid (lowercase command)
sys.stdout.write("UsEr jasleen\r\n")    # Valid (mixed-case command)
sys.stdout.write("USERjasleen\r\n")     # Invalid (no space after USER)
sys.stdout.write("usr jasleen\r\n")     # Invalid (unrecognized command keyword) 
sys.stdout.write("USER jasleあen\r\n")   # Invalid (illegal character '*')
sys.stdout.write("USER    jasleen\r\n") # Valid (multiple spaces allowed)
sys.stdout.write("USER jasleen" )       # Invalid (no CRLF terminator)
