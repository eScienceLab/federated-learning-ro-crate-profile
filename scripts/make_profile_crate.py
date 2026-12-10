from rocratepcc import (
    Author,
    Example,
    License,
    Profile,
    RootDataEntity,
    Specification,
    TextualResource,
    UsedType,
)
from rocratepcc.py.main import Organization
from arctrl.rocrate import LDNode

from utils import load_types_from_context_file, make_crate_preview, validate_crate

#######################################
# PROFILE METADATA                    #
# update these parts for your profile #
#######################################

# Version of the profile (use semantic versioning if possible)
version = "0.1"
version_tag = "0.1"  # github tag

# Path where your versioned profile files live, relative to the `scripts/` directory
profile_dir = f"../{version}/"

# List all types which are used in this profile.
# List them individually with the `UsedType` class, and/or load from a `context.json` file.
# Retain the default CreativeWork and Profile lines below - all profiles use these.
types = [
    UsedType(iri="https://schema.org/CreativeWork", name="CreativeWork"),
    UsedType(iri="http://www.w3.org/ns/dx/prof/Profile", name="Profile"),
    UsedType(iri="http://schema.org/CreateAction", name="CreateAction"),
    UsedType(iri="http://schema.org/SoftwareSourceCode", name="SoftwareSourceCode"),
    UsedType(iri="http://schema.org/SoftwareApplication", name="SoftwareApplication"),
    UsedType(iri="https://bioschemas.org/ComputationalWorkflow", name="ComputationalWorkflow"),
    UsedType(iri="http://schema.org/PropertyValue", name="PropertyValue"),
]

# List all authors of this profile
# format: Author(orcid="<16 digit ORCID>", name="<name>")
# do not include the "https://orcid.org/" prefix
authors = [
    Author(orcid="0000-0002-0035-6475", name="Eli Chadwick"),
    Author(orcid="0000-0002-2997-5990", name="Ana T. Freitas"),
    Author(orcid="0000-0001-5393-3195", name="Carles Hernandez")
]

# list funding projects or organizations
# this may be a list of Organization entries if needed, like the authors
funder = Organization(name="The University of Manchester", url="https://ror.org/027m9bs27")

# Keywords help people find your profile. Add relevant keywords for your domain.
keywords = [
    "federated learning",
    "machine learning",
]

# Identifier of the root data entity of the profile
# ideally this is a persistent identifier like a w3id
# but you can also use the GitHub Pages URL
# if there is no url available then use "./"
id = f"https://w3id.org/ro/fl-crate/{version}"

# Name of the profile
name = "Federated Learning RO-Crate Profile"

# Description of the profile
description = "This profile provides guidance on how to describe federated learning processes using RO-Crate."

# License by which the profile is published
license_rde = License(
    iri="https://spdx.org/licenses/Apache-2.0", name="Apache License 2.0"
)
# OPTIONAL - use a different license for the metadata.
# It's recommended to use a more permissive license (e.g. CC0) to enable reuse of the metadata.
# if you don't want to do this, instead set license_metadata = license_rde.
license_metadata = License(
    iri="https://spdx.org/licenses/CC0-1.0", name="Creative Commons Zero v1.0 Universal"
)

#######################################
# PROFILE RESOURCES                   #
# update these parts for your profile #
#######################################

# Resources for the profile (specifications, examples, etc.) are described using the TextualResource class:
# TextualResource(
#     name="<name>",
#     file_path=f"<path/URL of the resource>",
#     encoding_format="<MIME type>",
# )
# Using URLs for resources is recommended, as the profile metadata may travel without
# the other resources when used in other crates.
# You can use GitHub/GitHub Pages URLs for this, you don't need PIDs for every resource.

# Specifications
# List of the resources used as specifications for this profile.
# It's recommended to include at a minimum:
# 1) profile Markdown
# 2) profile HTML (webpage)
# 3) custom profile context, if relevant
specifications = [
    TextualResource(
        name="Federated Learning RO-Crate Profile description (Markdown)",
        file_path=f"https://github.com/eScienceLab/federated-learning-ro-crate-profile/blob/main/{version}/profile.md",
        encoding_format="text/markdown",
    ),
]

# Examples
# List of the resources used as examples for this profile (typically an example crate)
example = [
    TextualResource(
        name="Federated Learning RO-Crate (RO-Crate JSON-LD)",
        file_path=f"https://github.com/eScienceLab/federated-learning-ro-crate-profile/blob/main/{version}/example/ro-crate-metadata.json",
        encoding_format="application/ld+json",
    ),
    TextualResource(
        name="Federated Learning RO-Crate (RO-Crate HTML preview)",
        file_path=f"https://github.com/eScienceLab/federated-learning-ro-crate-profile/blob/main/{version}/example/ro-crate-preview.html",
        encoding_format="text/html",
    ),
]

# You can additionally include collections of guidance resources (e.g. implementation guides)
# and constraint resources (e.g. SHACL files) following the pattern above.

# List of all the resource descriptors.
# If you added guidance & constraint resources above, uncomment the relevant lines and include them here.
resourceDescriptors = [
    Specification(specifications),
    Example(example),
    # Guidance()
    # Constraint()
]

######################################
# ASSEMBLING THE PROFILE CRATE       #
# automated, should not need editing #
######################################

# The root data entity of the profile
rootEntity = RootDataEntity(
    id=id,
    name=name,
    description=description,
    license=license_rde,
    used_types=types,
    resource_descriptors=resourceDescriptors,
    authors=authors,
    keywords=keywords,
    version=version,
)

# add funding
rootEntity.SetProperty("http://schema.org/funder", funder)

# Profile entity
profile = Profile(
    rootEntity, license=license_metadata, ro_crate_spec="https://w3id.org/ro/crate/1.3"
)

# Convert the profile to a JSON-LD string
string = profile.ToROCrateJsonString(spaces=2)

# override the base RO-Crate context version
# due to upstream weirdness in ROCratePCC
# can be removed when https://github.com/nfdi4plants/ROCratePCC/issues/4 is complete
string = string.replace(
    "https://w3id.org/ro/crate/1.2/context", "https://w3id.org/ro/crate/1.3/context"
)

# Write the string to a file "ro-crate-metadata.json"
with open(f"{profile_dir}/ro-crate-metadata.json", "w", encoding="utf-8") as f:
    f.write(string)

print("RO-Crate generated. Validating...")

validate_crate(profile_dir)

print("Writing HTML preview...")

make_crate_preview(profile_dir)
