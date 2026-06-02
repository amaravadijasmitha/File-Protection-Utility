import base64

choice = input("1. Protect File\n2. Restore File\nEnter choice: ")

if choice == "1":
    text = input("Enter file content: ")
    encoded = base64.b64encode(text.encode()).decode()
    print("Protected Content:")
    print(encoded)

elif choice == "2":
    encoded_text = input("Enter protected content: ")
    decoded = base64.b64decode(encoded_text.encode()).decode()
    print("Restored Content:")
    print(decoded)

else:
    print("Invalid Choice")
