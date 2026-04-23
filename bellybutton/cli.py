"""Command-line interface."""

from __future__ import print_function

import os
import sys
import argparse
import subprocess
from collections import namedtuple
from textwrap import dedent

from bellybutton.exceptions import InvalidNode
from bellybutton.linting import lint_file
from bellybutton.parsing import load_config

try:
    from itertools import zip_longest
except ImportError:
    from itertools import izip_longest as zip_longest

from bellybutton.initialization import generate_config


PARSER = argparse.ArgumentParser()
SUBPARSERS = PARSER.add_subparsers()


LintingFailure = namedtuple('LintingFailure', 'failure path lineno line rule')


def success(msg):
    pass


def error(msg):
    pass


def cli_command(fn):
    """Register function as subcommand."""
    pass


@cli_command
def init(project_directory='.', force=False):
    """Initialize bellybutton config for project."""
    pass


def walk_python_files(root_dir):
    """Walk the specified directory, yielding paths for python source files."""
    pass


def open_python_files(filepaths):
    """For each specified filepath, yield (path, content) pairs."""
    pass


def get_git_modified(project_directory):
    """Get all modified filepaths between current ref and origin/master."""
    pass


def linting_failures(filepaths, rules):
    """Given a set of filepaths and a set of rules, yield all rule violations."""
    pass


@cli_command
def lint(modified_only=False, project_directory='.', verbose=False):
    """Lint project."""
    pass


def main():
    """Entrypoint for CLI."""
    args = PARSER.parse_args()
    exit_code = args.func(**{
        arg: getattr(args, arg)
        for arg in args.func.__code__.co_varnames[:args.func.__code__.co_argcount]
    })
    sys.exit(exit_code)


if __name__ == '__main__':
    main()
