# Python Project - Application

Python Project Blueprint

## Development

Check the [Makefile](./Makefile) for automation as the initial step, it defines all project commands.

Short summary of commands in a desired order of use.

```shell
make venv # Create virtual environment (first step)

make install # Install dependencies (second step)
mske lock    # Lock dependencies
make upgrade # Upgrade dependencies

make lint   # Check the code style
make format # Fix style issues
make test   # Run tests

make build # Create distributable packages (artefacts)

# Set repository access configurations
# Alternative configuration is provided in the notes section
export TWINE_USERNAME=your_ldap_user
export TWINE_PASSWORD=your_ldap_password
export TWINE_REPOSITORY_URL="https://nexus.mycompany.com/repository/pypi-internal/"
make publish # Publish the artefacts

make clean # Remove all generated files

make all # In development (lock install upgrade lint test build)
```

## Usage

TODO

## Notes

### Troubleshooting

If virtualenv gets broken it will not expose binaries properly example:

```shell
make test
make: pytest: No such file or directory
```

In such case reset it by:

```shell
rm -rf .venv
make venv
make install
```

## References

- [Python](https://www.python.org)
- [Python - Releases](https://www.python.org/downloads/)
- [Python 3.14 - Documentation](https://docs.python.org/3.14/)
- [PIP](https://pip.pypa.io/en/stable/)
- [PyPI - Package Index](https://pypi.org)
- [pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
- [PyTest](https://docs.pytest.org/en/stable/)
- [Ruff - Linting](https://docs.astral.sh/ruff/)
- [Twine - Package Publishing](https://twine.readthedocs.io/en/stable/)
- [Emoji Library](https://openmoji.org/library/) - Used in Makefile
