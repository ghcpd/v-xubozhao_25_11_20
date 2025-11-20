import pathlib


def test_readme_default_mode_format():
    readme = pathlib.Path(__file__).parents[1].joinpath("README.md").read_text()

    # The documentation should explicitly state the default mode without extra
    # Markdown code backticks around the quoted value so the human-readable form
    # matches the implementation expectation used by other tests.
    assert 'Default: "normal"' in readme
    assert 'Default: `"normal"`' not in readme
