# File write pannurom
with open("sample.txt", "w") as f:
    f.write("Hello , I am a Computer Student da . ")

# File la padikkalaam
with open("sample.txt", "r") as f:
    content = f.read()
    print(content)