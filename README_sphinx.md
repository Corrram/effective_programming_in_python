# Sphinx Documentation Generator

These steps generate HTML documentation from the docstrings of a Python package.
They assume a project managed with uv whose package lies in a `src` folder, like
`lecture6_testing/portfolio-analytics` with the package `src/portfolio_analytics`.
Run all commands in the project folder unless a step says otherwise.

## Installation

Use the package manager to install Sphinx and the Read the Docs theme as development dependencies.

```bash
uv add --group dev sphinx sphinx-rtd-theme
```

## Generating first documentation

1. Create a `docs` folder in the project folder and change into it:
    ```bash
    mkdir docs
    cd docs
    ```

2. Run the Sphinx quickstart:
    ```bash
    uv run sphinx-quickstart
    ```
    Select `y` for separate source and build directories, then enter the project name, author etc.
    This creates the folders `source` and `build` and a few more files in the `docs` folder.

3. Still in the `docs` folder, create one page per module of the package:
    ```bash
    uv run sphinx-apidoc -o ./source ../src/<package_name>
    ```
    For the example project, `<package_name>` is `portfolio_analytics`.
    Without a `src` folder, use `../<package_name>` instead.
    This creates `modules.rst` and `<package_name>.rst` in `docs/source`.

4. Add `modules` to the table of contents in `source/index.rst`, below `:caption: Contents:` and after an empty line:
    ```rst
    .. toctree::
       :maxdepth: 2
       :caption: Contents:

       modules
    ```

5. Adjust `source/conf.py`: at the top of the file, add
    ```python
    import os
    import sys

    sys.path.insert(0, os.path.abspath("../../src"))
    ```
    This lets Sphinx import the package. Without a `src` folder, use `"../../"` instead.
    If the path is wrong, the build prints `ModuleNotFoundError` and the module pages stay empty.

6. Adjust `source/conf.py`: in the general configuration, set
    ```python
    extensions = [
        "sphinx.ext.autodoc",
        "sphinx.ext.doctest",
        "sphinx.ext.napoleon",
        # "sphinx.ext.todo",
        # "sphinx.ext.viewcode",
    ]
    ```

7. Adjust `source/conf.py`: in the options for HTML output, set
    ```python
    html_theme = "sphinx_rtd_theme"
    html_static_path = ["_static"]
    ```

8. In the `docs` folder, build the documentation:
    ```bash
    uv run sphinx-build -b html ./source build/html
    ```
    Open `build/html/index.html` in a web browser to view it.

## Update documentation

1. Update the docstrings etc.
2. In the `docs` folder, repeat step 8.

### If the module structure changes

Delete the pages created by `sphinx-apidoc` in step 3 and repeat step 3.
Do not delete `index.rst` or pages you wrote yourself.
In the `docs` folder, run (bash)
```bash
rm source/modules.rst source/<package_name>*.rst
```
or (PowerShell)
```powershell
Remove-Item source\modules.rst, source\<package_name>*.rst
```

## Testing documentation

In the `docs` folder, run
```bash
uv run sphinx-build -b doctest ./source build/doctest
```
This runs the code examples (lines starting with `>>>`) in the documentation and checks that they give the expected output.
To treat warnings, such as reStructuredText syntax errors or failed imports, as errors, use
```bash
uv run sphinx-build -b html -W ./source build/html
```
