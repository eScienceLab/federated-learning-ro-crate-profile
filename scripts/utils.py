# Helper functions for Profile Crate creation
import json
import subprocess
from subprocess import CalledProcessError
import traceback

from rocratepcc import UsedType
from rocrate_validator import services, models

####################
# helper functions #
####################


def load_types_from_context_file(context_file: str) -> list[UsedType]:
    with open(context_file, "r") as f:
        c = json.load(f)
        context = c.get("@context", None)
        if not context:
            raise ValueError('no "@context" found in input file')
        return [UsedType(iri=iri, name=key) for key, iri in context.items()]


def make_crate_preview(profile_dir: str):
    try:
        subprocess.run(["rochtml", f"{profile_dir}/ro-crate-metadata.json"], check=True)
    except CalledProcessError as e:
        traceback.print_exception(e)
        print(
            "Could not generate HTML preview. Ensure you have the rochtml command installed (`npm install -g ro-crate-html`)."
        )


#####################
#  crate validation #
#####################
def validate_crate(crate_uri):
    # Create an instance of `ValidationSettings` class to configure the validation
    settings = services.ValidationSettings(
        # Set the path to the RO-Crate root directory
        rocrate_uri=crate_uri,
        # Set the requirement level for the validation
        requirement_severity=models.Severity.REQUIRED,
        # requirement_severity=models.Severity.RECOMMENDED, # use for best practices!
    )

    # Call the validation service with the settings
    result = services.validate(settings)

    # Check if the validation was successful
    if not result.has_issues():
        print("RO-Crate is valid!")
    else:
        print("RO-Crate is invalid!")
        # Explore the issues
        for issue in result.get_issues():
            # Every issue object has a reference to the check that failed, the severity of the issue, and a message describing the issue.
            print(
                f'Detected issue of severity {issue.severity.name} with check "{issue.check.identifier}": {issue.message}'
            )
