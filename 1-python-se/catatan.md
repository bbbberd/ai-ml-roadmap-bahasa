# Catatan

```bash
berd@Berd:~/ai-ml-project/phase-1$ python3 profil.py 
Traceback (most recent call last):
  File "/home/berd/ai-ml-project/phase-1/profil.py", line 5, in <module>
    prnt("Halo python pertama, nama " + nama + " tinggal di " + kota + " b
erumur " + str(umur))
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

```bash
berd@Berd:~/ai-ml-project/phase-1$ python3 profil.py 
  File "/home/berd/ai-ml-project/phase-1/profil.py", line 5
    print(Halo python pertama, nama " + nama + " tinggal di " + kota + " b
erumur " + str(umur))
                                                                          
       ^
SyntaxError: unterminated string literal (detected at line 5)
```

```bash
berd@Berd:~/ai-ml-project/phase-1$ python3 profil.py 
Traceback (most recent call last):
  File "/home/berd/ai-ml-project/phase-1/profil.py", line 5, in <module>
    print("Halo python pertama, nama " + nama + " tinggal di " + kota + " 
berumur " + umur)
          ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~^~~~~~
TypeError: can only concatenate str (not "int") to str
```


