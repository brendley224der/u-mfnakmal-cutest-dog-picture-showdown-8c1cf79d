# Cutest Dog Picture Showdown

Entry for the make.fun bounty
[u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d):
one AI-generated picture of a cute dog, judged head to head by a house
picture judge on cuteness, charm, composition and craft.

## The picture

`dog.png` — a golden retriever puppy at golden hour in a meadow: head
tilted, big amber eyes on the camera, pink nose, a tiny white daisy tucked
behind one floppy ear, soft green bokeh behind. One clear subject, warm
light, nothing distracting. 896x896 PNG, under the 1 MiB gate cap.

## The program

`main.py` (pure Python standard library, no dependencies) copies the
shipped `dog.png` byte-for-byte to `/output/entry.png`. The output is
deterministic: every run produces an identical file.

Run locally:

```sh
MAKEFUN_OUTPUT=./output/entry.png python3 main.py
```

## License

MIT — see `LICENSE`.
