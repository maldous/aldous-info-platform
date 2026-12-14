# Current validation boundary

Run the commands in [README](README.md#tests) against the selected source
revision. Record the source revision, changed paths, executor and actual result.
`scripts/check-export.py` validates the tracked application against the current
manifest and checks local asset and module links.

Source checks establish only their stated scope. They do not prove a live
deployment, account access, DNS, TLS, external-site availability or browser
behavior outside the exercised environment. A deployment requires the existing
publisher, the current live source and a separately authorised provider action.

Earlier validation observations are retained once in
[validation history](docs/archive/validation-history.md).
