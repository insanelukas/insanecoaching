# insanecoaching
Insane Coaching website

## Puslapių generatorius

`/sedmenys/` ir `/planai/` surenkami skriptu, jų HTML ranka neredaguojamas:

```
python3 tools/build.py
```

Tekstai, kainos, narystės paketai ir programų kortelės yra `tools/build.py` viršuje ir šablonuose.
Nauja paruošta programa `/planai/` puslapyje – nauja kortelė `PLANAI_HTML` skyriuje `<div class="shop">`.
