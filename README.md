<!--
© 2026 The University of Manchester, UK

Licensed under the Apache License, Version 2.0 (the “License”); you may not use this file except in compliance with the License. You may obtain a copy of the License at

<http://www.apache.org/licenses/LICENSE-2.0>

Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an “AS IS” BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License. 
-->

# Federated Learning RO-Crate Profile

**Note:** This is a first draft currently in active development.
## Federated Learning RO-Crate Profile

A RO-Crate profile for federated learning is being developed as part of the [Fed-A-Crate project](https://elixir-europe.org/how-we-work/scientific-programme/science/hdtr/genomic-data) within the [ELIXIR Human Data and Translational Research programme](https://elixir-europe.org/how-we-work/scientific-programme/science/hdtr).

## About the profile

See the profile website <https://esciencelab.org.uk/federated-learning-ro-crate-profile/>.

## How to use this repo

The `make_crate.py` Python script creates an example crate that represents the profile.

To run the scripts you must install the requirements listed in `requirements.txt`, e.g. `pip install -r requirements.txt`.

The scripts automatically run validation against the RO-Crate 1.1 specification when generating the RO-Crate. This should tell you if you did anything wrong according to the base spec (but does not mean that all entities are linked correctly). 

The script generates an RO-Crate in the `fl-crate` folder. To generate a HTML preview of the crate (useful for checking things are linked as intended):
```
npm install ro-crate-html
rochtml fl-crate/ro-crate-metadata.json
```

The `0.1/example` folder contains the example RO-Crate hosted on the [website](https://esciencelab.org.uk/federated-learning-ro-crate-profile/). This can be manually updated as required by copying from `fl-crate` (the folders are separated to prevent accidentally updating the live example while working on changes to the `make_crate.py` script).

## Where to find useful metadata and identifiers

* People: https://orcid.org/
* Organizations: https://ror.org/
* Places: https://www.geonames.org/v3/

## Licensing

Profile Crates and JSON-LD examples within this specification are distributed
under [CC0 1.0 Universal (CC0 1.0) Public Domain Dedication](https://creativecommons.org/publicdomain/zero/1.0/).

Other files, including the specification text and helper scripts, are licensed under the [Apache License, Version 2.0](http://www.apache.org/licenses/LICENSE-2.0).
