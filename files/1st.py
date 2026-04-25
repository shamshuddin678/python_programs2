writer = "hlo writer"
with open("files/creators.txt","w") as f:
    f.write(str(writer))

with open("files/creators.txt","a") as f:
    f.write("\nhlo i have appened")