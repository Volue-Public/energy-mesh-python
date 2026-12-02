Installation
----------------

To be able to communicate with a Mesh server using the Mesh Python SDK some initial setup is needed. Here we suggest one possible setup.

Git
**********

Git is a version control system. To be able to follow along using this guide you will need git to be able to install the Mesh Python SDK.

#. Download and install:

    * Go to `git-scm.com <https://git-scm.com/downloads>`_ and download the installer.

    * Installation with default settings should suffice.

#. Configure:

    Git needs to be configured with your name and email address::

        $ git config --global user.name "name"
        $ git config --global user.email "email_address"


GitHub
**********

GitHub is a cloud based storage for git repositories. The Mesh Python SDK is hosted on `GitHub <https://github.com/Volue-Public/energy-mesh-python>`_.

To be able to access the code you will need a GitHub user and that user needs to be given access by Volue.

If you don't have a GitHub user you can `join here <https://github.com/join>`_.


Python
**********

Mesh Python SDK works with Python 3.11, 3.12, 3.13, 3.14, and 3.15. Support for earlier and later versions is not guaranteed due to dependencies.
See the :ref:`versions:Python version support policy` for details on when Python versions are added and dropped.

#. Download and install (Windows):

    #. Go to `python.org <https://www.python.org/downloads/windows/>`_ and download the latest supported release.

    #. Follow installation instructions. Select "Add Python 3.xx to PATH" for easy access on the command line.

    #. For Python installation help refer to official `Python documentation <https://www.python.org/about/gettingstarted/>`_.


Development environment
***************************

To be able to use the Mesh Python SDK to communicate with a Mesh Server or to do development you will need to write Python code that uses the functionality in the Mesh Python package.

There are many ways to do this, but here we present one of them.

PyCharm
~~~~~~~~~~~~~~

PyCharm is an IDE designed to write and execute Python code.

When working with multiple python projects they may depend on different python versions and/or versions of external libraries. For this purpose, the standard library comes with a concept called `Virtual Environments and Packages <https://docs.python.org/3/tutorial/venv.html>`_ to help maintain these separate versions.

#. Download and install:

    a. Go `here <https://www.jetbrains.com/pycharm/download/#section=windows>`_ and download the installer.

    #. Run the installer and follow the steps in the installation wizard.

#. Create a `new project <https://www.jetbrains.com/help/pycharm/creating-and-running-your-first-python-project.html#creating-simple-project>`_.

#. Create a `python file <https://www.jetbrains.com/help/pycharm/creating-and-running-your-first-python-project.html#create-file>`_ for your code.

#. Good to know:

    a. PyCharm Terminal:

        'View' -> 'Tool Windows' -> 'Terminal' will bring up a command line where the virtual environment is activated.

        .. note::
            This is the command line where you should run commands for installing new packages. Example: 'python -m pip install <some_python_package>'.

    #. Execute a script:

        Right click on the <your_python_script>.py in the 'Project' view to the right in PyCharm and select 'Run'.


Mesh Python SDK
**********************

Depending on how you intend to use the Mesh Python SDK there are two ways to install it.

If you intend to use it to communicate with a Mesh Server you are a user. If you intend to contribute to development of the SDK you are a developer.

.. _Setup for users:

Setup for users (recommended)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

As a user you can install the Mesh Python SDK using Python's standard package manager system `pip <https://packaging.python.org/en/latest/tutorials/installing-packages/>`_::

    python -m pip install git+https://github.com/Volue-Public/energy-mesh-python

.. note::
    See :doc:`versions` if you need a specific Mesh version.


Setup for users (offline environments)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To install the Mesh Python SDK on a machine without internet connection, you first need to
prepare the required wheel packages on a machine with internet connection and then copy them to the
target machine.

.. important::
    The machine used to prepare the wheels **must have the same Python version and
    platform** (e.g. Windows/Linux, 64-bit) as the target offline machine. Wheel files
    contain platform-specific tags (e.g. ``cp313-cp313-win_amd64``) and are not
    interchangeable between Python versions or platforms.

**Step 1 — Build wheels (on a machine with internet access)**

Build the Mesh Python SDK wheel together with all of its runtime dependencies::

    # Replace X.Y.Z with the appropriate volue.mesh package version
    python -m pip wheel git+https://github.com/Volue-Public/energy-mesh-python@vX.Y.Z -w ./offline_installer

This will:

- Build the ``volue.mesh`` package into a ``.whl`` file.
- Download pre-built wheels for all runtime dependencies into the same directory.

.. note::
    See :doc:`versions` if you need a specific Mesh version.

**Step 2 — Copy to the target machine**

Copy the entire `offline_installer` directory to the target machine.

**Step 3 — Install on the target machine**

Finally, run the following in the directory with the copied wheels::

    python -m pip install volue.mesh --no-index --find-links ./offline_installer

.. _Setup for developers:

Setup for developers
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. Clone the repository::

    git clone https://github.com/Volue-Public/energy-mesh-python.git

#. Install Poetry:

    This library uses `Poetry`_ for development, installation and packaging. To
    work with the repository you should `install poetry <https://github.com/python-poetry/poetry#installation>`_.
    The steps below assume Poetry binary is added to your PATH.

    To install all our development and runtime dependencies to a virtual environment go to the Mesh Python SDK repository directory and run::

      poetry install

    To create a package run::

      poetry build

    This will also (re)generate our grpc/protobuf sources, and should be ran after making changes to proto file(s).

    To run arbitrary commands in the Poetry environment run::

      poetry run {command}
      # e.g.: poetry run python src\volue\mesh\examples\get_version.py

    Or use::

      poetry shell
      # then e.g.: python src\volue\mesh\examples\get_version.py

    to drop into a shell with the dependencies available.

#.  For the development we are using `Black <https://github.com/psf/black>`_
    auto formatter. It is added as a development dependency and installed
    automatically by Poetry, so you don't need to install anything extra.
    Before committing your changes and creating a Pull Request to Python SDK
    repository make sure the code is correctly formatted, by running::

        poetry run black .

    Most IDEs have options to automate the usage of auto formatters like
    *Black*, e.g.: the formatting can be executed on file save, so you don't
    need to make an explicit call like presented above.

Tests
=====

There are different types of tests. Some tests require running Mesh server
instance with specific test model named: SimpleThermalTestModel. Such tests are
marked with `database`. Other types like `unittest` do not require Mesh server
at all. To see all types of tests see `markers` in [tool.pytest.ini_options]
section in pyproject.toml file.

Pytest allows you to `specify <https://docs.pytest.org/en/latest/how-to/usage.html#specifying-which-tests-to-run>`_
which tests to run. For example, to check all tests except authentication and
long tests::

    poetry run pytest -m "not authentication and not long"


When submitting a new Pull Request the tests are run automatically using GitHub
Actions.


Dependencies
=============

The Mesh Python SDK depends on the Python standard library, but also `gRPC <https://grpc.io/>`_ and `Apache Arrow <https://arrow.apache.org/>`_.

These dependencies are managed, installed and referenced by the library using `Poetry`_.
No additional dependencies should be needed after running the pip install.

.. _Poetry: https://python-poetry.org/docs/

.. _Dependency pinning strategy:

Pinning strategy
^^^^^^^^^^^^^^^^

The Mesh Python SDK communicates with the Mesh server using gRPC. The gRPC and
protobuf Python sources (`*_pb2_grpc.py` and `*_pb2.py` files) are generated
from the `.proto` files with `grpcio-tools` when the `volue.mesh` package is
built.

The generated sources check the versions of the `grpcio` and `protobuf`
packages installed in your environment and refuse to work if any of them is
**older** than the version the sources were generated for. For example::

    RuntimeError: The grpc package installed is at version 1.85.1, but the generated code in volue/mesh/proto/auth/v1alpha/auth_pb2_grpc.py depends on grpcio>=1.86.0.

To make sure this does not happen we use the following strategy:

- `grpcio-tools`, used only for building the package, is pinned to an **exact**
  version. This makes the generated sources the same no matter when and where
  the package is built.
- `poetry-core`, used only for building the package, is also pinned to an
  **exact** version. It decides which files are packaged and what metadata the
  package gets.
- Dependencies of `grpcio-tools` (`grpcio`, `protobuf` and `setuptools`) are
  **not pinned** in the build environment, pip installs their latest allowed
  versions. They are not used when generating the sources, because
  `grpcio-tools` contains its own copy of the protobuf compiler.
- `grpcio` and `protobuf`, used when running the package, have **lower bounds**
  equal to the versions the pinned `grpcio-tools` generates the sources for.
  When installing `volue.mesh`, pip upgrades those packages if needed or
  reports a conflict if some other package in your environment does not allow
  it.
- There are **no upper bounds** on `grpcio` and `protobuf`, so you can upgrade
  them without waiting for a new Mesh Python SDK release, e.g. to get security
  fixes.

.. note::
    Mesh Python SDK versions up to 1.18.0 (inclusive) generate the sources
    with the latest `grpcio-tools` version available at installation time.
    The declared lower bounds of `grpcio` and `protobuf` are therefore not
    enough. If you get an error like the one above, upgrade the reported
    package, e.g.::

        python -m pip install --upgrade grpcio protobuf

The pinned `grpcio-tools` version is chosen from the oldest minor release that
supports all Python versions supported by the Mesh Python SDK. From that minor
release we take the latest patch release available at the time of changing the
pin.

The pin is not updated proactively when newer `grpcio-tools` versions are
released. It is changed only when needed, e.g. to support a new Python
version, and always together with the `grpcio` and `protobuf` lower bounds.

.. _Version compatibility:

Version compatibility
=====================

The Mesh Python SDK will perform the version compatibility check:

- when connecting to the Mesh server for the synchronous code
- when creating a Mesh session for the asynchronous code

The Mesh Python SDK will ask the server for its version number
and will validate it according to the rules found in the :doc:`versions` section.

The Mesh server will also perform the version compatibility check based on the version
sent by the Mesh Python SDK in the gRPC request metadata.
For the version metadata to be correctly populated, the `volue.mesh` package
should be installed using the :ref:`recommended procedure <Setup for users>`.
When using the Mesh Python SDK directly from the source,
the version compatibility check will be skipped.
