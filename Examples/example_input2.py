import sys

sys.stdout.write("USER Trey\r\n")    # Valid
sys.stdout.write("Pass TreyDay\r\n")
sys.stdout.write("SYSt\r\n")
sys.stdout.write("NOOP,\r\n")
sys.stdout.write("Hello\r\n")
sys.stdout.write("TYPE I\r\n")
sys.stdout.write("TYPE C\r\n")
sys.stdout.write("TYPE A\r\n")
sys.stdout.write("PORT 152,2,131,205,31,144\r\n")
sys.stdout.write("PORT 7000,2,111,200,311,144\r\n")
sys.stdout.write("PORT 152,2,131,205,31,144\r\n")
sys.stdout.write("RETRs README.md\r\n")
sys.stdout.write("retrREADME.md\r\n")
sys.stdout.write("RETR Examples/trey.jpeg\r\n")
sys.stdout.write(" QUIT \r\n")
sys.stdout.write(" QUIT , \r\n")
sys.stdout.write("QUIT\r\n")
