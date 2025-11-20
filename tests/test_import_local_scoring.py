import os
import scoring


def test_scoring_module_is_local():
    # Confirm that the scoring module imported by tests is the local module
    module_path = os.path.abspath(scoring.__file__)
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    assert module_path.startswith(project_root), f"scoring module path {module_path} is not local to project {project_root}"
