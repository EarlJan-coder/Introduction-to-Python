# Absolute path
# ex: c:\Program Files\Microsoft.....

# Relative Path

from pathlib import Path

path = Path()
for file in path.glob('*.*'):
    print(file)