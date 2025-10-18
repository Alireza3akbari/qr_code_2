import qrcode 

# Get user input
name = input("Enter your name: ")
family = input("Enter your family: ")
phone = input("Enter your phone number (+98*********): ")

# Create vCard content
vcard_text = f"""BEGIN:VCARD
VERSION:3.0
N:{family};{name};;;
FN:{name} {family}
TEL;TYPE=CELL:{phone}
END:VCARD"""

# Generate QR code
img = qrcode.make(vcard_text)

# Save QR code as PNG
img.save("vcard.png")

# Print confirmation
print("QR code saved as vcard.png")
print("\n--- vCard content ---")
print(vcard_text)
