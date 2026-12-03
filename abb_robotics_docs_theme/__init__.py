"""Sphinx theme for ABB Robotics documentation, based on the Read the Docs theme."""

from pathlib import Path

__version__ = "0.2.0"

_THEME_DIR = Path(__file__).parent


def _set_default_logo(app, config):
    # The ABB Robotics primary logo, red on white. A project can still set its own html_logo.
    if not config.html_logo:
        config.html_logo = str(_THEME_DIR / "static" / "images" / "abb_robotics_logo.svg")
    # The ABB mark alone, for the browser tab. A project can still set its own html_favicon.
    if not config.html_favicon:
        config.html_favicon = str(_THEME_DIR / "static" / "images" / "abb_favicon.svg")


def setup(app):
    app.setup_extension("sphinx_rtd_theme")
    app.add_html_theme("abb_robotics", str(_THEME_DIR))
    # Load the ABB Robotics colours after every other stylesheet, including those of extensions
    # such as sphinx-design, so they override their defaults.
    app.add_css_file("css/abb_robotics.css", priority=900)
    app.connect("config-inited", _set_default_logo)
    return {"version": __version__, "parallel_read_safe": True, "parallel_write_safe": True}
