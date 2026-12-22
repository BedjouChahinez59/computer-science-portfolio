c=float(input("entrez la température en celsius"))
print(f"la temperature est{c}C")
f=c*9/5+32
print(f"{c}C equivalent à {f}F ")
if c<10:
    print('froid')
elif c>=10 and c<=25:
    print("tempere")
else:
    print("chaud")

 