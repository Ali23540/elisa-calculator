# ELISA calculator

A small Python script that estimates sample concentrations from an ELISA standard curve.

## Run it

    python elisa.py example_data.csv

Needs Python 3.6 or newer. No extra packages.

## Input format

A CSV file with the columns `name,type,concentration,od`.
`type` is `standard`, `blank` or `sample`. Concentrations are in pg/mL.

## How it works

1. Averages replicate wells and subtracts the blank.
2. Interpolates each sample between the two nearest standards, on a log concentration scale.
3. Reports samples outside the standard range as "out of range".

## Limits

For learning only. It does not fit a 4-parameter logistic curve, apply dilution factors
or check replicate variation. The example data is made up. Do not use it for GxP work.
