import os

file_path = r"C:\Users\HP\OneDrive\Documents\custom-tshirt\static\designs\design_177271.png"

if os.path.exists(file_path):
    print("File exists ✅")
else:
    print("File NOT found ❌")