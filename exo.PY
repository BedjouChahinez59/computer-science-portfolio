notes=[1,5,14,17,3]
somme=0
print("liste des notes:",notes)
moyenne=sum(notes)/len(notes)
print(f"la moyenne est:{moyenne:.2f}")
note_max=max(notes)
note_min=min(notes)
print(f"le max est:{note_max}")
print(f"le min est :{note_min}")
notes_sup=[note for note in notes if note>moyenne]
print("notes superieures à la moyenne:",notes_sup)
