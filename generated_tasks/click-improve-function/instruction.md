
# Task: Replace Aliases When Reloading Configuration

## Objective

Update the `Config.read_config()` method in `examples/aliases/aliases.py` so that loading a configuration file replaces the existing aliases instead of retaining outdated aliases.

## Requirements

1. Read aliases from the `[aliases]` section of the supplied INI configuration file.
2. When a new configuration contains an `[aliases]` section, replace all previously loaded aliases with the new aliases.
3. When a new configuration does not contain an `[aliases]` section, clear the previously loaded aliases.
4. Preserve the existing public method name and method signature.
5. Do not modify unrelated functionality.

## Expected behavior

For example:

- First configuration: `push=push_cmd`, `deploy=deploy_cmd`
- Second configuration: `push=release_cmd`
- Expected aliases after the second load: only `push=release_cmd`

If the second configuration has no `[aliases]` section, the aliases dictionary must be empty.

## Validation

The solution must pass the automated tests provided with this task.
