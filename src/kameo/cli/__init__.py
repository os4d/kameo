"""CLI entrypoint for Kameo."""

import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

import click


@click.group()
def kameo():
    """KaMeo CLI."""
