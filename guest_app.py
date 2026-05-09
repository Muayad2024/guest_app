from pathlib import Path
name = input('Please enter your full name\n')
path = Path(r"C:\Users\user\Desktop\guest.txt")
path.write_text(name)