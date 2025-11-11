name = ["kumar","senthil","anbu","Ram"]

for i in name:
    print(i)

for i in name:
    if i == "ravi":
        print(f"Hello,{i}!")

for i in name:
    if i.startswith("s"):
        continue
    print(f"Hi , {i}")