# OrbitRights
A local review queue for licensing civilian environmental satellite datasets. Document conditions before reusing data in research and public reports; missing records never become approvals.

## Run
Requires Python 3.10+; no dependencies or network.
```sh
python orbitrights.py licenses.json requests.json --as-of 2026-12-08
python -m unittest -v
```
The CLI emits JSON indicating blocked, review required or ready for human review, with reasons and source references. Example records are entirely fictional. License records are manually entered by a reviewer; the program never interprets legal text or grants rights. An expiry date is treated as inclusive.

## Provenance
Independent software MVP addressing YC's Winter 2027 **Startups in a World of Abundant Space Access** by Ankit Gupta (https://www.ycombinator.com/rfs/). NASA's commercial data acquisition documentation illustrates variable licensing and approval requirements: https://science.nasa.gov/earth-science/csda/faqs/ . This project is not affiliated with YC or NASA. It is restricted to administrative license review; no imagery, coordinates, targeting, or satellite operations.

## Limits
No legal advice, automatic extraction, real vendor integration, identity verification, or permission enforcement. A qualified human must review original agreements and decide.
