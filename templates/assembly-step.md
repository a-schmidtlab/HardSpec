# Assemble <module>

<!-- Save as assembly/<module>.md. GitBuilding syntax: parts [name]{Qty: n} at first mention,
     tools [name]{Qty: 1, Cat: tool}; steps as "## Step n: <verb object>".
     One image per step: assembly/images/NN-short-name.jpg, about 1600 px wide, part centred, no people.
     The parts list at the top is derived from the steps (by hand until GitBuilding is used). -->

Model state: tag `gate-<name>-YYYY-MM` / commit <hash> · Duration: <min> · Skills: <none / soldering / ...>

## Parts

- [<part name>]{Qty: 1}

## Tools

- [<tool>]{Qty: 1, Cat: tool}

## Step 1: <verb object>

![<01-short-name>](images/<01-short-name>.jpg)

<One to three sentences.> **Torque <value> Nm.** **Check:** <what to inspect before continuing>.

## Step 2: <verb object>

![<02-short-name>](images/<02-short-name>.jpg)

<...>

## Finish

- Run <VER-NN, for example the leak test> and file the report in `tests/`.
