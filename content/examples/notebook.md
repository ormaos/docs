---
title: notebook
description: A Jupyter notebook of weekly sales with tax whose cells record their own steps with ormaos.record().
---

A Jupyter notebook, `report.ipynb`, that reads the sales of the week from `sales.csv`, leaves out single sales above 1000 (the key-account team handles those), adds tax and sums the week. Four of its cells run their step inside `with ormaos.record():`, so each step of a session is recorded as it runs.

- Source: [`ormaos-examples/use-cases/notebook`](https://github.com/ormaos/ormaos-examples/tree/ecaccccae3d1196216f7c39a89c1bc0d93be9216/use-cases/notebook)
- Guide: [Notebook](/python/guides/notebook/)

## Run it

`run_notebook.py` runs the cells from top to bottom in a new kernel with nbclient, writes the result to `report.executed.ipynb` and prints what the last cell printed. Or open `report.ipynb` in Jupyter and run the cells by hand.

```bash
pip install -r requirements.txt
pip install git+https://github.com/ormaos/ormaos-python
python run_notebook.py
```

{% output example="notebook" cmd="python run_notebook.py" /%}

## Recorded

The cells record themselves: there is no `ormaos run`. Each block is one recording.

{% output example="notebook" cmd="ormaos list" /%}

{% output example="notebook" cmd="ormaos tree r2" /%}
